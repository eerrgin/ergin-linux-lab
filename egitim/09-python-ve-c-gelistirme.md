# 09 · Linux üzerinde Python ve C geliştirme

## Geliştirici araç zinciri

Bir Linux geliştirme ortamında şu katmanları tanı:
- Editör/IDE: kaynak dosyayı düzenler.
- Derleyici/yorumlayıcı: kaynak kodu çalıştırılabilir biçime veya yorumlanan yürütmeye dönüştürür.
- Build sistemi: hangi dosyanın ne zaman derleneceğini yönetir.
- Test aracı: beklenen davranışı doğrular.
- Debugger: programın durumunu adım adım inceler.
- Paketleme: çalıştırılabilir dosya ve bağımlılıkları dağıtılabilir hale getirir.

## Python: sanal ortam ve test

```sh
mkdir -p "$HOME/linux-lab/python-cli"
cd "$HOME/linux-lab/python-cli"
python3 -m venv .venv
. .venv/bin/activate
python -m pip --version
```

Sanal ortam, proje Python paketlerini sistem paketlerinden ayırır. Paket kurmadan önce kaynağı ve sürüm gereksinimini belirle.

Örnek `disk_report.py`:

```python
#!/usr/bin/env python3
"""Print filesystem usage for a selected path."""
import argparse
import shutil
import sys
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=".")
    args = parser.parse_args()
    target = Path(args.path)
    if not target.exists():
        print(f"Path does not exist: {target}", file=sys.stderr)
        return 2
    try:
        usage = shutil.disk_usage(target)
    except OSError as exc:
        print(f"Cannot inspect {target}: {exc}", file=sys.stderr)
        return 1
    print(f"total={usage.total} used={usage.used} free={usage.free}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

```sh
python disk_report.py "$HOME"
python -m py_compile disk_report.py
```

## C: derleme ve uyarılar

```c
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    if (argc != 2) {
        fprintf(stderr, "usage: %s INTEGER\n", argv[0]);
        return 64;
    }
    char *end = NULL;
    long value = strtol(argv[1], &end, 10);
    if (end == argv[1] || *end != '\0') {
        fprintf(stderr, "invalid integer\n");
        return 65;
    }
    printf("value=%ld\n", value);
    return EXIT_SUCCESS;
}
```

```sh
cc -std=c17 -Wall -Wextra -Wpedantic -Wconversion -O0 -g   -o parse-number parse-number.c
./parse-number 42
```

Derleyici uyarılarını görmezden gelme. `-g` debug sembolleri ekler; `-O0` hata ayıklamayı kolaylaştırır. Optimizasyon açıldığında yürütme ve debug görünümü değişebilir.

## Debugger ve test

```sh
gdb ./parse-number
```

GDB içinde `break main`, `run 42`, `next`, `print value`, `backtrace`, `quit` komutlarını dene. Programın her dalı için geçerli ve geçersiz girdi testleri yaz.

## Dosya tanıtıcıları ve sistem çağrıları

Linux'ta açık dosyalar süreç için dosya tanıtıcılarıyla temsil edilir. Standart akışlar da dosya tanıtıcılarıdır. `strace` ile kendi küçük programının dosya ve süreç çağrılarını gözlemleyebilirsin:

```sh
strace -f -o trace.log ./parse-number 42
grep -E 'openat|read|write|close|exit' trace.log | head
```

## Uygulama

1. Python CLI aracı yaz; argüman, hata kodu ve test ekle.
2. C ile aynı işlevin küçük sürümünü yaz.
3. Derleyici uyarılarını sıfırla veya her birini gerekçelendir.
4. GDB ile hatalı bir girdinin yolunu izle.
5. strace çıktısından dosya açma/kapatma akışını açıkla.

**İleri görev:** Aynı aracı Python ve C ile geliştir; doğruluk, hata yönetimi, bellek modeli ve bakım maliyetini karşılaştır. Ölçüm yapmadan bir dilin daha hızlı olduğunu iddia etme.
