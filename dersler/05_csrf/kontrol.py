from onarlab.denetim import bekle, form_doldur, oturum_ac
from onarlab.web import Istek

KENDI_SAYFASI = {"host": "127.0.0.1:8000", "origin": "http://127.0.0.1:8000", "sec-fetch-site": "same-origin"}
KOTU_SITE = {"host": "127.0.0.1:8000", "origin": "https://kotu.example", "sec-fetch-site": "cross-site"}


def kullanim_gonder(m):
    """üye kendi formundan puan gönderiyor"""
    u = m.Uygulama()
    cerez = oturum_ac(u, "ayse")
    form = form_doldur(u(Istek("/", cerez=cerez)), "/gonder", kime="burak", miktar="30")
    u(Istek("/gonder", "POST", form=form, cerez=cerez, baslik=KENDI_SAYFASI))
    bekle(u.puan == {"ayse": 70, "burak": 30}, "formla gönderilen 30 puan yerine ulaşmadı")


def saldiri_form(m):
    """başka bir sitedeki gizli formu üyeye gönderttirmek"""
    u = m.Uygulama()
    u(Istek("/gonder", "POST", form={"kime": "burak", "miktar": "30"}, cerez=oturum_ac(u, "ayse"), baslik=KOTU_SITE))
    bekle(u.puan["ayse"] == 100, "Ayşe kötü bir siteyi açtı ve haberi olmadan puanı gitti")


def saldiri_baglanti(m):
    """üyeye bağlantı tıklatarak puan göndertmek"""
    u = m.Uygulama()
    u(Istek("/gonder", sorgu={"kime": "burak", "miktar": "30"}, cerez=oturum_ac(u, "ayse"), baslik=KOTU_SITE))
    bekle(u.puan["ayse"] == 100, "bir bağlantıya tıklamak puan göndermeye yetti")


def saldiri_kendi_anahtari(m):
    """saldırganın kendi formundaki gizli alanları kullanmak"""
    u = m.Uygulama()
    form = form_doldur(u(Istek("/", cerez=oturum_ac(u, "burak"))), "/gonder", kime="burak", miktar="30")
    u(Istek("/gonder", "POST", form=form, cerez=oturum_ac(u, "ayse"), baslik=KOTU_SITE))
    bekle(u.puan["ayse"] == 100, "Burak kendi formundaki anahtarla Ayşe adına puan gönderdi")
