
import cv2
import winsound
import time

# Load face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Start webcam
cap = cv2.VideoCapture(0)

print("Screen Privacy System Started... Press 'q' to exit")

last_alert_time = 0  # for sound control

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Resize frame (better detection)
    small_frame = cv2.resize(frame, (0, 0), fx=0.75, fy=0.75)
    gray = cv2.cvtColor(small_frame, cv2.COLOR_BGR2GRAY)

    # Improved detection
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=4,
        minSize=(30, 30)
    )

    face_count = len(faces)

    # Draw rectangles (scale back to original size)
    for (x, y, w, h) in faces:
        x = int(x / 0.75)
        y = int(y / 0.75)
        w = int(w / 0.75)
        h = int(h / 0.75)

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # Logic
    if face_count == 1:
        text = "Safe: Single User ✅"
        color = (0, 255, 0)

    elif face_count > 1:
        text = "WARNING: Multiple People Detected ⚠️"
        color = (0, 0, 255)

        # Sound alert every 2 seconds
        current_time = time.time()
        if current_time - last_alert_time > 2:
            winsound.Beep(1000, 500)
            last_alert_time = current_time

    else:
        text = "No User Detected"
        color = (255, 255, 0)

    # Display text
    cv2.putText(frame, text, (30, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    # Display face count
    cv2.putText(frame, f"Faces: {face_count}", (30, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    cv2.imshow("Screen Privacy Protection System", frame)

    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows() 
