import cv2
import dlib
import time
import math

car_cascade=cv2.CascadeClassifier('vech.xml')
cap=cv2.VideoCapture('cctv.mp4')

width=1280
height=720

def estimatespeed(location1,location2):
    d_pixels=math.sqrt(math.pow(location2[0]-location1[0],2)+math.pow(location2[1]-location1[1],2))
    ppm=8.8
    d_meter=d_pixels/ppm
    fps=18
    speed=d_meter*fps*3.6
    return speed
def trackmultioblect():
    rectanglexcolor=(0,255,0)
    framecounter=0
    currentID=0
    fps=0
    carTracker={}
    carNumber={}
    carlocation1={}
    carlocation2={}
    speed=[None]*1000

    out=cv2.VideoWriter('outnew.avi',cv2.VideoWriter_fourcc('M','J','P','G'),10,(width,height))

    while True:
        start_time = time.time()
        ret, img = cap.read()
        if type(img) == type(None):
            break
        img = cv2.resize(img, (width, height))
        res_img = img.copy()
        frameCounter = frameCounter + 1
        carIDtodel = []
        for car_id in carTracker.key():
            trackingQuality=carTracker[car_id].update(img)
            if trackingQuality <7:
                carIDtodel.append(car_id)
        for car_id in carIDtodel:
            print("removing carid",str(car_id)+'from list of tracking')
            print("removing carid", str(car_id) + 'prev location')
            print("removing carid", str(car_id) + 'current location')
            carTracker.pop(car_id,None)
            carlocation1.pop(car_id,None)
            carlocation2.pop(car_id,None)
        if not (framecounter % 10):
            gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            cars=car_cascade.detectMultiScale(gray,1.1,13,18,(24,24))
            for (_x,_y,_w,_h) in cars:
                x=int(_x)
                y=int(_y)
                w = int(_w)
                h = int(_h)
                x_bar=x*0.5*w
                y_bar=y*0.5*h
                matchcarID=None
                for car_id in carTracker.keys():
                    trackedpostion=carTracker[car_id].get_position()
                    t_x=int(trackedpostion.left())
                    t_y=int(trackedpostion.top())
                    t_w=int(trackedpostion.width())
                    t_h=int(trackedpostion.height())

                    t_x_bar=t_x+0.5*t_w
                    t_y_bar=t_y+0.5*t_h

                    if ((t_x <= x_bar <= (t_x + t_w)) and (t_y <= y_bar <= (t_y + t_h)) and (
                            x <= t_x_bar <= (x + w)) and (y <= t_y_bar <= (y + h))):
                        matchCarID = car_id
                if matchCarID is None:
                    print(' Creating new tracker' + str(currentID))
                    tracker = dlib.correlation_tracker()
                    tracker.start_track(img, dlib.rectangle(x, y, x + w, y + h))

                    carTracker[currentID] = tracker
                    carlocation1[currentCarID] = [x, y, w, h]

                    currentCarID = currentCarID + 1
    for car_id in carTracker.keys():
        trackedpostion = carTracker[car_id].get_position()

        t_x = int(trackedpostion.left())
        t_y = int(trackedpostion.top())
        t_w = int(trackedpostion.width())
        t_h = int(trackedpostion.height())

        cv2.rectangle(res_img, (t_x, t_y), (t_x + t_w, t_y + t_h), rectanglexcolor, 4)

        carlocation2[car_id] = [t_x, t_y, t_w, t_h]

    end_time = time.time()
    if not (end_time == start_time):
        fps = 1.0 / (end_time - start_time)
    for i in carlocation1.keys():
        if framecounter % 1 == 0:
            [x1, y1, w1, h1] = carlocation1[i]
            [x2, y2, w2, h2] = carlocation2[i]
            carlocation1[i] = [x2, y2, w2, h2]
            if [x1, y1, w1, h1] != [x2, y2, w2, h2]:
                if (speed[i] == None or speed[i] == 0) and y1 >= 275 and y1 <= 285:
                    speed[i] = estimatespeed([x1, y1, w1, h1], [x1, y2, w2, h2])
                if speed[i] != None and y1 >= 180:
                    cv2.putText(res_img, str(int(speed[i])) + "km/h", (int(x1 + w1 / 2), int(y1 - 5)),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 100), 2)

                cv2.imshow('result', res_img)

                out.write(res_img)
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
        cv2.DestroyAllWindows()

        if __name__ == '__main__':
            trackMultipleObjects()


