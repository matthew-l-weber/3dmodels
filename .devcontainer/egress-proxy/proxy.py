"""Fail-closed egress proxy: allowlist + header injection + JSONL audit log.

Stdlib only. Embedded VERBATIM in ~/.local/bin/agent-sbx (heredoc) -- keep
the two byte-identical (extract the heredoc and cmp). The env-driven bind
block serves both launchers: sidecar defaults (0.0.0.0:8888), agent-sbx
passes PROXY_HOST=127.0.0.1 PROXY_PORT=0 plus a port-file argv.

Environment:
  ALLOW_HOSTS   Comma-separated bare hostnames. A request host matches when it
                equals an entry or is a subdomain of one (case-insensitive).
                Empty/unset allows nothing (fail-closed). A single "*"
                entry allows all hosts (explicit opt-out of filtering).
  SECRETS_FILE  Optional file of per-host credentials, one per line:
                  host|Header-Name|value
                The header is attached to forwarded non-CONNECT requests for
                that host when present (exact-host match, lowercased). Normal
                HTTPS uses CONNECT and is tunnelled opaquely, so no header is
                injected there. Values are never written to the audit log.
  LOG_FILE      JSONL audit log; one {"ts","decision","method","host","port",
                "path"} object per request, created mode 0600.
  PROXY_HOST/PROXY_PORT  Bind address (defaults 0.0.0.0:8888).
"""

import datetime
import http.client
import json
import os
import select
import socket
import socketserver
import ssl
import sys
import threading
import urllib.parse

