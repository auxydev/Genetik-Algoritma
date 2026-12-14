import cv2
import numpy as np
from parcalar import parcalar, silah_adi,kural_sayisi, parca_sayisi

genislik = 1100
yukseklik = 760
bant = 110
panel_x = 760

olcek = 2.2
kayma_x = 220
kayma_y = 320

BEYAZ = (255, 255, 255)
SIYAH = (30, 30, 30)
GRI = (120, 120, 120)
HEDEF_GRI = (205, 205, 205)          # hedef konum çizgileri
BANT_RENGI = (32, 48, 40)            # koyu zeytin yeşili
BANT_YAZI = (220, 234, 232)
PANEL_RENGI = (230, 239, 238)

OTURDU_RENGI = (34, 107, 79)         # yeşil
UYUMSUZ_RENGI = (46, 61, 200)        # kırmızı
UYUMSUZ_DOLGU = (190, 190, 245)      # açık kırmızı
EKSIK_RENGI = (0, 140, 255)          # turuncu

SERIT_NORMAL = (60, 170, 226)        # sarı
SERIT_YUKSELDI = (94, 168, 147)      # yeşil
SERIT_DUSTU = (79, 101, 226)         # kırmızı

durum_rengi = {
    "oturdu": OTURDU_RENGI,
    "uyumsuz": UYUMSUZ_RENGI,
    "eksik": EKSIK_RENGI,
}
durum_yazisi = {
    "oturdu": "Oturdu",
    "uyumsuz": "Uyumsuz",
    "eksik": "Eksik",
}

turkce = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")

def yazi(tuval,metin,x,y,boyut=0.5,renk=SIYAH,kalinlik=1):
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(tuval,metin,(int(x),int(y)),font,boyut,renk,kalinlik,cv2.LINE_AA)

def beyaz_tuval():
    return np.full((yukseklik, genislik, 3), 255, dtype=np.uint8)

def mm_den_piksele(noktalar,dx=0,dy=0):
    dizi = np.array(noktalar, dtype=np.float64)
    dizi = (dizi + [dx, dy]) * olcek + [kayma_x, kayma_y]
    return dizi.astype(np.int32)

def parca_ciz(tuval,parca,durum):
    if durum in ("uyumsuz", "eksik"):
        dx, dy = parca["dis_konum"]
    else:
        dx, dy = 0, 0

    cokgenler = [mm_den_piksele(sekil, dx, dy) for sekil in parca["sekiller"]]

    if durum == "hedef":
        cv2.polylines(tuval, cokgenler, isClosed=True, color=HEDEF_GRI, thickness=1)
        return
    if durum == "oturdu":
        dolgu, kenar, kalinlik = parca["renk"], SIYAH, 1
    elif durum == "uyumsuz":
        dolgu, kenar, kalinlik = UYUMSUZ_DOLGU, UYUMSUZ_RENGI, 2
    else: # eksik
        dolgu, kenar, kalinlik = EKSIK_RENGI, SIYAH, 2

    if dolgu is not None:
        if parca.get("delikli"):
            cv2.fillPoly(tuval, cokgenler, color=dolgu)
        else:
            for c in cokgenler:
                cv2.fillPoly(tuval, [c], color=dolgu, lineType=cv2.LINE_AA)

    cv2.polylines(tuval, cokgenler, isClosed=True, color=kenar, thickness=kalinlik, lineType=cv2.LINE_AA) # kenar çizgisi


