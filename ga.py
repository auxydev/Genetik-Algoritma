import random
from parcalar import parcalar, parca_sayisi, aday_sayisi, kural_sayisi


agirlik_kural = 0.4
agirlik_parca = 0.3
agirlik_oturan = 0.3 # toplamları 1 olmalıdır

def rastgele_birey():
    sira = list(range(parca_sayisi))
    random.shuffle(sira) # rastgele sıraya göre parçaları yerleştirir
    secim = [random.randrange(aday_sayisi) for _ in range(parca_sayisi)]
    return {"sira": sira, "secim": secim}

def kopyala(birey):
    return {"sira": list(birey["sira"]), "secim": list(birey["secim"])}

def montaj_simulasyonu(birey):
    oturanlar = set()
    durumlar = []
    for parca_no in birey["sira"]:
        if birey["secim"][parca_no] != 0:
            durumlar.append("uyumsuz")
        else:
            on_kosullar = parcalar[parca_no]["on_kosul"]
            if all(kural in oturanlar for kural in on_kosullar):
                oturanlar.add(parca_no)
                durumlar.append("oturdu")
            else:
                durumlar.append("uyumsuz")
    return durumlar, len(oturanlar)

def degerlendir(birey):
    konum = [0] * parca_sayisi
    for adim, parca_no in enumerate(birey["sira"]):
        konum[parca_no] = adim
    kural = 0
    for parca_no, parca in enumerate(parcalar):
        for on_kosul in parca["on_kosul"]:
            if konum[parca_no] > konum[on_kosul]: # ön koşul parçası daha önce takılmışsa kural sağlanır
                kural += 1
    dogru_parca = birey["secim"].count(0)
    durumlar, oturan_parca = montaj_simulasyonu(birey)
    puan = 100 * (agirlik_kural * kural / kural_sayisi +
                agirlik_parca * dogru_parca / parca_sayisi +
                agirlik_oturan * oturan_parca / parca_sayisi)
    birey["puan"] = puan
    birey["durumlar"] = durumlar
    birey["ayrintilar"] = {"kural": kural, "dogru_parca": dogru_parca, "oturan_parca": oturan_parca}
    return birey

def turnuva_secimi(populasyon, turnuva_boyutu):
    adaylar = random.sample(populasyon, turnuva_boyutu)
    return max(adaylar, key=lambda birey: birey["puan"]) # rastgele seçilen adaylar arasından en yüksek puanlı bireyi döndürür

def sirali_caprazlama(sira_a, sira_b):
    n = len(sira_a)
    i, j = sorted(random.sample(range(n), 2))
    cocuk = [None] * n
    cocuk[i:j + 1] = sira_a[i:j + 1]
    kalanlar = [x for x in sira_b if x not in cocuk]
    bos_yerler = [k for k in range(n) if cocuk[k] is None]
    for yer, parca in zip(bos_yerler, kalanlar):
        cocuk[yer] = parca
    return cocuk

def tekduzen_caprazlama(secim_a, secim_b):
    return [random.choice([a, b]) for a, b in zip(secim_a, secim_b)] # a ve b adaylarının her parça için rastgele seçim yapar

def mutasyon(birey, sira_orani, parca_orani):
    if random.random() < sira_orani:
        i, j = random.sample(range(parca_sayisi), 2)
        birey["sira"][i], birey["sira"][j] = birey["sira"][j], birey["sira"][i]

    for p in range(parca_sayisi):
        if random.random() < parca_orani:
            digerleri = [a for a in range(aday_sayisi) if a != birey["secim"][p]]
            birey["secim"][p] = random.choice(digerleri)

def nesil_kaydi(nesil, populasyon, onceki_eniyi):
    sirali = sorted(populasyon, key=lambda birey: birey["puan"], reverse=True)
    en_iyi = sirali[0]
    puanlar = [birey["puan"] for birey in sirali]
    en_iyi_puan = round(en_iyi["puan"], 2)
    return {
        "nesil": nesil,
        "en_iyi": en_iyi_puan,
        "ortalama": round(sum(puanlar) / len(puanlar), 2),
        "en_kotu": round(min(puanlar), 2),
        "yukseldi": onceki_eniyi is not None and en_iyi_puan > onceki_eniyi,
        "dustu": onceki_eniyi is not None and en_iyi_puan < onceki_eniyi,
        "birey": kopyala(en_iyi),
        "durumlar": list(en_iyi["durumlar"]),
        "ayrintilar": dict(en_iyi["ayrintilar"]),
    }

def genetik_algoritma(ayarlar, her_nesilde=None):
    random.seed(ayarlar["tohum"])     # aynı tohum = aynı rastgele sayılar = aynı sonuç

    # 0. nesil: tamamen rastgele bireyler
    populasyon = [degerlendir(rastgele_birey()) for _ in range(ayarlar["populasyon"])]
    gecmis = [nesil_kaydi(0, populasyon, None)]
    if her_nesilde:
        her_nesilde(gecmis[-1])

    for nesil in range(1, ayarlar["nesil"] + 1):
        sirali = sorted(populasyon, key=lambda b: b["puan"], reverse=True)

        # 1) ELİTİZM: en iyi 'elit' birey olduğu gibi yeni nesle geçer.
        #    Elitizmsiz GA'da ayarlar["elit"] = 0 olduğu için bu liste boş kalır.
        yeni = [degerlendir(kopyala(b)) for b in sirali[:ayarlar["elit"]]]

        # 2-4) Yeni nesil dolana kadar çocuk üret
        while len(yeni) < ayarlar["populasyon"]:
            anne = turnuva_secimi(populasyon, ayarlar["turnuva"])
            baba = turnuva_secimi(populasyon, ayarlar["turnuva"])

            if random.random() < ayarlar["caprazlama"]:
                cocuklar = [
                    {"sira": sirali_caprazlama(anne["sira"], baba["sira"]),
                     "secim": tekduzen_caprazlama(anne["secim"], baba["secim"])},
                    {"sira": sirali_caprazlama(baba["sira"], anne["sira"]),
                     "secim": tekduzen_caprazlama(baba["secim"], anne["secim"])},
                ]
            else:
                # çaprazlama olmazsa çocuklar ebeveynlerin kopyasıdır, mutasyonla değiştirilecektir
                cocuklar = [kopyala(anne), kopyala(baba)]

            for cocuk in cocuklar:
                if len(yeni) < ayarlar["populasyon"]:
                    mutasyon(cocuk, ayarlar["sira_mutasyonu"], ayarlar["parca_mutasyonu"])
                    yeni.append(degerlendir(cocuk)) # değerlendirir ve yeni nesle ekler

        populasyon = yeni
        gecmis.append(nesil_kaydi(nesil, populasyon, gecmis[-1]["en_iyi"]))
        if her_nesilde:
            her_nesilde(gecmis[-1]) # her nesil tamamlandığında çağrılır

        # Doğru montaj bulunduysa ve ayar açıksa dur
        if ayarlar["dogruyu_bulunca_dur"] and gecmis[-1]["en_iyi"] >= 99.99:
            break

    return gecmis