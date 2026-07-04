import re


def metni_normalize_et(metin: str) -> str:
    if not metin:
        return ""

    metin = str(metin).lower()

    ceviriler = {
        "ı": "i",
        "ğ": "g",
        "ü": "u",
        "ş": "s",
        "ö": "o",
        "ç": "c",
        "â": "a",
        "î": "i",
        "û": "u"
    }

    for eski, yeni in ceviriler.items():
        metin = metin.replace(eski, yeni)

    metin = re.sub(r"\s+", " ", metin)
    return metin.strip()


def kampanya_turu_belirle(
    kampanya_metni: str,
    link_metni: str = "",
    kampanya_basligi: str = "",
    kampanya_url: str = ""
) -> str:
    """
    Kampanya türünü belirler.
    Öncelik: URL + başlık + link metni.
    Sayfa içeriği en son kullanılır çünkü menü/footer yanlış yönlendirebilir.
    """

    url_metin = metni_normalize_et(kampanya_url)
    baslik_metin = metni_normalize_et(kampanya_basligi)
    link_metin = metni_normalize_et(link_metni)
    tam_metin = metni_normalize_et(kampanya_metni)

    ana_metin = f"{url_metin} {baslik_metin} {link_metin}"
    genis_metin = f"{ana_metin} {tam_metin}"

    # 1. URL / başlık / link üzerinden güçlü sınıflandırma
    if any(kelime in ana_metin for kelime in [
        "konut", "gayrimenkul", "ev-finansmani", "ev finansmani"
    ]):
        return "Konut Finansmanı Kampanyası"

    if any(kelime in ana_metin for kelime in [
        "tasit", "arac", "otomobil", "oto-finansman", "araba"
    ]):
        return "Taşıt Finansmanı Kampanyası"

    if any(kelime in ana_metin for kelime in [
        "ihtiyac", "bireysel-finansman", "bireysel finansman"
    ]):
        return "İhtiyaç Finansmanı Kampanyası"

    if any(kelime in ana_metin for kelime in [
        "kart", "kredi-kartlari", "bankkart", "card"
    ]):
        return "Kart Kampanyası"

    if any(kelime in ana_metin for kelime in [
        "yatirim", "fon", "altin", "doviz", "tfx", "katilim-fonu", "katilim fonu"
    ]):
        return "Yatırım Ürünü Kampanyası"

    if any(kelime in ana_metin for kelime in [
        "kampanya", "alisveris", "puan", "odul", "hediye", "iade"
    ]):
        return "Alışveriş Puanı Kampanyası"

    # 2. Eğer URL/başlık yetmezse sayfa metnine bak
    if any(kelime in genis_metin for kelime in [
        "konut finansmani", "ev sahibi", "gayrimenkul finansmani"
    ]):
        return "Konut Finansmanı Kampanyası"

    if any(kelime in genis_metin for kelime in [
        "tasit finansmani", "arac finansmani", "otomobil finansmani"
    ]):
        return "Taşıt Finansmanı Kampanyası"

    if any(kelime in genis_metin for kelime in [
        "ihtiyac finansmani", "bireysel finansman"
    ]):
        return "İhtiyaç Finansmanı Kampanyası"

    if any(kelime in genis_metin for kelime in [
        "kredi karti", "banka karti", "kart kampanyasi", "kart kampanyalari"
    ]):
        return "Kart Kampanyası"

    if any(kelime in genis_metin for kelime in [
        "yatirim", "katilim fonu", "altin hesabi", "doviz", "birikim"
    ]):
        return "Yatırım Ürünü Kampanyası"

    if any(kelime in genis_metin for kelime in [
        "finansman", "kar payi", "vade", "taksit"
    ]):
        return "Finansman Kampanyası"

    return "Belirlenemedi"


def hedef_kitle_belirle(kampanya_metni: str) -> str:
    if not kampanya_metni:
        return "Belirtilmemiş"

    metin = metni_normalize_et(kampanya_metni)

    if any(kelime in metin for kelime in [
        "yeni musteri", "yeni musteriler", "ilk kez musteri"
    ]):
        return "Yeni müşteriler"

    if any(kelime in metin for kelime in [
        "maas musterisi", "maas musterilerine"
    ]):
        return "Maaş müşterileri"

    if any(kelime in metin for kelime in [
        "mevcut musteri", "mevcut musteriler"
    ]):
        return "Mevcut müşteriler"

    if any(kelime in metin for kelime in [
        "emekli", "emekliler"
    ]):
        return "Emekli müşteriler"

    if any(kelime in metin for kelime in [
        "ogrenci", "ogrenciler"
    ]):
        return "Öğrenciler"

    if any(kelime in metin for kelime in [
        "kobi", "esnaf", "ticari", "isletme"
    ]):
        return "KOBİ / ticari müşteriler"

    return "Belirtilmemiş"