import re


def kar_payi_orani_cikar(metin: str):
    if not metin:
        return None

    metin = str(metin).lower()

    desenler = [
        r"%\s*(\d+[,.]\d+|\d+)",
        r"(\d+[,.]\d+|\d+)\s*%",
        r"(\d+[,.]\d+|\d+)\s*kâr payı",
        r"(\d+[,.]\d+|\d+)\s*kar payı",
        r"(\d+[,.]\d+|\d+)\s*kar payi"
    ]

    for desen in desenler:
        sonuc = re.search(desen, metin)
        if sonuc:
            oran = sonuc.group(1).replace(",", ".")
            try:
                return float(oran)
            except ValueError:
                return None

    return None


def vade_cikar(metin: str):
    if not metin:
        return None

    metin = str(metin).lower()

    desenler = [
        r"(\d+)\s*aya\s*kadar",
        r"(\d+)\s*ay\s*vadeli",
        r"(\d+)\s*ay\s*vade",
        r"(\d+)\s*ay"
    ]

    vadeler = []

    for desen in desenler:
        for sonuc in re.finditer(desen, metin):
            try:
                vadeler.append(int(sonuc.group(1)))
            except ValueError:
                pass

    if vadeler:
        return max(vadeler)

    return None


def para_ifadesini_sayiya_cevir(para_metni: str):
    if not para_metni:
        return None

    temiz = str(para_metni).lower()
    temiz = temiz.replace("tl", "")
    temiz = temiz.replace("₺", "")
    temiz = temiz.replace("türk lirası", "")
    temiz = temiz.replace("turk lirasi", "")
    temiz = temiz.strip()

    temiz = temiz.replace(".", "")
    temiz = temiz.replace(",", ".")

    try:
        return float(temiz)
    except ValueError:
        return None


def tum_para_tutarlarini_bul(metin: str):
    if not metin:
        return []

    desen = r"(\d{1,3}(?:\.\d{3})*(?:,\d+)?|\d+(?:,\d+)?)\s*(?:TL|₺|Türk Lirası|Turk Lirasi)"

    sonuclar = []

    for eslesme in re.finditer(desen, str(metin), re.IGNORECASE):
        para_ifadesi = eslesme.group(1)
        deger = para_ifadesini_sayiya_cevir(para_ifadesi)

        if deger is not None:
            sonuclar.append({
                "deger": deger,
                "baslangic": eslesme.start(),
                "bitis": eslesme.end()
            })

    return sonuclar


def odul_miktari_cikar(metin: str):
    if not metin:
        return None

    metin_kucuk = str(metin).lower()
    para_tutarlari = tum_para_tutarlarini_bul(metin)

    odul_kelimeleri = [
        "ödül", "odul",
        "puan",
        "hediye",
        "alışveriş çeki", "alisveris ceki",
        "iade",
        "bonus",
        "nakit",
        "para puan",
        "chip-para",
        "worldpuan"
    ]

    adaylar = []

    for para in para_tutarlari:
        baslangic = max(0, para["baslangic"] - 120)
        bitis = min(len(metin_kucuk), para["bitis"] + 120)
        cevre_metin = metin_kucuk[baslangic:bitis]

        if any(kelime in cevre_metin for kelime in odul_kelimeleri):
            adaylar.append(para["deger"])

    if adaylar:
        return max(adaylar)

    return None


def finansman_tutari_cikar(metin: str):
    if not metin:
        return None

    metin_kucuk = str(metin).lower()
    para_tutarlari = tum_para_tutarlarini_bul(metin)

    finansman_kelimeleri = [
        "finansman tutarı",
        "finansman tutari",
        "finansman limiti",
        "finansman desteği",
        "finansman destegi",
        "tutarına kadar",
        "tutarina kadar",
        "limit"
    ]

    adaylar = []

    for para in para_tutarlari:
        baslangic = max(0, para["baslangic"] - 120)
        bitis = min(len(metin_kucuk), para["bitis"] + 120)
        cevre_metin = metin_kucuk[baslangic:bitis]

        if any(kelime in cevre_metin for kelime in finansman_kelimeleri):
            adaylar.append(para["deger"])

    if adaylar:
        return max(adaylar)

    return None


def masraf_durumu_cikar(metin: str):
    if not metin:
        return "Belirtilmemiş"

    metin = str(metin).lower()

    if any(ifade in metin for ifade in [
        "masrafsız",
        "masrafsiz",
        "masraf alınmamaktadır",
        "masraf alinmamaktadir",
        "dosya masrafı alınmamaktadır",
        "dosya masrafi alinmamaktadir",
        "dosya masrafı yok",
        "dosya masrafi yok"
    ]):
        return "Masrafsız / dosya masrafı yok"

    if any(ifade in metin for ifade in [
        "tahsis ücreti",
        "tahsis ucreti",
        "dosya masrafı",
        "dosya masrafi",
        "ekspertiz ücreti",
        "ekspertiz ucreti",
        "masraf",
        "ücret",
        "ucret"
    ]):
        return "Masraf / ücret bilgisi var"

    return "Belirtilmemiş"


def kampanya_bitis_tarihi_cikar(metin: str):
    if not metin:
        return "Belirtilmemiş"

    aylar = (
        "Ocak|Şubat|Subat|Mart|Nisan|Mayıs|Mayis|Haziran|Temmuz|"
        "Ağustos|Agustos|Eylül|Eylul|Ekim|Kasım|Kasim|Aralık|Aralik"
    )

    desen = rf"(\d{{1,2}}\s+(?:{aylar})\s+\d{{4}})"

    sonuc = re.search(desen, str(metin), re.IGNORECASE)

    if sonuc:
        return sonuc.group(1)

    return "Belirtilmemiş"