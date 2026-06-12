import csv
import os

def gelismis_not_kayit_sistemi():
    dosya_adi = 'ogrenci_veritabani.csv'
    dosya_mevcut_mu = os.path.exists(dosya_adi)

    with open(dosya_adi, mode='a',newline='',encoding="utf-8") as dosya:
        yazici = csv.writer(dosya)

        if not dosya_mevcut_mu:
            yazici.writerow(["Ad","Soyad","Vize","Final","Ortalama","Durum"])
            print("Dosya oluşturuldu.")
        
        while True:
            print("Yeni Öğrenci Kayıt Paneli")

            ad = input("Öğrencinin Adı: ").strip().capitalize()
            soyad = input("Öğrencinin Soyadı: ").strip().upper()
            
            try:
                vize = float(input("Vize Notu (0-100):"))
                final = float(input("Final Notu (0-100):"))

                if not (0 <= vize <= 100 and 0 <= final <= 100):
                    print("HATA: Notlar 0 ile 100 arasında olmalıdır.")
                    continue
            except ValueError:
                print("HATA: Lütfen geçerli bir sayısal değer giriniz.")
                continue

            ortalama = (vize * 0.4) + (final * 0.6)
            ortalama = round(ortalama, 2)

            durum = "Geçti" if ortalama >= 50 else "Kaldı"

            yazici.writerow([ad,soyad,vize,final,ortalama,durum])

            secim = input("Başka bir öğrenci eklemek ister misin ? (E / H)").strip().lower()
            if secim != 'e':
                break

if __name__ == "__main__":
    gelismis_not_kayit_sistemi()