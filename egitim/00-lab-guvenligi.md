# 00 · Güvenli Linux laboratuvarı

## Amaç

Linux öğrenirken sistemin kendisini bozmak zorunda değilsin. Gerçek yönetim becerisi, değişiklik yapmadan önce etki alanını ve geri dönüş yolunu hesaplamaktır.

## Önerilen kurulum

- Ana işletim sistemini koru; Linux'u sanal makinede çalıştır.
- İlk VM için güncel Debian veya Ubuntu LTS kurulum medyasını yalnızca resmî kaynaktan edin.
- VM'ye 2 CPU, 4 GB RAM ve 30 GB sanal disk başlangıç için yeterlidir; donanımına göre azaltılabilir.
- İlk güncelleme ve kullanıcı oluşturma tamamlanınca snapshot al.
- Günlük kullanım için yönetici olmayan bir kullanıcı kullan.
- Deneme verilerini `~/linux-lab/` altında tut.

Sanal makine ayarları donanıma ve hipervizöre göre değişir; bunlar kesin gereksinim değil başlangıç önerisidir.

## İlk hazırlık

```sh
mkdir -p "$HOME/linux-lab"/{input,output,bin,notes}
printf 'alpha\nbeta\ngamma\n' > "$HOME/linux-lab/input/sample.txt"
cp "$HOME/linux-lab/input/sample.txt" "$HOME/linux-lab/output/sample-copy.txt"
sha256sum "$HOME/linux-lab/input/sample.txt" "$HOME/linux-lab/output/sample-copy.txt"
```

İki özet aynıysa kopya bayt düzeyinde aynıdır. Hash eşitliği dosyaların kaynağını veya güvenilirliğini tek başına kanıtlamaz.

## Değişiklik öncesi kontrol

1. Hangi dosya, servis, kullanıcı veya ağ arayüzü etkilenecek?
2. Komut yalnızca okuyor mu, yoksa yazıyor/değiştiriyor mu?
3. Gerekli yetki nedir? En düşük yetkiyle yapılabilir mi?
4. Snapshot veya yedek var mı?
5. Başarısız olursa nasıl geri alınır?
6. İşlem sonrası hangi komutla doğrulanır?

## Güvenli ve riskli komut sınıfları

| Sınıf | Örnek | Yaklaşım |
|---|---|---|
| Gözlem | `id`, `uname`, `df`, `ps` | Çıktıdaki özel bilgileri koru |
| Yerel dosya | `mkdir`, `cp`, `printf` | Yalnız laboratuvar dizininde |
| Yetki değişimi | `chmod`, `chown`, `setfacl` | Önce küçük test dosyası |
| Servis | `systemctl` | Önce `status` ve `cat`; sonra VM |
| Depolama | `mount`, `mkfs`, `parted` | Yalnız disposable VM/disk imajı |
| Ağ güvenliği | firewall ve route değişiklikleri | Konsol erişimi ve geri alma planı |

## Deney defteri şablonu

- Tarih / saat:
- Dağıtım ve sürüm:
- Amaç:
- Başlangıç durumu:
- Komutlar:
- Beklenen sonuç:
- Gerçek sonuç:
- Hata / sapma:
- Geri alma:
- Sonuç ve açık sorular:

## Alıştırmalar

1. Bir snapshot oluştur ve adlandır.
2. `linux-lab` dizinine örnek veri koy; hash al.
3. Bir dosyayı kopyala ve hash'leri karşılaştır.
4. VM'yi snapshot'a döndür; değişikliğin geri alındığını doğrula.
5. Deney defterini doldur.

**Başarı ölçütü:** Yalnızca VM'yi kurmuş olmak değil, en az bir değişikliği güvenle geri alabilmek.