ALLOW = {
    h.strip().lower().rstrip(".")
    for h in os.environ.get("ALLOW_HOSTS", "").split(",")
    if h.strip()
}
ALLOW_ALL = "*" in ALLOW
INJECT = {}
secrets_path = os.environ.get("SECRETS_FILE", "")
if secrets_path and os.path.isfile(secrets_path):
    with open(secrets_path, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("|", 2)
            if len(parts) == 3:
                INJECT[parts[0].strip().lower()] = (parts[1].strip(), parts[2].strip())

LOG_FILE = os.environ.get("LOG_FILE", "")
LOG_LOCK = threading.Lock()

def allowed(host: str) -> bool:
    if ALLOW_ALL:
        return True
    host = host.lower().rstrip(".")
    return any(host == a or host.endswith("." + a) for a in ALLOW)

def get_header(headers: dict, name: str, default: str = "") -> str:
    lname = name.lower()
    for k, v in headers.items():
        if k.lower() == lname:
            return v
    return default

def read_chunked(rfile) -> bytes:
    chunks = []
    while True:
        line = rfile.readline(65536)
        if not line:
            raise ValueError("truncated chunked request body")
        size = int(line.split(b";", 1)[0].strip(), 16)
        if size == 0:
            while True:
                trailer = rfile.readline(65536)
                if trailer in (b"\r\n", b"\n", b""):
                    break
            return b"".join(chunks)
        data = rfile.read(size)
        if len(data) != size:
            raise ValueError("truncated chunk")
        chunks.append(data)
        rfile.read(2)  # trailing CRLF

def log_event(decision: str, method: str, host: str, port: int, path: str = "") -> None:
    if not LOG_FILE:
        return
    entry = {
        "ts": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "decision": decision,
        "method": method.upper(),
        "host": host.lower().rstrip("."),
        "port": port,
        "path": path,
    }
    with LOG_LOCK:
        fd = os.open(LOG_FILE, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        with os.fdopen(fd, "a", encoding="utf-8") as lf:
            lf.write(json.dumps(entry) + "\n")

class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        line = self.rfile.readline(65536).decode("latin1").strip()
        if not line:
            return
        parts = line.split()
        if len(parts) < 3:
            return
        method, target, _ = parts[0], parts[1], parts[2]

        headers = {}
        while True:
            hline = self.rfile.readline(65536).decode("latin1")
            if hline in ("\r\n", "\n", ""):
                break
            if ":" in hline:
                k, v = hline.split(":", 1)
                headers[k.strip()] = v.strip()

        if method.upper() == "CONNECT":
            host, _, port_s = target.partition(":")
            port = int(port_s or "443")
            if not allowed(host):
                log_event("DENY", method, host, port)
                self.wfile.write(b"HTTP/1.1 403 Forbidden\r\nConnection: close\r\n\r\n")
                return
            log_event("ALLOW", method, host, port)
            try:
                upstream = socket.create_connection((host, port), timeout=10)
            except OSError:
                self.wfile.write(b"HTTP/1.1 502 Bad Gateway\r\nConnection: close\r\n\r\n")
                return
            self.wfile.write(b"HTTP/1.1 200 Connection Established\r\n\r\n")
            self.wfile.flush()
            conns = [self.connection, upstream]
            try:
                while True:
                    r, _, _ = select.select(conns, [], [], 60)
                    if not r:
                        break
                    for s in r:
                        data = s.recv(65536)
                        if not data:
                            return
                        (upstream if s is self.connection else self.connection).sendall(data)
            finally:
                upstream.close()
            return

        parsed = urllib.parse.urlsplit(target)
        scheme = (parsed.scheme or "http").lower()
        host = parsed.hostname or get_header(headers, "Host").split(":")[0]
        default_port = 443 if scheme == "https" else 80
        try:
            port = parsed.port or default_port
        except ValueError:
            host = host or ""
            port = default_port
            log_event("DENY", method, host, port, parsed.path or "/")
            self.wfile.write(b"HTTP/1.1 400 Bad Request\r\nConnection: close\r\n\r\n")
            return
        clean_path = parsed.path or "/"
        if scheme not in ("http", "https") or not host or not allowed(host):
            log_event("DENY", method, host or "", port, clean_path)
            self.wfile.write(b"HTTP/1.1 403 Forbidden\r\nConnection: close\r\n\r\n")
            return

        log_event("ALLOW", method, host, port, clean_path)

        # Read the request body before forwarding (handle chunked uploads too).
        transfer_encoding = get_header(headers, "Transfer-Encoding").lower()
        try:
            if "chunked" in transfer_encoding:
                body = read_chunked(self.rfile)
            else:
                length = int(get_header(headers, "Content-Length", "0") or "0")
                body = self.rfile.read(length) if length > 0 else None
        except (ValueError, OSError):
            log_event("DENY", method, host, port, clean_path)
            self.wfile.write(b"HTTP/1.1 400 Bad Request\r\nConnection: close\r\n\r\n")
            return

        out_headers = {
            k: v for k, v in headers.items()
            if k.lower() not in (
                "proxy-connection", "connection", "host",
                "content-length", "transfer-encoding",
            )
        }
        if host.lower() in INJECT:
            hk, hv = INJECT[host.lower()]
            out_headers = {k: v for k, v in out_headers.items() if k.lower() != hk.lower()}
            out_headers[hk] = hv

        req_path = clean_path
        if parsed.query:
            req_path += "?" + parsed.query
        conn_cls = http.client.HTTPSConnection if scheme == "https" else http.client.HTTPConnection
        if scheme == "https":
            conn = conn_cls(host, port, timeout=30, context=ssl.create_default_context())
        else:
            conn = conn_cls(host, port, timeout=30)
        try:
            conn.request(method, req_path, body=body, headers=out_headers)
            resp = conn.getresponse()
            payload = resp.read()
            self.wfile.write(f"HTTP/1.1 {resp.status} {resp.reason}\r\n".encode("latin1"))
            for rk, rv in resp.getheaders():
                if rk.lower() in ("transfer-encoding", "connection", "content-length"):
                    continue
                self.wfile.write(f"{rk}: {rv}\r\n".encode("latin1"))
            self.wfile.write(f"Content-Length: {len(payload)}\r\nConnection: close\r\n\r\n".encode("latin1"))
            self.wfile.write(payload)
        except OSError:
            self.wfile.write(b"HTTP/1.1 502 Bad Gateway\r\nConnection: close\r\n\r\n")
        finally:
            conn.close()

class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

# Bind address is env-driven so this one file serves both launchers:
#  - devcontainer egress-proxy sidecar: PROXY_HOST/PROXY_PORT unset -> 0.0.0.0:8888
#  - bubblewrap agent-sbx style:        PROXY_HOST=127.0.0.1 PROXY_PORT=0 + port-file argv
# (agent-sbx embeds this file verbatim -- see the module docstring.)
PROXY_HOST = os.environ.get("PROXY_HOST", "0.0.0.0")
PROXY_PORT = int(os.environ.get("PROXY_PORT", "8888"))
srv = Server((PROXY_HOST, PROXY_PORT), Handler)
if len(sys.argv) > 1:
    with open(sys.argv[1], "w", encoding="utf-8") as pf:
        pf.write(str(srv.server_address[1]))
srv.serve_forever()
