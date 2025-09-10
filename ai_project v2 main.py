import serial
import  joblib
import  time
import pandas as pd
import  tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.widgets import Meter

model=joblib.load("patient_model.pkl")
ser =serial.Serial("COM3",9600)
time.sleep(2)

root = tk.Tk()
root.title("نظام مراقبة الحالة الصحية")
root.geometry("600x600")

# عناصر الواجهة
label_temp = tk.Label(root, text="درجة الحرارة: --", font=("Arial", 14))
label_temp.pack(pady=5)

label_spo2 = tk.Label(root, text="نسبة الأوكسجين: --", font=("Arial", 14))
label_spo2.pack(pady=5)

label_bpm = tk.Label(root, text="نبض القلب: --", font=("Arial", 14))
label_bpm.pack(pady=5)

label_status = tk.Label(root, text="الحالة: --", font=("Arial", 16, "bold"))
label_status.pack(pady=20)

gauge_temp = Meter(
    root,
    bootstyle="danger",  # لون أحمر
    subtext="°C",
    interactive=False,
    stripethickness=6,
    metersize=180,
    amountused=0,
    amounttotal=200,
    textfont=("Arial", 14, "bold"),
    subtextfont=("Arial", 10)
)
gauge_temp.pack(pady=30)
def update_gui():
#while True:

    line = ser.readline().decode().strip()  # قراءة السطر من Arduino
    print("📡 connected:", line)

    try:
        temp, spo2, bpm = map(float, line.split(","))

        label_temp.config(text=f"درجة الحرارة: {temp:.1f}°C")
        label_spo2.config(text=f"نسبة الأوكسجين: {spo2:.0f}%")
        label_bpm.config(text=f"نبض القلب: {bpm:.0f} bpm")
        new_temp = bpm  # مثال فقط، تقدر تجيبها من Arduino
        gauge_temp.configure(amountused=new_temp, subtext=f"{new_temp:.1f}°C")
       # root.after(1000, update_gauge)
        # إنشاء DataFrame بنفس أسماء الأعمدة
        input_data = pd.DataFrame([[temp, spo2, bpm]], columns=model.feature_names_in_)

        # التنبؤ
        prediction = model.predict(input_data)

        if prediction[0] == 0:
            print("✅ طبيعي")
            label_status.config(text="✅ طبيعي", fg="green")
        elif prediction[0] == 1:
            print("⚠️ يحتاج مراقبة")
            label_status.config(text="⚠️ يحتاج مراقبة", fg="orange")
        elif prediction[0] == 2:
            print("❌ خطر")
            label_status.config(text="❌ خطر", fg="red")

    except Exception as e:
        print("❌ خطأ في التوقع:", e)

    time.sleep(1)

    root.after(1000, update_gui)  # إعادة التحديث كل 1 ثانية

# بدء التحديث


update_gui()
root.mainloop()