# TALOS Otonom Araç Sensör Verisi Analizi

**Geliştirici:** Ali İhsan Dağaşan  
**Topluluk:** Bursa Uludağ Üniversitesi Yapay Zeka Topluluğu (UÜYZT) — TALOS Otonom Araç Takımı  
**Kapsam:** TALOSLU OLMAK — 3. Hafta Tekrar Uygulaması (Python + NumPy + Pandas)  

---

## 1. Proje Hakkında

Bu uygulama, ilk 2 haftada öğrenilen **Python (fonksiyonlar, sınıflar/OOP, veri yapıları)**, **Pandas** ve **NumPy** bilgilerini bir arada kullanan otonom araç temalı bir sensör verisi analiz aracıdır.

Uygulama, **TALOS-1** otonom aracının 15 saniyelik test sürüşüne ait CSV telemetri dosyasını (`sensor_verisi.csv`) Pandas ile okur, eksik sensör ölçümlerini temizler ve NumPy ile hız ile engel mesafesi istatistiklerini (ortalama hız, standart sapma, ortalama engel mesafesi ve en yakın engel) hesaplayarak sürüş güvenlik raporunu üretir.

### Karşılanan Gereksinimler
- **Konu:** Otonom araç sensör verisi analizi (`hiz_kmh`, `engel_mesafesi_m`, `serit_sapma_m`, `sensor_tipi`).
- **Pandas:** `pd.read_csv()` ile CSV okuma, `dropna()` ile eksik sensör verisi temizleme, `iloc` ve `to_numpy()` dönüşümü.
- **NumPy:** `np.mean()`, `np.min()`, `np.argmin()`, `np.max()`, `np.std()` ve `np.sum()` ile istatistik ve en yakın engel hesabı.
- **OOP ve Modüler Yapı:** 2 sınıf (`SensorKaydi`, `OtonomSensorAnalizcisi`) ve 5 modüler fonksiyon (`csv_verisi_yukle`, `risk_seviyesi_belirle`, `metrikleri_hesapla`, `raporu_yazdir`, `main`).

---

## 2. Akış Şeması (Flowchart: Giriş → İşlem → Çıkış)

### 2.1. Mermaid Akış Şeması

```mermaid
flowchart TD
    Start(["BAŞLA: python sensor_analizi.py"]) --> Input[/"GİRİŞ: sensor_verisi.csv Dosyasını Pandas ile Oku (pd.read_csv)"/]
    Input --> Clean["İŞLEM: csv_verisi_yukle()<br/>Eksik hız veya engel satırlarını dropna() ile temizle"]
    Clean --> ToNumPy["İŞLEM: OtonomSensorAnalizcisi.analiz_et()<br/>Hız ve engel sütunlarını NumPy dizilerine çevir"]
    ToNumPy --> Calc["İŞLEM: metrikleri_hesapla()<br/>np.mean, np.max, np.std, np.min ve np.argmin hesapla"]
    Calc --> Record["İŞLEM: En yakın engel satırından SensorKaydi nesnesi oluştur"]
    Record --> Risk{"KARAR: risk_seviyesi_belirle()<br/>En Yakın Engel Mesafesi?"}
    Risk -- "< 5.0 m" --> Crit["KRİTİK (Acil Fren Gerekli!)"]
    Risk -- "5.0 m – 12.0 m" --> Warn["DİKKAT (Hız Azaltılmalı)"]
    Risk -- ">= 12.0 m" --> Safe["GÜVENLİ (Normal Seyir)"]
    Crit --> Out[/"ÇIKIŞ: raporu_yazdir() ile Analiz Raporunu Terminale Yazdır"/]
    Warn --> Out
    Safe --> Out
    Out --> EndNode(["BİTİR"])
```

### 2.2. Metin Tabanlı (ASCII) Akış Şeması

