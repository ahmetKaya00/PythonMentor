def su_ihtiyaci_hesapla(kilo):
    ihtiyac_ml = kilo * 33
    return ihtiyac_ml

print("----Günlük Su Tüketim Takipçisi----")
hasta_kilosu = float(input("Lütfen Kilonuzu Giriniz (kg):"))
hedef_su = su_ihtiyaci_hesapla(hasta_kilosu)

icilen_su_miktari = 0

while icilen_su_miktari < hedef_su:
    kalan_su = hedef_su - icilen_su_miktari
    print(f"Günlük Hedef: {hedef_su} ml | Kalan Su İhtiyacı: {kalan_su} ml")

    yeni_icilen = float(input("Kaç ml su içtiniz? (Örn: 1 Bardak 200ml)"))

    icilen_su_miktari = icilen_su_miktari + yeni_icilen

    if icilen_su_miktari >= hedef_su:
        print("Tebrikler! Günlük Su Hedefinize Ulaştınız!")
    else:
        print("Harika Gidiyorsunuz Devam Edin!")