"""Bağlantı önizleme: verilen adresin başlığını gösterir."""
import html
import re
from urllib.parse import urlsplit

from onarlab.ag import Ag
from onarlab.web import sayfa


class Uygulama:
    def __init__(self, ag=None):
        self.ag = ag or Ag()  # sahte internet, onarlab/ag.py dosyasına bak

    def __call__(self, istek):
        adres = istek.sorgu.get("adres", "")
        form = '<form action="/"><input name="adres" size="40" placeholder="http://"> <button>Önizle</button></form>'
        if not adres:
            return sayfa("Bağlantı önizleme", form)
        try:
            govde = self.indir(adres)
        except (LookupError, ValueError):
            return sayfa("Bu adres açılamıyor", form, 400)
        baslik = re.search("<title>(.*?)</title>", govde)
        return sayfa("Önizleme", f"<p>{html.escape(baslik.group(1) if baslik else adres)}</p>{form}")

    def indir(self, adres):
        for _ in range(4):  # en fazla 3 yönlendirme
            if urlsplit(adres).hostname in ("localhost", "127.0.0.1"):
                raise ValueError("iç adres")
            govde, yeni = self.ag.getir(adres)
            if yeni is None:
                return govde
            adres = yeni
        raise ValueError("çok fazla yönlendirme")
