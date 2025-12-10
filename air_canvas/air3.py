import cv2
import numpy as np
from cvzone.HandTrackingModule import HandDetector
from collections import deque

# Initialize hand detector
detector = HandDetector(detectionCon=0.8, maxHands=1)

# Setup variables (color, indexes, etc.)
bpoints = [deque(maxlen=1024)]
gpoints = [deque(maxlen=1024)]
rpoints = [deque(maxlen=1024)]
ypoints = [deque(maxlen=1024)]
blue_index = green_index = red_index = yellow_index = 0
kernel = np.ones((5, 5), np.uint8)
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255)]
colorIndex = 0

# Setup canvas
paintWindow = np.zeros((471, 636, 3)) + 255
cv2.rectangle(paintWindow, (40, 1), (140, 65), (0, 0, 0), 2)
cv2.putText(paintWindow, "CLEAR", (49, 33), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)

# Similar setup for other color buttons
# (continue from your code for rectangles/text setup...)

cv2.namedWindow('Paint', cv2.WINDOW_AUTOSIZE)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    hands, img = detector.findHands(frame)

    if hands:
        lmList = hands[0]["lmList"]  # List of 21 landmarks
        finger = lmList[8]  # Index fingertip
        thumb = lmList[4]  # Thumb tip
        center = (finger[0], finger[1])

        cv2.circle(img, center, 5, (0, 255, 0), -1)

        # If fingers are close (like a pinch), treat it as stop drawing
        if abs(finger[1] - thumb[1]) < 30:
            # Treat as new stroke
            bpoints.append(deque(maxlen=512))
            gpoints.append(deque(maxlen=512))
            rpoints.append(deque(maxlen=512))
            ypoints.append(deque(maxlen=512))
            blue_index += 1
            green_index += 1
            red_index += 1
            yellow_index += 1

        elif center[1] <= 65:
            # Handle button interactions here (similar logic)
            if 40 <= center[0] <= 140:
                bpoints = [deque(maxlen=512)]
                gpoints = [deque(maxlen=512)]
                rpoints = [deque(maxlen=512)]
                ypoints = [deque(maxlen=512)]
                blue_index = green_index = red_index = yellow_index = 0
                paintWindow[67:, :, :] = 255
            elif 160 <= center[0] <= 255:
                colorIndex = 0
            elif 275 <= center[0] <= 370:
                colorIndex = 1
            elif 390 <= center[0] <= 485:
                colorIndex = 2
            elif 505 <= center[0] <= 600:
                colorIndex = 3
        else:
            if colorIndex == 0:
                bpoints[blue_index].appendleft(center)
            elif colorIndex == 1:
                gpoints[green_index].appendleft(center)
            elif colorIndex == 2:
                rpoints[red_index].appendleft(center)
            elif colorIndex == 3:
                ypoints[yellow_index].appendleft(center)

    points = [bpoints, gpoints, rpoints, ypoints]

    for i in range(len(points)):
        for j in range(len(points[i])):
            for k in range(1, len(points[i][j])):
                if points[i][j][k - 1] is None or points[i][j][k] is None:
                    continue
                cv2.line(img, points[i][j][k - 1], points[i][j][k], colors[i], 2)
                cv2.line(paintWindow, points[i][j][k - 1], points[i][j][k], colors[i], 2)

    cv2.imshow("Output", img)
    cv2.imshow("Paint", paintWindow)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
