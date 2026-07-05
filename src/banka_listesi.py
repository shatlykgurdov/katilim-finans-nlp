import pandas as pd


def bddk_katilim_bankalari_df() -> pd.DataFrame:
    bankalar = [
        {
            "banka_adi": "ADİL KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.adilkatilim.com.tr",
            "dijital_banka_mi": True,
        },
        {
            "banka_adi": "ALBARAKA TÜRK KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.albarakaturk.com.tr",
            "dijital_banka_mi": False,
        },
        {
            "banka_adi": "DÜNYA KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.dunyakatilim.com.tr",
            "dijital_banka_mi": False,
        },
        {
            "banka_adi": "HAYAT FİNANS KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.hayatfinans.com.tr",
            "dijital_banka_mi": True,
        },
        {
            "banka_adi": "KUVEYT TÜRK KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.kuveytturk.com.tr",
            "dijital_banka_mi": False,
        },
        {
            "banka_adi": "T.O.M. KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.tombank.com.tr",
            "dijital_banka_mi": True,
        },
        {
            "banka_adi": "TÜRKİYE EMLAK KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.emlakbank.com.tr",
            "dijital_banka_mi": False,
        },
        {
            "banka_adi": "TÜRKİYE FİNANS KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.turkiyefinans.com.tr",
            "dijital_banka_mi": False,
        },
        {
            "banka_adi": "VAKIF KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.vakifkatilim.com.tr",
            "dijital_banka_mi": False,
        },
        {
            "banka_adi": "ZİRAAT KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.ziraatkatilim.com.tr",
            "dijital_banka_mi": False,
        },
    ]

    return pd.DataFrame(bankalar)