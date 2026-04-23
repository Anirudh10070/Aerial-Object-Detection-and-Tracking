# Aerial Object Detection and Tracking (ROS 2)

## Overview
This project implements a real-time object detection and tracking pipeline using YOLOv8 and ByteTrack integrated with ROS 2.

## Features
- Real-time object detection
- Multi-object tracking with IDs
- Confidence scores and class labels
- ROS-based modular pipeline

## Tech Stack
- ROS 2 Jazzy
- YOLOv8
- ByteTrack
- OpenCV

## How to Run

Terminal 1:
ros2 run aerial_detection video_pub

Terminal 2:
ros2 run aerial_detection detector

Terminal 3:
ros2 run image_tools showimage --ros-args -r image:=/detections/image
