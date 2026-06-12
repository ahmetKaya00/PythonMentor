import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,r2_score

np.random.seed(42)

proje_verileri = {
    'Arastirmaci_Sayisi': [3,5,2,8,4,6,3,7,5,2],
    'Proje_Suresi_Ay': [12,24,6,36,18,24,12,30,18,12],
    'Proje_Butcesi_BinTL': [350,680,180,950,480,720,390,880,550,220]
}

df_proje = pd.DataFrame(proje_verileri)

print(df_proje.head())

x = df_proje[['Arastirmaci_Sayisi','Proje_Suresi_Ay']]
y = df_proje['Proje_Butcesi_BinTL']

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.20,random_state=42)

butce_model = LinearRegression()

butce_model.fit(x_train,y_train)

print(butce_model.coef_)
print(butce_model.intercept_)

test_tahminleri = butce_model.predict(x_test)

ortalama_hata = mean_absolute_error(y_test, test_tahminleri)
r2 = r2_score(y_test,test_tahminleri)

print(f"Ortalama Hata Payı: {ortalama_hata:.2f} Bin TL")
print(f"Modelin Veriyi Açıklama Gücü: %{r2 * 100:.1f}")

yeni_proje = pd.DataFrame({'Arastirmaci_Sayisi': [6],'Proje_Suresi_Ay':[10]})

tahmini_butce = butce_model.predict(yeni_proje)

print(f"\n 4 Araştırmacı ve 15 aylık projenin tahmini bütçesi: {tahmini_butce[0]:.2f} Bin T")