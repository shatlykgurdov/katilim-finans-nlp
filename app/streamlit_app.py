import sys
from pathlib import Path

import pandas as pd
import streamlit as st


# ---------------------------------------------------------
# Project root path
# ---------------------------------------------------------
ROOT_DIR = Path(__file__).resolve().parents[1]

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


from src.chatbot import chatbot_cevapla


# ---------------------------------------------------------
# Streamlit page configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Katılım Bankacılığı Kampanya Dashboard",
    page_icon="📊",
    layout="wide",
)


# ---------------------------------------------------------
# Data file paths
# ---------------------------------------------------------
KARSILASTIRMA_DOSYASI = ROOT_DIR / "data" / "processed" / "kampanyalar_karsilastirma.csv"
FINAL_DOSYASI = ROOT_DIR / "data" / "processed" / "kampanyalar_final.csv"


def mevcut_veri_dosyasini_bul() -> Path:
    """
    GitHub'a data klasörü yüklenmediği için dashboard çalışmadan önce
    pipeline_calistir.py çalıştırılmış olmalıdır.
    """

    if KARSILASTIRMA_DOSYASI.exists():
        return KARSILASTIRMA_DOSYASI

    if FINAL_DOSYASI.exists():
        return FINAL_DOSYASI

    return None


VERI_DOSYASI = mevcut_veri_dosyasini_bul()

if VERI_DOSYASI is None:
    st.error(
        "Dashboard verisi bulunamadı.\n\n"
        "Bu projede data klasörü GitHub'a yüklenmemektedir. "
        "Lütfen önce terminalde proje ana klasöründe şu komutu çalıştırın:\n\n"
        "`python pipeline_calistir.py`\n\n"
        "Sonra dashboard'u tekrar başlatın:\n\n"
        "`python -m streamlit run app/streamlit_app.py`"
    )
    st.stop()


# ---------------------------------------------------------
# Data loading
# ---------------------------------------------------------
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
        "bilgi_sayisi",
    ]

    for sutun in sayisal_sutunlar:
        if sutun in df.columns:
            df[sutun] = pd.to_numeric(df[sutun], errors="coerce")

    return df


# ---------------------------------------------------------
# Formatting helpers
# ---------------------------------------------------------
def tl_formatla(deger):
    if pd.isna(deger):
        return "Belirtilmemiş"

    return f"{deger:,.0f} TL".replace(",", ".")


def oran_formatla(deger):
    if pd.isna(deger):
        return "Belirtilmemiş"

    return f"%{deger:.2f}"


def ay_formatla(deger):
    if pd.isna(deger):
        return "Belirtilmemiş"

    return f"{int(deger)} ay"


def kolon_var_mi(df: pd.DataFrame, kolon: str) -> bool:
    return kolon in df.columns


