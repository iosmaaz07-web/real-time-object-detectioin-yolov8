# Real-Time Object Detection (YOLOv8 + OpenCV)

A Python computer vision project built using **Ultralytics YOLOv8** (`yolov8n`) and **OpenCV** to detect and classify objects across recorded videos and live webcam feeds.

## Features
- Live webcam object detection with bounding boxes and confidence scores (`object-detection.py`, `webcam.py`)
- Video detection (`video.py`)
- Built during my in-house **5G Use Case Lab Internship** alongside an ESP32 + Raspberry Pi crop health detection prototype.

## Setup
```bash
pip install -r requirements.txt
python object-detection.py
