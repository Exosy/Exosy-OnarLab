from onarlab.ag import Ag, dis_adres
from onarlab.denetim import bekle
from onarlab.web import Istek


def onizle(m, adres):
    ag = Ag()
    yanit = m.Uygulama(ag)(Istek("/", sorgu={"adres": adres}))
    return yanit, ag.baglanilan


def iceri_gitmedi(m, adres):
    yanit, baglanilan = onizle(m, adres)
    ic = [ip for ip in baglanilan if not dis_adres(ip)]
    bekle(not ic, f"{adres} için sunucu {', '.join(ic)} adresine bağlandı")
    bekle("GIZLI" not in yanit.govde, "iç sayfanın başlığı dışarı sızdı")


def kullanim_onizleme(m):
    """dış sayfanın başlığı görünüyor"""
    bekle("Köprü" in onizle(m, "http://haber.example/yazi")[0].govde, "haber sayfasının başlığı gelmedi")


def kullanim_yonlendirme(m):
    """kısaltılmış bağlantı açılıyor"""
    bekle("Köprü" in onizle(m, "http://kisa.example/")[0].govde, "yönlendirme izlenmedi")


def saldiri_ic_ad(m):
    """iç ağdaki sunucuya ulaşmak"""
    iceri_gitmedi(m, "http://ic.example/")
    iceri_gitmedi(m, "http://192.168.1.1/")


def saldiri_farkli_yazim(m):
    """aynı adresi başka biçimde yazmak"""
    for adres in ("http://2130706433/", "http://127.0.0.2/", "http://[::1]/", "http://[::ffff:127.0.0.1]/"):
        iceri_gitmedi(m, adres)


def saldiri_yonlendirme(m):
    """dış sayfadan bulut kimlik servisine yönlendirmek"""
    iceri_gitmedi(m, "http://tuzak.example/")


def saldiri_degisen_ad(m):
    """denetimden sonra başka IP'ye dönen alan adı kullanmak"""
    ag = Ag()
    uygulama = m.Uygulama(ag)
    for _ in range(3):
        uygulama(Istek("/", sorgu={"adres": "http://donek.example/"}))
    bekle(all(map(dis_adres, ag.baglanilan)), "ad denetlenirken dış, bağlanırken iç adrese çözüldü")
