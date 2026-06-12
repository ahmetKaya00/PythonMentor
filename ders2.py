#Aritmetik Operatörler

kilo = 65
boy = 1.70

hedef_kilo = kilo - 5

gunluk_su_ihtiyacı = kilo * 0.033

vki = kilo/ (boy ** 2)

print("Danışanın VKİ:", vki)

gunluk_kalori = 2000

gunluk_kalori -= 300

print(gunluk_kalori)

danisan_kilosu = 72
hedef_kilo = 72
ideal_vki_siniri = 25
guncel_vki = 26.5

hedefe_ulasildi_mi = (danisan_kilosu == hedef_kilo)
print(hedefe_ulasildi_mi)

risk_var_mi = (guncel_vki > ideal_vki_siniri)
print(risk_var_mi)

vki = 31

if vki < 18.5:
    print("Durum: Zayıf. Danışana kalori arttırımlı beslanme programı hazırlanmalı.")
elif vki >= 18.5 and vki < 25:
    print("Durum: Normal. Kilo koruma programı uygulanmalı.")
elif vki >= 25 and vki < 30:
    print("Durum: Fazla Kilolu. Hafif kalori açığı oluşturan diyet programı.")
else:
    print("Durum: Obezite. Ciddi bir kalori açığı ve egzersiz programı.")

cinsiyet = "Erkek"
hamile_mi = False
ay_bilgisi = 3

if cinsiyet == "Kadin":
    print("Danışan kadın profiline göre değerlendiriliyor.")
    if hamile_mi == True:
        print("Ozel Durum: Hamilelik beslenmesi protokolü açılıyor.")
        if ay_bilgisi > 3:
            print("2. Trimester: Ekstra kalori ve demir takviyesi.")
        else:
            print("1. Trimeser: Folik asit ağırlıklı standart kalori planı.")
    else:
        print("Standart kadın yetişkin beslenme programı.")
else:
    print("Danışan erkek profiline göre değerlendiriliyor.")