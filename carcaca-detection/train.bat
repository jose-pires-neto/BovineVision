@echo off
cd /d %~dp0
darknet_src\build\darknet\x64\darknet.exe detector train data\carcaca.data cfg\carcaca-yolov3-tiny.cfg darknet_src\build\darknet\x64\yolov3.weights -map
pause