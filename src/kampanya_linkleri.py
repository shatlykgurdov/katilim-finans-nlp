import re
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup


KAMPANYA_ANAHTAR_KELIMELERI = [
    "kampanya",
    "kampanyalar",
    "finansman",
    "konut",
    "tasit",
    "taşıt",
    "arac",
    "araç",
    "ihtiyac",
    "ihtiyaç",
    "kart",
    "puan",
    "alisveris",
    "alışveriş",
    "odul",
    "ödül",
    "avantaj",
    "yatirim",
    "yatırım",
    "katilim-fonu",
    "katılım-fonu",
    "kar-payi",
    "kâr-payı",
    "kar-payı",
]


def metni_temizle(metin: str) -> str:
    if not isinstance(metin, str):
        return ""

    metin = metin.strip()
    metin = re.sub(r"\s+", " ", metin)
    return metin


def turkce_normalize(metin: str) -> str:
    metin = str(metin).lower()

    ceviriler = {
        "ç": "c",
        "ğ": "g",
        "ı": "i",
        "İ": "i",
        "ö": "o",
        "ş": "s",
        "ü": "u",
        "â": "a",
        "î": "i",
        "û": "u",
    }

    for eski, yeni in ceviriler.items():
        metin = metin.replace(eski, yeni)

    return metin


def ayni_domain_mi(ana_url: str, hedef_url: str) -> bool:
    try:
        ana_domain = urlparse(ana_url).netloc.replace("www.", "")
        hedef_domain = urlparse(hedef_url).netloc.replace("www.", "")
        return ana_domain == hedef_domain
    except Exception:
        return False


def kampanya_linki_mi(link_metni: str, link_url: str) -> bool:
    kontrol_metni = turkce_normalize(f"{link_metni} {link_url}")

    for kelime in KAMPANYA_ANAHTAR_KELIMELERI:
        if turkce_normalize(kelime) in kontrol_metni:
            return True

    return False


def guvenli_get(url: str):
    """
    Banka sitelerinde proxy, SSL veya yavaş bağlantı sorunları olursa
    programın tamamen durmasını engeller.
    """

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0 Safari/537.36"
        )
    }

    try:
        session = requests.Session()

        # Sistem proxy ayarları bazen bağlantıyı kilitleyebiliyor.
        # Bu nedenle requests'in ortam proxy ayarlarını kullanmasını kapatıyoruz.
        session.trust_env = False

        response = session.get(
            url,
            headers=headers,
            timeout=(5, 15),
            allow_redirects=True,
            verify=True,
        )

        response.raise_for_status()
        return response

    except requests.exceptions.Timeout:
        print(f"Zaman aşımı: {url}")
        return None

    except requests.exceptions.SSLError as hata:
        print(f"SSL hatası: {url} | {hata}")
        return None

    except requests.exceptions.ConnectionError as hata:
        print(f"Bağlantı hatası: {url} | {hata}")
        return None

    except requests.exceptions.RequestException as hata:
        print(f"İstek hatası: {url} | {hata}")
        return None

    except Exception as hata:
        print(f"Bilinmeyen hata: {url} | {hata}")
        return None


def ana_sayfadan_kampanya_linkleri_bul(
    banka_adi: str,
    web_sitesi: str,
    maksimum_link: int = 30,
) -> list:
    response = guvenli_get(web_sitesi)

    if response is None:
        print(f"Site atlandı: {banka_adi}")
        return []

    soup = BeautifulSoup(response.text, "lxml")

    bulunan_linkler = []
    gorulen_url_adaylari = set()

    for a in soup.find_all("a", href=True):
        link_metni = metni_temizle(a.get_text(" "))
        href = a.get("href")

        if not href:
            continue

        tam_url = urljoin(web_sitesi, href)

        if not tam_url.startswith("http"):
            continue

        if not ayni_domain_mi(web_sitesi, tam_url):
            continue

        if not kampanya_linki_mi(link_metni, tam_url):
            continue

        if tam_url in gorulen_url_adaylari:
            continue

        gorulen_url_adaylari.add(tam_url)

        bulunan_linkler.append(
            {
                "banka_adi": banka_adi,
                "web_sitesi": web_sitesi,
                "link_metni": link_metni,
                "kampanya_url_adayi": tam_url,
            }
        )

        if len(bulunan_linkler) >= maksimum_link:
            break

    print(f"{banka_adi} için bulunan link sayısı: {len(bulunan_linkler)}")

    return bulunan_linkler