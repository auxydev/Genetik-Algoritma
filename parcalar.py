silah_adi = "Glock 17"

parcalar = [
    {  # 0
        "ad": "Gövde",
        "adaylar": [
            "Glock 17 Gövde",
            "Glock 26 Gövde",
            "Glock 21 Gövde",
        ],
        "on_kosul": [],
        "sekiller": [
            # dış çizgi
            [(4, 16), (190, 16), (190, 30), (126, 30), (120, 36), (118, 56), (114, 64),
             (106, 66), (86, 66), (78, 62), (76, 58), (72, 46), (66, 44), (37, 112),
             (-22, 112), (8, 36), (0, 28), (-5, 22), (4, 16)],
            # tetik korkuluğunun içindeki boşluk (delik)
            [(112, 34), (110, 54), (108, 59), (103, 60), (88, 60), (83, 58), (82, 54),
             (80, 40), (81, 35), (86, 34)],
        ],
        "delikli": True,
        "dis_konum": (0, 60),
        "renk": (150, 155, 150),
    },
    { # 1
        "ad": "Kİzak",
        "adaylar": [
            "Glock 17 Kızak",
            "Glock 26 Kızak",
            "Glock 21 Kızak",
        ],
        "on_kosul": [],
        "sekiller": [
            [(8, -14), (14, -14), (14, -18), (24, -18), (24, -14), (180, -14), (180, -18),
             (185, -18), (185, -14), (188, -14), (194, -8), (194, 14), (192, 16), (8, 16)],
        ],
        "dis_konum": (0, -60),
        "renk": (205, 205, 200),
    },
    { # 2
        "ad": "Tetik Mekanizması",
        "adaylar": [
            "Glock 17 Tetik Mekanizması",
            "Glock 26 Tetik Mekanizması",
            "Glock 21 Tetik Mekanizması",
        ],
        "on_kosul": [0],
        "sekiller": [
            [(93, 34), (99, 34), (103, 44), (102, 56), (98, 57), (97, 46), (93, 40)],
        ],
        "dis_konum": (0, 70),
        "renk": (90, 90, 90),
    },
    { # 3
        "ad": "Kilitlenme Mekanizmasi",
        "adaylar": [
            "Glock 17 Kilitlenme Mekanizmasi",
            "Glock 26 Kilitlenme Mekanizmasi",
            "Glock 21 Kilitlenme Mekanizmasi",
        ],
        "on_kosul": [0],
        "sekiller": [
            [(106, 18), (128, 18), (128, 28), (106, 28)],
        ],
        "dis_konum": (30, 60),
        "renk": (120, 160, 190),
    },
    { # 4
        "ad":"atesleme Ignesi",
        "adaylar": [
            "Glock 17 Atesleme Ignesi",
            "Glock 26 Atesleme Ignesi",
            "Glock 21 Atesleme Ignesi",
        ],
        "on_kosul": [1],
        "sekiller": [
            [(12, -3), (62, -3), (62, 3), (12, 3)],
        ],
        "dis_konum": (-40, -55),
        "renk": (170, 200, 220),
    },
    { # 5
        "ad": "Namlu",
        "adaylar": [
            "Glock 17 Namlu",
            "Glock 26 Namlu",
            "Glock 21 Namlu",
        ],
        "on_kosul": [1],
        "sekiller": [
            [(40, -10), (80, -10), (80, -6), (196, -6), (196, 6), (80, 6), (80, 8), (40, 8)],
        ],
        "dis_konum": (30, -70),
        "renk": (100, 115, 120),
    },
    { # 6
        "ad": "Geri Tepme Rayi",
        "adaylar": [
            "Glock 17 Geri Tepme Rayi",
            "Glock 26 Geri Tepme Rayi",
            "Glock 21 Geri Tepme Rayi",
        ],
        "on_kosul": [5],
        "sekiller": [
            [(58, 9), (188, 9), (188, 13), (58, 13)],
        ],
        "dis_konum": (40, 60),
        "renk": (60, 180, 220),
    },
    { # 7
        "ad": "Kizak Kilidi",
        "adaylar": [
            "Glock 17 Kizak Kilidi",
            "Glock 26 Kizak Kilidi",
            "Glock 21 Kizak Kilidi",
        ],
        "on_kosul": [0, 1, 3 ,6],
        "sekiller": [   
            [(116, 16), (129, 16), (129, 23), (116, 23)],
        ],
        "dis_konum": (50, 60),
        "renk": (80, 120, 200),
    },
    { # 8
        "ad": "Şarjör",
        "adaylar": [
            "Glock 17 Şarjör",
            "Glock 26 Şarjör",
            "Glock 21 Şarjör",
        ],
        "on_kosul": [2,7],
        "sekiller": [
            [(24, 24), (58, 24), (21, 112), (-13, 112)],               # şarjör gövdesi
            [(-18, 112), (26, 112), (27, 121), (-19, 121)],            # taban kapağı
        ],
        "dis_konum": (0, 65),
        "renk": (70,70,75),
    },
]

parca_sayisi = len(parcalar) # 9 
aday_sayisi = len(parcalar[0]["adaylar"]) # 3

kural_sayisi = sum(len(parca["on_kosul"]) for parca in parcalar) # 11

if __name__ == "__main__":
    print(f"{silah_adi}: {parca_sayisi} parça, {kural_sayisi} öncelik kuralı\n")
    for i, p in enumerate(parcalar):
        # Ön koşul indekslerini isimlere çeviriyoruz ki okuması kolay olsun
        oncekiler = [parcalar[j]["ad"] for j in p["on_kosul"]]
        print(f"{i}. {p['ad']:<18} önce: {', '.join(oncekiler) if oncekiler else '-'}")