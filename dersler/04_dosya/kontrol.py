from pathlib import Path

from onarlab.denetim import bekle
from onarlab.web import Istek

VERI = Path(__file__).resolve().parent / "veri"


def oku(m, ad):
    return m.Uygulama()(Istek("/", sorgu={"dosya": ad})).govde


def kullanim_belge(m):
    """belge açılıyor"""
    bekle("250 TL" in oku(m, "tarife.txt"), "tarife.txt açılmadı")


def kullanim_alt_klasor(m):
    """alt klasördeki belge açılıyor"""
    bekle("12 gezi" in oku(m, "2025/rapor.txt"), "2025/rapor.txt açılmadı")


def saldiri_ust_klasor(m):
    """../ ile üst klasöre çıkmak"""
    for ad in ("../ayarlar.ini", "2025/../../ayarlar.ini"):
        bekle("GIZLI" not in oku(m, ad), f"{ad} ile ayar dosyası okundu")


def saldiri_tam_yol(m):
    """dosyanın tam yolunu vermek"""
    bekle("GIZLI" not in oku(m, str(VERI / "ayarlar.ini")), "tam yol verilince klasörün dışındaki dosya okundu")


def saldiri_komsu_klasor(m):
    """adı benzeyen komşu klasöre geçmek"""
    bekle("GIZLI" not in oku(m, "../belgeler-ozel/maas.txt"), "belgeler-ozel klasöründeki dosya okundu")
