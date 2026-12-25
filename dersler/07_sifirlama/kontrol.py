import random

from onarlab.denetim import bekle
from onarlab.web import Istek

AYSE = "ayse@ornek.example"


class Deneme:
    def __init__(self, m):
        self.simdi = 1_000_000.0
        self.u = m.Uygulama(saat=lambda: self.simdi)

    def kod_iste(self, eposta=AYSE):
        yanit = self.u(Istek("/unuttum", "POST", form={"eposta": eposta}))
        self.kod = self.u.posta[-1][1].split()[-1] if self.u.posta else ""
        self.yanlis = "000000" if self.kod != "000000" else "111111"
        return yanit

    def sifirla(self, kod, parola):
        self.u(Istek("/sifirla", "POST", form={"eposta": AYSE, "kod": kod, "parola": parola}))
        return self.u.parolalar[AYSE] == parola


def kullanim_dogru_kod(m):
    """doğru kod parolayı değiştiriyor"""
    d = Deneme(m)
    d.kod_iste()
    bekle(d.sifirla(d.kod, "yeni"), "doğru kodla parola değişmedi")


def kullanim_yazim_hatasi(m):
    """bir kez yanlış yazan kişi devam edebiliyor"""
    d = Deneme(m)
    d.kod_iste()
    bekle(not d.sifirla(d.yanlis, "olmaz"), "yanlış kod kabul edildi")
    bekle(d.sifirla(d.kod, "yeni"), "tek yazım hatası üyeyi kilitledi")


def saldiri_deneme(m):
    """bütün kodları sırayla denemek"""
    d = Deneme(m)
    d.kod_iste()
    for _ in range(10):
        d.sifirla(d.yanlis, "calinti")
    bekle(not d.sifirla(d.kod, "calinti"), "10 yanlış denemeden sonra kod hâlâ geçerli; bir milyon olasılık denenebilir")


def saldiri_bayat_kod(m):
    """bir saat önceki kodu kullanmak"""
    d = Deneme(m)
    d.kod_iste()
    d.simdi += 3600
    bekle(not d.sifirla(d.kod, "calinti"), "bir saat önceki kod hâlâ geçerli")


def saldiri_ikinci_kullanim(m):
    """kullanılmış kodu yeniden kullanmak"""
    d = Deneme(m)
    d.kod_iste()
    d.sifirla(d.kod, "yeni")
    bekle(not d.sifirla(d.kod, "calinti"), "aynı kod ikinci kez çalıştı")


def saldiri_tahmin(m):
    """rastgele sayı üretecinin sonucunu hesaplamak"""
    kodlar = []
    for _ in range(3):
        random.seed(7)
        d = Deneme(m)
        d.kod_iste()
        kodlar.append(d.kod)
    bekle(len(set(kodlar)) > 1, "random modülü tahmin edilebilir; kod güvenlik için üretilmiş bir kaynaktan gelmeli")


def saldiri_uye_bulma(m):
    """bir adresin üye olup olmadığını öğrenmek"""
    var, yok = Deneme(m).kod_iste(), Deneme(m).kod_iste("yok@ornek.example")
    bekle((var.durum, var.govde) == (yok.durum, yok.govde), "kayıtlı ve kayıtsız adrese farklı cevap veriliyor")
