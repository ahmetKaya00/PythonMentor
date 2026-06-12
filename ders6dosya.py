dosya = open("ders_notlari.txt","w",encoding="utf-8")
dosya.write("Beden dersi başladı\n")
dosya.write("Türkçe dersi başladı\n")
dosya.close()

dosya2 = open("ders_notlari.txt","a",encoding="utf-8")
dosya2.write("Başlıyoruz.")
dosya2.close()

dosya3 = open("ders_notlari.txt","r",encoding="utf-8")
icerik = dosya3.read()
print(icerik)
dosya3.close()

with open("test_verisi.txt","w",encoding="utf-8") as dosya:
    dosya.write("İçerik oluşturuldu.")