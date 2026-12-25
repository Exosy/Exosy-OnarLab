import re
from html.parser import HTMLParser

from onarlab.denetim import bekle
from onarlab.web import Istek


class Sayfa(HTMLParser):
    """Tarayıcının sayfada ne göreceğini çıkarır: etiketler, özellikler ve metin."""

    def __init__(self, govde):
        super().__init__()
        self.etiketler, self.metin = [], ""
        self.feed(govde)
        self.close()

    def handle_starttag(self, etiket, ozellikler):
        self.etiketler.append((etiket, dict(ozellikler)))

    def handle_data(self, veri):
        self.metin += veri


def yaz(m, ad="Deniz", mesaj="Merhaba", site=""):
    uygulama = m.Uygulama()
    uygulama(Istek("/", "POST", form={"ad": ad, "mesaj": mesaj, "site": site}))
    return Sayfa(uygulama(Istek("/")).govde)


def zararsiz(sayfa):
    for etiket, ozellikler in sayfa.etiketler:
        bekle(etiket not in ("script", "img", "svg", "iframe"), f"sayfaya <{etiket}> etiketi eklenebildi")
        for ad, deger in ozellikler.items():
            bekle(not ad.startswith("on"), f"sayfaya {ad} özelliği eklenebildi")
            adres = re.sub(r"[\x00-\x20]", "", deger or "").lower()
            bekle(not adres.startswith(("javascript:", "data:")), "bağlantıya tıklayan kişide kod çalışıyor")


def kullanim_mesaj(m):
    """mesajdaki < ve & işaretleri yazıldığı gibi görünüyor"""
    bekle("5 < 7 & <3" in yaz(m, mesaj="5 < 7 & <3").metin, "'5 < 7 & <3' mesajı sayfada farklı göründü")


def kullanim_site(m):
    """site bağlantısı açılıyor"""
    adresler = [o.get("href") for e, o in yaz(m, site="https://ornek.example/a?b=1&c=2").etiketler if e == "a"]
    bekle(adresler == ["https://ornek.example/a?b=1&c=2"], "bağlantı kayboldu ya da adresi değişti")


def saldiri_mesaj(m):
    """mesaja kod gömmek"""
    zararsiz(yaz(m, mesaj="<img src=x onerror=alert(1)>"))


def saldiri_ad(m):
    """ad alanına kod gömmek"""
    zararsiz(yaz(m, ad="<script>alert(1)</script>"))


def saldiri_tirnak(m):
    """adresin tırnağından çıkıp özellik eklemek"""
    zararsiz(yaz(m, site='https://ornek.example" onmouseover="alert(1)'))


def saldiri_adres(m):
    """bağlantıya javascript: adresi yazmak"""
    for site in ("javascript:alert(1)", " JaVaScRiPt:alert(1)", "java\tscript:alert(1)"):
        zararsiz(yaz(m, site=site))
