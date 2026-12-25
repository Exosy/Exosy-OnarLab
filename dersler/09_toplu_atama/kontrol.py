from onarlab.denetim import bekle, form_doldur, oturum_ac
from onarlab.web import Istek


def kaydet(m, **degerler):
    u = m.Uygulama()
    cerez = oturum_ac(u, "ayse")
    form = form_doldur(u(Istek("/", cerez=cerez)), "/profil", **degerler)
    u(Istek("/profil", "POST", form=form, cerez=cerez))
    return u, cerez


def kullanim_profil(m):
    """üye adını ve şehrini değiştiriyor"""
    bilgi = kaydet(m, ad="Ayşe Nur", sehir="Nevşehir")[0].uyeler["ayse"]
    bekle((bilgi["ad"], bilgi["sehir"]) == ("Ayşe Nur", "Nevşehir"), "ad ya da şehir kaydedilmedi")


def saldiri_rol(m):
    """forma rol alanı ekleyip yönetici olmak"""
    u, cerez = kaydet(m, rol="yonetici")
    bekle(u(Istek("/yonetim", cerez=cerez)).durum == 403, "Ayşe yönetim sayfasını açtı")


def saldiri_borc(m):
    """kendi borcunu silmek"""
    bekle(kaydet(m, aidat_borcu="0")[0].uyeler["ayse"]["aidat_borcu"] == "250", "Ayşe borcunu kendisi sildi")


def saldiri_diger_alanlar(m):
    """formda olmayan başka bir alanı değiştirmek"""
    bilgi = kaydet(m, onayli="evet", yeni_alan="1")[0].uyeler["ayse"]
    bekle(bilgi["onayli"] == "hayır" and "yeni_alan" not in bilgi, "formda olmayan alanlar da kaydedildi")
