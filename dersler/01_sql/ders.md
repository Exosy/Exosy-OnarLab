# SQL enjeksiyonu

Arama kutusuna yazılan metin sorgunun içine olduğu gibi ekleniyor. Tırnak işaretiyle metnin dışına çıkan biri, sorguyu kendisi yazmaya başlar.

## Dene

Uygulamayı başlat ve arama kutusuna şunu yaz:

    yok' UNION SELECT eposta, telefon FROM uyeler --

Kitap listesinde üyelerin telefonunu göreceksin. İkinci bir açık daha var: adres çubuğundaki `sirala` alanına bak.

## İpucu

Değerler sorguya `?` ile, ayrı bir parametre olarak verilir. Sütun adı ise bir değer değildir, `?` ile verilemez. Kullanıcıdan gelen adı, izin verdiğin adların listesiyle karşılaştır.

## Kaynak

https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
