# 03 · Metin işleme ve veri akışları

Linux araçlarının gücü, küçük programları boru hatlarıyla birleştirmektir. Bu yaklaşımın güvenilir olması için önce girdiyi, kodlamayı, ayırıcıyı ve hata akışını anlamalısın.

## Arama ve filtreleme

```sh
grep -n 'failed' app.log
grep -iE 'warn|error|fatal' app.log
grep -RIn --include='*.conf' 'timeout' ./config
```

`-i` büyük/küçük harf duyarlılığını kapatır; `-E` genişletilmiş düzenli ifade kullanır. `-R` alt dizinlerde arar. Bilinmeyen veya büyük dizinleri taramadan önce kapsamı sınırla.

## Sıralama, sayma ve benzersizleştirme

```sh
printf 'pear\napple\npear\nplum\n' > fruits.txt
sort fruits.txt
sort fruits.txt | uniq -c
sort fruits.txt | uniq
wc -l fruits.txt
```

`uniq` yalnızca ardışık tekrarları birleştirir; bu yüzden tüm tekrarları saymak için çoğu zaman önce `sort` gerekir.

## Alan odaklı awk

```sh
printf 'ada 12\nberk 7\ncem 19\n' > scores.txt
awk '$2 >= 10 { printf "%s: %s\n", $1, $2 }' scores.txt
awk '{ total += $2; count++ } END { if (count) printf "avg=%.2f\n", total/count }' scores.txt
```

Varsayılan alan ayırıcı boşluk/tab davranışıdır. CSV gibi tırnak ve virgül kuralları olan biçimleri basit awk ayırmasıyla güvenli biçimde çözümlediğini varsayma.

## sed ile kontrollü dönüşüm

```sh
printf 'mode=dev\nmode=test\n' > settings.txt
sed 's/mode=/environment=/' settings.txt
```

Bu örnek stdout'a yazar; kaynak dosyayı değiştirmez. Yerinde düzenleme seçeneği kullanmadan önce yedek al ve sonucu diff ile incele.

## JSON ve CSV

JSON için `jq` yararlı olabilir:

```sh
printf '{"service":"api","healthy":true,"retries":3}\n' > status.json
jq '.service, .healthy' status.json
jq 'select(.healthy == true)' status.json
```

CSV biçimi tırnaklı alan, satır sonu ve ayırıcı kuralları içerir. Gerçek CSV için CSV bilen bir araç veya Python'un `csv` modülünü kullan; `cut -d, ` her CSV dosyasını doğru ayrıştıramaz.

## Pipeline hata davranışı

Bash'te pipe zincirinin varsayılan dönüş kodu çoğu durumda son komutun kodudur. `set -o pipefail` zincirdeki başarısız bir komutun hatasını görünür kılmaya yardım eder. Bu ayar da her script hatasını otomatik olarak çözmez; her adımın varsayımını düşün.

```bash
set -o pipefail
if grep -i 'fatal' app.log | sort -u > fatal-types.txt; then
  printf 'analysis complete\n'
else
  printf 'pipeline failed\n' >&2
fi
```

## Uygulama: günlük özeti

Örnek veri üret:

```sh
printf '%s\n' 'INFO start' 'WARN slow' 'ERROR disk' 'INFO ready' 'ERROR timeout' > app.log
```

Görevler:
1. ERROR satırlarını numaralarıyla çıkar.
2. WARN ve ERROR sayılarını ayrı hesapla.
3. En sık geçen seviye etiketini bul.
4. Sonucu bir rapor dosyasına yaz.
5. Boş dosya ve bulunmayan desen durumunu test et.

## İleri görev

Bir günlük satırının zaman damgası, seviye, servis ve mesaj alanlarından oluştuğu varsayımıyla bir ayrıştırma kuralı tasarla. Hatalı satırları sessizce atma; ayrı hata sayacı ve örnek satırla raporla.
