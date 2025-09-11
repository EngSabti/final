import face_recognition
import cv2
import numpy as np


amer=face_recognition.load_image_file('C:\\Users\\hp\\Desktop\\opencv-course-master\\image\\6.jpg')

amer=cv2.cvtColor(amer,cv2.COLOR_BGR2RGB)
amer_test=face_recognition.load_image_file('C:\\Users\\hp\\Desktop\\opencv-course-master\\image\\9.jpg')

amer_test=cv2.cvtColor(amer_test,cv2.COLOR_BGR2RGB)

faceloc=face_recognition.face_locations(amer_test)[0]
encoderamer=face_recognition.face_encodings(amer_test)[0]
cv2.rectangle(amer_test,(faceloc[3],faceloc[0],faceloc[1]-140,faceloc[2]-140),(255,0,0),2)



facelocA=face_recognition.face_locations(amer)[0]
encoderA=face_recognition.face_encodings(amer)[0]
cv2.rectangle(amer,(facelocA[3],facelocA[0],facelocA[1]-140,facelocA[2]-140),(255,0,0),2)


res=face_recognition.compare_faces([encoderamer],encoderA)
facedis=face_recognition.face_distance([encoderamer],encoderA)

print(res, facedis)


print(facelocA)
cv2.imshow('amer',amer)
cv2.waitKey(0)
cv2.imshow('amer',amer_test)
#cv2.imshow('amer',amer)
cv2.waitKey(0)

