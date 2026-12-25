"""Puan cüzdanı: üyeler birbirine puan gönderir."""
import hmac
import secrets

from onarlab.web import OturumluUygulama, sayfa, yonlendir


class Uygulama(OturumluUygulama):
    kullanicilar = ("ayse", "burak")

    def __init__(self):
        super().__init__()
        self.puan = {"ayse": 100, "burak": 0}
        self.form_anahtarlari = {}  # oturum -> anahtar

    def sayfalar(self, istek, uye):
        # Anahtar oturuma bağlıdır. Başka bir üyenin anahtarı burada işe yaramaz.
        anahtar = self.form_anahtarlari.setdefault(istek.cerez["oturum"], secrets.token_hex(16))
        if istek.yol == "/gonder":
            if istek.yontem != "POST":
                return sayfa("Bu adres yalnız POST kabul eder", "", 405)
            if not hmac.compare_digest(anahtar.encode(), istek.form.get("anahtar", "").encode()):
                return sayfa("Form süresi doldu, sayfayı yenile", "", 403)
            kime, miktar = istek.form.get("kime"), istek.form.get("miktar", "")
            if kime not in self.puan or not miktar.isdecimal() or int(miktar) > self.puan[uye]:
                return sayfa("Gönderilemedi", "", 400)
            self.puan[uye] -= int(miktar)
            self.puan[kime] += int(miktar)
            return yonlendir("/")
        return sayfa("Cüzdan", f"""<p>{uye}, {self.puan[uye]} puanın var.</p>
<form method="post" action="/gonder"><input type="hidden" name="anahtar" value="{anahtar}">
<input name="kime" placeholder="Kime"> <input name="miktar" placeholder="Miktar">
<button>Gönder</button></form>""")
