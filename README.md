# 1. Hafta Atölye — Şerit Sapması Karar Modülü

**Geliştirici:** Ali İhsan Dağaşan  
**Kapsam:** TALOSLU OLMAK — 1. Hafta Python Atölye Çalışması  

## Proje Hakkında
Otonom aracın şeritten sapma değerini alarak direksiyon yön kararını (`SOLA DİREKSİYON`, `SAĞA DİREKSİYON`, `ORTADA`) döndüren modüler Python atölye uygulamasıdır.

## Akış Şeması (Giriş → İşlem → Çıkış)

```mermaid
flowchart LR
    In[/"GİRİŞ: sapma değeri (main.py)"/] --> Check{"KARAR: serit_sapmasi(sapma)"}
    Check -- "> 20" --> Left[/"ÇIKIŞ: SOLA DİREKSİYON"/]
    Check -- "< -20" --> Right[/"ÇIKIŞ: SAĞA DİREKSİYON"/]
    Check -- "-20 ile 20 arası" --> Mid[/"ÇIKIŞ: ORTADA"/]
```

## Dosyalar ve Çalıştırma
- `serit.py`: `serit_sapmasi(sapma)` karar fonksiyonunu barındıran modül.
- `main.py`: `serit` modülünü içe aktararak örnek sapma değeriyle sonucu ekrana yazdırır.

```bash
python main.py
```
