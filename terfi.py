from preprocessing import handle_missing_values,encode_categorial_data,scale_data,split_data

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

if __name__ == "__main__":
    data = pd.DataFrame({
    "Yas": [25,45,30,35,40],
    "Cinsiyet": ["Kadın","Erkek","Erkek","Kadın",None],
    "Maas": [3000,7000,None,5000,6000],
    "Deneyim": [2,20,5,10,15],
    "Departman": ["IT","Yonetim","Muhasebe","IT","Yonetim"],
    "Terfi":[0,1,0,1,1]
    })
    data = handle_missing_values(data)

    data = encode_categorial_data(data)

    scaler = StandardScaler()
    data[["Yas","Maas","Deneyim"]] = scaler.fit_transform(data[["Yas","Maas","Deneyim"]])

    x = data.drop(["Terfi"], axis=1)
    y = data["Terfi"]
    x_train,x_test,y_train,y_test = split_data(data)

    model = LogisticRegression()
    model.fit(x_train,y_train)

    new_employee = pd.DataFrame({
        "Yas": [28],
        "Cinsiyet": [2], 
        "Maas": [7500],
        "Deneyim": [6],
        "Departman_Muhasebe": [1],
        "Departman_Yonetim": [0]
    })

    new_employee[["Yas","Maas","Deneyim"]] = scaler.transform(new_employee[["Yas","Maas","Deneyim"]])
    prediction = model.predict(new_employee)

    if prediction[0] == 1:
        print("Terfi alabilir!")
    else:
        print("terfi alamaz!")
