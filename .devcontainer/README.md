# Sandboxed agent devcontainer

The agent container has **no direct egress**. It sits on `sandbox_net`
(`internal: true`) with a read-only root, no capabilities, and
`no-new-privileges`, and reaches the outside world only through the
`egress-proxy` sidecar, which enforces a host-owned allowlist and appends
every decision to a JSONL audit log.

```text
host: ~/agent-stack/proxy.py ──:ro──▶ egress-proxy ──▶ internet (allowlist only)
host: ~/agent-stack/secrets.env ─:ro──▶ egress-proxy     (header injection)
host: ~/agent-stack/logs/egress.jsonl ◀──:rw── egress-proxy (audit log)
repo ─:rw──▶ agent:/work        agent ──▶ egress-proxy:8888 (HTTP/S_PROXY)
repo/.devcontainer ─:ro──▶ agent:/work/.devcontainer      (policy is read-only)
~/.local/bin ─:ro──▶ agent  ~/.config+share/{opencode,muse,antigravity} ─:rw──▶ agent
~/.gemini ─:rw──▶ agent     test-db ◀──▶ agent (sandbox_net only)
```

## Quickstart (host)

```bash
bash .devcontainer/host-init.sh   # once: ~/agent-stack + state dirs
HOST_UID="$(id -u)" HOST_GID="$(id -g)" devcontainer up --workspace-folder .
devcontainer exec --workspace-folder . opencode --auto  # or: muse --yolo, agy --dangerously-skip-permissions
tail -f ~/agent-stack/logs/egress.jsonl           # watch ALLOW/DENY live
```

`host-init.sh` never overwrites existing host files; if your
`~/agent-stack/proxy.py` drifts from
`.devcontainer/egress-proxy/proxy.py` it prints a `diff` hint.

## What is sandboxed, exactly

- **Network:** `agent` and `test-db` are on `sandbox_net` (`internal: true`).
  Only `egress-proxy` also sits on `egress_net` and can dial out.
- **Egress policy:** `ALLOW_HOSTS` in `docker-compose.yml`
  (overridable per-boot with `AGENT_ALLOW_HOSTS`). Match is exact-or-subdomain,
  case-insensitive; anything else gets `403`, and anything unlisted is denied
  by default. A single `*` entry allows all hosts (explicit opt-out of
  filtering, for debugging only). Default covers `github.com`,
  `registry.npmjs.org`, `opencode.ai`, `googleapis.com`, `meta.com`,
  `meta.ai`, `antigravity.google`, `antigravity.google.com`.
- **Audit:** every proxied request appends
  `{"ts","decision","method","host","port","path"}` to
  `~/agent-stack/logs/egress.jsonl` (mode `0600`). Secret values are never logged.
- **Secrets:** `~/agent-stack/secrets.env` lines of
  `host|Header-Name|value` are injected by the proxy into forwarded plain-HTTP
  requests for that host. The file is mounted into `egress-proxy` only, never
  into `agent`.
- **Filesystem:** `agent` runs read-only + `cap_drop: ALL` +
  `no-new-privileges` as `${HOST_UID}:${HOST_GID}`. Writable: `/work` (the repo),
  `/tmp`, `$HOME` (tmpfs, ephemeral), and the mounted agent state dirs.
  `/work/.devcontainer` is overlaid `:ro` from `docker-compose.yml`, directly
  after the workspace mount (`devcontainer.json` `mounts` cannot own it — the
  CLI re-emits that entry as `:rw`). The tmpfs mounts carry explicit
  `uid/gid/mode`, otherwise they land owned by the userns root and lock the
  user out of `$HOME`.
- **Preflight:** every `devcontainer up` runs `post-start` plus a fail-closed
  check — no `~/.ssh`, and `https://example.com` must return `000` (no route)
  or `403` (proxy denial). `agent` also waits on both sidecars' healthchecks.

## Allowing a new host

1. Run the tool, then find what was blocked:
   `grep '"decision":"DENY"' ~/agent-stack/logs/egress.jsonl | tail`
2. Either export it for one boot (`AGENT_ALLOW_HOSTS="github.com,..." devcontainer up ...`)
   or extend the `ALLOW_HOSTS` default in `docker-compose.yml`.

Example: opencode with an Anthropic-backed model needs `api.anthropic.com`;
PyPI installs need `pypi.org,files.pythonhosted.org`.

## Agent quickstart: up / exec / logs / whitelist

All commands run on the host from the repo root. The container may not be
running until `devcontainer up`.

**Boot** (one-time setup first, then boot; re-run `up` to pick up
`docker-compose.yml` / `devcontainer.json` changes — add
`--remove-existing-container` when mounts or the image changed):

