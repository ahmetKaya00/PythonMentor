danisanlar = ["Merve","Hakan","Selin"]

for kisi in danisanlar:
    print(kisi + ", su içmeyi unutma!")

olcumler = [95,150,110,165]

for seker in olcumler:
    if seker > 140:
        print("Riskli Deger Saptandı:", seker)

meyveler = ["Elma","Armut","Muz"]

for meyve in meyveler:
    mesaj = meyve + " bir porsiyon olarak hazırlandı."
    print(mesaj)

for hafta in range(1,5):
    print(hafta, ". Hafta: Tartılma Günü")

karbonhidratlar = [30,45,20]
toplam = 0

for miktar in karbonhidratlar:
    toplam = toplam + miktar

print("Günlük Toplam Karbonhidlatlar:", toplam, "gram")

mevcut_kilo = 85

while mevcut_kilo > 70:
    print("Diyete devam!, Güncel Kilonuz:", mevcut_kilo);
    mevcut_kilo = mevcut_kilo - 2

bardak_sayisi = 0

while bardak_sayisi < 8:
    bardak_sayisi = bardak_sayisi + 1
    print(bardak_sayisi, ". bardak içildi.")

print("Tebrikler, Günlük su hedefinize ulaştınız.")

sifre = ""

while sifre != "diyet123":
    sifre = input("Lütfen şifrenizi giriniz:")
    if sifre != "diyet123":
        print("Yanlış şifre")

print("Sisteme başarılı bir şekilde girdiniz.")

