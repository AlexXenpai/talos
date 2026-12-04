# Bankamatik (ATM) Hesap ve İşlem Yönetim Sistemi

**Geliştirici:** Ali İhsan Dağaşan  
**Kapsam:** TALOSLU OLMAK — 1. Hafta (Python Giriş) Alternatif Proje Görevi  
**Uygulama Boyutu:** 99 Satır (50–100 satır kuralına tam uyumlu)  

---

## 1. Proje Tanıtımı
Bu proje, 1. Hafta föyündeki hazır proje örneklerinden biri olan **Bankamatik (ATM) Sistemini** nesne yönelimli programlama (`Hesap` ve `Bankamatik` sınıfları) ve 5 modüler fonksiyon (`tutar_dogrula`, `para_yatir`, `para_cek`, `islem_sil`, `bakiye_ve_gecmis_goster`) kullanarak gerçekleyen konsol uygulamasıdır.

---

## 2. Zorunlu Akış Şeması (Flowchart: Giriş → İşlem → Çıkış)

```mermaid
flowchart TD
    Start(["BAŞLA: ATM Sistemini Başlat"]) --> Init["İŞLEM: Bankamatik ve Hesap Nesnelerini Oluştur"]
    Init --> PinInput[/"GİRİŞ: Kullanıcıdan 4 Haneli Şifre Al (input)"/]
    PinInput --> PinCheck{"KARAR: kimlik_kontrol()<br/>Hesap Aktif ve Şifre Doğru mu?"}
    PinCheck -- "HAYIR" --> PinFail[/"ÇIKIŞ: 'Hatalı şifre!' Uyarısı Göster"/]
    PinFail --> EndNode(["BİTİR"])

    PinCheck -- "EVET" --> Menu[/"GİRİŞ: Menü Seçimi Al<br/>[1]Bakiye/Geçmiş [2]Yatır [3]Çek [4]Kayıt Sil [0]Çıkış"/]
    Menu --> Choice{"KARAR: Seçim Nedir?"}
    Choice -- "0 (Çıkış)" --> OutExit[/"ÇIKIŞ: 'İyi günler' Yazdır"/]
    OutExit --> EndNode

    Choice -- "1 (Görüntüle)" --> ProcShow["İŞLEM: bakiye_ve_gecmis_goster()"]
    ProcShow --> OutShow[/"ÇIKIŞ: Bakiye ve İşlem Geçmişini Yazdır"/]
    OutShow --> Menu

    Choice -- "2 veya 3 (Yatır/Çek)" --> InAmount[/"GİRİŞ: Tutar (TL) Al"/]
    InAmount --> ValAmount{"KARAR: tutar_dogrula()<br/>Tutar Sayısal ve Limit İçi mi?"}
    ValAmount -- "HAYIR" --> OutValErr[/"ÇIKIŞ: Doğrulama Hatası Yazdır"/]
    ValAmount -- "EVET" --> ProcTx["İŞLEM: para_yatir() veya para_cek()<br/>(Çekmede bakiye yeterli mi kontrol et)"]
    ProcTx --> OutTx[/"ÇIKIŞ: Güncel Bakiyeyi Yazdır"/]
    OutValErr --> Menu
    OutTx --> Menu

    Choice -- "4 (Kayıt Sil)" --> InDel[/"GİRİŞ: Silinecek İşlem ID Al"/]
    InDel --> ProcDel["İŞLEM: islem_sil() ile Geçmişten Kaydı Kaldır"]
    ProcDel --> OutDel[/"ÇIKIŞ: Silme Sonucunu Yazdır"/]
    OutDel --> Menu
```

---

## 3. Kodun Mantığını Açıklama
- **Sınıflar Neden Böyle Tasarlandı?** `Hesap` sınıfı müşterinin hesap numarası (`int`), adı (`str`), şifresi (`str`), bakiyesi (`float`), aktiflik durumu (`bool`), işlem geçmişi (`list` içinde `dict`) ve kullanılan işlem türlerini (`set`) tutar. `Bankamatik` sınıfı ise şube bilgisi, günlük çekim limiti ve işlem sayacını yönetir.
- **Fonksiyonlar Hangi Amaçla Yazıldı?** `tutar_dogrula` hatalı/negatif girişleri filtreler; `para_yatir` bakiye artırır; `para_cek` bakiye ve limit denetimiyle para çeker; `islem_sil` geçmiş kaydını temizler; `bakiye_ve_gecmis_goster` raporlama yapar.
- **Koşullar Nasıl Çalışıyor?** İlk olarak `hesap.aktif and (hesap.sifre == girilen_sifre)` ile iç içe yetki kontrolü yapılır, ardından menü ve limit kontrolleri `if-elif-else` bloklarıyla yürütülür.

```bash
python bankamatik.py
```
