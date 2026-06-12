def vki_hesaplama(kilo,boy):
    hesap = kilo / (boy*boy)
    return hesap

ahmet_vki = vki_hesaplama(95,1.80)

print("Ahmet'in VKİ: ", ahmet_vki)


ayse_vki = vki_hesaplama(65,1.50)

print("Ayşe'nin VKİ: ", ayse_vki)

def su_ihtiyaci(kilo,hareket_seviyesi=35):
    gunluk_su_ml = kilo * hareket_seviyesi
    return gunluk_su_ml

ofis_calisani = su_ihtiyaci(70)
print("Ofis Calisan: ", ofis_calisani)

sporcu = su_ihtiyaci(70,45)
print("Sporcu: ", sporcu)

def ogun_analizi(karbonhidrtat_gr, protein_gr, yag_gr):
    toplam_kalori = (karbonhidrtat_gr * 4) + (protein_gr * 4) + (yag_gr * 9)
    durum = "Bilinmiyor"
    if toplam_kalori > 600:
        durum = "Ağır bir öğün"
    else:
        durum = "Hafif bir öğün"
    
    return toplam_kalori, durum

kalori_sonucu , ogun_durumu = ogun_analizi(50,30,40)

print("Bu Öğün: ", kalori_sonucu, "Kalori ve ", ogun_durumu)

def gunluk_kalori_toplami(*alinan_kaloriler):
    toplam= sum(alinan_kaloriler)
    return toplam

danisan1= gunluk_kalori_toplami(300,500,400)

danisan2= gunluk_kalori_toplami(150,200,400,100,600,150)

print("1. Danışanın toplam kalorisi: ",danisan1)
print("2. Danışanın toplam kalorisi: ",danisan2)

def kalori_acigi_hesapla(harcanan_kalori, alinan_kalori):
    acik = harcanan_kalori - alinan_kalori
    return acik

gunluk_acik = kalori_acigi_hesapla(2500,2000)
print(gunluk_acik)

def protein_kalori_hesapla(protein_gram):
    kalori = protein_gram * 4
    return kalori

ogun_proteini = protein_kalori_hesapla(30)
print(ogun_proteini)