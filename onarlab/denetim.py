"""Dersleri bulur, uygulamayı yükler ve kontrollerini çalıştırır."""
import importlib.util
import re
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path

from .web import Istek

DERSLER = Path(__file__).resolve().parent.parent / "dersler"


class Olmadi(Exception):
    """Kontrol geçmedi."""


def bekle(kosul, mesaj):
    if not kosul:
        raise Olmadi(mesaj)


def oturum_ac(uygulama, uye):
    yanit = uygulama(Istek("/giris", "POST", form={"uye": uye}))
    return {"oturum": re.search(r"oturum=(\w+)", yanit.baslik["Set-Cookie"]).group(1)}


@dataclass
class Sonuc:
    tur: str
    ad: str
    gecti: bool
    mesaj: str = ""


@dataclass
class Ders:
    no: int
    klasor: Path

    @property
    def metin(self):
        return (self.klasor / "ders.md").read_text(encoding="utf-8")

    @property
    def baslik(self):
        return self.metin.splitlines()[0].lstrip("# ")

    @property
    def ipucu(self):
        return self.metin.split("## İpucu\n", 1)[1].split("\n## ", 1)[0].strip()

    @property
    def ipucusuz(self):
        return re.sub(r"## İpucu\n.*?(?=\n## |\Z)", f"## İpucu\n\npython onar.py ipucu {self.no}\n", self.metin, flags=re.S)

    def yukle(self, dosya="uygulama.py"):
        yol = self.klasor / dosya
        tanim = importlib.util.spec_from_file_location(f"ders{self.no}_{yol.stem}", yol)
        modul = importlib.util.module_from_spec(tanim)
        tanim.loader.exec_module(modul)
        return modul

    def denetle(self, dosya="uygulama.py"):
        """Önce normal kullanım, sonra saldırılar. Her kontrol temiz bir uygulamayla başlar."""
        kontrol = self.yukle("kontrol.py")
        try:
            uygulama = self.yukle(dosya)
        except Exception as hata:
            return [Sonuc("kullanım", "dosya yükleniyor", False, repr(hata))]
        sonuclar = []
        for ad, islev in vars(kontrol).items():
            tur = {"kullanim": "kullanım", "saldiri": "saldırı"}.get(ad.split("_")[0])
            if not tur or not callable(islev):
                continue
            try:
                islev(uygulama)
                sonuclar.append(Sonuc(tur, islev.__doc__, True))
            except Olmadi as hata:
                sonuclar.append(Sonuc(tur, islev.__doc__, False, str(hata)))
            except Exception as hata:
                sonuclar.append(Sonuc(tur, islev.__doc__, False, f"uygulama hata verdi: {hata!r}"))
        return sonuclar


def dersler():
    return [Ders(int(k.name[:2]), k) for k in sorted(DERSLER.iterdir()) if re.match(r"\d\d_", k.name)]


class _Formlar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.formlar = {}
        self.alanlar = None

    def handle_starttag(self, etiket, ozellikler):
        o = dict(ozellikler)
        if etiket == "form":
            self.alanlar = self.formlar.setdefault(o.get("action"), {})
        elif etiket == "input" and self.alanlar is not None and o.get("name"):
            self.alanlar[o["name"]] = o.get("value") or ""

    def handle_endtag(self, etiket):
        if etiket == "form":
            self.alanlar = None


def form_doldur(yanit, eylem, **degerler):
    """Sayfadaki formu tarayıcı gibi doldurur: gizli alanlar da gönderilir."""
    okuyucu = _Formlar()
    okuyucu.feed(yanit.govde)
    bekle(eylem in okuyucu.formlar, f"sayfada {eylem} adresine giden form kalmadı")
    return {**okuyucu.formlar[eylem], **degerler}
