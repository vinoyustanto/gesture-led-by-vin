import cv2
import mediapipe as mp
import serial
import time

# GANTI COM PORT SESUAI ESP32 KAMU
ser = serial.Serial('COM3', 9600)
time.sleep(2)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

last_cmd = ""

def send(cmd):
    global last_cmd
    if cmd != last_cmd:
        ser.write((cmd + "\n").encode())
        print(cmd)
        last_cmd = cmd

while True:
    success, img = cap.read()
    if not success:
        break

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    fingers = 0

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

            tips = [8, 12, 16, 20]  # telunjuk, tengah, manis, kelingking
            bases = [6, 10, 14, 18]

            for tip, base in zip(tips, bases):
                if handLms.landmark[tip].y < handLms.landmark[base].y:
                    fingers += 1

    # mapping gesture ke LED
    if fingers == 1:
        send("L1_ON")
    elif fingers == 2:
        send("L2_ON")
    elif fingers == 3:
        send("L3_ON")
    elif fingers == 4:
        send("L4_ON")
    elif fingers == 0:
        send("L1_OFF")
        send("L2_OFF")
        send("L3_OFF")
        send("L4_OFF")

    cv2.imshow("Gesture LED Control", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
