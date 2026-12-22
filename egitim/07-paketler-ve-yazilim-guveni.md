# 07 · Paketler ve yazılım güveni

## Paket yöneticisi ne yapar?

Dağıtımın paket yöneticisi yazılımı kurar, günceller, kaldırır ve bağımlılık ilişkilerini çözer. Paket yöneticisi yalnızca dosya kopyalamaz; imza, depo metadata'sı, sürüm ve yapılandırma betikleri gibi güven zincirlerini de yönetir.

Yaygın aileler:
- Debian/Ubuntu: APT ve dpkg.
- Fedora/RHEL türevleri: DNF ve RPM.
- Alpine: APK.
- Arch: pacman.

Komutlar ve paket adları dağıtıma göre değişir. Bir dağıtımın komutunu diğerinde körlemesine çalıştırma.

## Önce gözlem, sonra değişiklik

Debian/Ubuntu üzerinde:

```sh
apt policy bash
dpkg -l bash
apt-cache show bash
```

Fedora üzerinde:

```sh
dnf info bash
rpm -q bash
```

Bu örnekler kurulum yapmaz. Kurulum/güncelleme öncesi paket kaynağını, sürümünü, imza durumunu ve değişiklik özetini incele.

## Güven zinciri

Şu kavramları birbirinden ayır:
- Kaynak depo: paket metadata'sının alındığı adres.
- Paket imzası: paketin beklenen anahtarla imzalandığını doğrulamaya yarar.
- Hash: dosya içeriğinin belirli bir özetini verir; tek başına güvenilir kaynak kanıtı değildir.
- Sürüm: paketin hangi revizyonu olduğunu belirtir.
- SBOM: yazılım bileşenlerinin envanteri.
- Provenance: artefaktın nerede, hangi kaynak ve süreçle üretildiğine ilişkin kanıt.

## Sürüm ve güncelleme politikası

Güncelleme yapmadan önce:
1. Sistem sürümünü ve destek durumunu öğren.
2. Resmî depoları doğrula.
3. Bekleyen değişiklikleri oku.
4. Kritik servis ve yapılandırma yedeğini al.
5. Güncelleme sonrası servis, günlük ve testleri kontrol et.

Bir paketi yalnızca “en yeni” olduğu için kurmak her zaman doğru değildir. Güvenlik desteği, uyumluluk, kararlılık ve geri dönüş yolu birlikte değerlendirilmelidir.

## Uygulama

1. Dağıtımının paket yöneticisini tanımla.
2. Bash paketinin kaynağını ve sürümünü sorgula.
3. Bir paket metadata kaydındaki bağımlılıkları oku.
4. İmza doğrulamasının nerede yapıldığını resmî belgede bul.
5. Kendi yazdığın küçük bir program için bağımlılık listesi ve sürüm kaydı üret.

**İleri görev:** Bir yazılımı iki farklı dağıtım ailesinde kurulum yöntemi, sürüm politikası, imza ve güncelleme süreci açısından karşılaştır. “Güvenli” kararını yalnızca isimden verme.
