"""Dükkân: sepet, indirim kodu ve ödeme. HOSGELDIN kodu her üyeye bir kez %10 indirim verir."""
from onarlab.web import OturumluUygulama, sayfa, yonlendir

FIYATLAR = {"kupa": 120, "defter": 45}


class Uygulama(OturumluUygulama):
    kullanicilar = ("ayse", "burak")

    def __init__(self):
        super().__init__()
        self.sepetler = {u: [] for u in self.kullanicilar}  # (ürün, adet)
        self.indirimli = set()  # sepetinde kod olan üyeler
        self.kod_kullanan = set()  # kodu bir siparişte harcamış üyeler
        self.siparisler = []  # (üye, ödenen tutar)

    def tutar(self, uye):
        toplam = sum(adet * FIYATLAR[urun] for urun, adet in self.sepetler[uye])
        return toplam * 90 // 100 if uye in self.indirimli else toplam

    def sayfalar(self, istek, uye):
        if istek.yontem == "POST":
            if istek.yol == "/ekle":
                urun, adet = istek.form.get("urun"), istek.form.get("adet", "")
                # isdecimal eksi işaretini de kesirli sayıyı da geçirmez.
                if urun not in FIYATLAR or not adet.isdecimal() or not 1 <= int(adet) <= 100:
                    return sayfa("Ürün ya da adet geçersiz", "", 400)
                self.sepetler[uye].append((urun, int(adet)))
            elif istek.yol == "/kod":
                kod = istek.form.get("kod", "").strip().upper()
                if kod == "HOSGELDIN" and uye not in self.kod_kullanan:
                    self.indirimli.add(uye)
            elif istek.yol == "/ode" and self.sepetler[uye]:
                self.siparisler.append((uye, self.tutar(uye)))
                self.sepetler[uye] = []
                if uye in self.indirimli:
                    self.indirimli.remove(uye)
                    self.kod_kullanan.add(uye)
            return yonlendir("/")
        urunler = "".join(f"""<li>{urun}, {fiyat} TL <form method="post" action="/ekle">
<input type="hidden" name="urun" value="{urun}">
<input name="adet" value="1" size="3"> <button>Ekle</button></form></li>""" for urun, fiyat in FIYATLAR.items())
        return sayfa("Dükkân", f"""<ul>{urunler}</ul><p>Tutar: {self.tutar(uye)} TL</p>
<form method="post" action="/kod"><input name="kod" placeholder="İndirim kodu"> <button>Uygula</button></form>
<form method="post" action="/ode"><button>Öde</button></form>""")
