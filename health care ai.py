import pandas as pd
from sklearn.model_selection  import  train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

df=pd.read_csv("medical_data_100.csv")


#print(data.head(100))

status_map = {"طبيعي": 0, "حمى": 1, "خطر": 2}
df["Status"] = df["Status"].map(status_map)

x=df[["HR","SpO2","Temp"]]
y=df["Status"]

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=20,random_state=42)
model=KNeighborsClassifier(n_neighbors=5)
model.fit(x_train,y_train)


y_pred=model.predict(x_test)
accuracy=accuracy_score(y_test,y_pred)



print(f"✅ دقة النموذج: {accuracy*100:.2f}%")



simple=[[129,89,38.99]]

predicted=model.predict(simple)[0]

reverse_map = {0: "طبيعي", 1: "حمى", 2: "خطر"}
print("🔍 الحالة المتوقعة:", reverse_map[predicted])



