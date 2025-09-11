import  pandas as pd
from  sklearn.linear_model import  LinearRegression
import matplotlib.pyplot as plt
from  sklearn.metrics import  accuracy_score
import  serial
import time

sr=serial.Serial("COM3",9600)
time.sleep(2)
df=pd.read_csv("baghdad_summer_temp.csv")
x=df[["hour"]]
y=df["temp"]


model=LinearRegression()
model.fit(x,y)
while True:
    try:
        data = sr.readline().decode().strip()
        current_temp = float(data)
        print(f"📡 تم القراءة: {current_temp}°C")

        # توقع الحرارة القادمة
        # مثلاً: توقع الحرارة عند الساعة القادمة
        # أو تمرير رقم الوقت حسب وقت القراءة
        next_time = [[15]]  # افتراضًا
        predicted_temp = model.predict(next_time)

        print(f"🤖 التوقع للقراءة القادمة: {predicted_temp[0]:.2f}°C\n")
        # رسم البيانات
        plt.plot(df["hour"], df["temp"], label="درجات الحرارة")
        plt.plot([15], predicted_temp, 'ro', label="التوقع للساعة 24")
        plt.xlabel("الساعة")
        plt.ylabel("درجة الحرارة")
        plt.title("تنبؤ درجة الحرارة القادمة")
        plt.legend()
        plt.grid()
        plt.show()
    except Exception as e:
        print("❌ خطأ:", e)