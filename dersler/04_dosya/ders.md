# Klasör dışına çıkma

Dosya adı adresten alınıp klasör yoluna ekleniyor. `..` yazan biri bir üst klasöre çıkar ve paylaşılmayan dosyaları okur.

## Dene

Uygulamayı başlatıp adrese şunu ekle:

    /?dosya=../ayarlar.ini

## İpucu

`..` metnini silmeye çalışma, aşmanın yolu çoktur. `Path.resolve()` ile yolun gerçekte nereye çıktığını bul, sonra `is_relative_to` ile klasörün içinde kaldığını doğrula. `startswith` ile karşılaştırırsan yan klasör açık kalır.

## Kaynak

https://owasp.org/www-community/attacks/Path_Traversal
