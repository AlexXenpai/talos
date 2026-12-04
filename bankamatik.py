# TALOS 1. Hafta Alternatif Mini Proje: Bankamatik (ATM) Yönetim Sistemi
# Hazırlayan: Ali İhsan Dağaşan | Mimari: 2 Sınıf (Hesap, Bankamatik) ve 5 Fonksiyon

ISLEM_TURLERI = ("Yatırma", "Çekme", "Başlangıç")  # Değiştirilemez (tuple) işlem türleri

class Hesap:
    # 1. Sınıf: Kullanıcı hesap bilgilerini, bakiyeyi ve işlem geçmişini tutar
    def __init__(self, hesap_no, sahip_adi, sifre, baslangic_bakiye):
        self.hesap_no, self.sahip_adi = int(hesap_no), str(sahip_adi)
        self.sifre, self.bakiye = str(sifre), float(baslangic_bakiye)
        self.aktif = True                                    # bool: Hesap durumu
        self.gecmis = []                                     # list: İşlem sözlükleri (dict)
        self.kullanilan_turler = {"Başlangıç"}               # set: Benzersiz işlem türleri

    def kayit_ekle(self, islem_id, tur, tutar):
        self.gecmis.append({"id": islem_id, "tur": tur, "tutar": round(tutar, 2)})
        self.kullanilan_turler.add(tur)

    def durum_metni(self):
        return f"Hesap #{self.hesap_no} ({self.sahip_adi}) | Bakiye: {self.bakiye:.2f} TL"

class Bankamatik:
    # 2. Sınıf: ATM günlük limitini ve işlem sayacını yöneten sınıf
    def __init__(self, sube_adi, gunluk_limit=10000.0):
        self.sube_adi = str(sube_adi)
        self.gunluk_limit = float(gunluk_limit)
        self.islem_sayaci = 1

    def kimlik_kontrol(self, hesap, girilen_sifre):
        return hesap.aktif and (hesap.sifre == girilen_sifre)

def tutar_dogrula(tutar_metni, maksimum_limit):
    # 1. Fonksiyon (Doğrulama): Girilen tutarın sayısal ve limit dahilinde olduğunu doğrular
    if not tutar_metni.replace(".", "", 1).isdigit():
        return False, "Hata: Lütfen geçerli bir pozitif sayısal tutar giriniz!"
    tutar = float(tutar_metni)
    if tutar <= 0:
        return False, "Hata: İşlem tutarı 0'dan büyük olmalıdır!"
    if tutar > maksimum_limit:
        return False, f"Hata: Tek seferde en fazla {maksimum_limit} TL işlem yapılabilir!"
    return True, tutar

def para_yatir(atm, hesap, tutar_metni):
    # 2. Fonksiyon (Veri Ekleme / Yatırma): Doğrulanan tutarı bakiyeye ekler ve kaydeder
    gecerli, sonuc = tutar_dogrula(tutar_metni, atm.gunluk_limit * 2)
    if not gecerli:
        return sonuc
    hesap.bakiye += sonuc
    hesap.kayit_ekle(atm.islem_sayaci, ISLEM_TURLERI[0], sonuc)
    atm.islem_sayaci += 1
    return f"Yatırıldı: +{sonuc:.2f} TL | Yeni Bakiye: {hesap.bakiye:.2f} TL"

def para_cek(atm, hesap, tutar_metni):
    # 3. Fonksiyon (Veri Güncelleme / Çekme): Bakiye ve limit kontrolüyle para çeker
    gecerli, sonuc = tutar_dogrula(tutar_metni, atm.gunluk_limit)
    if not gecerli:
        return sonuc
    if sonuc > hesap.bakiye:
        return f"Yetersiz Bakiye! Mevcut bakiyeniz: {hesap.bakiye:.2f} TL"
    hesap.bakiye -= sonuc
    hesap.kayit_ekle(atm.islem_sayaci, ISLEM_TURLERI[1], sonuc)
    atm.islem_sayaci += 1
    return f"Çekildi: -{sonuc:.2f} TL | Kalan Bakiye: {hesap.bakiye:.2f} TL"

def islem_sil(hesap, islem_id):
    # 4. Fonksiyon (Veri Silme): İşlem geçmişinden belirtilen ID'li log kaydını siler
    for kayit in hesap.gecmis:
        if kayit["id"] == islem_id:
            hesap.gecmis.remove(kayit)
            return f"Kayıt Silindi: #{islem_id} ({kayit['tur']} - {kayit['tutar']} TL)"
    return f"Uyarı: #{islem_id} numaralı işlem kaydı bulunamadı!"

def bakiye_ve_gecmis_goster(atm, hesap):
    # 5. Fonksiyon (Veri Görüntüleme): Hesap özetini ve işlem geçmişini ekrana yazdırır
    print(f"\n=== {atm.sube_adi} | {hesap.durum_metni()} | Türler: {hesap.kullanilan_turler} ===")
    for k in hesap.gecmis:
        print(f"  İşlem #{k['id']} -> {k['tur']}: {k['tutar']:.2f} TL")

if __name__ == "__main__":
    atm = Bankamatik("TALOS Kampüs ATM")
    musteri = Hesap(1001, "Ali İhsan Dağaşan", "1923", 2500.0)
    if atm.kimlik_kontrol(musteri, input("4 Haneli Şifreniz (Varsayılan 1923): ").strip() or "1923"):
        while True:
            secim = input("\n[1]Bakiye/Geçmiş [2]Para Yatır [3]Para Çek [4]Kayıt Sil [0]Çıkış: ").strip()
            if secim == "0":
                print("Kartınızı almayı unutmayınız. İyi günler!")
                break
            elif secim == "1":
                bakiye_ve_gecmis_goster(atm, musteri)
            elif secim in ("2", "3"):
                tutar = input("Tutar (TL): ")
                print(para_yatir(atm, musteri, tutar) if secim == "2" else para_cek(atm, musteri, tutar))
            elif secim == "4":
                print(islem_sil(musteri, int(input("Silinecek İşlem ID: ") or "0")))
            else:
                continue
    else:
        print("Hatalı şifre! Güvenlik nedeniyle oturum kapatıldı.")
