# 14 · Git, Make ve sürekli kalite

Linux üzerinde yazılım geliştirmek, kaynak dosyayı yazıp derlemekle bitmez. Değişiklik geçmişi, tekrarlanabilir derleme, otomatik test ve sürümleme de geliştirme işinin parçasıdır.

## Git çalışma modeli

Git üç ana alanla çalışır:
- Working tree: üzerinde çalıştığın dosyalar.
- Index/staging area: bir sonraki commit'e seçtiğin değişiklikler.
- Repository: commit geçmişi ve referanslar.

```sh
git status --short
git diff
git diff --staged
git log --oneline --decorate -10
```

İlk commit öncesi kimlik ayarla:

```sh
git config --global user.name "Your Name"
git config --global user.email "you@example.invalid"
```

Bu örnek yerel Git ayarıdır. Gerçek e-posta adresini herkese açık commitlerde kullanıp kullanmayacağını düşün.

## Küçük ve anlaşılır commit

```sh
git add ornekler/linux_env_report.py
git diff --cached
git commit -m "feat: add read-only environment report"
```

Commit mesajı değişikliğin amacını söylesin. Bir commit'i ilgisiz dosya değişiklikleriyle doldurma. Gizli anahtar, token, parola veya kişisel sistem çıktısı commit etme.

## Branch ve merge

```sh
git switch -c feature/report-json
# değişiklikleri yap ve test et
git status
git diff
git switch main
git merge --no-ff feature/report-json
```

Gerçek depoda ana dal adının `main` olup olmadığını kontrol et. Merge öncesi testleri çalıştır ve conflict çözümünde iki tarafın davranışını anla.

## Make ile derleme otomasyonu

Makefile, hedefler ve bağımlılıklar üzerinden tekrarlanabilir işleri tanımlar. Örnek:

```make
CC ?= cc
CFLAGS ?= -std=c17 -Wall -Wextra -Wpedantic -Wconversion -O0 -g

.PHONY: all test clean
all: arg-parse

arg-parse: arg-parse.c
	$(CC) $(CFLAGS) -o $@ $<

test: arg-parse
	./arg-parse 42
	! ./arg-parse invalid

clean:
	rm -f arg-parse
```

`clean` hedefi yalnızca Makefile'ın ürettiği yerel dosyayı siler. Komutu çalıştırmadan önce hedefin ne yaptığını oku.

## Sürekli entegrasyon

CI her push veya pull request'te aynı kalite adımlarını tekrar çalıştırır:
1. Kaynak kodunu al.
2. Dil ve araç sürümlerini sabitle.
3. Syntax kontrolü yap.
4. Unit testleri çalıştır.
5. Derleme yap.
6. Örnek CLI komutlarını doğrula.
7. Başarısızlıkları görünür raporla.

CI yeşil olması uygulamanın güvenli veya hatasız olduğunu kanıtlamaz; yalnızca tanımlı kontrollerin geçtiğini gösterir.

## Uygulama

1. Yeni bir Git branch oluştur.
2. Python raporlayıcıya bir özellik ekle.
3. Önce test yaz, sonra kodu değiştir.
4. Git diff'i gözden geçir ve küçük commit yap.
5. C örneğini Makefile ile derle.
6. CI workflow'unun testleri çalıştırmasını sağla.
7. Pull request açıklamasında kapsam, test sonucu ve bilinen sınırlamaları yaz.

## İleri görev

Linux Workstation Engineering Kit için bir release süreci tasarla: semantik sürüm, changelog, test matrisi, SBOM, imza ve geri dönüş planı. Kaynak kodu ile dağıtım artefaktının aynı şey olmadığını açıkla.
