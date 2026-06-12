import math
notlar = [65,80,95,50,75]

toplam_not = sum(notlar)
kisi_sayisi = len(notlar)
ortalama = toplam_not / kisi_sayisi
print("En Yüksek Not:", max(notlar))
print("En Düşük Not:", min(notlar))
print("Toplam:", toplam_not)
print("Kişi Sayısı:", kisi_sayisi)
print("Ortalama:", ortalama)

ham_not = 73.3

ogrenci_dostu_not = math.ceil(ham_not)
print(ogrenci_dostu_not)

kati_hoca_notu = math.floor(ham_not)
print(kati_hoca_notu)

sinif_notlari = [45.1,55.2,65.3]

standart_toplam = sum(sinif_notlari)
print(standart_toplam)

hassas_toplam = math.fsum(sinif_notlari)
print(hassas_toplam)