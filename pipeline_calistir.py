from pathlib import Path
import pandas as pd

from src.banka_listesi import bddk_katilim_bankalari_df
from src.manuel_linkler import manuel_kampanya_linkleri_df
from src.kampanya_linkleri import ana_sayfadan_kampanya_linkleri_bul
from src.kampanya_veri_seti import kampanya_veri_seti_olustur
from src.veri_temizleme import temiz_kampanya_verisi_olustur
from src.veri_isleme import kampanya_verisini_isle
from src.veri_kalite import final_veri_seti_olustur
from src.karsilastirma_verisi import karsilastirma_verisi_olustur


def klasorleri_olustur():
    Path("data/raw").mkdir(parents=True, exist_ok=True)
    Path("data/processed").mkdir(parents=True, exist_ok=True)


def banka_listesini_kaydet():
    df = bddk_katilim_bankalari_df()
    dosya_yolu = "data/raw/bddk_katilim_bankalari.csv"
    df.to_csv(dosya_yolu, index=False, encoding="utf-8-sig")
    print(f"BDDK banka listesi kaydedildi: {dosya_yolu}")


def link_adaylarini_olustur():
    bankalar_df = pd.read_csv("data/raw/bddk_katilim_bankalari.csv")

    tum_linkler = []

    for _, satir in bankalar_df.iterrows():
        banka_adi = satir["banka_adi"]
        web_sitesi = satir["web_sitesi"]

        print(f"Taranıyor: {banka_adi}")

        linkler = ana_sayfadan_kampanya_linkleri_bul(
            banka_adi=banka_adi,
            web_sitesi=web_sitesi,
            maksimum_link=30
        )

        tum_linkler.extend(linkler)

    otomatik_df = pd.DataFrame(tum_linkler)
    manuel_df = manuel_kampanya_linkleri_df()

    birlesik_df = pd.concat([otomatik_df, manuel_df], ignore_index=True)
    birlesik_df = birlesik_df.drop_duplicates(subset=["kampanya_url_adayi"])

    dosya_yolu = "data/raw/kampanya_link_adaylari_birlesik.csv"
    birlesik_df.to_csv(dosya_yolu, index=False, encoding="utf-8-sig")

    print(f"Link adayları kaydedildi: {dosya_yolu}")
    print(f"Toplam link adayı: {len(birlesik_df)}")


def main():
    klasorleri_olustur()

    banka_listesini_kaydet()

    link_adaylarini_olustur()

    kampanya_veri_seti_olustur(
        link_adaylari_dosyasi="data/raw/kampanya_link_adaylari_birlesik.csv",
        cikti_dosyasi="data/raw/gercek_kampanyalar_debug.csv",
        banka_basina_maksimum_link=20
    )

    temiz_kampanya_verisi_olustur(
        girdi_dosyasi="data/raw/gercek_kampanyalar_debug.csv",
        cikti_dosyasi="data/processed/kampanyalar_temiz.csv"
    )

    kampanya_verisini_isle(
        girdi_dosyasi="data/processed/kampanyalar_temiz.csv",
        cikti_csv="data/processed/kampanyalar_islenmis.csv",
        cikti_excel="data/processed/kampanyalar_islenmis.xlsx"
    )

    final_veri_seti_olustur(
        girdi_dosyasi="data/processed/kampanyalar_islenmis.csv",
        cikti_dosyasi="data/processed/kampanyalar_final.csv"
    )

    karsilastirma_verisi_olustur(
        girdi_dosyasi="data/processed/kampanyalar_final.csv",
        cikti_csv="data/processed/kampanyalar_karsilastirma.csv",
        cikti_excel="data/processed/kampanyalar_karsilastirma.xlsx"
    )

    print("\nPipeline tamamlandı.")
    print("Dashboard için veri hazır: data/processed/kampanyalar_karsilastirma.csv")


if __name__ == "__main__":
    main()