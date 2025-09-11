import serial
import time
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestRegressor

df=pd.read_csv("baghdad_summer_temp.csv")

X = df[["hour", "temp"]][:-1]
y = df["temp"].shift(-1)[:-1]


model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

ser = serial.Serial("COM3", 9600)  # ← غيّر المنفذ حسب جهازك
time.sleep(2)

while True:
    try:
        line = ser.readline().decode().strip()
        if ',' in line:
            hour_str, temp_str = line.split(',')
            hour = int(hour_str)
            current_temp = float(temp_str)

            input_data = [[hour, current_temp]]
            prediction = model.predict(input_data)[0]

            print(f"📡 الساعة: {hour}")
            print(f"🌡️ الحرارة الحالية: {current_temp}°C")
            print(f"🧠 التوقع لساعة {hour + 1}: {prediction:.2f}°C\n")

        else:
            print("⚠️ تنسيق غير صحيح:", line)

    except Exception as e:
        print("❌ خطأ:", e)
