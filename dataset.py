import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)
import matplotlib.pyplot as plt # for plotting and visualozing data
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

data=pd.read_csv('diabetes.csv')
# print(data.info())
# print(data.head(5))
data.reset_index()
y=data.pop('Outcome')
# print(y.head(5))

X_train,X_test,y_train,y_test=train_test_split(data,y,test_size=0.3,random_state=0)
X_test = pd.DataFrame(X_test)
X_test.reset_index(drop=True, inplace=True)

y_test = pd.DataFrame(y_test)
y_test.reset_index(drop=True, inplace=True)
y_test.rename(columns = {'Outcome':'actual'}, inplace = True)

# print(y_test)

# y_test = pd.DataFrame(y_test)

knn = KNeighborsClassifier(n_neighbors=6)
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import accuracy_score, plot_confusion_matrix
#k_range = list(range(1, 31))
#param_grid = dict(n_neighbors=k_range)

# defining parameter range
#grid = GridSearchCV(knn, param_grid, cv=10, scoring='accuracy', return_train_score=False, verbose=1)

# fitting the model for grid search
knn.fit(X_train, y_train)
acc = knn.score(X_test, y_test)
print(acc)
print("DATASET PREDICTION")
y_pred = knn.predict(X_test)
y_pred_pd = pd.DataFrame(y_pred,columns=['predicted'])
frames = [X_test,y_test,y_pred_pd]
predicted_data = pd.concat(frames,axis=1)
print(predicted_data)

print("\nSAMPLE PREDICTION")
# Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age,Outcome
test_labels = ['Pregnancies','Glucose','BloodPressure','SkinThickness','Insulin','BMI','DiabetesPedigreeFunction','Age']
test_data = []
for feature in test_labels:
    val = input(feature + ": ")
    test_data.append(float(val))
print(test_data)

# test_data = [[6,148,72,35,0,33.6,0.627,50]]
test_frame = pd.DataFrame([test_data],columns=test_labels)
test_frame.reset_index(drop=True, inplace=True)

test_pred = knn.predict(test_frame)
if test_pred ==0:
    print('non-diabetes')
else:
    print('diabetes')

#accuracy = grid_search.best_score_ *100
#print("Accuracy for our training dataset with tuning is : {:.2f}%".format(accuracy) )
