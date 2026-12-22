# 02 · Dosya sistemi ve izinler

## Dosya ağacı ve mount

Linux tek bir dizin ağacı sunar. Ayrı diskler ve bölümler bu ağacın farklı noktalarına bağlanır (mount). Yaygın dizinlerin genel rolleri:

- `/etc`: sistem yapılandırması.
- `/home`: kullanıcı ev dizinleri.
- `/var`: değişken veri, günlük ve kuyruklar.
- `/usr`: dağıtım tarafından sağlanan programlar ve paylaşılan dosyalar.
- `/tmp`: geçici dosyalar.
- `/dev`: aygıt düğümleri.
- `/proc` ve `/sys`: çekirdek ve süreç bilgisi sunan sanal dosya sistemleri.

Bu dizinlerin içeriği dağıtım ve yapılandırmaya göre değişebilir.

```sh
findmnt
lsblk -f
df -hT
du -sh "$HOME/linux-lab"
stat "$HOME/linux-lab/input/sample.txt"
```

`df` dosya sistemi doluluğunu, `du` dizinlerin kullandığı alanı inceler. Sonuçları bire bir aynı değildir: açık ama silinmiş dosyalar, mount noktaları ve izinler fark yaratabilir.

## inode ve dosya adı

Dosya adı, bir dizin içindeki inode'a verilen addır. Aynı inode'a birden fazla hard link işaret edebilir. Sembolik link ise hedef yolu tutan ayrı bir nesnedir.

```sh
cd "$HOME/linux-lab"
printf 'data\n' > original.txt
ln original.txt hardlink.txt
ln -s original.txt symlink.txt
ls -li original.txt hardlink.txt symlink.txt
stat original.txt
readlink symlink.txt
```

Hard link aynı dosya nesnesine başka ad verir; sembolik link hedef yol çözümlemesine bağlıdır. Dizinlere hard link oluşturma genellikle engellenir.

## Kullanıcı ve grup

```sh
id
getent passwd "$USER"
getent group
groups
```

Her süreç bir kullanıcı kimliği ve grup kimlikleriyle çalışır. Dosya erişiminde sahip, grup ve diğer kullanıcılar için ayrı izinler değerlendirilir.

## rwx izinleri

```sh
touch private.txt
chmod 640 private.txt
stat -c '%A %a %U:%G %n' private.txt
```

- 4 = read, 2 = write, 1 = execute.
- 640 = sahibine rw, gruba r, diğerlerine izin yok.
- Dizinlerde execute biti, dizine geçiş/arama hakkıyla ilişkilidir; dosya çalıştırmakla aynı anlama gelmez.

`chmod 755` her dosya için doğru seçim değildir. Gizli bilgi içeren dosyalar daha kısıtlı olmalıdır.

## umask, setuid ve sticky bit

```sh
umask
mkdir shared
chmod 1770 shared
stat -c '%A %a %n' shared
```

Umask yeni dosya/dizinlerde varsayılan izinlerden hangi bitlerin çıkarılacağını belirler. Sticky bit, ortak yazılabilir dizinlerde kullanıcıların başkasının dosyasını gelişigüzel silmesini sınırlar. Setuid/setgid özel anlamlar taşır; gelişigüzel etkinleştirilmemelidir.

## ACL ve capabilities

Klasik izinler sahip/grup/diğer üçlüsüdür. POSIX ACL daha ayrıntılı erişim listesi sağlayabilir. Linux capabilities ise bazı yönetici yetkilerini daha küçük parçalara ayırır. Bunları yalnızca laboratuvar dosyalarında incele:

```sh
getfacl private.txt
getcap -r /usr/bin 2>/dev/null | head
```

Komut yoksa dağıtım paketini resmî kaynaklardan araştır; sırf örneği çalıştırmak için rastgele kurulum yapma.

## Uygulama

1. `private.txt` oluştur ve 600 izin ver.
2. Ayrı bir test kullanıcısı oluşturduğun VM'de grup erişimini dene.
3. Hard link ve sembolik link oluştur; inode ve hedef davranışını karşılaştır.
4. ACL desteği olan bir dosya sisteminde bir kullanıcıya salt okuma izni ver.
5. Erişimi doğrula ve tüm değişiklikleri geri al.

**Sınav sorusu:** Bir dosyada execute izni olması, kullanıcının o dosyanın bulunduğu dizine erişebileceği anlamına gelir mi? Neden?
