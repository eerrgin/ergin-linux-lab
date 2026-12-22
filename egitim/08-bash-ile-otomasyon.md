# 08 · Bash ile güvenilir otomasyon

## Script bir programdır

Kabuk betiği yalnızca komutları arka arkaya yazmak değildir. Girdi doğrulama, quoting, hata kodları, geçici dosya temizliği, sinyaller ve günlük davranışı tasarlanmalıdır.

## Güvenli iskelet

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

usage() {
  printf 'Usage: %s DIRECTORY\n' "$0" >&2
}

if [[ $# -ne 1 ]]; then
  usage
  exit 64
fi

target=$1
if [[ ! -d "$target" ]]; then
  printf 'Not a directory: %s\n' "$target" >&2
  exit 66
fi

find "$target" -maxdepth 1 -type f -print0 |
  while IFS= read -r -d '' file; do
    printf '%s\n' "$file"
  done
```

`set -e` tüm hata koşullarını sihirli biçimde yakalamaz; koşul, pipeline, subshell ve komut ikamelerinde istisnaları vardır. `pipefail` pipeline içindeki başarısızlıkları daha görünür kılar. Yine de kritik işlemlerde açık `if` kontrolleri yaz.

## Dosya adları ve NUL ayracı

Dosya adları boşluk, tab ve satır sonu içerebilir. Bu yüzden satır satır `for file in $(find ...)` yaklaşımı güvenli değildir. `find -print0` ve NUL ayracı, dosya adı sınırlarını korur.

## Geçici dosya ve trap

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
tmp=$(mktemp)
cleanup() {
  rm -f -- "$tmp"
}
trap cleanup EXIT INT TERM
printf 'temporary report\n' > "$tmp"
cat "$tmp"
```

Bu örnek kendi oluşturduğu tek geçici dosyayı temizler. `rm` hedefi sabit ve doğrulanmış olmalıdır; değişkeni kontrol etmeden geniş kapsamlı silme yapma.

## Fonksiyon, dönüş kodu ve log

```bash
log() { printf '[%s] %s\n' "$(date -Is)" "$*" >&2; }

require_command() {
  command -v "$1" >/dev/null 2>&1 || {
    log "missing command: $1"
    return 127
  }
}

require_command awk
log "preflight complete"
```

Kullanıcıya gösterilecek normal çıktı ile hata/teşhis çıktısını ayır. Makine tarafından okunacak çıktı için sabit biçim üret.

## Test yaklaşımı

- Normal girdi.
- Boş girdi.
- Olmayan dosya/dizin.
- Boşluklu dosya adı.
- Yetkisiz dosya.
- Beklenmeyen komut hatası.
- Kesinti sinyali.
- İki kez çalıştırma (idempotency).

## Uygulama: dizin raporlayıcı

Bir script yaz:
- Tek dizin argümanı alsın.
- Dizin yoksa sıfır dışı kodla çıksın.
- Normal dosya ve alt dizin sayısını raporlasın.
- Gizli dosyaları da saysın.
- Dosya silmesin, değiştirmesin, ağ bağlantısı kurmasın.
- Boşluk ve satır sonu içeren dosya adlarında bozulmasın.

## İleri görev

Aynı script için shellcheck bulgularını incele, test verisiyle otomatik test yaz ve çıktıyı JSON olarak sun. JSON'u elle birleştirmek yerine Python veya jq ile güvenli biçimde üret.
