def vki_hesaplama(kilo,boy):
    endeks = kilo / (boy ** 2)
    return endeks

def durum_belirle(vki_degeri):
    if vki_degeri < 18.5:
        return "Zayıf - Kilo alma diyeti planlanmalı."
    elif 18.5 <= vki_degeri < 24.9:
        return "Normal - Koruma diyeti planlanmalı."
    elif 25 <= vki_degeri <29.9:
        return "Fazla Kilolu - Hafif kalori açığı yaratılmalı."
    else:
        return "Obez - Sıkı bir kilo verme diyeti ve egzersiz planlamalı."

print("---Kliniğe Hoş Geldiniz: Diyetisyen Asistanı Başlatıldı. ---")

while True:
    print("-" * 30)
    isim = input("Hastanın Adı (Programı kapatmank için 'q' tuşuna basabilirsiniz.):")

    if isim.lower() == 'q':
        print("Sistem kapatılıyor... İyi çalışmalar dilerim")
        break

    hasta_kilo = float(input(f"{isim} adlı hastanın kilosu (kg):"))
    hasta_boy = float(input(f"{isim} adlı hastanın boyu (örn: 1.70):"))

    hesaplanan_vki = vki_hesaplama(hasta_kilo,hasta_boy)
    rapor = durum_belirle(hesaplanan_vki)

    print(f"\n=> Sonuç: {isim} adlı hastanın VücutKitle İndeksi: {hesaplanan_vki}")
    print(f"=> Diyetisyenin Notu: {rapor}")