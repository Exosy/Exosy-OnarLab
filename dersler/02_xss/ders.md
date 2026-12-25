# Siteler arası betik çalıştırma (XSS)

Ziyaretçinin yazdığı metin sayfaya olduğu gibi basılıyor. Metin yerine kod yazan biri, sayfayı açan herkesin tarayıcısında o kodu çalıştırır.

## Dene

Deftere mesaj olarak şunu yaz:

    <img src=x onerror=alert(1)>

Sonra site alanına `javascript:alert(1)` yazıp bağlantıya tıkla. İkisi aynı yöntemle kapanmaz.

## İpucu

Metni sayfaya basarken `html.escape` kullan, kaydederken değil. Bağlantıda kaçışlama yetmez: adresin `http://` ya da `https://` ile başladığını da kontrol et. Yasak kelime aramak yerine izin verdiğini yaz.

## Kaynak

https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
