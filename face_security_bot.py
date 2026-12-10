"""
Face Recognition Security Bot - laptop side
Waits for the IR sensor signal 'P' from the board, checks the face with the
webcam, then sends 'K' (known face) or 'U' (unknown face) back to the board.

Install once:
    pip install opencv-python face_recognition pyserial

Put one clear front-facing photo of each allowed person in the folder
"known_faces" (for example known_faces/rahul.jpg).
"""

import glob
import os
import time

import cv2
import face_recognition
import serial

PORT = "COM3"            # change: Windows COM3/COM4..., Linux /dev/ttyUSB0, Mac /dev/cu.usbmodem...
BAUD = 9600
KNOWN_DIR = "known_faces"
CHECK_SECONDS = 4        # how long to look for a face after the IR sensor fires
TOLERANCE = 0.5          # lower = stricter matching


def load_known_faces():
    encodings, names = [], []
    patterns = ("*.jpg", "*.jpeg", "*.png")
    for pattern in patterns:
        for path in glob.glob(os.path.join(KNOWN_DIR, pattern)):
            image = face_recognition.load_image_file(path)
            found = face_recognition.face_encodings(image)
            if found:
                encodings.append(found[0])
                names.append(os.path.splitext(os.path.basename(path))[0])
                print("Loaded face:", names[-1])
            else:
                print("No face found in", path)
    return encodings, names


def check_face(camera, known_encodings, known_names):
    """Look at the camera for a few seconds. Returns a name or None."""
    end_time = time.time() + CHECK_SECONDS
    while time.time() < end_time:
        ok, frame = camera.read()
        if not ok:
            continue
        small = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
        locations = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, locations)

        for (top, right, bottom, left) in locations:
            cv2.rectangle(frame, (left * 2, top * 2), (right * 2, bottom * 2), (0, 255, 0), 2)
        cv2.imshow("Security Bot", frame)
        cv2.waitKey(1)

        for encoding in encodings:
            matches = face_recognition.compare_faces(known_encodings, encoding, tolerance=TOLERANCE)
            if True in matches:
                return known_names[matches.index(True)]
    return None


def main():
    known_encodings, known_names = load_known_faces()
    if not known_encodings:
        print("Add photos to the", KNOWN_DIR, "folder first.")
        return

    camera = cv2.VideoCapture(0)
    board = serial.Serial(PORT, BAUD, timeout=1)
    time.sleep(2)  # board resets when the port opens
    print("Ready. Waiting for a person at the door...")

    try:
        while True:
            line = board.readline().decode(errors="ignore").strip()
            if line != "P":
                continue
            print("Person detected, checking face...")
            name = check_face(camera, known_encodings, known_names)
            if name:
                print("Access granted:", name)
                board.write(b"K")
            else:
                print("Unknown face - alarm")
                board.write(b"U")
            time.sleep(6)
            board.reset_input_buffer()
    except KeyboardInterrupt:
        print("Stopped.")
    finally:
        camera.release()
        board.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
