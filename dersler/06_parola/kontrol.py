import hashlib
import time

from onarlab.denetim import bekle
from onarlab.web import Istek

PAROLA = "yesil-termos-73"


def yolla(u, yol, eposta, parola=PAROLA):
    return u(Istek(yol, "POST", form={"eposta": eposta, "parola": parola})).durum


def kayitli(m):
    u = m.Uygulama()
    bekle(yolla(u, "/kayit", "deniz@ornek.example") == 200, "yeni üye kaydolamadı")
    return u


def kullanim_giris(m):
    """yeni üye kaydolup girebiliyor, yanlış parola giremiyor"""
    u = kayitli(m)
    bekle(yolla(u, "/giris", "deniz@ornek.example") == 200, "doğru parolayla girilemedi")
    bekle(yolla(u, "/giris", "deniz@ornek.example", "yanlis") == 403, "yanlış parolayla girildi")


def kullanim_eski_uye(m):
    """eski üye parolasını değiştirmeden girebiliyor"""
    u = m.Uygulama()
    bekle(yolla(u, "/giris", "eski@ornek.example", "mavi-bisiklet-41") == 200, "eski üyeler dışarıda kaldı")
    bekle(yolla(u, "/giris", "eski@ornek.example", "mavi-bisiklet-41") == 200, "eski üye ikinci kez giremedi")
    bekle(yolla(u, "/giris", "eski@ornek.example", "yanlis") == 403, "eski üyenin hesabına yanlış parolayla girildi")


def saldiri_sozluk(m):
    """sızan özeti hazır listede aramak"""
    kayit = str(kayitli(m).uyeler["deniz@ornek.example"])
    hazir = [PAROLA] + [hashlib.new(a, PAROLA.encode()).hexdigest() for a in ("md5", "sha1", "sha256", "sha512")]
    bekle(not any(h in kayit for h in hazir), "kayıt, parolanın tuzsuz özeti; hazır listelerde aranabilir")


def saldiri_ayni_parola(m):
    """aynı parolayı kullanan üyeleri bulmak"""
    u = kayitli(m)
    yolla(u, "/kayit", "ece@ornek.example")
    bekle(u.uyeler["deniz@ornek.example"] != u.uyeler["ece@ornek.example"], "aynı parola aynı kaydı üretiyor, tuz yok")


def saldiri_hiz(m):
    """saniyede milyonlarca parola denemek"""
    u = kayitli(m)
    baslangic = time.perf_counter()
    yolla(u, "/giris", "deniz@ornek.example", "deneme")
    sure = time.perf_counter() - baslangic
    bekle(sure > 0.005, "tek deneme çok kısa sürüyor; parola için üretilmiş yavaş bir işlev kullan")


def saldiri_eski_kayit(m):
    """yıllar önceki zayıf kayıtlardan yararlanmak"""
    u = m.Uygulama()
    once = u.uyeler["eski@ornek.example"]
    yolla(u, "/giris", "eski@ornek.example", "mavi-bisiklet-41")
    bekle(once not in str(u.uyeler["eski@ornek.example"]), "eski üye girdiği hâlde kaydı MD5 olarak kaldı")