# ---------------------------------------------------------
# Main dashboard
# ---------------------------------------------------------
def main():
    st.title("📊 Katılım Bankacılığı Kampanya Analiz Dashboard")

    st.write(
        "Bu dashboard, katılım bankalarının kampanya ve ürün metinlerinden çıkarılan "
        "finansal bilgileri karşılaştırmalı olarak göstermektedir."
    )

    st.caption(f"Kullanılan veri dosyası: `{VERI_DOSYASI}`")

    df = veriyi_yukle(VERI_DOSYASI)

    if df.empty:
        st.warning("Veri dosyası boş görünüyor. Lütfen pipeline'ı tekrar çalıştırın.")
        st.stop()

    # -----------------------------------------------------
    # Sidebar filters
    # -----------------------------------------------------
    st.sidebar.header("Filtreler")

    if "banka_adi" not in df.columns:
        st.error("Veri setinde `banka_adi` kolonu bulunamadı.")
        st.stop()

    if "kampanya_turu" not in df.columns:
        st.error("Veri setinde `kampanya_turu` kolonu bulunamadı.")
        st.stop()

    banka_listesi = sorted(df["banka_adi"].dropna().unique())

    secilen_bankalar = st.sidebar.multiselect(
        "Banka seç",
        banka_listesi,
        default=banka_listesi,
    )

    kampanya_turu_listesi = sorted(df["kampanya_turu"].dropna().unique())

    secilen_turler = st.sidebar.multiselect(
        "Kampanya türü seç",
        kampanya_turu_listesi,
        default=kampanya_turu_listesi,
    )

    filtreli_df = df[
        (df["banka_adi"].isin(secilen_bankalar))
        & (df["kampanya_turu"].isin(secilen_turler))
    ].copy()

    if filtreli_df.empty:
        st.warning("Seçilen filtrelere göre kayıt bulunamadı.")
        st.stop()

    # -----------------------------------------------------
    # Summary metrics
    # -----------------------------------------------------
    st.subheader("Genel Özet")

    toplam_kayit = len(filtreli_df)
    banka_sayisi = filtreli_df["banka_adi"].nunique()
    kampanya_turu_sayisi = filtreli_df["kampanya_turu"].nunique()

    en_dusuk_kar_payi = (
        filtreli_df["kar_payi_orani"].min()
        if kolon_var_mi(filtreli_df, "kar_payi_orani")
        else None
    )

    en_uzun_vade = (
        filtreli_df["vade_ay"].max()
        if kolon_var_mi(filtreli_df, "vade_ay")
        else None
    )

    en_yuksek_odul = (
        filtreli_df["odul_miktari_tl"].max()
        if kolon_var_mi(filtreli_df, "odul_miktari_tl")
        else None
    )

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    col1.metric("Kayıt Sayısı", toplam_kayit)
    col2.metric("Banka Sayısı", banka_sayisi)
    col3.metric("Kampanya Türü", kampanya_turu_sayisi)
    col4.metric("En Düşük Kâr Payı", oran_formatla(en_dusuk_kar_payi))
    col5.metric("En Uzun Vade", ay_formatla(en_uzun_vade))
    col6.metric("En Yüksek Ödül", tl_formatla(en_yuksek_odul))

    st.divider()

    # -----------------------------------------------------
    # Campaign type distribution
    # -----------------------------------------------------
    st.subheader("Kampanya Türü Dağılımı")

    tur_df = filtreli_df["kampanya_turu"].value_counts().reset_index()
    tur_df.columns = ["kampanya_turu", "adet"]

    st.bar_chart(
        tur_df,
        x="kampanya_turu",
        y="adet",
    )

    st.divider()

    # -----------------------------------------------------
    # Bank record count
    # -----------------------------------------------------
    st.subheader("Banka Bazında Kayıt Sayısı")

    banka_df = filtreli_df["banka_adi"].value_counts().reset_index()
    banka_df.columns = ["banka_adi", "adet"]

    st.bar_chart(
        banka_df,
        x="banka_adi",
        y="adet",
    )

    st.divider()

    # -----------------------------------------------------
    # Profit share comparison
    # -----------------------------------------------------
    st.subheader("Kâr Payı Oranı Karşılaştırması")

    if not kolon_var_mi(filtreli_df, "kar_payi_orani"):
        st.info("Veri setinde kâr payı oranı kolonu bulunamadı.")
    else:
        kar_payi_df = (
            filtreli_df.dropna(subset=["kar_payi_orani"])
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
                y="kar_payi_orani",
            )

            st.dataframe(
                kar_payi_df.rename(
                    columns={
                        "banka_adi": "Banka",
                        "kar_payi_orani": "En Düşük Kâr Payı Oranı (%)",
                    }
                ),
                use_container_width=True,
                hide_index=True,
            )

    st.divider()

    # -----------------------------------------------------
    # Maturity comparison
    # -----------------------------------------------------
    st.subheader("Vade Karşılaştırması")

    if not kolon_var_mi(filtreli_df, "vade_ay"):
        st.info("Veri setinde vade kolonu bulunamadı.")
    else:
        vade_df = (
            filtreli_df.dropna(subset=["vade_ay"])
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
                y="vade_ay",
            )

            st.dataframe(
                vade_df.rename(
                    columns={
                        "banka_adi": "Banka",
                        "vade_ay": "En Uzun Vade (Ay)",
                    }
                ),
                use_container_width=True,
                hide_index=True,
            )

    st.divider()

    # -----------------------------------------------------
    # Reward comparison
    # -----------------------------------------------------
    st.subheader("Ödül / Avantaj Miktarı Karşılaştırması")

    if not kolon_var_mi(filtreli_df, "odul_miktari_tl"):
        st.info("Veri setinde ödül miktarı kolonu bulunamadı.")
    else:
        odul_df = (
            filtreli_df.dropna(subset=["odul_miktari_tl"])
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
                y="odul_miktari_tl",
            )

            st.dataframe(
                odul_df.rename(
                    columns={
                        "banka_adi": "Banka",
                        "odul_miktari_tl": "En Yüksek Ödül Miktarı (TL)",
                    }
                ),
                use_container_width=True,
                hide_index=True,
            )

    st.divider()

    # -----------------------------------------------------
    # Detailed table
    # -----------------------------------------------------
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
        "kampanya_url",
    ]

    mevcut_sutunlar = [
        sutun for sutun in gosterilecek_sutunlar if sutun in filtreli_df.columns
    ]

    st.dataframe(
        filtreli_df[mevcut_sutunlar],
        use_container_width=True,
        hide_index=True,
    )

    st.download_button(
        label="📥 Filtrelenmiş veriyi CSV indir",
        data=filtreli_df[mevcut_sutunlar].to_csv(
            index=False,
            encoding="utf-8-sig",
        ),
        file_name="filtrelenmis_kampanyalar.csv",
        mime="text/csv",
    )

    st.divider()

    # -----------------------------------------------------
    # Chatbot
    # -----------------------------------------------------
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
            st.dataframe(
                cevap,
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.success(cevap)


if __name__ == "__main__":
    main()