```text
                ([ BAŞLA: sensor_analizi.py ])
                              │
                              ▼
       [/ GİRİŞ: Pandas ile sensor_verisi.csv Okunur /]
                              │
                              ▼
      [ İŞLEM: Eksik Sensör Ölçümleri Temizlenir (dropna) ]
                              │
                              ▼
   [ İŞLEM: NumPy ile Ortalama Hız, Ortalama Engel ve En Yakın Engel Bulunur ]
                              │
                              ▼
        ◆ KARAR: En Yakın Engel Mesafesi Risk Eşiği ◆
         ├─ < 5.0 m   ──► KRİTİK (Acil Fren Gerekli!)
         ├─ < 12.0 m  ──► DİKKAT (Hız Azaltılmalı)
         └─ >= 12.0 m ──► GÜVENLİ (Normal Seyir)
                              │
                              ▼
        [/ ÇIKIŞ: Detaylı Sensör Analiz Raporu Yazdırılır /]
                              │
                              ▼
                         ([ BİTİR ])
```

---

## 3. Kodun Mantığı

- **`SensorKaydi` Sınıfı:** Tek bir zaman adımındaki sensör verisini (`zaman_sn`, `hiz_kmh`, `engel_mesafesi_m`, `sensor_tipi`) nesne olarak tutar ve `ozet_metni()` metoduyla okunabilir bir özet üretir.
- **`OtonomSensorAnalizcisi` Sınıfı:** CSV dosyasını yükleyip temizler, sütunları NumPy dizilerine dönüştürerek `analiz_et()` metodu ile tüm metrikleri ve en yakın engelin görüldüğü `SensorKaydi` nesnesini döndürür.
- **`csv_verisi_yukle(dosya_yolu)`:** Pandas `read_csv` ile veriyi alır; sensör kopmasından kaynaklanan boş (`NaN`) kayıtları ayıklar.
- **`metrikleri_hesapla(hizlar, mesafeler)`:** NumPy fonksiyonları ile ortalama hızı, maksimum hızı, hız standart sapmasını, ortalama engel mesafesini, en yakın engeli (`np.min`), en yakın engelin indeksini (`np.argmin`) ve kritik mesafe altındaki kayıt sayısını hesaplar.
- **`risk_seviyesi_belirle(en_yakin_engel_m)`:** En yakın engel mesafesini `5.0 m` (kritik) ve `12.0 m` (uyarı) eşikleriyle karşılaştırarak sürüş güvenlik durumunu belirler.
- **`raporu_yazdir(...)`:** Tüm analiz çıktısını terminalde düzenli bir rapor formatında gösterir.

---

## 4. Kurulum ve Çalıştırma

```bash
pip install -r requirements.txt
python sensor_analizi.py
```

### Örnek Terminal Çıktısı

```text
=== TALOS-1 OTONOM ARAÇ SENSÖR ANALİZ RAPORU ===
Veri Kaynağı         : sensor_verisi.csv
Geçerli Kayıt Sayısı : 14 (Temizlenen Eksik: 1)
----------------------------------------------------------
Ortalama Hız         : 31.21 km/s (Std: 10.53)
Maksimum Hız         : 44.80 km/s
Ortalama Engel Mes.  : 17.05 m
En Yakın Engel       : 2.40 m
En Yakın Engel Anı   : t=10 sn | Hız: 12.4 km/s | Engel: 2.40 m | Sensör: Ultrasonik+LiDAR
Kritik (<5m) Ölçüm   : 2 adet
Genel Güvenlik Durumu: KRİTİK (Acil Fren Gerekli!)
==========================================================
```

---

## 5. Dosya Yapısı

- [`sensor_verisi.csv`](sensor_verisi.csv) — 15 saniyelik örnek otonom araç sensör veri seti (1 adet eksik ölçüm içerir)
- [`sensor_analizi.py`](sensor_analizi.py) — Pandas + NumPy tabanlı ana analiz uygulaması
- [`requirements.txt`](requirements.txt) — Gerekli Python kütüphaneleri (`numpy`, `pandas`)
- [`README.md`](README.md) — Proje dokümantasyonu ve akış şeması
