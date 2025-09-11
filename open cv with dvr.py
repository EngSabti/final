import cv2

url = "rtsp://admin:admin12345678@192.168.182.17:554/Streaming/Channels/201/"

url2 = "rtsp://admin:admin12345678@192.168.182.17:554/Streaming/Channels/301/"

cap = cv2.VideoCapture(url)
cap2 = cv2.VideoCapture(url2)

while True:
    ret, frame = cap.read()
    ret2, frame2 = cap2.read()
    if not ret:
        print("فشل في قراءة الفيديو – تحقق من الرابط أو الاتصال بالشبكة")
        break

    if not ret2:
        print("فشل في قراءة الفيديو – تحقق من الرابط أو الاتصال بالشبكة")
        break



    cv2.imshow("A1", frame2)
    cv2.imshow("A2", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
# cap2.release()
cv2.destroyAllWindows()
