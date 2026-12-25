"""Kulüp: profil düzenleme ve yönetim sayfası."""
import html

from onarlab.web import OturumluUygulama, sayfa, yonlendir


class Uygulama(OturumluUygulama):
    kullanicilar = ("ayse", "burak")

    def __init__(self):
        super().__init__()
        self.uyeler = {
            "ayse": {"ad": "Ayşe", "sehir": "Kırşehir", "rol": "uye", "aidat_borcu": "250", "onayli": "hayır"},
            "burak": {"ad": "Burak", "sehir": "Ankara", "rol": "yonetici", "aidat_borcu": "0", "onayli": "evet"},
        }

    def sayfalar(self, istek, uye):
        bilgi = self.uyeler[uye]
        if istek.yol == "/yonetim":
            if bilgi["rol"] != "yonetici":
                return sayfa("Bu sayfa yöneticilere açık", "", 403)
            return sayfa("Yönetim", "<ul>" + "".join(
                f"<li>{html.escape(u['ad'])}, borç {html.escape(u['aidat_borcu'])} TL</li>"
                for u in self.uyeler.values()) + "</ul>")
        if istek.yol == "/profil" and istek.yontem == "POST":
            # Yasaklı alanları saymak yerine izinliler sayılır. Sonradan eklenen bir alan kendiliğinden korunur.
            bilgi.update({alan: istek.form[alan] for alan in ("ad", "sehir") if alan in istek.form})
            return yonlendir("/")
        return sayfa("Profil", f"""<p>Aidat borcu: {html.escape(bilgi["aidat_borcu"])} TL</p>
<form method="post" action="/profil"><input name="ad" value="{html.escape(bilgi["ad"])}">
<input name="sehir" value="{html.escape(bilgi["sehir"])}"> <button>Kaydet</button></form>""")