def ust_bant_ciz (tuval, gecmis, secili, algoritma_adi):
    kayit = gecmis[secili]
    tuval[0:bant, 0:genislik] = BANT_RENGI
    yazi(tuval, f"{algoritma_adi}  -  {silah_adi} montaji", 20, 34, 0.85, BANT_YAZI, 2)
    bilgi = (f"Iterasyon {kayit['nesil']} / {gecmis[-1]['nesil']}     "
             f"En iyi {kayit['en_iyi']:.2f}     Ortalama {kayit['ortalama']:.2f}     "
             f"En kotu {kayit['en_kotu']:.2f}")
    yazi(tuval, bilgi, 20, 62, 0.55, BANT_YAZI, 1)

    x0, x1 = 20, genislik - 20
    y_ust, y_alt = 72,104
    n = len(gecmis)
    cubuk = (x1-x0) / n

    en_dusuk = min(k["en_iyi"] for k in gecmis)
    taban = max(0, int((en_dusuk - 5) //10 * 10))

    for i, k in enumerate(gecmis):
        oran = (k["en_iyi"] - taban) / (100 -taban)
        yukseklik = max(2, int(oran * (y_alt - y_ust)))
        if k["dustu"]:
            renk = SERIT_DUSTU
        elif k["yukseldi"]:
            renk = SERIT_YUKSELDI
        else:
            renk = SERIT_NORMAL
        sol = int(x0 + i * cubuk)
        sag = max (sol + 1, int(x0 + (i + 1) * cubuk) - 1) # bir piksel boşluk bırak
        cv2.rectangle(tuval, (sol, y_alt - yukseklik), (sag, y_alt), renk, cv2.FILLED)

    orta = int(x0 + (secili + 0.5) * cubuk)
    cv2.line(tuval, (orta, y_ust - 4), (orta, y_alt), BEYAZ, 1, cv2.LINE_AA)
    ucgen = np.array([[orta - 5, y_ust - 8], [orta + 5, y_ust - 8], [orta, y_ust]], np.int32)
    cv2.fillPoly(tuval, [ucgen], BEYAZ, cv2.LINE_AA)

def sag_panel_ciz(tuval, gecmis, secili):
    kayit = gecmis[secili]
    birey = kayit["birey"]
    tuval[bant:, panel_x:] = PANEL_RENGI
    x = panel_x + 20

    yazi(tuval, f"{kayit['en_iyi']:.1f}", x, bant + 58, 1.6, SIYAH, 3)
    yazi(tuval, "uygunluk/100", x + 150, bant + 58, 0.5, GRI)
    a = kayit["ayrintilar"]
    yazi(tuval, f"Oncelik Kurallari  {a['kural']} / {kural_sayisi}", x, bant + 90, 0.5)
    yazi(tuval, f"Dogru parca         {a['dogru_parca']} / {parca_sayisi}", x, bant + 112, 0.5)
    yazi(tuval, f"Oturan parca        {a['oturan_parca']} / {parca_sayisi}", x, bant  + 134, 0.5)

    yazi(tuval, "Montaj Sirasi", x , bant + 172, 0.6, SIYAH, 2)
    y = bant + 198
    for adim,p in enumerate(birey['sira']):
        durum = kayit["durumlar"][adim]
        renk = durum_rengi[durum]
        cv2.rectangle(tuval, (x, y-10), (x + 10, y),renk, 1)
        yazi(tuval, f"{adim+1}. {parcalar[p]['ad']}", x + 18, y, 0.45,SIYAH)
        aday = parcalar[p]["adaylar"][birey["secim"][p]] 
        yazi(tuval, f"{aday} ({durum_yazisi[durum]})", x + 18, y+14, 0.36, renk)
        y += 34

    gx0, gx1 = x, genislik - 20
    gy0, gy1 = yukseklik - 120 , yukseklik - 20
    cv2.rectangle(tuval, (gx0,gy0), (gx1,gy1), BEYAZ, -1)
    cv2.rectangle(tuval, (gx0,gy0), (gx1,gy1), HEDEF_GRI, 1)
    yazi(tuval, "Puan Grafigi", gx0 + 6, gy0 + 16, 0.4, GRI)
    n = len(gecmis)
    
    if n >= 2:

        xs = np.linspace(gx0 + 4, gx1 - 4, n)
        for anahtar, renk in (("ortalama", (168, 111, 31)), ("en_iyi", OTURDU_RENGI)):
            puanlar = np.array([k[anahtar] for k in gecmis])
            ys = gy1 - 4 - puanlar / 100 * (gy1 - gy0 - 24)
            noktalar = np.column_stack([xs, ys]).astype(np.int32)
            cv2.polylines(tuval, [noktalar], False, renk, 2, cv2.LINE_AA)
        sx = int(xs[secili])
        cv2.line(tuval, (sx, gy0 + 2), (sx, gy1 - 2), (60, 170, 226), 1) 

def lejant_ciz(tuval):
    x, y = 20, bant + 30
    ornekler = [("Yerine Oturdu", (150,155,150), SIYAH),
                ("Uyumsuz Parca", UYUMSUZ_DOLGU, UYUMSUZ_RENGI),
                ("On Kosul Eksik", BEYAZ, EKSIK_RENGI),
                ("Hedef Konum", BEYAZ, HEDEF_GRI)]
    for metin, dolgu, kenar in ornekler:
        cv2.rectangle(tuval, (x,y -11), (x+14, y + 1), dolgu, -1)
        cv2.rectangle(tuval, (x,y -11), (x+14, y + 1), kenar, 1)
        yazi(tuval, metin, x+20, y, 0.45)
        x += 150
    yazi(tuval, "a / d: onceki / sonraki   w / s: 10 ileri / geri   bosluk: oynat   "
                "k: resmi kaydet   q: cikis", 20, yukseklik - 14, 0.42, GRI)

def iterasyon_resmi(gecmis, secili, algoratima_adi="Elitist GA"):
    tuval = beyaz_tuval()
    kayit = gecmis[secili]
    birey = kayit["birey"]

    parca_durumu = {}
    for parca_no, durum in zip(birey["sira"], kayit["durumlar"]):
        parca_durumu[parca_no] = durum

    for parca in parcalar:
        parca_ciz(tuval, parca, "hedef")

    for parca_no, parca in enumerate(parcalar):
        parca_ciz(tuval, parca, parca_durumu[parca_no])

    lejant_ciz(tuval)
    ust_bant_ciz(tuval, gecmis, secili, algoratima_adi)
    sag_panel_ciz(tuval, gecmis,secili)
    return tuval