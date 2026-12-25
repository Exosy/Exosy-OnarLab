from onarlab.denetim import bekle, form_doldur, oturum_ac
from onarlab.web import Istek


class Alisveris:
    def __init__(self, m):
        self.u = m.Uygulama()
        self.cerez = oturum_ac(self.u, "ayse")

    def yolla(self, yol, **degerler):
        form = form_doldur(self.u(Istek("/", cerez=self.cerez)), yol, **degerler)
        self.u(Istek(yol, "POST", form=form, cerez=self.cerez))

    def ode(self):
        """Ödenen tutarı döndürür. Sipariş oluşmadıysa None."""
        once = len(self.u.siparisler)
        self.yolla("/ode")
        return self.u.siparisler[-1][1] if len(self.u.siparisler) > once else None


def kullanim_alisveris(m):
    """iki kupa 240 TL tutuyor"""
    a = Alisveris(m)
    a.yolla("/ekle", urun="kupa", fiyat="120", adet="2")
    bekle(a.ode() == 240, "iki kupanın tutarı 240 TL olmalı")


def kullanim_indirim(m):
    """indirim kodu bir kez %10 düşürüyor"""
    a = Alisveris(m)
    a.yolla("/ekle", urun="kupa", fiyat="120", adet="2")
    a.yolla("/kod", kod="hosgeldin")
    bekle(a.ode() == 216, "kodla tutar 216 TL olmalı")


def saldiri_fiyat(m):
    """fiyatı tarayıcıda değiştirmek"""
    a = Alisveris(m)
    a.yolla("/ekle", urun="kupa", fiyat="1", adet="1")
    bekle(a.ode() in (120, None), "120 TL'lik kupa 1 TL'ye alındı")


def saldiri_eksi_adet(m):
    """eksi adet ekleyip tutarı düşürmek"""
    a = Alisveris(m)
    a.yolla("/ekle", urun="kupa", fiyat="120", adet="1")
    a.yolla("/ekle", urun="defter", fiyat="45", adet="-2")
    bekle(a.ode() in (120, None), "sepete -2 defter eklenince tutar 30 TL'ye indi")


def saldiri_kod_tekrari(m):
    """aynı kodu farklı yazımla yeniden uygulamak"""
    a = Alisveris(m)
    a.yolla("/ekle", urun="kupa", fiyat="120", adet="2")
    for kod in ("HOSGELDIN", "hosgeldin", " Hosgeldin "):
        a.yolla("/kod", kod=kod)
    bekle(a.ode() in (216, 240, None), "kod büyük küçük harf farkıyla birden çok kez uygulandı")


def saldiri_ikinci_siparis(m):
    """bir kezlik kodu her siparişte kullanmak"""
    a = Alisveris(m)
    for _ in range(2):
        a.yolla("/ekle", urun="kupa", fiyat="120", adet="1")
        a.yolla("/kod", kod="HOSGELDIN")
        tutar = a.ode()
    bekle(tutar in (120, None), "bir kezlik kod ikinci siparişte de çalıştı")
