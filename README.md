# Ergin Linux Lab

Ergin Kaplan Atölyesi · Linux sistem mühendisliği çalışma alanı

Bu depo, Linux'u günlük masaüstü kullanımından terminalde yazılım geliştirmeye, sistem yönetimine, güvenli işletime ve performans teşhisine kadar uygulamalı biçimde öğretir. Hedef komut ezberi değil; sistemi ölçmek, davranışını açıklamak ve güvenli araçlar geliştirmektir.

## Öğrenme programı

**[Tam Linux Mühendisliği Müfredatı](egitim/README.md)**

15 modüllük program:
1. Güvenli laboratuvar ve sanal makine
2. Kabuk, yollar, quoting, pipe ve exit status
3. Dosya sistemi, inode, kullanıcı/grup, izin ve ACL
4. grep, sed, awk, düzenli ifadeler ve veri akışları
5. Süreçler, sinyaller, systemd ve journal
6. Depolama, mount, dosya sistemleri ve yedek
7. IP, DNS, route, socket, SSH ve TLS
8. Paket yöneticileri, imza ve yazılım tedarik zinciri
9. Güvenilir Bash otomasyonu
10. Python ve C ile Linux üzerinde program geliştirme
11. Hata ayıklama, sistem çağrıları ve performans
12. Namespaces, cgroups, konteyner ve çekirdek kavramları
13. Güvenlik, yedekleme ve olay müdahalesi
14. Bitirme projesi: Linux Workstation Engineering Kit
15. Git, Make ve CI ile sürüm kontrolü ve otomatik kalite kapıları

Her modülde açıklama, terminal örneği, alıştırma ve ileri görev bulunur.

## İlk güvenli oturum

```sh
git clone https://github.com/eerrgin/ergin-linux-lab.git
cd ergin-linux-lab
sh lablar/oku-sistem.sh
```

Betik salt-okunur bir genel bakış verir; paket kurmaz, dosya silmez, servis değiştirmez ve yönetici yetkisi istemez. Çıktıdaki süreç ve sistem bilgilerini herkese açık paylaşmadan önce gözden geçir.

## Depo düzeni

| Yol | İçerik |
| --- | --- |
| `index.html` | Görsel rehber ve mühendislik rotası |
| `egitim/` | 15 modüllük ileri seviye Türkçe Linux müfredatı |
| `ergin-kaplan-atolye-talimat.md` | Terminal ilk adımlar |
| `ornekler/` | C, Python ve Bash uygulamaları |
| `lablar/oku-sistem.sh` | Salt-okunur sistem özeti |
| `docs/ileri-yol.md` | İleri seviye proje planı |
| `docs/lisans-ve-kaynak.md` | Paket, kaynak ve lisans kontrol listesi |
| `CONTENT-LICENSE.md` | Eğitim içeriği ve kod lisanslarının kapsamı |

## İlerleme ekseni

Kabuk → dosya sistemi → süreçler → servisler → depolama → ağ → paket güveni → otomasyon → yazılım geliştirme → gözlemlenebilirlik → izolasyon → güvenli işletim → platform mühendisliği.

Linux çekirdeği ile bir dağıtımın bütün bileşenlerinin lisansını tek kabul etme. Üçüncü taraf dosya eklemeden veya dağıtmadan önce kaynak ve lisans koşullarını dosya/paket bazında doğrula.

## Lisans

Özgün eğitim metinleri CC BY 4.0, özgün kaynak kodu ve betikler MIT lisanslıdır. Üçüncü taraf içerikler kapsam dışıdır. Ayrıntı: [CONTENT-LICENSE.md](CONTENT-LICENSE.md), [LICENSE](LICENSE) ve [BELIRT.md](BELIRT.md).
