from tensorflow.keras.preprocessing import image
from tensorflow.keras.models import load_model

import numpy as np
model = load_model("glass_classifier_model.h5")  # أو "glass_classifitr_model.h5" حسب الاسم عندك

# تحميل الصورة
img_path = "p7.jpg"
img = image.load_img(img_path, target_size=(224, 224))  # نفس حجم التدريب
print(img)
img_array = image.img_to_array(img)
img_array = img_array / 255.0  # تطبيع نفس Rescaling
img_array = np.expand_dims(img_array, axis=0)  # إضافة بعد للـ batch

# التنبؤ
prediction = model.predict(img_array)
print("Prediction:", prediction[0][0])

# تحديد الحالة
if prediction[0][0] <= 0.01:
    print("🔴 الزجاج مكسور")
else:
    print("🟢 الزجاج سليم")
