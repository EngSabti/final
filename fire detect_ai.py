import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# تحميل النموذج المدرب
model = load_model("fire_detect_model.keras")  # عدل الاسم إذا غيرته

# أسماء الأصناف حسب ترتيب softmax
class_names = ['Fire', 'Normal', 'Smoke']

# دالة لتحليل الصورة
def predict_image(img_path):
    img = image.load_img(img_path, target_size=(224, 224))  # حجم إدخال MobileNetV2
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0  # نفس المعالجة أثناء التدريب

    prediction = model.predict(img_array)
    class_index = np.argmax(prediction)
    confidence = prediction[0][class_index]

    return class_names[class_index], confidence

# واجهة Tkinter
def upload_image():
    file_path = filedialog.askopenfilename()
    if file_path:
        # عرض الصورة
        img = Image.open(file_path)
        img = img.resize((224, 224))
        img_tk = ImageTk.PhotoImage(img)
        panel.config(image=img_tk)
        panel.image = img_tk

        # توقع
        result, conf = predict_image(file_path)
        label_result.config(text=f"Prediction: {result} ({conf*100:.2f}%)")

# إنشاء النافذة
window = tk.Tk()
window.title("Fire/Smoke/Normal Detection")
window.geometry("300x400")

btn = tk.Button(window, text="Upload Image", command=upload_image)
btn.pack(pady=10)

panel = tk.Label(window)
panel.pack()

label_result = tk.Label(window, text="", font=("Arial", 14))
label_result.pack(pady=10)

window.mainloop()
