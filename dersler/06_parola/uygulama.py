"""Üyelik: kayıt ve giriş. Kayıtlı üyelerin parolası eski yöntemle saklanmış durumda."""
import hashlib

from onarlab.web import sayfa

FORM = """<form method="post" action="/{}"><input name="eposta" placeholder="E-posta">
<input name="parola" type="password" placeholder="Parola"> <button>{}</button></form>"""


def ozetle(parola):
    return hashlib.md5(parola.encode()).hexdigest()


def dogrula(parola, kayit):
    return ozetle(parola) == kayit


class Uygulama:
    def __init__(self):
        self.uyeler = {"eski@ornek.example": "a78ec5e4c1e67c29e8feda7580d3be11"}

    def __call__(self, istek):
        eposta, parola = istek.form.get("eposta", ""), istek.form.get("parola", "")
        if istek.yol == "/kayit" and istek.yontem == "POST":
            if not eposta or not parola or eposta in self.uyeler:
                return sayfa("Kayıt yapılamadı", "", 400)
            self.uyeler[eposta] = ozetle(parola)
            return sayfa("Kayıt tamam", "")
        if istek.yol == "/giris" and istek.yontem == "POST":
            kayit = self.uyeler.get(eposta)
            if kayit is None or not dogrula(parola, kayit):
                return sayfa("E-posta ya da parola yanlış", "", 403)
            return sayfa("Giriş yapıldı", "")
        return sayfa("Üyelik", FORM.format("kayit", "Kayıt ol") + FORM.format("giris", "Gir"))
