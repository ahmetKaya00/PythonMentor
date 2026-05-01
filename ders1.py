isim = "Ahmet" #Metinsel ifadedir
yas = 38 #sayisal ifadedir
boy = 1,79 #ondalık ifadedir
calisiyor_mu = True #evet hayır boolean

sayi1 = 123
sayi2 = "123"

print("Kullanici Adi:")
print(isim)
print(sayi2)
# print(sayi1 + sayi2) Aynı değerler değil hata verir.

print(type(sayi1))
print(type(sayi2))


hava_durumu = "Karlı"

if hava_durumu == "yağmurlu":
    print("Yanına şemsiyeni al!")
elif hava_durumu == "güneşli":
    print("Şort giyebilir, dondurma yiyebilirsin.")
elif hava_durumu == "Karlı":
    print("Yanına mont al")
else:
    print("Hava durumu karışık.")


