import pandas as pd

data = pd.DataFrame({
    "Yas": [25,45,30,35,40],
    "Cinsiyet": ["Kadın","Erkek","Erkek","Kadın",None],
    "Maas": [3000,7000,None,5000,6000],
    "Deneyim": [2,20,5,10,15],
    "Departman": ["IT","Yonetim","Muhasebe","IT","Yonetim"],
    "Terfi":[0,1,0,1,1]
})

print("Veri Setinin ilk 5 satırı: ")
print(data.head())

print("\nVeri Seti Bilgisi: ")
print(data.info())

print("\nEksik Değerlerin Sayısı: ")
print(data.isnull().sum())

print("\nİstatistiksel Özet: ")
print(data.describe())