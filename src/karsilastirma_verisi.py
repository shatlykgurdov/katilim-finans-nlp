import re
import pandas as pd


def metni_normalize_et(metin: str) -> str:
    if not metin:
        return ""

    metin = str(metin).lower()

    ceviriler = {
        "ı": "i",
        "ğ": "g",
        "ü": "u",
        "ş": "s",
        "ö": "o",
        "ç": "c"
    }

    for eski, yeni in ceviriler.items():
        metin = metin.replace(eski, yeni)

    metin = re.sub(r"\s+", " ", metin)
    return metin.strip()


def karsilastirmaya_uygun_mu(satir) -> bool:
    """
    Gerçek kampanya/ürün karşılaştırmasına uygun kayıtları seçer.
    Genel bilgi, form, sigorta, yatırımcı ilişkileri gibi sayfaları çıkarır.
    """

    baslik = metni_normalize_et(satir.get("kampanya_basligi", ""))
    link = metni_normalize_et(satir.get("link_metni", ""))
    url = metni_normalize_et(satir.get("kampanya_url", ""))
    metin = metni_normalize_et(satir.get("kampanya_metni", ""))

    kontrol = f"{baslik} {link} {url}"

    olumsuz_kelimeler = [
        "yatirimci iliskileri",
        "harcama itiraz",
        "form",
        "faydali bilgiler",
        "dijital ekstre",
        "sigortasi",
        "sigorta",
        "findeks",
        "sube",
        "iletisim",
        "hakkimizda",
        "kariyer"
    ]

    if any(kelime in kontrol for kelime in olumsuz_kelimeler):
        return False

    genel_sayfa_kelimeleri = [
        "kartlar",
        "banka kartlari",
        "kredi kartlari",
        "finansmanlar",
        "yatirim"
    ]

    # Başlık sadece genel kategori sayfasıysa çıkar
    if baslik in genel_sayfa_kelimeleri:
        return False

    bilgi_sayisi = satir.get("bilgi_sayisi", 0)

    try:
        bilgi_sayisi = int(bilgi_sayisi)
    except Exception:
        bilgi_sayisi = 0

    # Finansal bilgi varsa güçlü aday
    if bilgi_sayisi >= 1:
        return True

    # Kampanya kelimesi varsa ve metinde finansal/avantaj kelimesi varsa tut
    kampanya_isareti = any(kelime in kontrol for kelime in [
        "kampanya",
        "kampanyalar",
        "alisveris",
        "puan",
        "odul",
        "indirim"
    ])

    finansal_isaret = any(kelime in metin for kelime in [
        "tl",
        "vade",
        "kar payi",
        "kâr payi",
        "taksit",
        "puan",
        "indirim",
        "odul",
        "ödül",
        "masraf",
        "ucret",
        "ücret"
    ])

    if kampanya_isareti and finansal_isaret:
        return True

    return False


def karsilastirma_verisi_olustur(girdi_dosyasi: str, cikti_csv: str, cikti_excel: str):
    df = pd.read_csv(girdi_dosyasi)

    print("Final veri seti okundu.")
    print("Kayıt sayısı:", len(df))

    if "bilgi_sayisi" not in df.columns:
        bilgi_sutunlari = [
            "kar_payi_orani",
            "vade_ay",
            "finansman_tutari_tl",
            "odul_miktari_tl"
        ]
        df["bilgi_sayisi"] = df[bilgi_sutunlari].notna().sum(axis=1)

    df["karsilastirmaya_uygun_mu"] = df.apply(karsilastirmaya_uygun_mu, axis=1)

    karsilastirma_df = df[df["karsilastirmaya_uygun_mu"] == True].copy()

    # Çok zayıf tekrarları temizle
    karsilastirma_df = karsilastirma_df.drop_duplicates(subset=["kampanya_url"]).copy()

    karsilastirma_df.to_csv(cikti_csv, index=False, encoding="utf-8-sig")
    karsilastirma_df.to_excel(cikti_excel, index=False)

    print("\nKarşılaştırma veri seti oluşturuldu.")
    print("CSV:", cikti_csv)
    print("Excel:", cikti_excel)
    print("Karşılaştırmaya uygun kayıt sayısı:", len(karsilastirma_df))

    print("\nKampanya türü dağılımı:")
    print(karsilastirma_df["kampanya_turu"].value_counts())

    print("\nFinansal bilgi doluluk durumu:")
    print("Kâr payı oranı bulunan:", karsilastirma_df["kar_payi_orani"].notna().sum())
    print("Vade bulunan:", karsilastirma_df["vade_ay"].notna().sum())
    print("Finansman tutarı bulunan:", karsilastirma_df["finansman_tutari_tl"].notna().sum())
    print("Ödül miktarı bulunan:", karsilastirma_df["odul_miktari_tl"].notna().sum())
    print("Masraf bilgisi bulunan:", (karsilastirma_df["masraf_durumu"] != "Belirtilmemiş").sum())
    print("Kampanya bitiş tarihi bulunan:", (karsilastirma_df["kampanya_bitis_tarihi"] != "Belirtilmemiş").sum())

    print("\nİlk 20 karşılaştırma kaydı:")
    print(
        karsilastirma_df[
            [
                "banka_adi",
                "kampanya_basligi",
                "kampanya_turu",
                "kar_payi_orani",
                "vade_ay",
                "finansman_tutari_tl",
                "odul_miktari_tl",
                "masraf_durumu",
                "kampanya_bitis_tarihi",
                "bilgi_sayisi"
            ]
        ].head(20).to_string()
    )