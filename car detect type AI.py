import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image



model=load_model("car_type_classifier_mobilenet.keras")

class_names=[ "سيارة حمل", " سيارة شرطة", "سيارة اسعاف"]
def predict_image(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    prediction = model.predict(img_array)
    predicted_index = np.argmax(prediction)
    confidence = prediction[0][predicted_index]
    prediction = model.predict(img_array)
    print("التنبؤات:", prediction[0])
    return class_names[predicted_index], confidence


def load_and_predict():
    file_path = filedialog.askopenfilename()
    if file_path:
        # عرض الصورة
        img = Image.open(file_path).resize((300, 300))
        img_tk = ImageTk.PhotoImage(img)
        image_label.config(image=img_tk)
        image_label.image = img_tk

        # التنبؤ
        label, confidence = predict_image(file_path)

        result_label.config(

            text=f"🚗 النوع المتوقع: {label}\n🔎 النسبة: {confidence*100:.2f}%",
            fg="blue"

        )

# 🪟 إنشاء نافذة
window = tk.Tk()
window.title("تصنيف نوع السيارة بالذكاء الاصطناعي")
window.geometry("420x500")

# زر اختيار صورة
btn = tk.Button(window, text="تحميل صورة", font=("Arial", 14), command=load_and_predict)
btn.pack(pady=10)

# مكان عرض الصورة
image_label = tk.Label(window)
image_label.pack()

# مكان عرض النتيجة
result_label = tk.Label(window, text="", font=("Arial", 16))
result_label.pack(pady=20)

window.mainloop()