import re
import requests
from bs4 import BeautifulSoup


def sayfadan_metin_cek(url: str) -> dict:
    """
    Verilen URL'den sayfa başlığı ve temiz metin içeriğini çeker.
    Dış AI servisi kullanmaz. Sadece Python + BeautifulSoup kullanır.
    """

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers, timeout=20)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "noscript", "header", "footer", "nav"]):
            tag.decompose()

        baslik_tag = soup.find("h1")
        sayfa_basligi = baslik_tag.get_text(" ", strip=True) if baslik_tag else "Başlık bulunamadı"

        kampanya_metni = soup.get_text(" ", strip=True)
        kampanya_metni = re.sub(r"\s+", " ", kampanya_metni)

        return {
            "durum": "basarili",
            "url": url,
            "sayfa_basligi": sayfa_basligi,
            "kampanya_metni": kampanya_metni,
            "hata_mesaji": None
        }

    except Exception as hata:
        return {
            "durum": "hata",
            "url": url,
            "sayfa_basligi": None,
            "kampanya_metni": None,
            "hata_mesaji": str(hata)
        }