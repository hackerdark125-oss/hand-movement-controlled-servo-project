import cv2
import mediapipe as mp
import math
import serial
import time

# CHANGE 'COM3' TO YOUR ARDUINO PORT!
try:
    arduino = serial.Serial(port='COM3', baudrate=9600, timeout=.1)
    time.sleep(2) 
    print("Connected to Arduino!")
except:
    print("Check your Port (COM3, COM4?) or close Arduino IDE.")
    exit()

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    if not success: break
    
    img = cv2.flip(img, 1)
    h, w, c = img.shape
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Get coordinates
            x1 = int(hand_landmarks.landmark[4].x * w)
            y1 = int(hand_landmarks.landmark[4].y * h)
            x2 = int(hand_landmarks.landmark[8].x * w)
            y2 = int(hand_landmarks.landmark[8].y * h)

            # Draw
            cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 10, (255, 0, 255), cv2.FILLED)
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)

            # Calculate Distance & Angle
            length = math.hypot(x2 - x1, y2 - y1)
            angle = int(((length - 30) / (200 - 30)) * 180)
            
            if angle < 0: angle = 0
            if angle > 180: angle = 180

            # Send to Arduino
            arduino.write(bytes(str(angle) + '\n', 'utf-8'))
            
            cv2.putText(img, f'Angle: {angle}', (50, 50), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
            mp_drawing.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Hand Control", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()