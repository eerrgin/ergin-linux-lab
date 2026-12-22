# 06 · Ağ, DNS ve uzaktan erişim

## Ağ katmanlarını sırayla incele

Bir web isteğinin başarısız olması tek bir “internet yok” hatası değildir. Yerel arayüz, IP adresi, rota, DNS, TCP bağlantısı, TLS el sıkışması ve uygulama yanıtı ayrı ayrı incelenmelidir.

```sh
ip -br address
ip route
ip neigh
resolvectl status
ss -tulpn
```

Bazı dağıtımlarda DNS çözümleme aracı farklı olabilir. `/etc/resolv.conf` dosyasının doğrudan düzenlenmesi systemd-resolved veya NetworkManager kullanan sistemlerde kalıcı çözüm olmayabilir.

## DNS

```sh
getent ahosts example.com
dig example.com A
dig example.com AAAA
dig example.com MX
```

DNS adı IP adresine çevirmekten fazlasını yapar; kayıt türleri farklı amaçlara hizmet eder. DNS yanıtının gelmesi, hedef servisin çalıştığını kanıtlamaz.

## TCP ve yerel port

```sh
ss -tan
ss -lnt
curl -I --max-time 5 https://example.com
```

- LISTEN: yerel servis bağlantı bekliyor.
- ESTABLISHED: bağlantı kurulmuş.
- TIME-WAIT: TCP bağlantı kapanışından sonra bekleme durumu.

Bir portun açık görünmesi uygulamanın doğru yanıt verdiğini kanıtlamaz. Uygulama seviyesinde sağlık kontrolü gerekir.

## SSH güvenli kullanım

SSH anahtarları parola yerine kimlik doğrulama sağlayabilir. Özel anahtar gizli tutulmalı, dosya izinleri korunmalı ve erişim düzenli gözden geçirilmelidir.

```sh
ssh-keygen -t ed25519 -C "linux-lab-key"
ssh -v user@your-lab-host
```

Gerçek sunucuya bağlanırken host key parmak izini güvenilir kanaldan doğrula. `StrictHostKeyChecking=no` gibi kontrolleri kapatan seçenekleri alışkanlık haline getirme. Örnek anahtar üretimini yalnızca kendi hesabında yap; özel anahtarı depoya ekleme.

## TLS gözlemi

```sh
openssl s_client -connect example.com:443 -servername example.com </dev/null
```

Sertifika zinciri, ad eşleşmesi, geçerlilik süresi ve güvenilen CA zinciri önemlidir. Sertifikanın görüntülenmesi doğrulandığı anlamına gelmez; istemcinin doğrulama sonucunu ayrıca kontrol et.

## Ağ teşhis sırası

1. Arayüz ve link durumu.
2. IP adresi ve alt ağ maskesi.
3. Varsayılan rota.
4. DNS sorgusu.
5. TCP bağlantısı.
6. TLS doğrulaması.
7. Uygulama yanıt kodu ve günlükleri.

Her adımda zaman aşımı ve hata çıktısını kaydet.

## Uygulama

- Kendi VM'nde IP ve route tablosunu açıkla.
- Bir alan adını `getent` ve `dig` ile çözümle.
- Yerel test web sunucusu başlat ve `ss` ile dinleyen portu bul.
- SSH host key kavramını açıkla.
- TLS sertifikasında subject, issuer ve validity alanlarını incele.

Yalnızca sana ait veya açıkça test izni verilmiş sistemlerde bağlantı testi yap. Rastgele IP aralığı tarama bu müfredatın parçası değildir.
