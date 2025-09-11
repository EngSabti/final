import  cv2

# تحميل النموذج المدرب
net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt", "MobileNetSSD_deploy.caffemodel")

# الكلاسات (الأصناف)
CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
           "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
           "dog", "horse", "motorbike", "person", "pottedplant", "sheep",
           "sofa", "train", "tvmonitor"]

# فتح كاميرا أو بث RTSP
cap = cv2.VideoCapture("rtsp://admin:admin12345678@192.168.234.17:554/Streaming/Channels/101/")
counter = 0
line_position = 170
already_counted = []
s=1
while True:
    ret, frame = cap.read()
    if not ret:
        break

    height, width = frame.shape[:2]

    # تجهيز الصورة للنموذج
    blob = cv2.dnn.blobFromImage(frame, 0.007843, (300, 300), 127.5)
    net.setInput(blob)
    detections = net.forward()

    # رسم الخط
    cv2.line(frame, (300, line_position), (500, line_position), (0, 255, 0), 2)

    for i in range(detections.shape[2]):
        confidence = detections[0, 0, i, 2]
        if confidence > 0.5:
            idx = int(detections[0, 0, i, 1])
            if CLASSES[idx] != "person":
                continue

            box = detections[0, 0, i, 3:7] * [width, height, width, height]
            (startX, startY, endX, endY) = box.astype("int")
            centerY = int((startY + endY) / 2)
            print(startY)
            if startY <130:
                s=1
            # رسم المستطيل
            cv2.rectangle(frame, (startX, startY), (endX, endY), (255, 0, 0), 2)

            # التحقق إذا عبر الخط من الأسفل للأعلى
            if startY > line_position and s==1:
                counter+=1
                s=0


    # عرض العداد
    cv2.putText(frame, f"Count: {counter}", (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)

    cv2.imshow("People Counter", frame)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()