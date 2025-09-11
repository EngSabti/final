import cv2
import datetime
import  winsound
import os
url = "rtsp://admin:admin12345678@192.168.244.17:554/Streaming/Channels/201/"


output_dir = "motion_images"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)


# فتح الكاميرا
cap = cv2.VideoCapture(url)

# قراءة أول إطار كمرجع
ret, frame1 = cap.read()
frame1 = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)
frame1 = cv2.GaussianBlur(frame1, (21, 21), 0)

while True:
    ret, frame2 = cap.read()
    gray = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)

    # طرح الصورة الحالية من الصورة السابقة
    diff = cv2.absdiff(frame1, gray)
    thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)[1]
    thresh = cv2.dilate(thresh, None, iterations=2)

    # البحث عن الحركات
    contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    motion_detected = False
    for contour in contours:
        if cv2.contourArea(contour) < 500:
            continue
        motion_detected = True
        (x, y, w, h) = cv2.boundingRect(contour)
        cv2.rectangle(frame2, (x, y), (x + w, y + h), (0, 255, 0), 2)

    if motion_detected:
        winsound.Beep(1000,800)
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{output_dir}/motion_{timestamp}.jpg"
        cv2.imwrite(filename, frame2)

    # عرض الصورة
    cv2.imshow("Camera", frame2)

    # تحديث الإطار المرجعي
    frame1 = gray

    key = cv2.waitKey(30)
    if key == 27:  # زر ESC للخروج
        break

cap.release()
cv2.destroyAllWindows()




#pyinstaller --onefile --alram system ai.py   pyinstaller --onefile "alram system ai.py"