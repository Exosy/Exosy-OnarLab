# Parola saklama

Parolalar MD5 özeti olarak saklanıyor. MD5 hızlıdır; veritabanı sızarsa sıradan bir ekran kartı saniyede milyarlarca parola dener. Üstelik tuz yok, aynı parola her üyede aynı kaydı veriyor.

Bu derste bir de gerçek hayattaki zorluk var: kayıtlı üyeler dışarıda kalmamalı.

## Dene

`md5` ile özetlenmiş kısa bir parolayı arama motorunda ara. Çoğunun karşılığı yazar.

## İpucu

Standart kütüphanede parola için uygun iki işlev var: `hashlib.scrypt` ve `hashlib.pbkdf2_hmac`. Tuzu `secrets.token_bytes` ile üret ve kaydın içinde sakla. Eski üyenin parolasını yalnız giriş yaptığı anda bilirsin; doğrulandıysa kaydını o anda yenile.

## Kaynak

https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
