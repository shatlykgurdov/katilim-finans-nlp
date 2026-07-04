from pathlib import Path
from src.chatbot import chatbot_cevapla

import pandas as pd
import streamlit as st

VERI_DOSYASI = ROOT_DIR / "data" / "processed" / "kampanyalar_karsilastirma.csv"

if not VERI_DOSYASI.exists():
    st.error(
        "Dashboard verisi bulunamadı. Önce terminalde şu komutu çalıştırın:\n\n"
        "python pipeline_calistir.py"
    )
    st.stop()


st.set_page_config(
    page_title="Katılım Bankacılığı Kampanya Dashboard",
    page_icon="📊",
    layout="wide"
)


VERI_DOSYASI = Path("data/processed/kampanyalar_karsilastirma.csv")

if not VERI_DOSYASI.exists():
    VERI_DOSYASI = Path("data/processed/kampanyalar_final.csv")


@st.cache_data
def veriyi_yukle(dosya_yolu: Path) -> pd.DataFrame:
    df = pd.read_csv(dosya_yolu)

    sayisal_sutunlar = [
        "kar_payi_orani",
        "vade_ay",
        "finansman_tutari_tl",
        "odul_miktari_tl",
        "metin_uzunlugu",
        "kalite_puani",
        "bilgi_sayisi"
    ]

    for sutun in sayisal_sutunlar:
        if sutun in df.columns:
            df[sutun] = pd.to_numeric(df[sutun], errors="coerce")

    return df


def tl_formatla(deger):
    if pd.isna(deger):
        return "Belirtilmemiş"
    return f"{deger:,.0f} TL".replace(",", ".")


def oran_formatla(deger):
    if pd.isna(deger):
        return "Belirtilmemiş"
    return f"%{deger:.2f}"


