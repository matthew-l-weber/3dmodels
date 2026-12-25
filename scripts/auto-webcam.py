#apt update
#apt install -y curl nano python3-urllib3

# https://cppsecrets.com/users/134719711011510411710810811211564103109971051084699111109/Python-Difference-between-urllib-urllib2-urllib3-packages.php

import json
import urllib3
import psutil
import os
import time


def octoprint(path):
  http = urllib3.PoolManager()
  r = http.request("GET", "http://192.168.1.71/api/{}".format(path), headers={"X-Api-Key": "E611D32613E74336B7CE3912B23068F4"})
  return json.loads(r.data)


def checkWebcamD():
  for proc in psutil.process_iter():
    if proc.name() == "mjpg_streamer":
      return True
  return False


if __name__ == "__main__":

  while True:
    printer = octoprint("job")
    if "Offline" in printer['state'] or "Operational" in printer['state']:
      print("Webcam off")
      if checkWebcamD():
       os.system("/bin/s6-svc -d  /run/s6/services/mjpg-streamer/")

# v4l2-ctl -d /dev/video0 --list-ctrls
# v4l2-ctl -d /dev/video0 --set-ctrl=saturation=128
# v4l2-ctl -d /dev/video0 --set-ctrl=contrast=20

    if "Printing" in printer['state']:
      print("Printing...")
    # If we are printing, check the webcam
    # if the webcam service is not running, turn it on
      if not checkWebcamD():
        print("Turning webcam on")
        os.system("/bin/s6-svc -u /run/s6/services/mjpg-streamer/")
    time.sleep(60)

