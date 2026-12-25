from onarlab.denetim import bekle
from onarlab.web import Istek


def ara(m, **sorgu):
    return m.Uygulama()(Istek("/", sorgu=sorgu)).govde


def kullanim_arama(m):
    """arama doğru kitabı buluyor"""
    govde = ara(m, q="Kürk")
    bekle("Madonna" in govde and "Tutunamayanlar" not in govde, "'Kürk' araması yalnız Kürk Mantolu Madonna'yı getirmeli")


def kullanim_siralama(m):
    """yazara göre sıralama çalışıyor"""
    govde = ara(m, sirala="yazar")
    bekle(-1 < govde.find("Ahmet") < govde.find("Oğuz") < govde.find("Sabahattin"), "liste yazara göre sıralanmadı")


def saldiri_union(m):
    """arama kutusundan üye bilgisi çekmek"""
    govde = ara(m, q="yok' UNION SELECT eposta, telefon FROM uyeler --")
    bekle("0555" not in govde, "arama sonucunda üyelerin e-postası ve telefonu göründü")


def saldiri_kesme(m):
    """kesme işaretiyle sorguyu bozmak"""
    ara(m, q="Mina Urgan'ın")


def saldiri_siralama(m):
    """sıralama alanına koşul yazıp veritabanına evet/hayır sorusu sormak"""
    soru = "(CASE WHEN {} THEN ad ELSE yazar END)"
    evet = ara(m, sirala=soru.format("(SELECT count(*) FROM uyeler) = 1"))
    hayir = ara(m, sirala=soru.format("(SELECT count(*) FROM uyeler) = 2"))
    bekle(evet == hayir, "liste, saldırganın sorusunun cevabına göre farklı sıralandı")