```bash
bash .devcontainer/host-init.sh   # once: ~/agent-stack + state dirs
HOST_UID="$(id -u)" HOST_GID="$(id -g)" devcontainer up --workspace-folder .
```

**Exec** (one command, or an interactive shell; `sh -c '...'` quotes as usual):

```bash
devcontainer exec --workspace-folder . make scad FILE=models/my-part/design.scad
devcontainer exec --workspace-folder . sh -c 'touch /work/.devcontainer/probe'  # must fail: read-only
devcontainer exec --workspace-folder . bash    # interactive shell
devcontainer exec --workspace-folder . muse    # or: opencode, agy
```

**Logs** (host-owned, outside the repo so the agent cannot tamper with them):

```bash
tail -f ~/agent-stack/logs/egress.jsonl                          # watch ALLOW/DENY live
grep '"decision":"DENY"' ~/agent-stack/logs/egress.jsonl | tail  # what was just blocked
```

**Whitelist** (when a tool needs a host that shows up as `DENY`): export it
for one boot, or extend the default, then re-`up`:

```bash
AGENT_ALLOW_HOSTS="github.com,api.anthropic.com,..." \
  HOST_UID="$(id -u)" HOST_GID="$(id -g)" devcontainer up --workspace-folder .
# or: extend the ALLOW_HOSTS default in docker-compose.yml, then re-up
```

Match is exact-or-subdomain, case-insensitive. Example: opencode with an
Anthropic-backed model needs `api.anthropic.com`; PyPI installs need
`pypi.org,files.pythonhosted.org`.

**Per-agent notes:**

- **muse/opencode/agy** run from the `:ro` `~/.local/bin` mount with their
  host state (`~/.config`, `~/.local/share`, `~/.gemini`) mounted `:rw`, so
  auth, sessions, and settings carry over and persist.
- **muse** sets `MUSE_NO_AUTO_UPDATE=1` in the container because its install
  dir is read-only; update it on the host (`muse` outside the container).
  Its runtime API host is `api.meta.ai` (covered via `meta.ai`); login/update
  hosts are only needed on the host.
- **agy** is the Antigravity CLI: state in `~/.gemini` + `~/.config/antigravity`
  + `~/.local/share/antigravity`, API on `antigravity.google(_com)` (in the
  default allowlist).
- **opencode** installs to `~/.opencode/bin`, which is not on the container
  `PATH`; the binary is file-mounted `:ro` onto `/usr/local/bin/opencode`
  (not `~/.local/bin` — a file mount cannot live under another `:ro` bind,
  and a symlink won't work since its target isn't visible in the container).
  Install/update opencode on the host; self-update inside the container
  fails read-only, by design.
- Agent binaries respect `HTTP(S)_PROXY`/`NO_PROXY` (both cases are exported);
  `test-db` is on `NO_PROXY` and reachable at
  `postgres://app:testonly-password@test-db:5432/app_test`.

## CAD notes (read-only implications)

- `make scad/cad/verify/render/test` work unchanged; the agent image is this
  repo's CAD `Dockerfile`, and `/opt/cad-venv` is on `PATH`.
- Printer config moved out of `$HOME` to
  `/opt/cad-devcontainer/config/printer-ender3v2.env` (image HOME is tmpfs);
  `PRINTER_PROFILE` points there.
- No `apt`/`pip` installs into the system image at runtime (read-only root).
  Runtime installs are ephemeral by design (`/tmp`, `$HOME`, or a venv under
  `/work`); to add system packages, extend the `Dockerfile` and rebuild.
- Git works over `https://` through the proxy; there are no SSH keys and no
  SSH route in the sandbox, so use HTTPS remotes.

## Troubleshooting

- `devcontainer up` fails in `egress-proxy`: run `host-init.sh` first —
  a missing `~/agent-stack/proxy.py` bind source makes docker create a
  directory in its place; delete it and re-run init.
- `opencode` missing (or a directory) in the container: same cause with a
  different source — `~/.opencode/bin/opencode` was absent at `up`, so
  docker created a directory at the file path. Delete it, install opencode
  on the host, and re-`up` with `--remove-existing-container`.
- Root-owned `~/.config/...` dirs: same cause (skipped init). `sudo chown`
  back to yourself, then run init.
- `postStartCommand` failure: `example.com` returned something other than
  `000`/`403` (proxy misconfigured or bypassed), or `~/.ssh` exists in the
  container. Inspect with `devcontainer exec` and fix before trusting the sandbox.
- `test-db` data is on `tmpfs`: wiped on every stop, by design.
