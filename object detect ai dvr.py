from ultralytics import YOLO
import cv2
import torch
import winsound
model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True)

url = "rtsp://admin:admin12345678@192.168.171.17:554/Streaming/Channels/201/"

cap = cv2.VideoCapture(url)
while True:
    ret, frame = cap.read()
    if not ret:
        print("فشل في قراءة الفريم من الكاميرا")
        break

    # اكتشاف الأجسام
    results = model(frame)
    lab=results.xyxyn[0][:,-1]
    nam=results.names
    for label in lab:
        if nam[int(label)]=='person':
         print("persons is detected!!!")
         winsound.Beep(1000,900)
         break
    print("resu=",results.names)
    print("label=",lab)

    # عرض النتائج على الفريم
    annotated_frame = results.render()[0]

    # عرض الصورة
    cv2.imshow("YOLO Detection", annotated_frame)

    # للخروج
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()