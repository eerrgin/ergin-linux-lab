# 11 · İzolasyon, namespaces, cgroups ve çekirdek

## Kullanıcı alanı ve kernel alanı

Uygulamalar çoğunlukla kullanıcı alanında çalışır. Donanım ve temel kaynak yönetimi çekirdek tarafından yürütülür. Uygulama, dosya açma veya süreç oluşturma gibi işler için sistem çağrısı arayüzünü kullanır.

Sistem çağrısı, kütüphane fonksiyonu ve kabuk komutu aynı katman değildir. Örneğin `printf` C kütüphanesi fonksiyonu olabilir; çıktı sonunda `write` sistem çağrısına dönüşebilir.

## Namespaces

Linux namespaces süreçlerin bazı kaynak görünümlerini izole eder:
- PID: süreç numarası görünümü.
- Mount: mount ağacı.
- Network: ağ arayüzü ve soket görünümü.
- User: kullanıcı ve grup kimliği eşlemesi.
- UTS: hostname/domain adı.
- IPC: süreçler arası iletişim nesneleri.
- Cgroup: cgroup görünümü.

Namespace tek başına tam güvenlik sınırı değildir. Capabilities, seccomp, LSM, mount seçenekleri, cgroup sınırları ve çekirdek yapılandırması birlikte değerlendirilmelidir.

## Cgroups

Control groups süreç gruplarının CPU, bellek ve I/O gibi kaynak kullanımını sınırlamak ve izlemek için kullanılır. cgroup v2 yaygın modern arayüzdür; dağıtım ve sistem yapılandırmasına göre kullanılabilirlik değişebilir.

```sh
cat /proc/self/cgroup
findmnt -t cgroup,cgroup2
systemd-cgls
```

Sistemin cgroup hiyerarşisini yalnızca okuyarak incele. Kaynak limitlerini değiştirme deneyi için disposable VM kullan.

## Rootless konteyner

Podman gibi araçlar rootless konteyner çalıştırabilir. Rootless kullanım riski azaltabilir ama host kernel paylaşımı, mount ve ağ ayarları gibi konuları ortadan kaldırmaz. Konteyneri VM ile eşdeğer kabul etme.

## Kernel modülleri ve sürücüler

```sh
uname -r
lsmod | head
modinfo ext4
```

Modül yükleme/çıkarma, kernel parametresi değiştirme veya sürücü kurma işlemleri bu okuma modülünün parçası değildir. Önce modülün hangi çekirdek sürümüyle uyumlu olduğunu ve imza politikasını anla.

## eBPF ve gözlemlenebilirlik

eBPF, çekirdek olaylarını güvenlik ve performans gözlemi için programlanabilir biçimde incelemeyi sağlar. Güçlü olduğu kadar yanlış kullanımda sistem üzerinde yük ve güvenlik riski doğurabilir. Yalnızca desteklenen test VM'inde, salt gözlem amaçlı örneklerle başla.

## Uygulama

1. `uname -r` ile kernel sürümünü kaydet.
2. `/proc/self/cgroup` içeriğini açıkla.
3. PID namespace kavramını çizimle anlat.
4. Rootless konteyner ile VM arasındaki güven sınırlarını karşılaştır.
5. Bir sistem çağrısının kullanıcı programından kernel'e gidiş yolunu açıkla.

**İleri görev:** Basit bir uygulamayı rootless konteynerde çalıştır; ağ, mount, kullanıcı ve kaynak sınırlarını belgeleyip hangi kontrollerin host kernel tarafından uygulandığını yaz.
