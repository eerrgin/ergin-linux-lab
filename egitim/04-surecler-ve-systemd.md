# 04 · Süreçler, sinyaller ve systemd

## Program ve süreç

Program diskteki dosyadır; süreç ise çalışmakta olan örnektir. Bir süreç PID, ebeveyn PID, kullanıcı kimliği, açık dosyalar, bellek eşlemleri ve çalışma dizini gibi niteliklere sahiptir.

```sh
ps -eo pid,ppid,user,stat,etime,comm --sort=pid | head -30
pstree -p
top
```

Süreç durumu sütunundaki harfleri `man ps` içinden oku. Tek bir CPU yüzdesini kalıcı performans sonucu gibi yorumlama.

## Sinyaller ve kontrollü durdurma

```sh
sleep 300 &
pid=$!
printf 'started pid=%s\n' "$pid"
kill -TERM "$pid"
wait "$pid"
printf 'exit=%s\n' "$?"
```

SIGTERM uygulamaya düzenli kapanma fırsatı verir. SIGKILL zorla sonlandırır ve uygulamanın temizlik yapmasına izin vermez; ilk tercih olmamalıdır. PID'nin doğru süreç olduğundan emin olmadan sinyal gönderme.

## İş kontrolü

```sh
sleep 60 &
jobs -l
fg %1
```

Ön plan, arka plan, job ID ve PID farklı kavramlardır. `Ctrl+Z` işi durdurur; `bg` arka planda devam ettirir.

## systemd temel okuma

Birçok dağıtım systemd kullanır; tüm Linux sistemlerinde zorunlu değildir.

```sh
systemctl is-system-running
systemctl list-units --type=service --state=running
systemctl status ssh
systemctl cat ssh
journalctl -u ssh --since today
```

Servis adı dağıtıma göre `ssh` veya `sshd` olabilir. Önce mevcut unit'i oku; sonra durum ve günlükleri incele.

## Unit kavramları

- `[Unit]`: açıklama ve bağımlılık ilişkileri.
- `[Service]`: çalıştırılacak program, kullanıcı, yeniden başlatma davranışı.
- `[Install]`: etkinleştirme hedefi.

Bir servis yazarken mutlak executable yolu, özel servis kullanıcısı, yazılabilir dizinler ve log davranışı açık olmalıdır. `ExecStart` satırının shell komutu gibi genişletileceğini varsayma.

## Kaynak gözlemi

```sh
uptime
free -h
vmstat 1 5
iostat -xz 1 3
```

Bazı araçlar ayrıca kurulmalıdır. Load average CPU kullanım yüzdesi değildir; çalışabilir ve kesintisiz I/O bekleyen işler de etkileyebilir. Bellek kullanımında cache/buffer ayrımını dikkate al.

## Uygulama

1. `sleep` ile arka plan işi başlat ve PID'yi bul.
2. TERM ile kapat, exit status'u not et.
3. Bir sistem servisinin unit dosyasını oku.
4. İlgili journal kayıtlarını bul.
5. Hatalı servis başlatma senaryosunu yalnızca kendi test unit'inle VM'de oluştur ve düzelt.

**İleri görev:** Basit bir kullanıcı servisi oluştur; kendi kullanıcı hesabınla çalışsın, yalnızca laboratuvar dizinine yazsın ve başarısız olduğunda journal'a anlamlı kayıt bıraksın. Önce geri alma adımını yaz.
