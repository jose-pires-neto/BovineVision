@echo off
cd /d %~dp0
darknet_src\build\darknet\x64\darknet_no_gpu.exe detector test data\carcaca.data cfg\carcaca-yolov3-tiny.cfg backup\carcaca-yolov3-tiny_final.weights -thresh 0.25
pause