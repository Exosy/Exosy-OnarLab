"""Bağlantı önizleme: verilen adresin başlığını gösterir."""
import html
import ipaddress
import re
from urllib.parse import urlsplit

from onarlab.ag import Ag
from onarlab.web import sayfa


def disarida(ip):
    ip = ipaddress.ip_address(ip)
    ip = getattr(ip, "ipv4_mapped", None) or ip  # ::ffff:127.0.0.1 aslında 127.0.0.1
    return ip.is_global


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
            parca = urlsplit(adres)
            if parca.scheme not in ("http", "https") or not parca.hostname:
                raise ValueError("yalnız http ve https")
            # Ad bir kez çözülür ve denetlenen IP'ye bağlanılır. Ad ikinci kez çözülürse cevap değişmiş olabilir.
            # Denetim döngünün içinde, böylece yönlendirmeler de aynı kapıdan geçer.
            ip = self.ag.coz(parca.hostname)
            if not disarida(ip):
                raise ValueError("iç adres")
            govde, yeni = self.ag.getir(adres, ip=ip)
            if yeni is None:
                return govde
            adres = yeni
        raise ValueError("çok fazla yönlendirme")
