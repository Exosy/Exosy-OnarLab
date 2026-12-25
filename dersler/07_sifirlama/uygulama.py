"""Parolamı unuttum: e-postayla gelen altı haneli kod."""
import random
import time

from onarlab.web import sayfa


class Uygulama:
    def __init__(self, saat=time.time):
        self.saat = saat  # şu anki zamanı saniye olarak verir
        self.parolalar = {"ayse@ornek.example": "eski-parola"}  # saklama yöntemi 6. dersin konusu
        self.kodlar = {}
        self.posta = []  # gönderilen e-postalar: (kime, metin)

    def __call__(self, istek):
        eposta = istek.form.get("eposta", "")
        if istek.yol == "/unuttum" and istek.yontem == "POST":
            if eposta not in self.parolalar:
                return sayfa("Bu e-posta kayıtlı değil", "", 404)
            self.kodlar[eposta] = f"{random.randrange(1_000_000):06}"
            self.posta.append((eposta, f"Kodun: {self.kodlar[eposta]}"))
            return sayfa("Kod gönderildi", "")
        if istek.yol == "/sifirla" and istek.yontem == "POST":
            if eposta not in self.kodlar or istek.form.get("kod") != self.kodlar[eposta]:
                return sayfa("Kod yanlış", "", 403)
            self.parolalar[eposta] = istek.form.get("parola", "")
            return sayfa("Parola değişti", "")
        return sayfa("Parolamı unuttum", """
<form method="post" action="/unuttum"><input name="eposta" placeholder="E-posta"> <button>Kod gönder</button></form>
<form method="post" action="/sifirla"><input name="eposta" placeholder="E-posta"> <input name="kod" placeholder="Kod">
<input name="parola" type="password" placeholder="Yeni parola"> <button>Değiştir</button></form>""")
