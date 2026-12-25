# Siteler arası istek sahteciliği (CSRF)

Tarayıcı, uygulamaya giden her isteğe oturum çerezini ekler. İsteği başka bir site başlatmış olsa bile. Uygulama isteğin kendi formundan geldiğini kontrol etmiyor.

## Dene

`ayse` olarak gir ve şu adresi aç. Bunu bir başkası sana bağlantı olarak da gönderebilirdi:

    /gonder?kime=burak&miktar=30

## İpucu

Veri değiştiren adresler yalnız POST kabul etmeli. Forma, oturuma bağlı rastgele bir gizli değer koy ve gelen istekte karşılaştır. Bunun yerine `sec-fetch-site` ya da `origin` başlığını denetleyen çözüm de kabul edilir. Gerçek projede çerezi ayrıca `SameSite=Lax` yap.

## Kaynak

https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
