# Sunucuya istek yaptırma (SSRF)

Sunucu, kullanıcının verdiği adrese kendisi bağlanıyor. Sunucunun ulaşabildiği iç sayfalar böylece dışarıya açılır. Uygulamada bir engel var ama yalnız iki yazımı tanıyor.

Bu ders gerçek internete bağlanmaz. Sahte ağ `onarlab/ag.py` dosyasında.

## Dene

Önizleme kutusuna sırayla şunları yaz:

    http://127.0.0.1/
    http://2130706433/
    http://tuzak.example/

## İpucu

Yazılan metni değil, bağlanılacak IP adresini denetle: `ipaddress.ip_address(ip).is_global`. Adı `self.ag.coz` ile bir kez çöz, denetle ve `self.ag.getir(adres, ip=ip)` ile aynı IP'ye bağlan. Her yönlendirmede baştan denetle.

## Kaynak

https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
