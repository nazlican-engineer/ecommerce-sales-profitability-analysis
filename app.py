
# Gerekli kütüphaneleri içe aktarıyoruz.
import streamlit as st
import pandas as pd
import plotly.express as px


# SAYFA AYARLARI

st.set_page_config(
    page_title="Satış ve Kârlılık Dashboard",
    page_icon="📊",
    layout="wide"
)


# DASHBOARD TASARIMI

# CSS kullanarak dashboard'un görsel tasarımını düzenliyoruz.
st.markdown("""
<style>

    /* Ana sayfanın arka planı */
    .stApp {
        background-color: #EEF2F7;
        color: #142B49;
    }

    /* Üst menünün arka planı */
    [data-testid="stHeader"] {
        background-color: #EEF2F7;
    }

    /* Sayfa kenar boşlukları */
    .block-container {
        padding-top: 3rem;
        padding-bottom: 2rem;
    }

    /* Sol filtre menüsü */
    [data-testid="stSidebar"] {
        background-color: #142B49;
    }

    /* Filtre menüsündeki başlık ve etiketler */
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] label p {
        color: #FFFFFF !important;
    }

    /* Ana başlık paneli */
    .dashboard-header {
        background-color: #142B49;
        padding: 25px;
        border-radius: 14px;
        margin-bottom: 20px;
        border-left: 6px solid #10B981;
    }

    .dashboard-header h1 {
        color: #FFFFFF !important;
        font-size: 30px;
        margin: 0;
        padding: 0;
    }

    .dashboard-header p {
        color: #CBD5E1;
        font-size: 15px;
        margin-top: 10px;
        margin-bottom: 0;
    }

    /* Bölüm başlıkları */
    h2, h3 {
        color: #142B49 !important;
    }

    /* KPI kartlarının tasarımı */
    .kpi-card {
        background-color: #FFFFFF;
        border-radius: 12px;
        padding: 18px 12px;
        border-top: 5px solid #2563EB;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.07);
        min-height: 120px;
        text-align: center;
        box-sizing: border-box;
    }

    /* KPI kartlarının başlıkları */
    .kpi-label {
        color: #64748B;
        font-size: 14px;
        font-weight: 500;
        margin-bottom: 12px;
    }

    /* Sayıların kesilmesini önlüyoruz */
    .kpi-value {
        color: #142B49;
        font-size: clamp(17px, 1.5vw, 26px);
        font-weight: 700;
        white-space: normal;
        overflow-wrap: anywhere;
        line-height: 1.4;
    }

    /* Grafik panelleri */
    [data-testid="stPlotlyChart"] {
        background-color: #FFFFFF;
        border-radius: 12px;
        padding: 10px;
        box-shadow: 0 3px 8px rgba(0, 0, 0, 0.05);
    }

    /* Araştırma sorusunun bulunduğu panel */
    .research-card {
        background-color: #FFFFFF;
        border-left: 5px solid #2563EB;
        border-radius: 12px;
        padding: 22px;
        margin-bottom: 15px;
    }

    .research-card h3 {
        color: #142B49;
        margin-top: 0;
    }

    .research-card p {
        color: #334155;
        font-size: 16px;
        line-height: 1.6;
    }

</style>
""", unsafe_allow_html=True)


# DASHBOARD BAŞLIĞI

st.markdown("""
<div class="dashboard-header">
    <h1>📊 E-Ticaret Satış ve Kârlılık Dashboard</h1>
    <p>2025 Yılı Finansal Performans ve Ürün Kategorisi Analizi</p>
</div>
""", unsafe_allow_html=True)


# VERİ YÜKLEME VE FİNANSAL HESAPLAMALAR

# Dashboard için hazırladığımız veri setini yüklüyoruz.
df = pd.read_csv("data/dashboard_data.csv")

# Tarih sütununu tarih veri tipine dönüştürüyoruz.
df["Tarih"] = pd.to_datetime(df["Tarih"])

# Yalnızca teslim edilmiş siparişleri seçiyoruz.
sales = df[df["Durum"] == "Teslim Edildi"].copy()

# Satış gelirini hesaplıyoruz.
sales["SatisGeliri"] = (
    sales["Adet"] * sales["BirimFiyat"] *
    (1 - sales["IndirimOrani"])
)

# Toplam maliyeti hesaplıyoruz.
sales["ToplamMaliyet"] = (
    sales["Adet"] * sales["BirimMaliyet"]
)

