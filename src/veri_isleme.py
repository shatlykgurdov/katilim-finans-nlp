import pandas as pd

from src.bilgi_cikarimi import (
    kar_payi_orani_cikar,
    vade_cikar,
    finansman_tutari_cikar,
    odul_miktari_cikar,
    masraf_durumu_cikar,
    kampanya_bitis_tarihi_cikar
)


def kampanya_verisini_isle(girdi_dosyasi: str, cikti_csv: str, cikti_excel: str):
    df = pd.read_csv(girdi_dosyasi)

    print("Temiz veri okundu.")
    print("Kayıt sayısı:", len(df))

    df["kar_payi_orani"] = df["kampanya_metni"].apply(kar_payi_orani_cikar)
    df["vade_ay"] = df["kampanya_metni"].apply(vade_cikar)
    df["finansman_tutari_tl"] = df["kampanya_metni"].apply(finansman_tutari_cikar)
    df["odul_miktari_tl"] = df["kampanya_metni"].apply(odul_miktari_cikar)
    df["masraf_durumu"] = df["kampanya_metni"].apply(masraf_durumu_cikar)
    df["kampanya_bitis_tarihi"] = df["kampanya_metni"].apply(kampanya_bitis_tarihi_cikar)

    df.to_csv(cikti_csv, index=False, encoding="utf-8-sig")
    df.to_excel(cikti_excel, index=False)

    print("\nİşlenmiş kampanya verisi oluşturuldu.")
    print("CSV:", cikti_csv)
    print("Excel:", cikti_excel)

    print("\nFinansal bilgi doluluk durumu:")
    print("Kâr payı oranı bulunan:", df["kar_payi_orani"].notna().sum())
    print("Vade bulunan:", df["vade_ay"].notna().sum())
    print("Finansman tutarı bulunan:", df["finansman_tutari_tl"].notna().sum())
    print("Ödül miktarı bulunan:", df["odul_miktari_tl"].notna().sum())
    print("Masraf bilgisi bulunan:", (df["masraf_durumu"] != "Belirtilmemiş").sum())
    print("Kampanya bitiş tarihi bulunan:", (df["kampanya_bitis_tarihi"] != "Belirtilmemiş").sum())

    print("\nİlk 20 kayıt:")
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
                "kampanya_bitis_tarihi"
            ]
        ].head(20).to_string()
    )