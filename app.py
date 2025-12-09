import cv2
import mediapipe as mp

# short aliases
mp_h = mp.solutions.hands
mp_d = mp.solutions.drawing_utils

# create Mediapipe Hands model (single-hand, moderate confidence)
model = mp_h.Hands(max_num_hands=1,
                   min_detection_confidence=0.7,
                   min_tracking_confidence=0.7)

# open default camera (0)
cam = cv2.VideoCapture(0)

while True:
    ok, frame = cam.read()              # read a frame
    if not ok:
        break

    frame = cv2.flip(frame, 1)          # mirror the image (user-friendly)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)  # convert BGR->RGB for Mediapipe

    results = model.process(rgb)        # run hand detection & landmark estimation

    # if hands found, draw landmarks and connections on the BGR frame
    if results.multi_hand_landmarks:
        for hand_lms in results.multi_hand_landmarks:
            mp_d.draw_landmarks(frame, hand_lms, mp_h.HAND_CONNECTIONS)

    # show a simple status text when no hands are detected
    text = "Hands detected" if results.multi_hand_landmarks else "No hands"
    cv2.putText(frame, text, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Hand Detection", frame)  # display the frame

    # exit on ESC key
    if cv2.waitKey(1) & 0xFF == 27:
        break

# cleanup
cam.release()
cv2.destroyAllWindows()
