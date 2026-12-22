# 13 · Bitirme projesi: Linux Workstation Engineering Kit

## Proje amacı

Kendi Linux sistemini inceleyip raporlayan, tekrar çalıştırılabilir ve güvenli bir komut satırı aracı geliştir. Araç varsayılan olarak salt okunur olmalı; paket kurmamalı, servis değiştirmemeli, firewall kuralı eklememeli ve disk yazma işlemi yapmamalıdır.

## Asgari gereksinimler

1. Dağıtım ve kernel sürümünü raporla.
2. Kullanıcı kimliği ve grupları göster.
3. CPU, bellek ve disk özetini al.
4. Süreçlerden en yüksek CPU kullanan ilk 10'u göster.
5. Dinleyen TCP/UDP portlarını listele; erişim yetkisi yoksa bunu açıkça yaz.
6. Çıktıyı JSON ve insan tarafından okunur metin biçiminde üret.
7. Her başarısız alt komut için ayrı hata durumu kaydet.
8. Kullanıcı adı, iç IP ve hostname gibi alanları rapordan maskeleme seçeneği sun.
9. Birim testleri ve örnek fixture dosyaları ekle.
10. README içinde desteklenen dağıtımları ve sınırlamaları açıkla.

## Mimari önerisi

- `cli.py`: argümanlar ve çıkış kodları.
- `collectors/`: her sistem kaynağı için bağımsız toplayıcı.
- `formatters/`: JSON ve metin çıktısı.
- `tests/`: sahte komut çıktılarıyla testler.
- `docs/THREAT-MODEL.md`: veri ve güven sınırları.
- `docs/OPERATIONS.md`: çalıştırma, hata ayıklama ve geri alma.

## Kalite kapıları

- Python: type hints, argparse, pathlib, subprocess için güvenli argüman listesi.
- Shell: quoting, NUL güvenli dosya işleme, açık hata kodları.
- C: uyarısız derleme, sınır kontrolleri, bellek sahipliği açıklaması.
- Test: normal, boş, eksik komut, izin reddi ve bozuk veri.
- Güvenlik: varsayılan salt okunur, shell=True kullanmama, gizli bilgileri loglamama.
- Dokümantasyon: her komutun hangi bilgiyi topladığı ve hangi bilgiyi toplamadığı.

## Değerlendirme (100 puan)

| Alan | Puan |
|---|---:|
| Doğruluk ve hata yönetimi | 20 |
| Güvenli varsayılanlar | 20 |
| Kod mimarisi ve okunabilirlik | 15 |
| Test kapsamı | 15 |
| Linux kavramlarını açıklama | 15 |
| Dokümantasyon ve tekrar üretilebilirlik | 15 |

## Teslim

- Kaynak kodu ve testler.
- Örnek JSON ve metin raporu (kişisel veri içermeyen).
- Bir ekran görüntüsü yerine komut çıktısı ve test sonucu.
- Tasarım kararları ve bilinen sınırlamalar.
- 5 dakikalık teknik sunum: bir hipotez, bir deney, bir hata ve çözüm.

**Başarı ölçütü:** Araç yalnızca kendi bilgisayarında çalıştığı için değil, başka bir test VM'sinde de belgelenmiş şekilde kurulup aynı sonuç sınıfını üretebildiği için tamamlanır.
