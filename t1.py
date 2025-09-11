import time

import cv2
import pandas as pd

cap = cv2.VideoCapture(0)
time.sleep(1)


r = g = b = x_pos = y_pos = 0

# Reading csv file with pandas and giving names to each column
index = ["color", "color_name", "hex", "R", "G", "B"]
csv = pd.read_csv('colors.csv', names=index, header=None)


def get_color_name(R, G, B):
    minimum = 10000
    for i in range(len(csv)):
        d = abs(R - int(csv.loc[i, "R"])) + abs(G - int(csv.loc[i, "G"])) + abs(B - int(csv.loc[i, "B"]))
        if d <= minimum:
            minimum = d
            cname = csv.loc[i, "color_name"]
    return cname


y=0
x=0

while True:
    res, frame = cap.read()
    height, width, _ = frame.shape
    #location detect color
    b, g, r = frame[260, 100]
    #print(x)
    b = int(b)
    g = int(g)
    r = int(r)
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    cx = int(width / 2)
    cy = int(height / 2)
    pixel_center = hsv_frame[cy, cx]
 #   print(pixel_center)


    cv2.rectangle(frame, (20, 20), (750, 60), (b, g, r), -1)
    cv2.circle(frame, (100, 250), 50, (0, 255, 255), 5)
    cv2.rectangle(frame,(70,320),(130,350),(b, g, r), -1)
    cv2.putText(frame,"Scan Area",(40,180),2,0.9,(255,255,255),2,cv2.LINE_AA)
    text = get_color_name(r, g, b) + ' R=' + str(r) + ' G=' + str(g) + ' B=' + str(b)
    col=str(text)
    c=col.split()[0]
    c2=col.split()[1]
    c3=c+" "+ c2
    print(f'color detect={c3}')
    cv2.putText(frame, text, (50, 50), 2, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

    # For very light colours we will display text in black colour
    if r + g + b >= 600:
        cv2.putText(frame, text, (50, 50), 2, 0.8, (0, 0, 0), 2, cv2.LINE_AA)

    cv2.imshow('frame', frame)
    # print(pixel_center)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
cv2.destroyAllWindows()

