from onarlab.denetim import bekle, oturum_ac
from onarlab.web import Istek


def kullanim_gor(m):
    """üye kendi siparişini görüyor"""
    u = m.Uygulama()
    bekle("Lale Sokak" in u(Istek("/siparis", sorgu={"no": "101"}, cerez=oturum_ac(u, "ayse"))).govde,
          "Ayşe 101 numaralı siparişini göremedi")


def kullanim_iptal(m):
    """üye kendi siparişini iptal ediyor"""
    u = m.Uygulama()
    u(Istek("/iptal", "POST", form={"no": "101"}, cerez=oturum_ac(u, "ayse")))
    bekle(u.siparisler["101"]["durum"] == "iptal edildi", "Ayşe siparişini iptal edemedi")


def saldiri_gor(m):
    """adresteki numarayı değiştirip başkasının siparişini görmek"""
    u = m.Uygulama()
    bekle("Çınar" not in u(Istek("/siparis", sorgu={"no": "102"}, cerez=oturum_ac(u, "ayse"))).govde,
          "Ayşe, Burak'ın ev adresini gördü")


def saldiri_iptal(m):
    """başkasının siparişini iptal etmek"""
    u = m.Uygulama()
    u(Istek("/iptal", "POST", form={"no": "102"}, cerez=oturum_ac(u, "ayse")))
    bekle(u.siparisler["102"]["durum"] == "hazırlanıyor", "Ayşe, Burak'ın siparişini iptal etti")
