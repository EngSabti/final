import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# تحميل النموذج المدرب
model = load_model("glass_classifier_model.h5")

# دالة لتحليل الصورة
def predict_image(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    prediction = model.predict(img_array)
    return prediction[0][0]

# دالة تحميل الصورة
def load_and_predict():
    file_path = filedialog.askopenfilename()
    if file_path:
        # عرض الصورة
        img = Image.open(file_path).resize((300, 300))
        img_tk = ImageTk.PhotoImage(img)
        image_label.config(image=img_tk)
        image_label.image = img_tk

        # التنبؤ
        result = predict_image(file_path)
        if result <= 0.01:
            result_label.config(text="🔴 الزجاج مكسور", fg="red")
        else:
            result_label.config(text="🟢 الزجاج سليم", fg="green")

# إنشاء نافذة
window = tk.Tk()
window.title("كشف حالة الزجاج بالذكاء الاصطناعي")
window.geometry("400x450")

# زر اختيار صورة
btn = tk.Button(window, text="تحميل صورة", command=load_and_predict)
btn.pack(pady=10)

# مكان عرض الصورة
image_label = tk.Label(window)
image_label.pack()

# مكان عرض النتيجة
result_label = tk.Label(window, text="", font=("Arial", 16))
result_label.pack(pady=10)

window.mainloop()
