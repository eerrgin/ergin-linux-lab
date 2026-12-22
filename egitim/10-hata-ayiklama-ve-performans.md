# 10 · Hata ayıklama ve performans ölçümü

## Belirti, hipotez ve kanıt

“Bilgisayar yavaş” bir teşhis değildir. Belirtiyi ölçülebilir hale getir:
- CPU mu dolu?
- Bellek baskısı mı var?
- Disk I/O mu bekleniyor?
- Ağ gecikmesi mi yükselmiş?
- Tek bir servis mi kilitlenmiş?
- Uygulama mı, çekirdek mi, bağımlı servis mi?

Her hipotez için bir ölçüm, beklenen sonuç ve yanlışlanma koşulu belirle.

## Günlükler

```sh
journalctl -b -p warning
journalctl -u ssh --since '1 hour ago'
dmesg --level=err,warn
```

Günlüklerin saklanma politikası ve erişim izinleri dağıtıma göre değişir. Kayıtlarda kullanıcı adı, IP, dosya yolu veya token bulunabilir; paylaşmadan önce temizle.

## /proc ve /sys

```sh
cat /proc/uptime
cat /proc/loadavg
cat /proc/meminfo | head
cat /proc/cpuinfo | head
```

`/proc` ve `/sys` sıradan kalıcı dosya dizinleri değildir; çekirdek ve süreç durumunu yansıtan sanal arayüzlerdir. Bazı değerlerin biçimi kernel sürümüne göre değişebilir.

## strace ve perf

```sh
strace -c ls "$HOME"
perf stat -- ls "$HOME"
```

`strace` sistem çağrılarını gözlemleyerek program davranışını anlamaya yardım eder; gözlemin kendisi performansı etkileyebilir. `perf` donanım ve kernel desteğine, izin ayarlarına bağlıdır. Ölçüm aracının maliyetini de hesaba kat.

## Ölçüm protokolü

1. Soruyu önceden yaz.
2. Donanım, kernel, dağıtım, güç modu ve araç sürümlerini kaydet.
3. Aynı iş yükünü aynı koşullarda çalıştır.
4. Isınma koşusunu ayrı tut.
5. Tek ölçüm yerine birden fazla tekrar yap.
6. Medyan ve dağılımı raporla.
7. Ölçülmeyen faktörleri sınırlama olarak belirt.

## CPU, bellek ve I/O

```sh
uptime
top
free -h
vmstat 1 5
iostat -xz 1 5
pidstat 1 5
```

Bazı araçlar sysstat paketinden gelir. `free` çıktısında “available” alanını yorumla; “used” değerini tek başına bellek yetersizliği sayma.

## Uygulama: kontrollü darboğaz raporu

VM içinde kendi yazdığın CPU işi ve dosya okuma işi oluştur. Önce boşta, sonra iş yükü çalışırken ölç. Her koşulda:
- CPU kullanımı,
- bellek,
- I/O bekleme,
- duvar saati süresi,
- süreç sayısı
kaydet.

Sistemi zorlayacak yoğun stres testlerini ana bilgisayarda çalıştırma.

## İleri görev

Bir performans iddiasını tekrar üretilebilir rapora dönüştür. Sonuçları farklı VM kaynaklarında karşılaştırırken sanallaştırma overhead'ini ve host yükünü sınırlama olarak yaz.
