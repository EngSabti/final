import  pandas as pd
from sklearn.ensemble import  RandomForestClassifier
from sklearn.model_selection import  train_test_split
from  sklearn.metrics import  accuracy_score
import  joblib



data= pd.read_csv("health_data.csv")
x = data[["temperature", "spo2", "bpm"]]
y = data["status"]

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)
model=RandomForestClassifier(n_estimators=100)
model.fit(x_train,y_train)
y_pred=model.predict(x_test)
acc=accuracy_score(y_test,y_pred)
print(f"acc:{acc*100:.2f}%")
print("✔️ أسماء الأعمدة:", model.feature_names_in_)
joblib.dump(model,"patient_model.pkl")


