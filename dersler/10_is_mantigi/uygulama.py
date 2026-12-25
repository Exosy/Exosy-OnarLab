"""Dükkân: sepet, indirim kodu ve ödeme. HOSGELDIN kodu her üyeye bir kez %10 indirim verir."""
from onarlab.web import OturumluUygulama, sayfa, yonlendir

FIYATLAR = {"kupa": 120, "defter": 45}


class Uygulama(OturumluUygulama):
    kullanicilar = ("ayse", "burak")

    def __init__(self):
        super().__init__()
        self.sepetler = {u: [] for u in self.kullanicilar}  # (ürün, adet, birim fiyat)
        self.kodlar = {u: [] for u in self.kullanicilar}
        self.siparisler = []  # (üye, ödenen tutar)

    def tutar(self, uye):
        toplam = sum(adet * fiyat for _, adet, fiyat in self.sepetler[uye])
        for _ in self.kodlar[uye]:
            toplam = toplam * 90 // 100
        return toplam

    def sayfalar(self, istek, uye):
        if istek.yontem == "POST":
            if istek.yol == "/ekle":
                self.sepetler[uye].append((istek.form["urun"], int(istek.form["adet"]), int(istek.form["fiyat"])))
            elif istek.yol == "/kod":
                kod = istek.form.get("kod", "")
                if kod.strip().upper() == "HOSGELDIN" and kod not in self.kodlar[uye]:
                    self.kodlar[uye].append(kod)
            elif istek.yol == "/ode" and self.sepetler[uye]:
                self.siparisler.append((uye, self.tutar(uye)))
                self.sepetler[uye], self.kodlar[uye] = [], []
            return yonlendir("/")
        urunler = "".join(f"""<li>{urun}, {fiyat} TL <form method="post" action="/ekle">
<input type="hidden" name="urun" value="{urun}"><input type="hidden" name="fiyat" value="{fiyat}">
<input name="adet" value="1" size="3"> <button>Ekle</button></form></li>""" for urun, fiyat in FIYATLAR.items())
        return sayfa("Dükkân", f"""<ul>{urunler}</ul><p>Tutar: {self.tutar(uye)} TL</p>
<form method="post" action="/kod"><input name="kod" placeholder="İndirim kodu"> <button>Uygula</button></form>
<form method="post" action="/ode"><button>Öde</button></form>""")
