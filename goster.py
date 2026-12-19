import argparse
import json
import os

import cv2

from cizim import iterasyon_resmi

pencere = "Genetik Algoritma - Iterasyonlar"
cubuk = "Iterasyon" # kaydırma çubuğunun adı

def main():
    parser = argparse.ArgumentParser(description="Kaydedilen iterasyonlari goster")
    parser.add_argument("dosya", nargs="?", default="elitist", help="elitist, elitizmsiz veya .json yolu")
    parser.add_argument("iterasyon", nargs="?", type=int, default=None, help="baslangic iterasyonu (varsayilan: son)")
    secenekler = parser.parse_args()

    yol = secenekler.dosya
    if not yol.endswith(".json"):
        yol = os.path.join("sonuclar", f"{yol}.json")
    if not os.path.exists(yol):
        print(f"{yol} bulunamadi. Once calistirin:  python calistir.py")
        return

    with open(yol, encoding="utf-8") as f:
        veri = json.load(f)
    gecmis = veri["gecmis"]
    algoritma_adi = veri["algoritma"]
    son = len(gecmis) - 1

    secili = son if secenekler.iterasyon is None else secenekler.iterasyon
    secili = max(0, min(secili, son)) # 0 ile son arasında tut

    cv2.namedWindow(pencere, cv2.WINDOW_AUTOSIZE)
    cv2.createTrackbar(cubuk, pencere, secili, max(1, son), lambda deger: None) # değeri döngüde okuyoruz

    oynatiliyor = False
    cizilen = None # aynı iterasyonu tekrar çizmemek için
    resim = None

    print(f"{algoritma_adi}: {len(gecmis)} iterasyon. a/d ile gezinin, q ile cikin.")

    while True:
        secili = min(cv2.getTrackbarPos(cubuk, pencere), son)
        if secili != cizilen:
            resim = iterasyon_resmi(gecmis, secili, algoritma_adi)
            cizilen = secili
        cv2.imshow(pencere, resim)

        tus = cv2.waitKey(250 if oynatiliyor else 30) & 0xFF # oynatırken saniyede 4 iterasyon

        if cv2.getWindowProperty(pencere, cv2.WND_PROP_VISIBLE) < 1: # pencere X ile kapatıldı
            break

        yeni = secili
        if tus in (ord("q"), 27): # 27 = Esc
            break
        elif tus == ord("d"):
            yeni = secili + 1
        elif tus == ord("a"):
            yeni = secili - 1
        elif tus == ord("w"):
            yeni = secili + 10
        elif tus == ord("s"):
            yeni = secili - 10
        elif tus == ord(" "):
            oynatiliyor = not oynatiliyor
            if oynatiliyor and secili == son: # sondaysa baştan başlat
                yeni = 0
        elif tus == ord("k"):
            os.makedirs("resimler", exist_ok=True)
            dosya = os.path.join("resimler", f"{algoritma_adi.split()[0].lower()}_iterasyon_{secili:03d}.png")
            cv2.imwrite(dosya, resim)
            print(f"Kaydedildi: {dosya}")
        elif oynatiliyor:
            yeni = secili + 1
            if yeni > son:
                oynatiliyor = False

        yeni = max(0, min(yeni, son))
        if yeni != secili:
            cv2.setTrackbarPos(cubuk, pencere, yeni) # tuşla değişince çubuğu da güncelle

    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
