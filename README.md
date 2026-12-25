# OnarLab

Açığı olan küçük web uygulamalarını onararak güvenli kod yazmayı öğreten laboratuvar. Türkçe, internetsiz çalışır, kurulum istemez.

Alışılmış laboratuvarlarda açığı bulup kullanırsın. Burada kodu düzeltirsin. Denetleyici iki şeye birden bakar: saldırı durdu mu, uygulama hâlâ çalışıyor mu?

```text
$ python onar.py kontrol 3

3. Başkasının kaydına erişim (IDOR)

  kullanım  çalışıyor   üye kendi siparişini görüyor
  kullanım  çalışıyor   üye kendi siparişini iptal ediyor
  saldırı   engellendi  adresteki numarayı değiştirip başkasının siparişini görmek
  saldırı   BAŞARILI    başkasının siparişini iptal etmek
                        Ayşe, Burak'ın siparişini iptal etti

Açık duruyor. Düzenlenecek dosya: dersler/03_yetki/uygulama.py
```

## Başla

Python 3.9 ya da üstü yeterli.

```bash
git clone https://github.com/Exosy/Exosy-OnarLab.git
cd Exosy-OnarLab
python onar.py oku 1
```

Sonra her derste aynı döngü:

1. `python onar.py oku 1` dersi gösterir.
2. `python onar.py baslat 1` uygulamayı tarayıcıda açman için çalıştırır. Saldırıyı kendin dene.
3. `dersler/01_sql/uygulama.py` dosyasını düzelt.
4. `python onar.py kontrol 1` onarımını denetler.

Takılırsan `python onar.py ipucu 1`. Baştan başlamak için `git restore dersler/01_sql/uygulama.py`.

## Dersler

| | Konu | Yarım onarımda açık kalan |
|---|---|---|
| 1 | SQL enjeksiyonu | sıralama sütunu |
| 2 | XSS | `javascript:` bağlantısı |
| 3 | Başkasının kaydına erişim | görüntüleme kapanır, iptal açık kalır |
| 4 | Klasör dışına çıkma | adı benzeyen komşu klasör |
| 5 | CSRF | saldırganın kendi form anahtarı |
| 6 | Parola saklama | eski üyelerin MD5 kayıtları |
| 7 | Parola sıfırlama kodu | deneme sınırı ve süre |
| 8 | SSRF | yönlendirme ve değişen alan adı |
| 9 | Toplu atama | yasak listesinde unutulan alan |
| 10 | İş mantığı | kodun farklı yazımı, ikinci sipariş |

Birden çok doğru çözüm vardır. Denetleyici kodun nasıl yazıldığına değil, ne yaptığına bakar. Her derste karşılaştırman için bir `cozum.py` bulunur; önce kendin dene.

## Dikkat

Uygulamalar bilerek açıklıdır. Yalnız `127.0.0.1` üzerinde çalışırlar; başka bir adreste yayımlama. Öğrendiklerini yalnız kendi sistemlerinde ya da yazılı izin aldığın sistemlerde dene.

Derslerdeki küçük web katmanı öğretmek için yazıldı, gerçek projede kullanma.

## Katkı

Yeni ders önerileri için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bak.

Lisans: MIT
