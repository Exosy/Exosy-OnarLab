"""Mağaza: sipariş görüntüleme ve iptal."""
import html

from onarlab.web import OturumluUygulama, sayfa, yonlendir


class Uygulama(OturumluUygulama):
    kullanicilar = ("ayse", "burak")

    def __init__(self):
        super().__init__()
        self.siparisler = {
            "101": {"uye": "ayse", "urun": "Kask", "adres": "Lale Sokak 4", "durum": "hazırlanıyor"},
            "102": {"uye": "burak", "urun": "Eldiven", "adres": "Çınar Caddesi 19", "durum": "hazırlanıyor"},
        }

    def siparisim(self, no, uye):
        """Siparişi yalnız sahibine verir. Başkasınınki, hiç yokmuş gibi davranır."""
        siparis = self.siparisler.get(no)
        return siparis if siparis and siparis["uye"] == uye else None

    def sayfalar(self, istek, uye):
        if istek.yol == "/siparis":
            siparis = self.siparisim(istek.sorgu.get("no"), uye)
            if siparis is None:
                return sayfa("Sipariş bulunamadı", "", 404)
            return sayfa("Sipariş", f"<p>{html.escape(siparis['urun'])}, {siparis['durum']}</p>"
                                    f"<p>Adres: {html.escape(siparis['adres'])}</p>")
        if istek.yol == "/iptal" and istek.yontem == "POST":
            siparis = self.siparisim(istek.form.get("no"), uye)
            if siparis is None:
                return sayfa("Sipariş bulunamadı", "", 404)
            siparis["durum"] = "iptal edildi"
            return yonlendir("/")
        liste = "".join(
            f'<li><a href="/siparis?no={no}">{no}</a> {html.escape(s["urun"])}, {s["durum"]} '
            f'<form method="post" action="/iptal" style="display:inline"><input type="hidden" name="no" value="{no}">'
            "<button>İptal</button></form></li>" for no, s in self.siparisler.items() if s["uye"] == uye)
        return sayfa("Siparişlerim", f"<ul>{liste}</ul>")
