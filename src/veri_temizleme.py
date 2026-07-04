
import pandas as pd

from src.kampanya_siniflandirma import kampanya_turu_belirle, hedef_kitle_belirle


def temiz_kampanya_verisi_olustur(girdi_dosyasi: str, cikti_dosyasi: str):
    df = pd.read_csv(girdi_dosyasi)

    print("Ham kayıt sayısı:", len(df))

    # Sadece başarılı çekilen kayıtlar
    if "cekme_durumu" in df.columns:
        df = df[df["cekme_durumu"] == "basarili"].copy()

    # Kampanya metni boş olmayanlar
    df = df[df["kampanya_metni"].notna()].copy()

    # Metin uzunluğu yoksa hesapla
    if "metin_uzunlugu" not in df.columns:
        df["metin_uzunlugu"] = df["kampanya_metni"].astype(str).str.len()

    # Çok kısa sayfaları çıkar
    df = df[df["metin_uzunlugu"] >= 500].copy()

    # Aynı URL tekrarlarını temizle
    df = df.drop_duplicates(subset=["kampanya_url"]).copy()

    # Kampanya türünü yeniden hesapla
    df["kampanya_turu"] = df.apply(
        lambda satir: kampanya_turu_belirle(
            kampanya_metni=satir.get("kampanya_metni", ""),
            link_metni=satir.get("link_metni", ""),
            kampanya_basligi=satir.get("kampanya_basligi", ""),
            kampanya_url=satir.get("kampanya_url", "")
        ),
        axis=1
    )

    # Hedef kitleyi yeniden hesapla
    df["hedef_kitle"] = df["kampanya_metni"].apply(hedef_kitle_belirle)

    tutulacak_sutunlar = [
        "banka_adi",
        "web_sitesi",
        "link_metni",
        "kampanya_basligi",
        "kampanya_url",
        "kampanya_metni",
        "metin_uzunlugu",
        "kampanya_turu",
        "hedef_kitle"
    ]

    df = df[tutulacak_sutunlar].copy()

    df.to_csv(cikti_dosyasi, index=False, encoding="utf-8-sig")

    print("Temiz kayıt sayısı:", len(df))
    print("Dosya oluşturuldu:", cikti_dosyasi)

    print("\nBanka bazında kayıt sayısı:")
    print(df["banka_adi"].value_counts())

    print("\nKampanya türü dağılımı:")
    print(df["kampanya_turu"].value_counts())