def main():
    st.title("📊 Katılım Bankacılığı Kampanya Analiz Dashboard")
    st.write(
        "Bu dashboard, katılım bankalarının kampanya ve ürün metinlerinden çıkarılan "
        "finansal bilgileri karşılaştırmalı olarak göstermektedir."
    )

    df = veriyi_yukle(VERI_DOSYASI)

    st.sidebar.header("Filtreler")

    banka_listesi = sorted(df["banka_adi"].dropna().unique())
    secilen_bankalar = st.sidebar.multiselect(
        "Banka seç",
        banka_listesi,
        default=banka_listesi
    )

    kampanya_turu_listesi = sorted(df["kampanya_turu"].dropna().unique())
    secilen_turler = st.sidebar.multiselect(
        "Kampanya türü seç",
        kampanya_turu_listesi,
        default=kampanya_turu_listesi
    )

    filtreli_df = df[
        (df["banka_adi"].isin(secilen_bankalar)) &
        (df["kampanya_turu"].isin(secilen_turler))
    ].copy()

    st.subheader("Genel Özet")

    toplam_kayit = len(filtreli_df)
    banka_sayisi = filtreli_df["banka_adi"].nunique()
    kampanya_turu_sayisi = filtreli_df["kampanya_turu"].nunique()

    en_dusuk_kar_payi = filtreli_df["kar_payi_orani"].min() if "kar_payi_orani" in filtreli_df.columns else None
    en_uzun_vade = filtreli_df["vade_ay"].max() if "vade_ay" in filtreli_df.columns else None
    en_yuksek_odul = filtreli_df["odul_miktari_tl"].max() if "odul_miktari_tl" in filtreli_df.columns else None

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    col1.metric("Kayıt Sayısı", toplam_kayit)
    col2.metric("Banka Sayısı", banka_sayisi)
    col3.metric("Kampanya Türü", kampanya_turu_sayisi)
    col4.metric("En Düşük Kâr Payı", oran_formatla(en_dusuk_kar_payi))
    col5.metric("En Uzun Vade", f"{int(en_uzun_vade)} ay" if pd.notna(en_uzun_vade) else "Belirtilmemiş")
    col6.metric("En Yüksek Ödül", tl_formatla(en_yuksek_odul))

    st.divider()

    st.subheader("Kampanya Türü Dağılımı")

    tur_df = (
        filtreli_df["kampanya_turu"]
        .value_counts()
        .reset_index()
    )
    tur_df.columns = ["kampanya_turu", "adet"]

    st.bar_chart(
        tur_df,
        x="kampanya_turu",
        y="adet"
    )

    st.divider()

    st.subheader("Banka Bazında Kayıt Sayısı")

    banka_df = (
        filtreli_df["banka_adi"]
        .value_counts()
        .reset_index()
    )
    banka_df.columns = ["banka_adi", "adet"]

    st.bar_chart(
        banka_df,
        x="banka_adi",
        y="adet"
    )

    st.divider()

    st.subheader("Kâr Payı Oranı Karşılaştırması")

    kar_payi_df = (
        filtreli_df
        .dropna(subset=["kar_payi_orani"])
        .groupby("banka_adi", as_index=False)["kar_payi_orani"]
        .min()
        .sort_values("kar_payi_orani")
    )

    if kar_payi_df.empty:
        st.info("Kâr payı oranı bulunan kayıt yok.")
    else:
        st.bar_chart(
            kar_payi_df,
            x="banka_adi",
            y="kar_payi_orani"
        )

        st.dataframe(
            kar_payi_df.rename(columns={
                "banka_adi": "Banka",
                "kar_payi_orani": "En Düşük Kâr Payı Oranı (%)"
            }),
            use_container_width=True
        )

    st.divider()

    st.subheader("Vade Karşılaştırması")

    vade_df = (
        filtreli_df
        .dropna(subset=["vade_ay"])
        .groupby("banka_adi", as_index=False)["vade_ay"]
        .max()
        .sort_values("vade_ay", ascending=False)
    )

    if vade_df.empty:
        st.info("Vade bilgisi bulunan kayıt yok.")
    else:
        st.bar_chart(
            vade_df,
            x="banka_adi",
            y="vade_ay"
        )

        st.dataframe(
            vade_df.rename(columns={
                "banka_adi": "Banka",
                "vade_ay": "En Uzun Vade (Ay)"
            }),
            use_container_width=True
        )

    st.divider()

    st.subheader("Ödül / Avantaj Miktarı Karşılaştırması")

    odul_df = (
        filtreli_df
        .dropna(subset=["odul_miktari_tl"])
        .groupby("banka_adi", as_index=False)["odul_miktari_tl"]
        .max()
        .sort_values("odul_miktari_tl", ascending=False)
    )

    if odul_df.empty:
        st.info("Ödül miktarı bulunan kayıt yok.")
    else:
        st.bar_chart(
            odul_df,
            x="banka_adi",
            y="odul_miktari_tl"
        )

        st.dataframe(
            odul_df.rename(columns={
                "banka_adi": "Banka",
                "odul_miktari_tl": "En Yüksek Ödül Miktarı (TL)"
            }),
            use_container_width=True
        )

    st.divider()

    st.subheader("Detaylı Kampanya Tablosu")

    gosterilecek_sutunlar = [
        "banka_adi",
        "kampanya_basligi",
        "kampanya_turu",
        "hedef_kitle",
        "kar_payi_orani",
        "vade_ay",
        "finansman_tutari_tl",
        "odul_miktari_tl",
        "masraf_durumu",
        "kampanya_bitis_tarihi",
        "kampanya_url"
    ]

    mevcut_sutunlar = [sutun for sutun in gosterilecek_sutunlar if sutun in filtreli_df.columns]

    st.dataframe(
        filtreli_df[mevcut_sutunlar],
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="📥 Filtrelenmiş veriyi CSV indir",
        data=filtreli_df[mevcut_sutunlar].to_csv(index=False, encoding="utf-8-sig"),
        file_name="filtrelenmis_kampanyalar.csv",
        mime="text/csv"
    )
    st.divider()

    st.subheader("🤖 Kampanya Chatbot")

    st.write(
        "Bu chatbot, dış AI API kullanmadan yerel veri seti üzerinden cevap verir. "
        "Örneğin: 'En düşük kâr payı hangi bankada?', 'Konut kampanyalarını göster', "
        "'Kart kampanyalarını listele'."
    )

    kullanici_sorusu = st.text_input("Sorunuzu yazın:")

    if kullanici_sorusu:
        cevap = chatbot_cevapla(kullanici_sorusu, filtreli_df)

        if isinstance(cevap, pd.DataFrame):
            st.dataframe(cevap, use_container_width=True, hide_index=True)
        else:
            st.success(cevap)


if __name__ == "__main__":
    main()
