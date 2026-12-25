"""Üyelik: kayıt ve giriş. Kayıtlı üyelerin parolası eski yöntemle saklanmış durumda."""
import hashlib
import hmac
import secrets

from onarlab.web import sayfa

FORM = """<form method="post" action="/{}"><input name="eposta" placeholder="E-posta">
<input name="parola" type="password" placeholder="Parola"> <button>{}</button></form>"""


# OWASP'ın scrypt için önerdiği ayarlardan biri. Her deneme bilerek yavaş ve bellek harcar.
N, R, P = 2**14, 8, 5


def ozetle(parola):
    tuz = secrets.token_bytes(16)
    ozet = hashlib.scrypt(parola.encode(), salt=tuz, n=N, r=R, p=P)
    # Ayarlar da saklanır ki ileride yükseltildiğinde eski kayıtlar okunabilsin.
    return f"scrypt${N}${R}${P}${tuz.hex()}${ozet.hex()}"


def dogrula(parola, kayit):
    if eski_kayit(kayit):
        return hmac.compare_digest(hashlib.md5(parola.encode()).hexdigest(), kayit)
    _, n, r, p, tuz, ozet = kayit.split("$")
    deneme = hashlib.scrypt(parola.encode(), salt=bytes.fromhex(tuz), n=int(n), r=int(r), p=int(p))
    return hmac.compare_digest(deneme.hex(), ozet)


def eski_kayit(kayit):
    return not kayit.startswith("scrypt$")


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
            if eski_kayit(kayit):  # parola yalnız şu anda elimizde, yenilemenin zamanı bu
                self.uyeler[eposta] = ozetle(parola)
            return sayfa("Giriş yapıldı", "")
        return sayfa("Üyelik", FORM.format("kayit", "Kayıt ol") + FORM.format("giris", "Gir"))
