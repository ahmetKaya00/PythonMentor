import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier

data_classification = {
    "Age": [22,25,47,52,46,56,55,60,62,61],
    "Income": [25000,32000,47000,52000,46000,58000,60000,62000,64000,63000],
    "Purchased": [0,0,1,1,1,1,1,1,1,1]
}

df_classification = pd.DataFrame(data_classification)

print(df_classification.head())

x_cls = df_classification[["Age","Income"]]
y_cls = df_classification["Purchased"]

x_train_cls, x_test_cls, y_train_cls, y_test_cls = train_test_split(x_cls,y_cls,test_size=0.2,random_state=42);

model = LogisticRegression()

model.fit(x_train_cls,y_train_cls)
y_pred_logistic = model.predict(x_test_cls)

for gerçek, tahmin in zip(y_test_cls,y_pred_logistic):
    print(f"Gerçek: {gerçek} -> Tahmin: {tahmin}")

accuracy_logistic = accuracy_score(y_test_cls,y_pred_logistic)

print(accuracy_logistic)

model_knn = KNeighborsClassifier(n_neighbors=3)

model_knn.fit(x_train_cls,y_train_cls)

y_pred_knn = model_knn.predict(x_test_cls)

for gerçek, tahmin in zip(y_test_cls, y_pred_knn):
    print(f"Gerçek: {gerçek} -> Tahmin: {tahmin}")

accuracy_knn = accuracy_score(y_test_cls, y_pred_knn)

print(f"Doğruluk: {accuracy_knn:.4f}")