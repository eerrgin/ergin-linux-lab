# 05 · Depolama ve dosya sistemleri

## Katmanları ayır

Bir depolama yolunda fiziksel/virtual disk, bölüm tablosu, bölüm, blok aygıtı, dosya sistemi ve mount noktası farklı katmanlardır. Bir dosyanın yolu disk bölümünün adı değildir.

```sh
lsblk -o NAME,TYPE,SIZE,FSTYPE,UUID,MOUNTPOINTS
findmnt
df -hT
df -i
```

- `lsblk`: blok aygıtları ve ilişkileri.
- `findmnt`: mount ağacı.
- `df -h`: kapasite doluluğu.
- `df -i`: inode doluluğu.

Bir disk boş alanı varken inode tükenmiş olabilir; çok sayıda küçük dosya bunu doğurabilir.

## Dosya sistemi kavramları

ext4, XFS, Btrfs ve diğer dosya sistemleri farklı özellikler ve yönetim modelleri sunar. Günlük kullanım için tek bir “en iyi” dosya sistemi yoktur. Seçim; dağıtım desteği, snapshot ihtiyacı, iş yükü, kurtarma yaklaşımı ve yönetim becerisine bağlıdır.

## Mount ve kalıcılık

```sh
findmnt /
cat /etc/fstab
blkid
```

`/etc/fstab` sistem açılışında bağlanacak dosya sistemlerini tanımlar. UUID kullanmak aygıt adlarının değişmesine karşı yardımcı olabilir. Hatalı fstab girdisi açılışı etkileyebilir; düzenlemeden önce yedek al ve VM konsoluna erişimin olduğundan emin ol.

## Yedek ve doğrulama

Yedek almak, geri yüklemeyi doğrulamakla aynı değildir. Bir yedek planı şunları tanımlamalıdır:
- Hangi veriler?
- Ne sıklıkta?
- Ne kadar süre tutulacak?
- Şifreleme ve anahtar yönetimi nasıl?
- RPO (kabul edilebilir veri kaybı) ve RTO (hedef toparlanma süresi) nedir?
- Geri yükleme nasıl test edilecek?

Örnek: laboratuvar dosyasını arşivle ve içerik listesini doğrula:

```sh
tar -czf lab-backup.tar.gz -C "$HOME" linux-lab
tar -tzf lab-backup.tar.gz | head
sha256sum lab-backup.tar.gz
```

Bu bir yedek stratejisi değildir; yalnızca arşiv oluşturma örneğidir. Kopyayı farklı bir fiziksel ortamda saklamak ve geri yükleme provası yapmak gerekir.

## Tehlikeli işlemler

`mkfs`, `wipefs`, `dd`, `parted`, `fdisk` ve benzeri araçlar yanlış aygıta uygulanırsa veri kaybına yol açabilir. Bu modülde gerçek disk üzerinde biçimlendirme yapılmaz. Blok aygıtı laboratuvarı gerekiyorsa disposable VM ve ayrılmış sanal disk kullan; hedefi seri numarası/UUID ile doğrula.

## Uygulama

1. `lsblk`, `findmnt`, `df` çıktısını karşılaştır.
2. `df -h` ve `df -i` farkını açıkla.
3. Laboratuvar dizinini arşivle.
4. Arşivi ayrı dizine aç ve dosya karmalarını karşılaştır.
5. Yedek planı için RPO/RTO belirle.

**İleri görev:** İki farklı dosya sistemi için snapshot, checksum, journal ve kurtarma özelliklerini resmî belgelerden karşılaştır; ölçmediğin performans iddiası yazma.
