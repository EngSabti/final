import time

import face_recognition
import cv2
import numpy as np
import os

from datetime import datetime
path='C:\\Users\\hp\\Desktop\\opencv-course-master\\image'


images=[]
classnames=[]
mylist=os.listdir(path)
print(mylist)


for cl in mylist:
    curimg=cv2.imread(f'{path}//{cl}')
    images.append(curimg)
    classnames.append(os.path.splitext(cl)[0])

print(classnames)

def findEncodings(images):
    encodelist=[]
    for img in images:
        img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        encode=face_recognition.face_encodings(img)[0]
        encodelist.append(encode)
    return encodelist

def markAttendance(name):
    with open('datalogger.csv','r+') as f:
        mydatalist=f.readline()
        nameslist=[]
        for line in mydatalist:
            entry=line.split(',')
            nameslist.append(entry[0])
        if name not in nameslist:
            now=datetime.now()
            dtstring=now.strftime('%H:%M:%S')
            f.writelines(f'\n{name},{dtstring}')

encodelistknown=findEncodings(images)

print(len(encodelistknown))

print('encode complete')

cap=cv2.VideoCapture('C:\\Users\\hp\\Desktop\\opencv-course-master\\code open cv\\6.mp4')
time.sleep(1)
while True:
    success,img=cap.read()
    imgs=cv2.resize(img,(0,0),None,0.25,0.25)
    imgs=cv2.cvtColor(imgs,cv2.COLOR_BGR2RGB)
    facesCF=face_recognition.face_locations(imgs, number_of_times_to_upsample=0, model="cnn")
    endCF=face_recognition.face_encodings(imgs,facesCF)
    for encodeface,faceloc in zip(endCF,facesCF):
        matches=face_recognition.compare_faces(encodelistknown,encodeface)
        fasdis=face_recognition.face_distance(encodelistknown,encodeface)
        print(fasdis)
        matchindex=np.argmin(fasdis)
        if matches[matchindex]:
            name=classnames[matchindex].upper()
            print(name)
            y1,x2,y2,x1=faceloc
            y1, x2, y2, x1=y1*4,x2*4,y2*4,x1*4
            cv2.rectangle(img,(x1,y1),(x2,y2),(0,255,255),2)
            cv2.rectangle(img,(x1,y2-35),(x2,y2),(0,255,255),)
            cv2.putText(img,name,(x1+6,y2-6),cv2.FONT_HERSHEY_PLAIN,1,(255,255,255),2)
            markAttendance(name)
    cv2.imshow('web',img)
    
    key=cv2.waitKey(1) & 0xFF
    if key==ord('q'):
        break
cv2.destroyAllWindows()
