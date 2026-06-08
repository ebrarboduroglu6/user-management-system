# Python ile Dosya Tabanlı Kullanıcı Yönetim Sistemi

Bu proje, Python programlama dili kullanılarak geliştirilmiş, konsol (terminal) üzerinden çalışan bir kullanıcı yönetim simülasyonudur. Projede veriler herhangi bir harici veritabanı yerine, kalıcı olarak bir metin dosyasında (`kullanicilar.txt`) saklanır.

## 🚀 Özellikler

* **Kullanıcı Ekleme:** Yeni kullanıcı adları sisteme kaydedilir. Boş giriş engellenir ve mükerrer (aynı isimde) kayıt kontrolü yapılır.
* **Kullanıcı Listeleme:** Kayıtlı tüm kullanıcılar numaralandırılmış bir liste halinde terminalde gösterilir.
* **Kullanıcı Silme:** Listeden seçilen kullanıcı numarasına göre ilgili kayıt dosyadan güvenli bir şekilde kaldırılır.
* **Hata Yönetimi:** Dosyanın ilk başta bulunamaması durumu (`FileNotFoundError`) ve geçersiz menü/numara seçimleri (örn. harf girilmesi) try-except blokları ve mantıksal kontrollerle yönetilir.

## 🛠️ Kullanılan Teknolojiler

* **Dil:** Python 3.x
* **Veri Depolama:** Built-in File I/O (Metin Dosyası İşlemleri)

## 💻 Kurulum ve Çalıştırma

Projeyi yerel bilgisayarınızda çalıştırmak için aşağıdaki adımları takip edebilirsiniz:

1. Bu depoyu klonlayın:
   ```bash
   git clone [https://github.com/](https://github.com/)[Kendi-GitHub-Kullanici-Adin]/[Repo-Adin].git
