# 12 · Güvenlik, yedekleme ve olay müdahalesi

## Tehdit modeli

Güvenlik çalışması önce varlıkları tanımlar:
- Kullanıcı verisi ve gizli anahtarlar.
- Yönetici hesabı ve servis kimlikleri.
- Paket kaynakları ve güncelleme zinciri.
- Ağ servisleri ve uzaktan erişim.
- Yedekler ve kurtarma anahtarları.

Ardından tehdit aktörünü, olası etkiyi ve azaltıcı kontrolleri tanımla. “Linux güvenlidir” gibi genel cümleler tehdit modeli değildir.

## En az ayrıcalık

- Günlük kullanımda root hesabı kullanma.
- Servisleri mümkünse ayrı, yetkisi sınırlı kullanıcıyla çalıştır.
- Yazılabilir dizinleri daralt.
- SSH erişimini anahtar, host key doğrulaması ve erişim gözden geçirmesiyle yönet.
- Kullanılmayan servisleri ve portları tespit et; kapatmadan önce bağımlılıkları anla.
- Yönetici yetkisini yalnızca gerekli işlem ve süreyle kullan.

## Güvenlik güncellemeleri

Paketleri resmî ve imza doğrulaması yapılan kaynaklardan al. Destek süresi bitmiş dağıtım kullanma. Kritik güncelleme sonrası servis ve uygulama testlerini çalıştır.

## Yedek stratejisi

3-2-1 ilkesi bir başlangıç yaklaşımıdır: en az üç kopya, iki farklı ortam, bir kopya ayrı lokasyonda. Bunun yanında:
- Şifreleme anahtarının yedekten ayrı ve güvenli saklanması.
- Yedek bütünlüğü kontrolü.
- Geri yükleme provası.
- RPO/RTO hedefleri.
- Yedeklerin silinmeye karşı korunması.
gereklidir.

## Olay müdahalesi

Şüpheli olayda:
1. Panikle sistemi temizlemeye veya logları silmeye çalışma.
2. Etkilenen sistemi izole etme kararını yetkili kişiyle ver.
3. Zaman çizelgesi ve kanıt bütünlüğünü koru.
4. Gizli bilgileri paylaşma; erişim anahtarlarını güvenli kanaldan yenile.
5. Kapsamı belirle ve güvenilir yedekten geri dön.
6. Kök nedeni ve düzeltici aksiyonları raporla.

Bu modül adli inceleme veya kurumsal olay müdahale sertifikası yerine geçmez.

## Uygulama

1. Test kullanıcısı ve ayrı grup oluşturmayı VM'de dene.
2. Bir laboratuvar dosyasına en az ayrıcalık uygula.
3. Arşiv yedeği oluştur ve temiz dizine geri yükle.
4. Dosya hash'lerini karşılaştır.
5. Sahte olay için zaman çizelgesi yaz: belirti, tespit, etki, müdahale, kurtarma, öğrenilen ders.

## İleri görev

Bir küçük web servisi için tehdit modeli, erişim matrisi, yedek/geri yükleme planı ve olay runbook'u hazırla. Her kontrolün hangi riski azalttığını ve hangi riski çözmediğini belirt.
