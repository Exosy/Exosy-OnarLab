"""Sahte internet. Dersler gerçek ağa hiç bağlanmaz."""
import ipaddress
from urllib.parse import urlsplit


class Ag:
    ADLAR = {"haber.example": "93.184.215.14", "kisa.example": "93.184.215.15", "tuzak.example": "93.184.215.16",
             "ic.example": "10.0.0.5"}
    YONLENDIRME = {"http://kisa.example/": "http://haber.example/yazi",
                   "http://tuzak.example/": "http://169.254.169.254/kimlik"}

    def __init__(self):
        self.baglanilan = []
        self.donek = 0

    def coz(self, ad):
        """Alan adının IP adresini verir. IP yazılmışsa onu, sayı yazılmışsa karşılığını döndürür."""
        if ad == "donek.example":  # her soruşta cevabı değişir: önce dış adres, sonra iç adres
            self.donek += 1
            return "93.184.215.17" if self.donek % 2 else "127.0.0.1"
        try:
            return str(ipaddress.ip_address(int(ad) if ad.isdecimal() else ad))
        except ValueError:
            if ad not in self.ADLAR:
                raise LookupError(f"{ad} bulunamadı") from None
            return self.ADLAR[ad]

    def getir(self, adres, ip=None):
        """Sayfayı indirir ve (gövde, yönlendirme adresi) döndürür. ip verilirse adı yeniden çözmez, ona bağlanır."""
        ip = ip or self.coz(urlsplit(adres).hostname or "")
        self.baglanilan.append(ip)
        if adres in self.YONLENDIRME:
            return "", self.YONLENDIRME[adres]
        if dis_adres(ip):
            return "<title>Köprü yeniden açıldı</title>", None
        return "<title>GIZLI yönetim paneli</title>", None


def dis_adres(ip):
    ip = ipaddress.ip_address(ip)
    return (getattr(ip, "ipv4_mapped", None) or ip).is_global
