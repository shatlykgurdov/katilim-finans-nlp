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
        "ç": "c",
        "â": "a",
        "î": "i",
        "û": "u"
    }

    for eski, yeni in ceviriler.items():
        metin = metin.replace(eski, yeni)

    metin = re.sub(r"\s+", " ", metin)
    return metin.strip()


def kampanya_kalite_puani_hesapla(satir) -> int:
    """
    Her sayfanın gerçek kampanya/ürün sayfası olup olmadığını puanlar.
    """

    baslik = metni_normalize_et(satir.get("kampanya_basligi", ""))
    link_metni = metni_normalize_et(satir.get("link_metni", ""))
    url = metni_normalize_et(satir.get("kampanya_url", ""))
    metin = metni_normalize_et(satir.get("kampanya_metni", ""))

    kontrol_metni = f"{baslik} {link_metni} {url}"

    puan = 0

    # Güçlü olumlu işaretler
    olumlu_kelimeler = [
        "kampanya",
        "finansman",
        "konut",
        "tasit",
        "arac",
        "ihtiyac",
        "kart",
        "kredi-kart",
        "bankkart",
        "puan",
        "alisveris",
        "yatirim",
        "fon",
        "altin",
        "doviz",
        "katilim"
    ]

    for kelime in olumlu_kelimeler:
        if kelime in kontrol_metni:
            puan += 2
            break

    # Metin içinde finansal bilgi varsa ek puan
    finansal_kelimeler = [
        "kar payi",
        "kâr payi",
        "vade",
        "taksit",
        "tl",
        "odul",
        "ödül",
        "puan",
        "masraf",
        "ucret",
        "ücret"
    ]

    for kelime in finansal_kelimeler:
        if kelime in metin:
            puan += 1
            break

    # Metin yeterince uzunsa
    if len(metin) >= 1000:
        puan += 1

    # Güçlü olumsuz işaretler
    olumsuz_kelimeler = [
        "yatirimci iliskileri",
        "yatirimci-iliskileri",
        "harcama itiraz formu",
        "form",
        "faydali bilgiler",
        "faydali-bilgiler",
        "iletisim",
        "sube",
        "hakkimizda",
        "insan kaynaklari",
        "kariyer"
    ]

    for kelime in olumsuz_kelimeler:
        if kelime in kontrol_metni:
            puan -= 4
            break

    return puan


def final_veri_seti_olustur(girdi_dosyasi: str, cikti_dosyasi: str):
    df = pd.read_csv(girdi_dosyasi)

    print("İşlenmiş kayıt sayısı:", len(df))

    df["kalite_puani"] = df.apply(kampanya_kalite_puani_hesapla, axis=1)

    # Çok düşük kaliteli sayfaları çıkar
    df = df[df["kalite_puani"] >= 2].copy()

    # Aşırı yüksek ve muhtemelen yanlış kâr payı oranlarını boşalt
    # Aylık kâr payı oranları için 15 üstünü şüpheli kabul ediyoruz.
    df.loc[df["kar_payi_orani"] > 15, "kar_payi_orani"] = None

    # Tamamen bilgi içermeyen zayıf satırları çıkar
    bilgi_sutunlari = [
        "kar_payi_orani",
        "vade_ay",
        "finansman_tutari_tl",
        "odul_miktari_tl"
    ]

    df["bilgi_sayisi"] = df[bilgi_sutunlari].notna().sum(axis=1)

    # Kart/yatırım sayfalarında finansman bilgisi olmayabilir, onları tamamen silmiyoruz.
    df.to_csv(cikti_dosyasi, index=False, encoding="utf-8-sig")

    print("Final kayıt sayısı:", len(df))
    print("Dosya oluşturuldu:", cikti_dosyasi)

    print("\nKampanya türü dağılımı:")
    print(df["kampanya_turu"].value_counts())

    print("\nFinansal bilgi doluluk durumu:")
    print("Kâr payı oranı bulunan:", df["kar_payi_orani"].notna().sum())
    print("Vade bulunan:", df["vade_ay"].notna().sum())
    print("Finansman tutarı bulunan:", df["finansman_tutari_tl"].notna().sum())
    print("Ödül miktarı bulunan:", df["odul_miktari_tl"].notna().sum())
    print("Masraf bilgisi bulunan:", (df["masraf_durumu"] != "Belirtilmemiş").sum())
    print("Kampanya bitiş tarihi bulunan:", (df["kampanya_bitis_tarihi"] != "Belirtilmemiş").sum())

    print("\nİlk 20 final kayıt:")
    print(
        df[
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
                "kalite_puani",
                "bilgi_sayisi"
            ]
        ].head(20).to_string()
    )