import pandas as pd

from src.veri_toplama import sayfadan_metin_cek
from src.kampanya_siniflandirma import kampanya_turu_belirle, hedef_kitle_belirle


def kampanya_veri_seti_olustur(
    link_adaylari_dosyasi: str,
    cikti_dosyasi: str,
    banka_basina_maksimum_link: int = 10
):
    """
    Debug versiyon:
    Link adaylarını okur, sayfalardan metin çeker ve hepsini kaydeder.
    Böylece hangi sayfalardan metin gelip gelmediğini görebiliriz.
    """

    linkler_df = pd.read_csv(link_adaylari_dosyasi)

    print("Link adayları dosyası okundu.")
    print("Toplam link adayı:", len(linkler_df))

    if linkler_df.empty:
        print("Link adayı bulunamadı.")
        return

    linkler_df = linkler_df.dropna(subset=["kampanya_url_adayi"])
    linkler_df = linkler_df.drop_duplicates(subset=["kampanya_url_adayi"])

    kampanyalar = []

    for banka_adi, banka_linkleri in linkler_df.groupby("banka_adi"):
        print(f"\nBanka taranıyor: {banka_adi}")

        banka_linkleri = banka_linkleri.head(banka_basina_maksimum_link)

        for _, satir in banka_linkleri.iterrows():
            url = satir["kampanya_url_adayi"]
            web_sitesi = satir["web_sitesi"]
            link_metni = satir.get("link_metni", "")

            print(f"  Sayfa çekiliyor: {url}")

            sonuc = sayfadan_metin_cek(url)

            if sonuc["durum"] != "basarili":
                print("  Hata:", sonuc.get("hata_mesaji"))

                kampanyalar.append({
                    "banka_adi": banka_adi,
                    "web_sitesi": web_sitesi,
                    "link_metni": link_metni,
                    "kampanya_basligi": None,
                    "kampanya_url": url,
                    "kampanya_metni": None,
                    "metin_uzunlugu": 0,
                    "cekme_durumu": "hata",
                    "hata_mesaji": sonuc.get("hata_mesaji"),
                    "kampanya_turu": "Belirlenemedi",
                    "hedef_kitle": "Belirtilmemiş"
                })

                continue

            kampanya_metni = sonuc["kampanya_metni"]
            metin_uzunlugu = len(kampanya_metni) if kampanya_metni else 0

            print(f"  Metin uzunluğu: {metin_uzunlugu}")

            kampanya = {
                "banka_adi": banka_adi,
                "web_sitesi": web_sitesi,
                "link_metni": link_metni,
                "kampanya_basligi": sonuc["sayfa_basligi"],
                "kampanya_url": url,
                "kampanya_metni": kampanya_metni,
                "metin_uzunlugu": metin_uzunlugu,
                "cekme_durumu": "basarili",
                "hata_mesaji": None,
                "kampanya_turu": kampanya_turu_belirle(kampanya_metni),
                "hedef_kitle": hedef_kitle_belirle(kampanya_metni)
            }

            kampanyalar.append(kampanya)
            print("  Kaydedildi.")

    kampanyalar_df = pd.DataFrame(kampanyalar)

    kampanyalar_df.to_csv(cikti_dosyasi, index=False, encoding="utf-8-sig")

    print("\nDebug kampanya veri seti oluşturuldu.")
    print(f"Dosya konumu: {cikti_dosyasi}")
    print(f"Toplam kayıt sayısı: {len(kampanyalar_df)}")

    if not kampanyalar_df.empty:
        print()
        print(kampanyalar_df[
            [
                "banka_adi",
                "link_metni",
                "kampanya_basligi",
                "metin_uzunlugu",
                "cekme_durumu",
                "kampanya_turu",
                "kampanya_url"
            ]
        ].head(30).to_string())