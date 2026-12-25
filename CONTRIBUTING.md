# Katkı

Bir ders dört dosyadan oluşur:

- `uygulama.py`: normal kullanımda çalışan ama açığı olan uygulama
- `cozum.py`: aynı uygulamanın onarılmış hâli, farkı olabildiğince küçük
- `kontrol.py`: `kullanim_` ile başlayan normal kullanım, `saldiri_` ile başlayan saldırı denemeleri
- `ders.md`: kısa anlatım, ardından Dene, İpucu ve Kaynak bölümleri

Kurallar:

- En az iki saldırı denemesi olsun ve biri, akla ilk gelen yarım onarımı yakalasın.
- Kontrol kodun metnine değil davranışına baksın. Farklı ama doğru bir çözüm de geçebilmeli.
- Gerçek ağa bağlanma, ek paket isteme.
- Örneklerde gerçek kişi, adres ya da anahtar kullanma. Alan adları `.example` ile bitsin.

Göndermeden önce bütün dersler ilk hâlindeyken testi çalıştır. Açık hâlin her saldırıya yenildiğini, çözümün hepsinden geçtiğini doğrular:

```bash
python test/test_onarlab.py
```
