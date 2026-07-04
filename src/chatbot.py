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

    return metin.strip()


def tl_formatla(deger):
    if pd.isna(deger):
        return "belirtilmemiş"

    return f"{deger:,.0f} TL".replace(",", ".")


def oran_formatla(deger):
    if pd.isna(deger):
        return "belirtilmemiş"

    return f"%{deger:.2f}"


def chatbot_cevapla(soru: str, df: pd.DataFrame):
    soru_norm = metni_normalize_et(soru)

    if df.empty:
        return "Veri setinde uygun kayıt bulunamadı."

    # En düşük kâr payı oranı
    if ("en dusuk" in soru_norm or "dusuk" in soru_norm) and (
        "kar payi" in soru_norm or "oran" in soru_norm
    ):
        temiz = df.dropna(subset=["kar_payi_orani"])

        if temiz.empty:
            return "Kâr payı oranı bilgisi bulunan kampanya yok."

        satir = temiz.loc[temiz["kar_payi_orani"].idxmin()]

        return (
            f"En düşük kâr payı oranı {satir['banka_adi']} tarafından sunulmaktadır. "
            f"Kampanya: {satir['kampanya_basligi']}. "
            f"Kâr payı oranı: {oran_formatla(satir['kar_payi_orani'])}."
        )

    # En uzun vade
    if ("en uzun" in soru_norm or "uzun vade" in soru_norm) and "vade" in soru_norm:
        temiz = df.dropna(subset=["vade_ay"])

        if temiz.empty:
            return "Vade bilgisi bulunan kampanya yok."

        satir = temiz.loc[temiz["vade_ay"].idxmax()]

        return (
            f"En uzun vade {satir['banka_adi']} tarafından sunulmaktadır. "
            f"Kampanya: {satir['kampanya_basligi']}. "
            f"Vade: {int(satir['vade_ay'])} ay."
        )

    # En yüksek ödül
    if ("en yuksek" in soru_norm or "yuksek" in soru_norm) and (
        "odul" in soru_norm or "avantaj" in soru_norm or "puan" in soru_norm
    ):
        temiz = df.dropna(subset=["odul_miktari_tl"])

        if temiz.empty:
            return "Ödül/avantaj miktarı bulunan kampanya yok."

        satir = temiz.loc[temiz["odul_miktari_tl"].idxmax()]

        return (
            f"En yüksek ödül/avantaj {satir['banka_adi']} tarafından sunulmaktadır. "
            f"Kampanya: {satir['kampanya_basligi']}. "
            f"Ödül miktarı: {tl_formatla(satir['odul_miktari_tl'])}."
        )

    # En yüksek finansman tutarı
    if ("en yuksek" in soru_norm or "yuksek" in soru_norm) and (
        "finansman tutari" in soru_norm or "limit" in soru_norm or "tutar" in soru_norm
    ):
        temiz = df.dropna(subset=["finansman_tutari_tl"])

        if temiz.empty:
            return "Finansman tutarı bilgisi bulunan kampanya yok."

        satir = temiz.loc[temiz["finansman_tutari_tl"].idxmax()]

        return (
            f"En yüksek finansman tutarı {satir['banka_adi']} tarafından sunulmaktadır. "
            f"Kampanya: {satir['kampanya_basligi']}. "
            f"Finansman tutarı: {tl_formatla(satir['finansman_tutari_tl'])}."
        )

    # Kampanya türü bazlı arama
    if "konut" in soru_norm:
        sonuc = df[df["kampanya_turu"].str.contains("Konut", na=False)]

        if sonuc.empty:
            return "Konut finansmanı kampanyası bulunamadı."

        return sonuc[
            [
                "banka_adi",
                "kampanya_basligi",
                "kar_payi_orani",
                "vade_ay",
                "finansman_tutari_tl",
                "kampanya_url"
            ]
        ].head(10)

    if "tasit" in soru_norm or "arac" in soru_norm:
        sonuc = df[df["kampanya_turu"].str.contains("Taşıt", na=False)]

        if sonuc.empty:
            return "Taşıt finansmanı kampanyası bulunamadı."

        return sonuc[
            [
                "banka_adi",
                "kampanya_basligi",
                "kar_payi_orani",
                "vade_ay",
                "finansman_tutari_tl",
                "kampanya_url"
            ]
        ].head(10)

    if "ihtiyac" in soru_norm:
        sonuc = df[df["kampanya_turu"].str.contains("İhtiyaç", na=False)]

        if sonuc.empty:
            return "İhtiyaç finansmanı kampanyası bulunamadı."

        return sonuc[
            [
                "banka_adi",
                "kampanya_basligi",
                "kar_payi_orani",
                "vade_ay",
                "finansman_tutari_tl",
                "kampanya_url"
            ]
        ].head(10)

    if "kart" in soru_norm:
        sonuc = df[df["kampanya_turu"].str.contains("Kart", na=False)]

        if sonuc.empty:
            return "Kart kampanyası bulunamadı."

        return sonuc[
            [
                "banka_adi",
                "kampanya_basligi",
                "odul_miktari_tl",
                "kampanya_bitis_tarihi",
                "kampanya_url"
            ]
        ].head(10)

    # Banka adına göre arama
    for banka in df["banka_adi"].dropna().unique():
        banka_norm = metni_normalize_et(banka)

        if banka_norm in soru_norm:
            sonuc = df[df["banka_adi"] == banka]

            return sonuc[
                [
                    "banka_adi",
                    "kampanya_basligi",
                    "kampanya_turu",
                    "kar_payi_orani",
                    "vade_ay",
                    "odul_miktari_tl",
                    "kampanya_url"
                ]
            ].head(10)

    return (
        "Bu soruya mevcut veri setiyle cevap veremedim. "
        "Şunları sorabilirsiniz: 'En düşük kâr payı hangi bankada?', "
        "'En uzun vade hangi bankada?', 'Konut kampanyalarını göster', "
        "'Kart kampanyalarını listele'."
    )