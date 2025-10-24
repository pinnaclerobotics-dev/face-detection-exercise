import cv2
from face_detection import run_video_feed, release_video, count_faces

# --- BEGIN: MAIN LOOP ---

while True:
    frame, faces = run_video_feed()
    if frame is None:
        break

    cv2.imshow("Face Detection", frame)

    # --- BEGIN: YOUR PROJECT'S LOGIC ---

    # If a face is detected, print on the terminal how many faces were detected in total
    face_count = count_faces(frame)
    if face_count > 0:
        print("Face detected! Count:", face_count)

    # --- END: YOUR PROJECT'S LOGIC ---

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# --- END: MAIN LOOP ---

# Cleanup
release_video()