# Brüt kârı hesaplıyoruz.
sales["BrutKar"] = (
    sales["SatisGeliri"] - sales["ToplamMaliyet"]
)


# FİLTRELER

st.sidebar.title("🎛️ Filtreler")

# Ürün kategorilerini listeliyoruz.
kategoriler = sorted(sales["Kategori"].unique().tolist())

# Kullanıcının birden fazla kategori seçmesini sağlıyoruz.
secili_kategoriler = st.sidebar.multiselect(
    "Ürün Kategorisi",
    kategoriler,
    default=kategoriler
)

# Tarih aralığı seçimi oluşturuyoruz.
tarih_araligi = st.sidebar.date_input(
    "Tarih Aralığı",
    value=(
        sales["Tarih"].min().date(),
        sales["Tarih"].max().date()
    ),
    min_value=sales["Tarih"].min().date(),
    max_value=sales["Tarih"].max().date(),
    format="DD/MM/YYYY"
)

# Kategori seçimine göre verileri filtreliyoruz.
sales = sales[sales["Kategori"].isin(secili_kategoriler)]

# Tarih seçimine göre verileri filtreliyoruz.
if len(tarih_araligi) == 2:
    baslangic, bitis = tarih_araligi

    sales = sales[
        (sales["Tarih"].dt.date >= baslangic) &
        (sales["Tarih"].dt.date <= bitis)
    ].copy()

else:
    st.info("Lütfen başlangıç ve bitiş tarihlerini seçiniz.")
    st.stop()

# Seçilen filtrelere uygun veri olup olmadığını kontrol ediyoruz.
if sales.empty:
    st.warning("Seçilen filtrelere uygun sipariş bulunamadı.")
    st.stop()


# TEMEL PERFORMANS GÖSTERGELERİ (KPI)

st.subheader("Genel Performans Göstergeleri")

# Finansal göstergelerimizi hesaplıyoruz.
toplam_gelir = sales["SatisGeliri"].sum()
toplam_kar = sales["BrutKar"].sum()

kar_marji = (
    (toplam_kar / toplam_gelir) * 100
    if toplam_gelir != 0 else 0
)

# Her satır bir siparişi temsil ettiği için satır sayısını hesaplıyoruz.
siparis_sayisi = len(sales)

# TÜRKÇE SAYI FORMATLAMA

# Sayıları Türkçe sayı formatına dönüştüren fonksiyon.
def sayi_formatla(deger):
    return (
        f"{deger:,.2f}"
        .replace(",", "_")
        .replace(".", ",")
        .replace("_", ".")
    )


# KPI KARTLARI

# KPI kartlarımızı oluşturmak için bir fonksiyon tanımlıyoruz.
def kpi_karti(baslik, deger, renk):

    st.markdown(f"""
    <div class="kpi-card" style="border-top-color: {renk};">
        <div class="kpi-label">{baslik}</div>
        <div class="kpi-value">{deger}</div>
    </div>
    """, unsafe_allow_html=True)


# Yan yana dört KPI kartı oluşturuyoruz.
col1, col2, col3, col4 = st.columns(4)

with col1:
    kpi_karti(
        "💰 Toplam Satış Geliri",
        f"{sayi_formatla(toplam_gelir)} ₺",
        "#2563EB"
    )

with col2:
    kpi_karti(
        "📈 Toplam Brüt Kâr",
        f"{sayi_formatla(toplam_kar)} ₺",
        "#10B981"
    )

with col3:
    kpi_karti(
        "🎯 Brüt Kâr Marjı",
        f"%{sayi_formatla(kar_marji)}",
        "#8B5CF6"
    )

with col4:
    kpi_karti(
        "📦 Teslim Edilen Sipariş",
        siparis_sayisi,
        "#F59E0B"
    )

st.divider()


# KATEGORİ BAZLI ANALİZ

# Finansal metrikleri kategorilere göre gruplandırıyoruz.
kategori_analizi = sales.groupby("Kategori")[
    ["SatisGeliri", "ToplamMaliyet", "BrutKar"]
].sum().reset_index()

# Kategori bazında brüt kâr marjını hesaplıyoruz.
kategori_analizi["KarMarji"] = (
    kategori_analizi["BrutKar"] /
    kategori_analizi["SatisGeliri"]
) * 100

