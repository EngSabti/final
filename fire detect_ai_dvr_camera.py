from tensorflow.keras.models import load_model
import cv2
import numpy as np

model = load_model("fire_detect_model.keras")
labels = ["Fire", "Normal", "Smoke"]

url = "rtsp://admin:admin12345678@192.168.171.17:554/Streaming/Channels/201/"

cap = cv2.VideoCapture(url)



while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Resize to model input
    img = cv2.resize(frame, (224, 224))  # تأكد الحجم يطابق تدريبك
    img = img.astype('float32') / 255.0
    img = np.expand_dims(img, axis=0)

    # Prediction
    prediction = model.predict(img)[0]
    class_index = np.argmax(prediction)
    label = labels[class_index]
    confidence = prediction[class_index] * 100

    # عرض التوقع على الصورة
    cv2.putText(frame, f"{label} ({confidence:.2f}%)", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Fire Detection", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()