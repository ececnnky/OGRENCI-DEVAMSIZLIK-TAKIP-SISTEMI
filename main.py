
print("DEVAMSIZLIK TAKİP SİSTEMİ")

ogrenciler = {}

while True:
    print("\n1- Devamsızlık Ekle")
    print("2- Öğrencileri Görüntüle")
    print("3- Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "1":
        isim = input("Öğrenci adı: ")
        gun = int(input("Devamsızlık günü: "))

        if isim in ogrenciler:
            ogrenciler[isim] += gun
        else:
            ogrenciler[isim] = gun

        print("Devamsızlık kaydedildi.")

    elif secim == "2":
        for isim, gun in ogrenciler.items():
            print(isim, "-", gun, "gün")

    elif secim == "3":
        print("Program kapatılıyor.")
        break

    else:
        print("Geçersiz seçim!")
