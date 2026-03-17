import cv2
import pygame
import time

# ══════════════════════════════════════════════
#            CONFIGURATION — EDIT HERE
# ══════════════════════════════════════════════

CAMERA_SOURCE  = 0       # 0 = default camera | 1 = external camera
                         # "http://192.168.x.x:4747/video" = phone over Wi-Fi
ALARM_ENABLED  = True    # True = alarm on | False = alarm off
CLOSED_SECONDS = 2.0     # seconds of closed eyes before alarm triggers

# ══════════════════════════════════════════════

# ── Initialize alarm ──────────────────────────
pygame.mixer.init()
alarm_sound   = pygame.mixer.Sound("alarm.wav")
alarm_playing = False

# ── Load OpenCV Haar Cascade classifiers ──────
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
eye_cascade  = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_eye.xml")

# ── Open camera ───────────────────────────────
cap = cv2.VideoCapture(CAMERA_SOURCE)
print("Drowsiness Detector started. Press Q to quit.")

eyes_closed_start = None

while True:
    ret, frame = cap.read()
    if not ret:
        print("Camera not accessible. Check CAMERA_SOURCE in config.")
        break

    h, w = frame.shape[:2]
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(100, 100))

    eyes_detected = False

    for (fx, fy, fw, fh) in faces:
        cv2.rectangle(frame, (fx, fy), (fx+fw, fy+fh), (255, 0, 0), 2)

        # Search for eyes only in the top half of the face
        roi_gray  = gray[fy:fy + fh//2, fx:fx + fw]
        roi_color = frame[fy:fy + fh//2, fx:fx + fw]

        eyes = eye_cascade.detectMultiScale(
            roi_gray, scaleFactor=1.1, minNeighbors=10, minSize=(30, 30))

        if len(eyes) >= 2:
            eyes_detected = True
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(roi_color, (ex, ey),
                              (ex+ew, ey+eh), (0, 255, 0), 2)

    # ── Drowsiness logic ──────────────────────
    if len(faces) > 0 and not eyes_detected:
        if eyes_closed_start is None:
            eyes_closed_start = time.time()
        elapsed = time.time() - eyes_closed_start

        if elapsed >= CLOSED_SECONDS:
            status = "DROWSY!"
            color  = (0, 0, 255)
            if ALARM_ENABLED and not alarm_playing:
                alarm_sound.play(-1)
                alarm_playing = True
        else:
            status = "EYES CLOSING..."
            color  = (0, 165, 255)
    else:
        eyes_closed_start = None
        status = "AWAKE"
        color  = (0, 255, 0)
        if alarm_playing:
            alarm_sound.stop()
            alarm_playing = False

    # ── On-screen display ─────────────────────
    cv2.putText(frame, f"Status : {status}", (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)
    cv2.putText(frame, f"Alarm  : {'ON' if ALARM_ENABLED else 'OFF'}", (30, 95),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
    cv2.putText(frame, "Press Q to quit", (30, h - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)

    cv2.imshow("Drowsiness Detector", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ── Cleanup ───────────────────────────────────
if alarm_playing:
    alarm_sound.stop()
cap.release()
cv2.destroyAllWindows()
print("Detector stopped.")