#!/usr/bin/env python3
"""OnarLab: açığı olan kodu onar, onarımını denetlet.

  python onar.py             dersleri ve durumlarını listeler
  python onar.py oku 1       dersi gösterir
  python onar.py baslat 1    uygulamayı tarayıcıda denemek için çalıştırır
  python onar.py kontrol 1   onarımını denetler
  python onar.py ipucu 1     takıldığında
"""
import argparse
import sys

from onarlab.denetim import dersler
from onarlab.web import sun


def listele(hepsi):
    acik = 0
    for ders in hepsi:
        onarildi = all(s.gecti for s in ders.denetle())
        acik += not onarildi
        print(f"  {ders.no:>2}  {'onarıldı' if onarildi else 'açık    '}  {ders.baslik}")
    print(f"\n{len(hepsi) - acik}/{len(hepsi)} onarıldı. Başlamak için: python onar.py oku 1")


def kontrol(ders):
    sonuclar = ders.denetle()
    print(f"{ders.no}. {ders.baslik}\n")
    for s in sonuclar:
        durum = ("çalışıyor" if s.gecti else "BOZULDU") if s.tur == "kullanım" else ("engellendi" if s.gecti else "BAŞARILI")
        print(f"  {s.tur:<8}  {durum:<10}  {s.ad}")
        if not s.gecti:
            print(f"  {'':<22}{s.mesaj}")
    if all(s.gecti for s in sonuclar):
        print(f"\nOnarıldı. Kendi çözümünü karşılaştır: {ders.klasor.name}/cozum.py")
        return 0
    if any(not s.gecti for s in sonuclar if s.tur == "kullanım"):
        print("\nUygulama normal kullanımda bozuk. Güvenli ama çalışmayan kod onarım sayılmaz.")
    else:
        print(f"\nAçık duruyor. Düzenlenecek dosya: dersler/{ders.klasor.name}/uygulama.py")
    return 1


def main(argv=None):
    for akis in (sys.stdout, sys.stderr):
        if hasattr(akis, "reconfigure"):
            akis.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("komut", nargs="?", choices=("liste", "oku", "baslat", "kontrol", "ipucu"), default="liste")
    ap.add_argument("no", nargs="?", type=int, help="ders numarası")
    ap.add_argument("--kapi", type=int, default=8000, help="baslat için kapı numarası (varsayılan 8000)")
    a = ap.parse_args(argv)
    hepsi = dersler()
    if a.komut == "liste":
        listele(hepsi)
        return 0
    ders = next((d for d in hepsi if d.no == a.no), None)
    if ders is None:
        print(f"Ders numarası 1 ile {len(hepsi)} arasında olmalı.", file=sys.stderr)
        return 2
    if a.komut == "kontrol":
        return kontrol(ders)
    if a.komut == "baslat":
        sun(ders.yukle().Uygulama(), a.kapi)
    else:
        print(ders.ipucusuz if a.komut == "oku" else ders.ipucu)
    return 0


if __name__ == "__main__":
    sys.exit(main())
