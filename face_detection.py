# Copyright (c) 2025 Rafael Red Angelo M. Hizon
# Licensed under the Apache License Version 2.0 (see LICENSE file for details)

import cv2

# Load the face detection model
facedetect = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Initialize video capture object
video = cv2.VideoCapture(0)


# Detects faces in a given frame and returns a list of bounding boxes
def detect_faces(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = facedetect.detectMultiScale(gray, 1.3, 5)
    return faces


# Returns the number of faces detected in the frame
def count_faces(frame):
    faces = detect_faces(frame)
    return len(faces)


# Reads a single frame from the video feed, detects faces, draws boxes, and returns the frame and faces
def run_video_feed():
    ret, frame = video.read()
    if not ret:
        print("Failed to capture video frame.")
        return None, []

    faces = detect_faces(frame)

    # Draw boxes
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (128, 0, 128), 3)

    # Display the number of faces
    cv2.putText(frame, f"Faces: {len(faces)}", (30, 50),
                cv2.FONT_HERSHEY_PLAIN, 1, (128, 0, 128), 2)

    return frame, faces


# Releases video capture and destroys all OpenCV windows
def release_video():
    video.release()
    cv2.destroyAllWindows()
