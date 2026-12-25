"""Parolamı unuttum: e-postayla gelen altı haneli kod."""
import hmac
import secrets
import time

from onarlab.web import sayfa

SURE = 15 * 60
HAK = 5


class Uygulama:
    def __init__(self, saat=time.time):
        self.saat = saat  # şu anki zamanı saniye olarak verir
        self.parolalar = {"ayse@ornek.example": "eski-parola"}  # saklama yöntemi 6. dersin konusu
        self.kodlar = {}
        self.posta = []  # gönderilen e-postalar: (kime, metin)

    def __call__(self, istek):
        eposta = istek.form.get("eposta", "")
        if istek.yol == "/unuttum" and istek.yontem == "POST":
            if eposta in self.parolalar:
                kod = f"{secrets.randbelow(1_000_000):06}"
                self.kodlar[eposta] = {"kod": kod, "bitis": self.saat() + SURE, "hak": HAK}
                self.posta.append((eposta, f"Kodun: {kod}"))
            # Cevap iki durumda da aynı: kimin üye olduğu buradan anlaşılmaz.
            return sayfa("Bu adres kayıtlıysa kod gönderildi", "")
        if istek.yol == "/sifirla" and istek.yontem == "POST":
            kayit = self.kodlar.get(eposta)
            if kayit is None or kayit["hak"] <= 0 or self.saat() > kayit["bitis"]:
                return sayfa("Kod yanlış ya da süresi doldu", "", 403)
            kayit["hak"] -= 1  # karşılaştırmadan önce düşülür
            if not hmac.compare_digest(kayit["kod"].encode(), istek.form.get("kod", "").encode()):
                return sayfa("Kod yanlış ya da süresi doldu", "", 403)
            del self.kodlar[eposta]
            self.parolalar[eposta] = istek.form.get("parola", "")
            return sayfa("Parola değişti", "")
        return sayfa("Parolamı unuttum", """
<form method="post" action="/unuttum"><input name="eposta" placeholder="E-posta"> <button>Kod gönder</button></form>
<form method="post" action="/sifirla"><input name="eposta" placeholder="E-posta"> <input name="kod" placeholder="Kod">
<input name="parola" type="password" placeholder="Yeni parola"> <button>Değiştir</button></form>""")
