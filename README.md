# TALOS Otonom Araç Takımı — Haftalık Projeler

**Geliştirici:** Ali İhsan Dağaşan  
**Topluluk:** Bursa Uludağ Üniversitesi Yapay Zeka Topluluğu (UÜYZT) — TALOS Otonom Araç Takımı  

---

## Repo Yapısı (Branch Mimarisi)

Bu ana repoda, **TALOSLU OLMAK** eğitim programı boyunca geliştirilen tüm haftalık projeler ayrı **branch (dal)**'ler altında düzenli şekilde tutulmaktadır. Her proje branch'ine geçtiğinizde ilgili haftanın kodlarını, veri dosyalarını ve kendi `README.md` dokümantasyonunu doğrudan kök dizinde bulabilirsiniz.

| Hafta | Branch Adı | Proje Açıklaması | Kullanılan Teknolojiler |
| :---: | :--- | :--- | :--- |
| **1. Hafta** | [`1.hafta-gorev-yoneticisi`](https://github.com/AlexXenpai/talos/tree/1.hafta-gorev-yoneticisi) | TALOS Görev Yönetim Sistemi (To-Do List — Ana Mini Proje) | Python, OOP (`class`), Fonksiyonlar |
| **1. Hafta** | [`1.hafta-bankamatik`](https://github.com/AlexXenpai/talos/tree/1.hafta-bankamatik) | Bankamatik / ATM Sistemi (Alternatif Mini Proje) | Python, OOP (`class`), Fonksiyonlar |
| **1. Hafta** | [`1.hafta-atolye`](https://github.com/AlexXenpai/talos/tree/1.hafta-atolye) | Şerit Sapması ve Direksiyon Karar Modülü (Atölye Çalışması) | Python, Modül Yapısı |
| **3. Hafta** | [`3.hafta-sensor-analizi`](https://github.com/AlexXenpai/talos/tree/3.hafta-sensor-analizi) | Otonom Araç Sensör Verisi Analizi (Tekrar Uygulaması) | Python, Pandas, NumPy, OOP |

---

## Bir Proje Branch'ine Geçiş

```bash
# Tüm branch'leri listele
git branch -a

# Örnek: 3. hafta projesine geç
git checkout 3.hafta-sensor-analizi
```

## Yeni Bir Haftanın Projesini Ekleme

```bash
git checkout main
git checkout -b 4.hafta-proje-adi
# Proje dosyalarını ve README.md'yi ekle
git add .
git commit -m "feat: 4. hafta projesi eklendi"
git push -u origin 4.hafta-proje-adi
```
