from urllib.parse import urljoin, urlparse
import re
import requests
from bs4 import BeautifulSoup


KAMPANYA_ANAHTAR_KELIMELERI = [
    "kampanya",
    "kampanyalar",
    "finansman",
    "konut",
    "taşıt",
    "tasit",
    "araç",
    "arac",
    "ihtiyaç",
    "ihtiyac",
    "kart",
    "puan",
    "alışveriş",
    "alisveris",
    "ödül",
    "odul",
    "avantaj",
    "yatırım",
    "yatirim",
    "katılım fonu",
    "katilim fonu",
    "kar payı",
    "kar payi",
    "kâr payı"
]


def metni_temizle(metin: str) -> str:
    if not metin:
        return ""

    metin = metin.lower()
    metin = metin.replace("ı", "i")
    metin = metin.replace("ğ", "g")
    metin = metin.replace("ü", "u")
    metin = metin.replace("ş", "s")
    metin = metin.replace("ö", "o")
    metin = metin.replace("ç", "c")
    metin = re.sub(r"\s+", " ", metin)

    return metin.strip()


def ayni_domain_mi(ana_site: str, link: str) -> bool:
    ana_domain = urlparse(ana_site).netloc.replace("www.", "")
    link_domain = urlparse(link).netloc.replace("www.", "")

    return ana_domain == link_domain


def kampanya_linki_mi(link_metni: str, link_url: str) -> bool:
    kontrol_metni = metni_temizle(f"{link_metni} {link_url}")

    for kelime in KAMPANYA_ANAHTAR_KELIMELERI:
        if metni_temizle(kelime) in kontrol_metni:
            return True

    return False


def ana_sayfadan_kampanya_linkleri_bul(banka_adi: str, web_sitesi: str, maksimum_link: int = 30) -> list:
    """
    Banka ana sayfasındaki linkleri kontrol eder.
    Kampanya / finansman / kart / yatırım ile ilgili link adaylarını döndürür.
    """

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    linkler = []

    try:
        response = requests.get(web_sitesi, headers=headers, timeout=20)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for a in soup.find_all("a", href=True):
            link_metni = a.get_text(" ", strip=True)
            href = a.get("href")

            tam_url = urljoin(web_sitesi, href)

            if not tam_url.startswith("http"):
                continue

            if not ayni_domain_mi(web_sitesi, tam_url):
                continue

            if kampanya_linki_mi(link_metni, tam_url):
                linkler.append({
                    "banka_adi": banka_adi,
                    "web_sitesi": web_sitesi,
                    "link_metni": link_metni,
                    "kampanya_url_adayi": tam_url
                })

        # tekrar eden linkleri temizle
        temiz_linkler = []
        gorulen_url = set()

        for item in linkler:
            url = item["kampanya_url_adayi"]

            if url not in gorulen_url:
                temiz_linkler.append(item)
                gorulen_url.add(url)

        return temiz_linkler[:maksimum_link]

    except Exception as hata:
        return [{
            "banka_adi": banka_adi,
            "web_sitesi": web_sitesi,
            "link_metni": None,
            "kampanya_url_adayi": None,
            "hata": str(hata)
        }]