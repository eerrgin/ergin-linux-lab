# Linux Mühendisliği Öğrenme Programı

Ergin Linux Lab · Ergin Kaplan Atölyesi

Bu program, masaüstü Linux kullanıcılığından terminalde yazılım geliştirebilen, sistemi ölçebilen, güvenli biçimde yönetebilen ve sorunları kanıtla çözebilen bir mühendislik seviyesine ilerlemek için hazırlanmıştır.

**Hedef:** Komut ezberlemek değil; Linux'un kullanıcı alanı, çekirdek, dosya sistemi, süreç, ağ, paket ve güvenlik katmanlarının nasıl birlikte çalıştığını anlayıp küçük, test edilebilir araçlar yazmak.

## Öğrenme düzeni

Her modülde beş çıktı üret:
1. Kavramı kendi cümlenle açıkla.
2. Komutu veya kodu temiz bir sanal makinede çalıştır.
3. Beklenen sonucu ve gerçek sonucu karşılaştır.
4. Bir hata senaryosu tasarla ve nedenini teşhis et.
5. Deneyi, dağıtım/sürüm ve tarih bilgisiyle not et.

Başlangıç için Debian/Ubuntu tabanlı bir sanal makine uygundur. İkinci bir aşamada Fedora tabanlı bir sistemle paket ve servis farklılıklarını karşılaştır. Ana bilgisayarında deneme yapma; snapshot al, test kullanıcısı oluştur ve önce geri dönüş adımını yaz.

## Müfredat

| Sıra | Modül | Kazanım |
|---|---|---|
| 00 | [Laboratuvar güvenliği](00-lab-guvenligi.md) | VM, snapshot, test verisi ve geri alma |
| 01 | [Kabuk ve komut modeli](01-kabuk-ve-komut-modeli.md) | Bash, yollar, quoting, exit status |
| 02 | [Dosya sistemi ve izinler](02-dosya-sistemi-ve-izinler.md) | inode, mount, kullanıcı, grup, ACL |
| 03 | [Metin işleme ve veri akışları](03-metin-ve-veri-akislari.md) | grep, sort, awk, sed, pipe, regex |
| 04 | [Süreçler ve systemd](04-surecler-ve-systemd.md) | PID, sinyal, servis, journal |
| 05 | [Depolama ve dosya sistemleri](05-depolama-ve-dosya-sistemleri.md) | block device, filesystem, mount, yedek |
| 06 | [Ağ ve uzaktan erişim](06-ag-ve-uzaktan-erisim.md) | IP, DNS, route, socket, SSH, TLS |
| 07 | [Paketler ve yazılım güveni](07-paketler-ve-yazilim-guveni.md) | repo, imza, sürüm, bağımlılık |
| 08 | [Bash ile otomasyon](08-bash-ile-otomasyon.md) | güvenli script, hata yönetimi, test |
| 09 | [Python ve C geliştirme](09-python-ve-c-gelistirme.md) | CLI, derleme, test, debug |
| 10 | [Hata ayıklama ve performans](10-hata-ayiklama-ve-performans.md) | journal, /proc, strace, perf |
| 11 | [İzolasyon ve çekirdek kavramları](11-izolasyon-ve-cekirdek.md) | namespaces, cgroups, syscall, VM |
| 12 | [Güvenlik, yedek ve olay müdahalesi](12-guvenlik-yedek-olay.md) | least privilege, restore, response |
| 13 | [Bitirme projesi](13-bitirme-projesi.md) | gerçekçi Linux workstation toolkit |
| 14 | [Git, Make ve CI](14-git-make-ci.md) | sürüm kontrolü, derleme ve otomatik kalite kapıları |

## 12 haftalık tempo

- 1–2. hafta: modül 00–03; terminal ve veri akışları.
- 3–4. hafta: modül 04–05; süreç, servis, depolama.
- 5–6. hafta: modül 06–07; ağ ve paket güveni.
- 7–8. hafta: modül 08–09; Bash, Python, C.
- 9–10. hafta: modül 10–11; hata ayıklama ve izolasyon.
- 11. hafta: modül 12; güvenlik ve geri yükleme.
- 12. hafta: modül 13–14; bitirme projesi, Git akışı, CI ve teknik rapor.

