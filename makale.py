import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

np.random.seed(42)

veri_sozlugu = {
    'Kelime_Sayisi': [3200,4500,1200,5100,2800,1500,6000,3100,4800,2200],
    'Kaynakca_Sayisi': [15,35,8,40,12,5,50,20,30,10],
    'Kabul_Durumu':[0,1,0,1,0,0,1,0,1,0]
}

df = pd.DataFrame(veri_sozlugu)

print(df.head())

x = df[['Kelime_Sayisi','Kaynakca_Sayisi']]
y = df['Kabul_Durumu']

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.20, random_state=42)

model = LogisticRegression()

model.fit(x_train,y_train)

tahminler = model.predict(x_test)
basari_orani = accuracy_score(y_test,tahminler)

print(f"Modelin Sınav Basari Orani: %{basari_orani *100:.0f}")

yeni_makale = pd.DataFrame({'Kelime_Sayisi': [5000], 'Kaynakca_Sayisi': [35]})
yeni_tahmin = model.predict(yeni_makale)

if yeni_tahmin[0] == 1:
    print("\n Bu makaleyi büyük ihtimalle kabul edecek.")
else:
    print("\n Bu makaleyi büyük ihtimalle kabul etmeyecek.")
    