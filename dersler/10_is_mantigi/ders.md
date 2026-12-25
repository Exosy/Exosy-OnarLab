# İş mantığı hatası

Bu uygulamada enjeksiyon yok, oturum sağlam. Yine de 120 TL'lik kupa 1 TL'ye alınabiliyor. Açık, kuralların kodda eksik yazılmasından doğuyor; otomatik tarayıcılar bunu çoğunlukla göremez.

## Dene

Defterin adet kutusuna `-2` yaz ve sepete bir kupa ekle. Tutara bak.

## İpucu

Her değer için "bunu kim söylüyor?" diye sor. Fiyatı sunucu bilir, tarayıcıdan okunmaz. Adetin alt ve üst sınırı olmalı. "Bir kez" kuralı, siparişten sonra da hatırlanan bir kayda bağlanmalı.

## Kaynak

https://owasp.org/www-community/vulnerabilities/Business_logic_vulnerability
