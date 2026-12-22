# Ergin Linux Lab — ileri yol

Bu belge, uygulamalı müfredatın ileri proje haritasıdır. Modül modül öğrenmek için önce [egitim/README.md](../egitim/README.md) dosyasını izle. Her aşama için beklenen sonuç, hata senaryosu, geri dönüş notu ve test kanıtı yaz.

## A. Sistem okuma
- [ ] `/etc/os-release`, çekirdek sürümü, kullanıcı ve gruplar
- [ ] dosya sistemi, mount, inode ve disk doluluğu
- [ ] süreç ağacı, sinyaller, exit status ve zombie süreçler
- [ ] systemd unit durumu ve `journalctl` kayıtları
- [ ] bellek baskısı, CPU yükü ve I/O bekleme farkı

## B. Ağ ve servisler
- [ ] DNS çözümleme, rota, yerel port ve TCP durumu
- [ ] TLS sertifika zinciri ve süre sonu
- [ ] yalnızca kendi yerel test servisine istek/yanıt ölçümü
- [ ] zaman aşımı, yeniden deneme ve idempotency deneyi
- [ ] hata sonrası servis toparlanma süresini ölçme

## C. Güvenli işletim
- [ ] ayrı kullanıcı ve en az ayrıcalık ilkesi
- [ ] dosya izinleri, ACL ve Linux capabilities
- [ ] SSH anahtarlarının saklanması ve erişim gözden geçirmesi
- [ ] paket deposu, imza kontrolü ve sürüm sabitleme
- [ ] yedek alıp ayrı dizinde geri yüklemeyi doğrulama
- [ ] olay zaman çizelgesi ve kısa olay raporu

## D. Platform ve iç gözlem
- [ ] `strace` ile küçük bir sürecin sistem çağrılarını oku
- [ ] namespace ve cgroup kavramlarını rootless konteynerde incele
- [ ] `perf` ile profil al; ölçüm maliyetini de not et
- [ ] eBPF'yi yalnızca desteklenen test VM'inde incele
- [ ] QEMU/sanal makinede çekirdek derleme veya boot gözlemi
- [ ] aynı kaynak için iki temiz derlemeyi karşılaştır

## E. Üst projeler
- **Kernel Atlas:** Bir CLI programının dosya erişimlerini ve sistem çağrılarını gözle; bulguyu zaman çizelgesine dönüştür.
- **Rootless Runtime Lab:** Ağ, mount, kullanıcı ve kaynak sınırlarını rootless konteynerde ölç.
- **Supply-Chain Ledger:** Paket adı, sürüm, kaynak, SPDX lisansı ve imza doğrulamasını kaydet.
- **Service Failure Gym:** Yalnızca yerel örnek serviste kontrollü hata ve toparlanma senaryoları üret.
- **Tiny Process Watch:** C ile çocuk süreç, sinyal ve wait davranışını gösteren öğretici araç yaz.
- **Reproducible Build Bench:** İki temiz ortamda aynı kaynak kodunu derle, araç sürümlerini ve hash'leri karşılaştır.

## Laboratuvar kuralları
- Önce sanal makine veya geçici kullanıcı alanı.
- İlk turda `sudo` yok; gerekirse önce gerekçeyi ve geri dönüş adımını yaz.
- Üretim makinelerinde hata üretme ve başkasının sistemine tarama yapma.
- Çıktılarda kullanıcı adı, iç IP, host adı, dosya yolu veya sır bulunup bulunmadığını kontrol et.
- Depolama ve bootloader değişikliklerini yalnızca disposable VM'de dene.

## Tamamlanma ölçütü
Bir proje; test, açıklanmış sınırlama, tekrar üretilebilir kurulum, geri alma adımı ve kişisel veri içermeyen örnek çıktıyla teslim edilir.
