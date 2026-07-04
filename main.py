from src.karsilastirma_verisi import karsilastirma_verisi_olustur


def main():
    karsilastirma_verisi_olustur(
        girdi_dosyasi="data/processed/kampanyalar_final.csv",
        cikti_csv="data/processed/kampanyalar_karsilastirma.csv",
        cikti_excel="data/processed/kampanyalar_karsilastirma.xlsx"
    )


if __name__ == "__main__":
    main()