## İlgili Linux ve sistem depoları

- [Linux Temel Kullanım ve Tarih](https://github.com/eerrgin/Linux-Temel-Kullanim-Tarihi) — tarihçe, dağıtımlar ve Windows/Linux karşılaştırması.
- [OS-Atlas / Linux](https://github.com/eerrgin/OS-Atlas/tree/main/docs/03-linux) — işletim sistemi mimarisi.
- [Kodların Derin Analizi / Linux](https://github.com/eerrgin/Kodlarin-Derin-Analizi/blob/main/systems/linux.md) — çekirdek kod ağacı ve mimari.
- [Linux Scheduler v6.12 vaka analizi](https://github.com/eerrgin/Kodlarin-Derin-Analizi/blob/main/analyses/linux-scheduler-v6.12.md) — sürüm sabitlenmiş gerçek çekirdek kodu incelemesi.
- [Ergin Süreç Omurgası](https://github.com/eerrgin/ergin-surec-omurgasi) — Linux `/proc` süreç ölçümleri.
- [Ergin ELF Defteri](https://github.com/eerrgin/ergin-elf-defteri) — salt-okunur ELF başlık incelemesi.
- [Ergin Bellek Alanı](https://github.com/eerrgin/ergin-bellek-alani) — C bellek ömrü ve hizalama laboratuvarı.
- [Savunma Anatomisi](https://github.com/eerrgin/ergin-lab-savunma-anatomisi) — savunma odaklı güvenlik ve sistem yönetimi.

Bu bağlantılar ayrı depolardır; her birinin kapsamı, lisansı ve tamamlanma durumu kendi README dosyasında değerlendirilmelidir.

## İlk oturum

Aşağıdaki komutlar salt okunurdur ve çoğu dağıtımda bulunur:

```sh
cat /etc/os-release
uname -a
id
pwd
df -h
free -h
ps -eo pid,ppid,comm,%cpu,%mem --sort=-%cpu | head
```

Her satırın neyi gösterdiğini ve neyi göstermediğini yaz. Örneğin `free -h` anlık bellek görünümüdür; tek başına sistemin yavaşlığının nedenini kanıtlamaz.

## Dağıtım farkları

Komutların bir kısmı POSIX araçlarıdır; bazı seçenekler GNU, BSD veya dağıtım sürümüne göre değişebilir. Paket yöneticileri de farklıdır: Debian/Ubuntu ailesinde APT, Fedora ailesinde DNF, Alpine'de APK kullanılır. Her modülde dağıtım bağımlı adımlar etiketlenir.

## Güvenlik sınırı

- İlk aşamalarda `sudo` kullanma.
- `rm -rf`, disk bölümleme, `mkfs`, `dd`, firewall ve bootloader değişikliklerini yalnızca geri alınabilir VM laboratuvarında uygula.
- İnternetten kopyalanan `curl | sh` benzeri zincirleri incelemeden çalıştırma.
- Yalnızca sana ait veya açıkça izin verilmiş sistemlerde ağ testi yap.
- Gerçek kullanıcı verilerini, anahtarları, tokenları ve iç IP bilgilerini raporlara koyma.

## Kalite ölçütü

Bir modül tamamlandı sayılmak için komutların çalışması yetmez. Açıklama, tekrar üretilebilir adımlar, test girdisi, beklenen çıktı, hata durumu ve geri alma notu gerekir.

## Kaynak yaklaşımı

Açıklamalar ve alıştırmalar özgün olarak yazılır. Resmî belgeler doğrulama ve daha derin okuma için bağlantı olarak verilir; metinleri kopyalanmaz. Lisans ayrımı için [içerik ve kod lisansı](../CONTENT-LICENSE.md) dosyasını oku.