# Grafiklerde kullanılacak kategori renklerini belirliyoruz.
kategori_renkleri = {
    "Spor": "#2563EB",
    "Elektronik": "#10B981",
    "Ev ve Yaşam": "#8B5CF6",
    "Ofis": "#F59E0B"
}

# Grafiklerde kullanılacak finansal metrik isimlerini düzenliyoruz.
grafik_verisi = kategori_analizi.rename(columns={
    "SatisGeliri": "Satış Geliri",
    "BrutKar": "Brüt Kâr"
})


# GRAFİK 1 - SATIŞ GELİRİ VE BRÜT KÂR KARŞILAŞTIRMASI

st.subheader("Kategori Bazlı Performans")

# Grafiklerimizi yan yana yerleştiriyoruz.
grafik1, grafik2 = st.columns(2)

with grafik1:

    fig1 = px.bar(
        grafik_verisi.sort_values(
            "Satış Geliri",
            ascending=False
        ),
        x="Kategori",
        y=["Satış Geliri", "Brüt Kâr"],
        barmode="group",
        title="Satış Geliri ve Brüt Kâr Karşılaştırması",
        labels={
            "Kategori": "Ürün Kategorisi",
            "value": "Tutar (TL)",
            "variable": "Finansal Metrik"
        },
        color_discrete_sequence=["#2563EB", "#10B981"],
        template="plotly_white"
    )

    # Grafik açıklamalarını yatay olarak yerleştiriyoruz.
    fig1.update_layout(
        height=380,
        legend_title_text="",
        legend=dict(orientation="h", y=-0.25),
        separators=",."
    )

    st.plotly_chart(fig1, width="stretch")


# GRAFİK 2 - BRÜT KÂR DAĞILIMI

with grafik2:

    # Halka grafik negatif kâr değerlerini gösteremez.
    if (kategori_analizi["BrutKar"] >= 0).all() and toplam_kar > 0:

        fig2 = px.pie(
            kategori_analizi,
            names="Kategori",
            values="BrutKar",
            color="Kategori",
            title="Brüt Kârın Kategorilere Göre Dağılımı",
            hole=0.60,
            color_discrete_map=kategori_renkleri,
            template="plotly_white"
        )

        # Halka grafiğin üzerinde yüzdelik değerleri gösteriyoruz.
        fig2.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        fig2.update_layout(
            height=380,
            legend_title_text="",
            separators=",."
        )

        st.plotly_chart(fig2, width="stretch")

    else:
        st.info(
            "Negatif veya sıfır toplam kâr nedeniyle "
            "halka grafik gösterilemiyor."
        )


# GRAFİK 3 - BRÜT KÂR MARJI

grafik3, grafik4 = st.columns(2)

with grafik3:

    fig3 = px.bar(
        kategori_analizi.sort_values("KarMarji"),
        x="KarMarji",
        y="Kategori",
        orientation="h",
        title="Kategori Bazında Brüt Kâr Marjı",
        labels={
            "Kategori": "Ürün Kategorisi",
            "KarMarji": "Brüt Kâr Marjı (%)"
        },
        color="Kategori",
        color_discrete_map=kategori_renkleri,
        text="KarMarji",
        template="plotly_white"
    )

    # Sütunların üzerinde kâr marjı değerlerini gösteriyoruz.
    fig3.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="auto"
    )

    fig3.update_layout(
        height=380,
        showlegend=False,
        separators=",."
    )

    st.plotly_chart(fig3, width="stretch")


# GRAFİK 4 - AYLIK SATIŞ VE KÂRLILIK DEĞİŞİMİ

# Siparişleri ay bazında gruplandırıyoruz.
sales["Ay"] = sales["Tarih"].dt.to_period("M").astype(str)

aylik_analiz = sales.groupby("Ay")[
    ["SatisGeliri", "BrutKar"]
].sum().reset_index()

# Grafik açıklamalarını Türkçeleştiriyoruz.
aylik_analiz = aylik_analiz.rename(columns={
    "SatisGeliri": "Satış Geliri",
    "BrutKar": "Brüt Kâr"
})

