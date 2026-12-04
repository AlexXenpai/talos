"""TALOS Otonom Araç Sensör Verisi Analizi (3. Hafta Tekrar Uygulaması)."""

from pathlib import Path
import numpy as np
import pandas as pd

KRITIK_MESAFE_M = 5.0
UYARI_MESAFE_M = 12.0


class SensorKaydi:
    """Tek bir zaman anındaki otonom araç sensör ölçümünü temsil eder."""

    def __init__(self, zaman_sn: int, hiz_kmh: float, engel_mesafesi_m: float, sensor_tipi: str):
        self.zaman_sn = int(zaman_sn)
        self.hiz_kmh = float(hiz_kmh)
        self.engel_mesafesi_m = float(engel_mesafesi_m)
        self.sensor_tipi = str(sensor_tipi)

    def ozet_metni(self) -> str:
        """Kaydın okunabilir tek satırlık özetini döndürür."""
        return (
            f"t={self.zaman_sn} sn | Hız: {self.hiz_kmh:.1f} km/s | "
            f"Engel: {self.engel_mesafesi_m:.2f} m | Sensör: {self.sensor_tipi}"
        )


def csv_verisi_yukle(dosya_yolu: Path) -> tuple[pd.DataFrame, int]:
    """Pandas ile CSV dosyasını okur ve eksik sensör kayıtlarını temizler."""
    ham_df = pd.read_csv(dosya_yolu)
    temiz_df = ham_df.dropna(subset=["hiz_kmh", "engel_mesafesi_m"]).reset_index(drop=True)
    eksik_sayisi = len(ham_df) - len(temiz_df)
    return temiz_df, eksik_sayisi


def risk_seviyesi_belirle(en_yakin_engel_m: float) -> str:
    """En yakın engel mesafesine göre otonom sürüş güvenlik durumunu belirler."""
    if en_yakin_engel_m < KRITIK_MESAFE_M:
        return "KRİTİK (Acil Fren Gerekli!)"
    if en_yakin_engel_m < UYARI_MESAFE_M:
        return "DİKKAT (Hız Azaltılmalı)"
    return "GÜVENLİ (Normal Seyir)"


def metrikleri_hesapla(hizlar: np.ndarray, mesafeler: np.ndarray) -> dict[str, float | int]:
    """NumPy dizileri üzerinden hız ve engel mesafesi istatistiklerini hesaplar."""
    return {
        "ortalama_hiz": float(np.mean(hizlar)),
        "maks_hiz": float(np.max(hizlar)),
        "hiz_std": float(np.std(hizlar)),
        "ortalama_engel": float(np.mean(mesafeler)),
        "en_yakin_engel": float(np.min(mesafeler)),
        "en_yakin_indeks": int(np.argmin(mesafeler)),
        "kritik_an_sayisi": int(np.sum(mesafeler < KRITIK_MESAFE_M)),
    }


class OtonomSensorAnalizcisi:
    """Pandas ve NumPy kullanarak araç sensör verilerini analiz eden sınıf."""

    def __init__(self, arac_adi: str, csv_yolu: Path):
        self.arac_adi = arac_adi
        self.csv_yolu = csv_yolu
        self.veri_df, self.eksik_kayit_sayisi = csv_verisi_yukle(csv_yolu)

    def analiz_et(self) -> tuple[dict[str, float | int], SensorKaydi]:
        """Temizlenmiş veriyi NumPy dizilerine çevirip analiz sonucunu döndürür."""
        hiz_dizisi = self.veri_df["hiz_kmh"].to_numpy(dtype=float)
        engel_dizisi = self.veri_df["engel_mesafesi_m"].to_numpy(dtype=float)
        sonuclar = metrikleri_hesapla(hiz_dizisi, engel_dizisi)

        satir = self.veri_df.iloc[sonuclar["en_yakin_indeks"]]
        en_yakin_kayit = SensorKaydi(
            satir["zaman_sn"], satir["hiz_kmh"], satir["engel_mesafesi_m"], satir["sensor_tipi"]
        )
        return sonuclar, en_yakin_kayit


def raporu_yazdir(analizci: OtonomSensorAnalizcisi, sonuclar: dict, en_yakin: SensorKaydi) -> None:
    """Hesaplanan tüm sensör analizi metriklerini düzenli biçimde ekrana yazar."""
    durum = risk_seviyesi_belirle(sonuclar["en_yakin_engel"])
    print(f"\n=== {analizci.arac_adi} OTONOM ARAÇ SENSÖR ANALİZ RAPORU ===")
    print(f"Veri Kaynağı         : {analizci.csv_yolu.name}")
    print(f"Geçerli Kayıt Sayısı : {len(analizci.veri_df)} (Temizlenen Eksik: {analizci.eksik_kayit_sayisi})")
    print("-" * 58)
    print(f"Ortalama Hız         : {sonuclar['ortalama_hiz']:.2f} km/s (Std: {sonuclar['hiz_std']:.2f})")
    print(f"Maksimum Hız         : {sonuclar['maks_hiz']:.2f} km/s")
    print(f"Ortalama Engel Mes.  : {sonuclar['ortalama_engel']:.2f} m")
    print(f"En Yakın Engel       : {sonuclar['en_yakin_engel']:.2f} m")
    print(f"En Yakın Engel Anı   : {en_yakin.ozet_metni()}")
    print(f"Kritik (<{KRITIK_MESAFE_M:.0f}m) Ölçüm   : {sonuclar['kritik_an_sayisi']} adet")
    print(f"Genel Güvenlik Durumu: {durum}")
    print("=" * 58)


def main() -> None:
    """Uygulamanın başlangıç noktası."""
    veri_dosyasi = Path(__file__).resolve().parent / "sensor_verisi.csv"
    analizci = OtonomSensorAnalizcisi("TALOS-1", veri_dosyasi)
    sonuclar, en_yakin_kayit = analizci.analiz_et()
    raporu_yazdir(analizci, sonuclar, en_yakin_kayit)


if __name__ == "__main__":
    main()
