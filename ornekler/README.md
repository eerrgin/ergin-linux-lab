# Linux programlama örnekleri

Bu dizindeki örnekler eğitim için özgün olarak yazılmıştır. Betikler varsayılan olarak salt okunur davranır; sistem ayarı, paket, servis veya firewall değiştirmez.

## Python

```sh
python3 ornekler/linux_env_report.py
python3 ornekler/linux_env_report.py --path "$HOME" --json
python3 -m unittest discover -s ornekler -p 'test_*.py' -v
```

Rapor hostname, kullanıcı adı veya ağ adresi toplamaz. Disk ölçümü yalnızca seçilen dosya sistemi yolunun kapasitesini gösterir.

## Bash

```sh
bash ornekler/dizin-raporu.sh .
bash ornekler/dizin-raporu.sh "$HOME"
```

Bash 4+ beklenir. Dosya adları NUL ayracıyla işlenir; alt dizinlere özyinelemeli girilmez.

## C

```sh
cc -std=c17 -Wall -Wextra -Wpedantic -Wconversion -O0 -g \
  -o /tmp/arg-parse ornekler/arg-parse.c
/tmp/arg-parse 42
/tmp/arg-parse invalid
```

İkinci çağrı beklenen biçimde sıfır dışı dönüş koduyla biter. Derleyici uyarılarını incele; programı yönetici yetkisiyle çalıştırma.

## Geliştirme alışkanlığı

- Her örneği önce normal, sonra hatalı girdiyle çalıştır.
- Dönüş kodunu `echo $?` ile kontrol et.
- Kaynak kodunu değiştirdikten sonra testleri yeniden çalıştır.
- Kendi sisteminden alınmış kişisel bilgileri örnek çıktıya koyma.
