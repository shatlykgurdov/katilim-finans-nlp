import pandas as pd


def manuel_kampanya_linkleri_df() -> pd.DataFrame:
    linkler = [
        {
            "banka_adi": "ZİRAAT KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.ziraatkatilim.com.tr",
            "link_metni": "Bireysel Kampanyalar",
            "kampanya_url_adayi": "https://www.ziraatkatilim.com.tr/bireysel/kampanyalar",
        },
        {
            "banka_adi": "ZİRAAT KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.ziraatkatilim.com.tr",
            "link_metni": "Kart Kampanyaları",
            "kampanya_url_adayi": "https://www.ziraatkatilim.com.tr/kart-kampanyalari",
        },
        {
            "banka_adi": "ZİRAAT KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.ziraatkatilim.com.tr",
            "link_metni": "Konut Finansmanı",
            "kampanya_url_adayi": "https://www.ziraatkatilim.com.tr/bireysel/finansman-urunleri/konut-gayrimenkul-finansmani",
        },
        {
            "banka_adi": "ZİRAAT KATILIM BANKASI A.Ş.",
            "web_sitesi": "https://www.ziraatkatilim.com.tr",
            "link_metni": "Taşıt Finansmanı",
            "kampanya_url_adayi": "https://www.ziraatkatilim.com.tr/bireysel/finansman-urunleri/tasit-finansmani",
        },
    ]

    return pd.DataFrame(linkler)