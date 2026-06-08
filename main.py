def kullanicilari_oku():
    try:
        with open("kullanicilar.txt", "r") as dosya:
            return dosya.readlines()
    except FileNotFoundError:
        return []


def kullanici_ekle():
    kullanici = input("Kullanıcı adı: ").strip()

    if kullanici == "":
        print("Kullanıcı adı boş olamaz.")
        return

    kullanicilar = kullanicilari_oku()

    # tekrar kontrolü
    if kullanici + "\n" in kullanicilar:
        print("Bu kullanıcı zaten kayıtlı.")
        return

    with open("kullanicilar.txt", "a") as dosya:
        dosya.write(kullanici + "\n")

    print("Kullanıcı kaydedildi.")


def kullanicilari_listele():
    kullanicilar = kullanicilari_oku()

    if len(kullanicilar) == 0:
        print("Henüz kayıtlı kullanıcı yok.")
        return

    print("\n--- Kullanıcı Listesi ---")
    for i, k in enumerate(kullanicilar, 1):
        print(f"{i}- {k.strip()}")


def kullanici_sil():
    kullanicilar = kullanicilari_oku()

    if len(kullanicilar) == 0:
        print("Silinecek kullanıcı yok.")
        return

    kullanicilari_listele()

    secim = input("Silinecek kullanıcı numarası: ")

    if not secim.isdigit():
        print("Geçersiz giriş.")
        return

    secim = int(secim)

    if secim < 1 or secim > len(kullanicilar):
        print("Geçersiz numara.")
        return

    silinen = kullanicilar.pop(secim - 1)

    with open("kullanicilar.txt", "w") as dosya:
        dosya.writelines(kullanicilar)

    print(f"{silinen.strip()} silindi.")


while True:

    print("\n===== KULLANICI SİSTEMİ =====")
    print("1- Kullanıcı Ekle")
    print("2- Kullanıcıları Listele")
    print("3- Kullanıcı Sil")
    print("4- Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "1":
        kullanici_ekle()

    elif secim == "2":
        kullanicilari_listele()

    elif secim == "3":
        kullanici_sil()

    elif secim == "4":
        print("Program sonlandırıldı.")
        break

    else:
        print("Geçersiz seçim.")