with grafik4:

    fig4 = px.line(
        aylik_analiz,
        x="Ay",
        y=["Satış Geliri", "Brüt Kâr"],
        title="Aylık Satış ve Kârlılık Değişimi",
        labels={
            "Ay": "Ay",
            "value": "Tutar (TL)",
            "variable": "Finansal Metrik"
        },
        markers=True,
        color_discrete_sequence=["#2563EB", "#10B981"],
        template="plotly_white"
    )

    # Çizgilerin kalınlığını artırıyoruz.
    fig4.update_traces(
        line=dict(width=3),
        marker=dict(size=7)
    )

    fig4.update_layout(
        height=380,
        legend_title_text="",
        legend=dict(orientation="h", y=-0.25),
        separators=",."
    )

    st.plotly_chart(fig4, width="stretch")

st.divider()


# DETAYLI ANALİZ TABLOSU

st.subheader("📋 Kategori Bazlı Finansal Sonuçlar")

# Tabloyu satış gelirine göre büyükten küçüğe sıralıyoruz.
tablo = kategori_analizi.sort_values(
    "SatisGeliri",
    ascending=False
)

# Sütun isimlerini daha okunabilir hale getiriyoruz.
tablo = tablo.rename(columns={
    "SatisGeliri": "Satış Geliri (TL)",
    "ToplamMaliyet": "Toplam Maliyet (TL)",
    "BrutKar": "Brüt Kâr (TL)",
    "KarMarji": "Brüt Kâr Marjı (%)"
})

# Finansal sonuçları tablo olarak gösteriyoruz.
st.dataframe(
    tablo.round(2),
    width="stretch",
    hide_index=True
)

st.divider()


# ANALİZ SONUÇLARI

st.subheader("💡 Öne Çıkan Bulgular")

# En yüksek satış gelirine sahip kategoriyi belirliyoruz.
en_yuksek_gelir = kategori_analizi.loc[
    kategori_analizi["SatisGeliri"].idxmax(),
    "Kategori"
]

# En yüksek brüt kâra sahip kategoriyi belirliyoruz.
en_yuksek_kar = kategori_analizi.loc[
    kategori_analizi["BrutKar"].idxmax(),
    "Kategori"
]

# En yüksek brüt kâr marjına sahip kategoriyi belirliyoruz.
en_yuksek_marj = kategori_analizi.loc[
    kategori_analizi["KarMarji"].idxmax(),
    "Kategori"
]

# Bulgularımızı kullanıcıya gösteriyoruz.
st.caption("Bulgular seçilen kategori ve tarih filtrelerine göre hesaplanmaktadır.")

st.success(
    f"En yüksek satış gelirine sahip kategori: "
    f"{en_yuksek_gelir}"
)

st.info(
    f"En yüksek toplam brüt kâra sahip kategori: "
    f"{en_yuksek_kar}"
)

st.info(
    f"En yüksek brüt kâr marjına sahip kategori: "
    f"{en_yuksek_marj}"
)

st.divider()


# ARAŞTIRMA SORUSU VE CEVABI

# Araştırma sorumuzu ayrı bir panelde gösteriyoruz.
st.markdown("""
<div class="research-card">
    <h3>🔍 Araştırma Sorusu</h3>
    <p>
        Satış geliri en yüksek ürün kategorisi,
        aynı zamanda en yüksek toplam brüt kârı
        sağlayan kategori midir?
    </p>
</div>
""", unsafe_allow_html=True)

st.subheader("Araştırma Sorusunun Cevabı")

# Karşılaştırma için en az iki kategori bulunmasını kontrol ediyoruz.
if len(kategori_analizi) < 2:

    st.warning(
        "Kategoriler arasında karşılaştırma yapabilmek için "
        "en az iki ürün kategorisine ait veri bulunmalıdır."
    )

elif en_yuksek_gelir == en_yuksek_kar:

    st.success(
        f"Evet. Seçilen filtreler kapsamında "
        f"{en_yuksek_gelir} kategorisi hem en yüksek "
        "satış gelirine hem de en yüksek toplam "
        "brüt kâra sahiptir."
    )

else:

    st.info(
        f"Hayır. En yüksek satış gelirine sahip kategori "
        f"{en_yuksek_gelir}, en yüksek toplam brüt kâra "
        f"sahip kategori ise {en_yuksek_kar} kategorisidir."
    )

st.caption(
    "Not: Brüt kâr hesaplamasına işletme giderleri, "
    "vergiler ve diğer operasyonel giderler dahil değildir."
)

st.divider()


# DASHBOARD ALT BİLGİSİ

st.caption(
    "E-Ticaret Satış ve Kârlılık Analizi | "
    "Python • Pandas • DuckDB • Plotly • Streamlit"
)
