import cv2
import face_recognition
import os
import numpy as np
import argparse

# -------------------------
# Argument Parser
# -------------------------
parser = argparse.ArgumentParser(description="Face Detection & Recognition")
parser.add_argument("--source", type=str, required=True,
                    help="Path to image/video file OR 'webcam'")
parser.add_argument("--camera", type=int, default=0,
                    help="Webcam index (default=0)")
args = parser.parse_args()

# -------------------------
# Load known faces
# -------------------------
known_face_encodings = []
known_face_names = []

KNOWN_FACES_DIR = "known_faces"
TOLERANCE = 0.6
FRAME_THICKNESS = 3
FONT_THICKNESS = 2
MODEL = "hog"

print("Loading known faces...")
for filename in os.listdir(KNOWN_FACES_DIR):
    path = os.path.join(KNOWN_FACES_DIR, filename)
    image = face_recognition.load_image_file(path)
    encodings = face_recognition.face_encodings(image)
    if len(encodings) > 0:
        encoding = encodings[0]
        known_face_encodings.append(encoding)
        known_face_names.append(os.path.splitext(filename)[0])
print(f"Loaded {len(known_face_names)} known faces.")

# -------------------------
# Processing Function
# -------------------------
def process_frame(frame):
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb_small_frame, model=MODEL)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

    for face_encoding, face_location in zip(face_encodings, face_locations):
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding, TOLERANCE)
        name = "Unknown"
        if True in matches:
            match_index = matches.index(True)
            name = known_face_names[match_index]
        top, right, bottom, left = [v * 4 for v in face_location]
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), FRAME_THICKNESS)
        cv2.putText(frame, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX,
                    0.75, (0, 255, 0), FONT_THICKNESS)

    return frame

# -------------------------
# Webcam Mode
# -------------------------
if args.source.lower() == "webcam":
    cap = cv2.VideoCapture(args.camera)
    if not cap.isOpened():
        print(f"❌ Cannot open webcam at index {args.camera}")
        exit(1)
    print(f"Starting webcam at index {args.camera}...")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = process_frame(frame)
        cv2.imshow("Face Detection & Recognition", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()

# -------------------------
# Image Mode
# -------------------------
elif args.source.lower().endswith((".jpg", ".jpeg", ".png")):
    image = cv2.imread(args.source)
    image = process_frame(image)
    cv2.imshow("Face Detection & Recognition", image)
    cv2.waitKey(0)

# -------------------------
# Video Mode
# -------------------------
elif args.source.lower().endswith((".mp4", ".avi", ".mov")):
    cap = cv2.VideoCapture(args.source)
    print(f"Processing video: {args.source}")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = process_frame(frame)
        cv2.imshow("Face Detection & Recognition", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()

else:
    print("Unsupported source type! Use 'webcam' or provide image/video file.")

cv2.destroyAllWindows()

