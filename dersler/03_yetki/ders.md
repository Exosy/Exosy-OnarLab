# Başkasının kaydına erişim (IDOR)

Uygulama giriş yapıldığına bakıyor ama istenen siparişin kime ait olduğuna bakmıyor. Listede yalnız kendi siparişinin görünmesi koruma sayılmaz.

## Dene

`ayse` olarak gir, siparişini aç ve adresteki 101'i 102 yap.

## İpucu

Kaydı numarayla değil, numara ve sahibiyle birlikte ara. Bunu tek bir işlevde yap ki görüntüleme, iptal ve sonradan eklenecek sayfalar aynı kapıdan geçsin. Numaraları tahmin edilemez yapmak tek başına çözüm değildir.

## Kaynak

https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html
