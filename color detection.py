import cv2

cap=cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH,1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT,720)

color="undefined"

while True:
    res,frame=cap.read()
    height,width,_=frame.shape
    hsv_frame=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    cx=int(width/2)
    cy=int(height/2)


    pixel_center=hsv_frame[cy,cx]
    col_val=pixel_center[0]
    if col_val < 9:
        color="red"
    elif col_val <22:
        color="orange"
    elif col_val < 35:
        color="yellow"
    elif col_val< 99:
        color="BLUE"
    else:
        color="undefined"

    print(col_val)
    cv2.putText(frame,(f'color={color}'),(40,100),cv2.FONT_HERSHEY_PLAIN,2,(0,0,255),3)
    cv2.circle(frame, (90, cy), 50, (0, 255, 255), 3)
    cv2.imshow('frame', frame)
    #print(pixel_center)
    key=cv2.waitKey(1)& 0xFF
    if key==ord('q'):
        break
cv2.destroyAllWindows()