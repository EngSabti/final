from PIL import Image
import os

# مسار مجلد الداتا
dataset_path = "car dataset"

# الامتدادات المقبولة
valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.webp']

# عدد الصور في كل مجلد
class_counts = {}

for folder in os.listdir(dataset_path):
    folder_path = os.path.join(dataset_path, folder)
    if not os.path.isdir(folder_path):
        continue  # تجاهل الملفات الغريبة داخل مجلد الداتا

    count = 0
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        file_root, file_ext = os.path.splitext(file_path)

        if file_ext.lower() not in valid_extensions:
            print(f"🗑️ حذف ملف غير صورة: {file_path}")
            os.remove(file_path)
            continue

        try:
            with Image.open(file_path) as img:
                img = img.convert("RGB")
                new_path = file_root + ".jpg"

                # حفظ كـ jpg
                img.save(new_path, "JPEG")

                # حذف الملف الأصلي إذا غير jpg
                if file_path != new_path:
                    os.remove(file_path)

                count += 1

        except Exception as e:
            print(f"❌ تم حذف صورة معطوبة: {file_path} - الخطأ: {e}")
            os.remove(file_path)

    class_counts[folder] = count

# تقرير نهائي
print("\n📊 تقرير الصور المتبقية:")
for cls, cnt in class_counts.items():
    print(f"📁 {cls}: {cnt} صورة")