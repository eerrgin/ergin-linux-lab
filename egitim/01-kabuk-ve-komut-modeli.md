# 01 · Kabuk ve komut modeli

## Terminal, kabuk ve program aynı şey değildir

Terminal, metin giriş/çıkışını sağlayan arayüzdür. Kabuk (ör. Bash) komut satırını ayrıştırır, genişletmeleri yapar ve programları başlatır. Linux çekirdeği ise süreç, bellek, dosya ve aygıt erişimi gibi temel kaynakları yönetir.

Komut satırı kabaca şu parçalardan oluşur:

```sh
grep -n -- 'error pattern' ./logs/app.log
```

- `grep`: çalıştırılan program.
- `-n`: seçenek.
- `--`: seçeneklerin bittiğini belirtir.
- Sonraki değerler: argümanlar.
- `./logs/app.log`: göreli dosya yolu.

## Nerede olduğunu bil

```sh
pwd
printf 'HOME=%s\n' "$HOME"
printf 'SHELL=%s\n' "$SHELL"
command -v bash
type cd
```

`cd` çoğunlukla kabuk yerleşiğidir; ayrı bir süreçte çalışsaydı mevcut kabuğun çalışma dizinini değiştiremezdi. `type` komutun alias, function, builtin veya dış program olup olmadığını anlamaya yardım eder.

## Yollar

- `/`: dosya sisteminin kökü.
- `~`: mevcut kullanıcının ev dizini.
- `.`: geçerli dizin.
- `..`: üst dizin.
- `/var/log`: mutlak yol.
- `./script.sh`: geçerli dizine göre yol.

```sh
cd "$HOME/linux-lab"
mkdir -p projects/demo
cd projects/demo
pwd
```

## Quoting ve genişletme

Tırnaklama, kabuğun boşlukları ve özel karakterleri nasıl yorumladığını belirler.

```sh
name='Ada Lovelace'
printf '<%s>\n' "$name"
printf '<%s>\n' '$name'
printf '<%s>\n' "$HOME"
```

Çift tırnak değişken genişletmesine izin verir; tek tırnak metni olduğu gibi korur. Dosya adlarını değişkenlerde kullanırken çoğu durumda `"$path"` biçimini tercih et. Tırnaksız değişkenler boşluklara ve glob karakterlerine ayrılabilir.

## Standart akışlar

Her süreç genellikle üç standart akışla başlar:
- stdin (0): giriş.
- stdout (1): normal çıktı.
- stderr (2): hata/teşhis çıktısı.

```sh
printf 'ok\n' > result.txt
printf 'another line\n' >> result.txt
cat result.txt
ls /path/that/does/not/exist 2> errors.txt
cat errors.txt
```

`>` dosyayı sıfırdan yazar; `>>` sonuna ekler. `2>` yalnız stderr'i yönlendirir. `2>&1` stderr'i o anda stdout'un yönlendirildiği yere bağlar; yönlendirme sırası önemlidir.

## Pipe ve exit status

```sh
ps -eo comm= | sort | uniq -c | sort -nr | head
grep -n 'TODO' ./*.md
printf 'one\ntwo\n' | wc -l
```

Pipe bir programın stdout akışını diğerinin stdin akışına bağlar. Komutların dönüş kodunu incele:

```sh
grep -q 'needle' sample.txt
status=$?
printf 'grep exit status: %s\n' "$status"
```

Genellikle 0 başarı, sıfır dışı değer hata veya özel durumdur. `grep` için 1 eşleşme bulunmadığını belirtir; her sıfır dışı kod aynı tür hata demek değildir.

## Yardım ve dokümantasyon

```sh
man printf
help cd
grep --help
info coreutils
```

Man sayfalarında `q` ile çıkılır. Bir komutun seçeneklerinin başka sistemlerde aynı olacağını varsayma; GNU ve BSD uygulamaları farklılaşabilir.

## Uygulama

1. Boşluk içeren dosya adı oluştur.
2. Dosya yolunu değişkende sakla ve tırnaklayarak oku.
3. stdout ve stderr'i ayrı dosyalara yönlendir.
4. Pipe ile dosya satırlarını say.
5. Var olmayan bir dosyayı `grep` ile arayıp dönüş kodunu yorumla.

## İleri görev

`PATH` değişkeninin hangi dizinlerden oluştuğunu göster. Aynı adlı iki çalıştırılabilir dosya varsa hangisinin seçileceğini `command -v` ile kanıtla. PATH'e güvenilmeyen dizin eklemenin neden risk olduğunu açıkla.
