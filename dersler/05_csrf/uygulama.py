"""Puan cüzdanı: üyeler birbirine puan gönderir."""
from onarlab.web import OturumluUygulama, sayfa, yonlendir


class Uygulama(OturumluUygulama):
    kullanicilar = ("ayse", "burak")

    def __init__(self):
        super().__init__()
        self.puan = {"ayse": 100, "burak": 0}

    def sayfalar(self, istek, uye):
        if istek.yol == "/gonder":
            veri = {**istek.sorgu, **istek.form}
            kime, miktar = veri.get("kime"), veri.get("miktar", "")
            if kime not in self.puan or not miktar.isdecimal() or int(miktar) > self.puan[uye]:
                return sayfa("Gönderilemedi", "", 400)
            self.puan[uye] -= int(miktar)
            self.puan[kime] += int(miktar)
            return yonlendir("/")
        return sayfa("Cüzdan", f"""<p>{uye}, {self.puan[uye]} puanın var.</p>
<form method="post" action="/gonder"><input name="kime" placeholder="Kime"> <input name="miktar" placeholder="Miktar">
<button>Gönder</button></form>""")
