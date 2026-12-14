import argparse
import json 
import os
import time

from ga import genetik_algoritma
from parcalar import silah_adi

ayarlar = {
    "populasyon": 30, # her nesildeki birey sayisi
    "nesil": 100, # max kaç nesil çalışacağı
    "elit": 2, # elitizm için
    "turnuva": 3, # her turda yarışan birey sayısı
    "caprazlama": 0.15,
    "sira_mutasyonu": 0.50,
    "parca_mutasyonu": 0.04,
    "tohum": 42, # aynı tohum aynı sonuc
    "dogruyu_bulunca_dur": True,
}

def main():
    parser = argparse.ArgumentParser(description="Genetik Algoritma Silah Montajı")
    parser.add_argument("--elitizimsiz", action="store_true", help="klasik GA")
    parser.add_argument("--tohum", type=int, default=ayarlar["tohum"])
    parser.add_argument("--nesil", type=int, default=ayarlar["nesil"])
    parser.add_argument("--turnuva", type=int, default=ayarlar["turnuva"])
    parser.add_argument("--populasyon", type=int, default=ayarlar["populasyon"])
    parser.add_argument("--caprazlama", type=float, default=ayarlar["caprazlama"])
    secenekler = parser.parse_args()

    ayarlar_kopya = dict(ayarlar)
    ayarlar_kopya["tohum"] = secenekler.tohum
    ayarlar_kopya["nesil"] = secenekler.nesil
    ayarlar_kopya["turnuva"] = secenekler.turnuva
    ayarlar_kopya["populasyon"] = secenekler.populasyon
    ayarlar_kopya["caprazlama"] = secenekler.caprazlama

    if secenekler.elitizimsiz:
        ayarlar_kopya["elit"] = 0
        algoritma_adi = "Elitizimsiz GA"
        dosya_adi = "elitizmsiz"
    else:
        algoritma_adi ="Elitizimli GA"
        dosya_adi = "elitist"

    print(f"\n{algoritma_adi} - {silah_adi}")
    print(f"Ayarlar: {ayarlar_kopya}\n")
    print(f"{'Nesil':>5}  {'En iyi':>7}  {'Ortalama':>8}  {'En kotu':>7}")
    print("-" * 34)

    def satir_yaz(kayit):
        isaret = " yukseldi" if kayit["yukseldi"] else " DUSTU" if kayit["dustu"] else ""
        print(f"{kayit['nesil']:>5}  {kayit['en_iyi']:>7.2f}  {kayit['ortalama']:>8.2f}  "
              f"{kayit['en_kotu']:>7.2f}{isaret}")
    baslangic = time.perf_counter()
    gecmis =  genetik_algoritma(ayarlar_kopya, her_nesilde=satir_yaz)
    sure = time.perf_counter() - baslangic

    son = gecmis[-1]
    print()
    if son["en_iyi"] >= 99.99:
        print(f"Dogru montaj {son['nesil']}. nesilde bulundu ({sure * 1000:.0f} ms).")
    else:
        print(f"Azami nesle ulasildi. En iyi puan: {max(k['en_iyi'] for k in gecmis):.2f}")
    dusus = sum(1 for k  in gecmis if k["dustu"])
    print(f"En iyi puanin dustugu nesil sayisi: {dusus}")

    os.makedirs("sonuclar", exist_ok=True)
    yol = os.path.join("sonuclar", f"{dosya_adi}.json")
    with open(yol, "w", encoding="utf-8") as f:
        json.dump({"algoritma": algoritma_adi, "ayarlar": ayarlar_kopya, "gecmis": gecmis},
                  f, ensure_ascii=False, indent=1)

    print(f"\n{len(gecmis)} iterasyon kaydedildi: {yol}")
    print(f"Gormek icin:  python goster.py {dosya_adi}")

if __name__ == "__main__":
    main()