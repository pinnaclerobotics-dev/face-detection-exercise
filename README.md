<img src="https://raw.githubusercontent.com/pinnaclerobotics-dev/face-detection-exercise/main/assets/banner.png" alt="Pinnacle Robotics Logo" width="1920"/>

# Face Detection Exercise

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](https://www.apache.org/licenses/LICENSE-2.0)
[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.12-green.svg)](https://pypi.org/project/opencv-python/)

## Introduction

This repository was created as part of **Module 10** in the mini-course _Robotics for Programmers: Bridging Software & Hardware_.  
It serves as a learning exercise to help beginners practice integrating software with hardware for robotics and embedded systems.

## Getting Started

### 1. Download or Clone the Repository

`git clone https://github.com/pinnaclerobotics-dev/face-detection-exercise.git`

### 2. Install Dependencies

This project uses **OpenCV**. To install it, run:

`pip install opencv-python`

**Note:** _OpenCV automatically installs **NumPy** as a dependency. You do not need to install it manually._

### 3. Haar Cascade Model

This project uses the file **haarcascade_frontalface_default.xml**, a pre-trained Haar Cascade classifier from OpenCV for face detection.
It is utilized within the face detection components created for this exercise.

For reference: https://github.com/opencv/opencv/tree/master/data

**IMPORTANT NOTE:**

_The **haarcascade_frontalface_default.xml** file includes its own **copyright notice** that you should review. You should also check the **licenses of this repository, OpenCV, and any future projects you build** to ensure proper and responsible use of open-source materials._

## Project Structure

This repository contains two Python files:

- **face_detection.py** – Contains the functions for detecting and counting faces.
- **main.py** – The main program that runs the video feed and your custom logic.

### Key Functions

In **face_detection.py**:

- `run_video_feed()` – Captures a frame from the webcam, detects faces, draws bounding boxes, and returns the frame and detected faces.
- `count_faces(frame)` – Returns the number of faces detected in the given frame.

### Selecting a Camera

The program uses your computer’s **default camera**.

If you have multiple cameras connected and want to use a different one, change the integer index passed to `cv2.VideoCapture()` in **line 10** of **face_detection.py**.

For example:  
`video = cv2.VideoCapture(0)` → uses the default camera  
`video = cv2.VideoCapture(1)` → uses the second connected camera, and so on.

Each number corresponds to a different camera device index recognized by your system.

## Running the Project

Run the main file in your IDE or execute it using this command:

`python main.py`

A window will display your camera feed.

By default, the program:

- Continuously captures frames from your webcam.
- Detects faces in real time, including in images or videos.
- Draws bounding boxes around detected faces.
- Displays a face counter on the window.
- Prints the total number of detected faces to the terminal when at least one face is found.

Press the `q` key to exit the program.

## Your Task

Currently, this project operates entirely within the software realm, performing face detection and counting without producing any tangible or physical output.
Your task is to **integrate a hardware component or system** to extend the project’s functionality.

Modify the section labeled **YOUR PROJECT'S LOGIC** in **main.py** to add your hardware-based features.

## Summary

| Component                           | Description                                  |
| ----------------------------------- | -------------------------------------------- |
| face_detection.py                   | Implements the core face detection functions |
| main.py                             | Main program and entry point                 |
| haarcascade_frontalface_default.xml | Pre-trained model for face detection         |

---

Share with us your awesome ideas:

<img src="https://raw.githubusercontent.com/pinnaclerobotics-dev/face-detection-exercise/main/assets/qr-code.png" alt="Pinnacle Robotics QR Code" width="150"/>

[Pinnacle Robotics on Facebook](https://www.facebook.com/pinnaclerobotics)

**Happy hacking!**
