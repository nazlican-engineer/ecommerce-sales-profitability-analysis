# E-Ticaret Satış ve Kârlılık Analizi

## Yönetici Özeti

- 2025 yılı içerisinde teslim edilen 323 siparişten toplam 644.968,20 TL satış geliri ve 256.228,20 TL brüt kâr elde edilmiştir.
- Spor kategorisi, 240.068,30 TL satış geliri ve 94.568,30 TL brüt kâr ile her iki göstergede de lider kategoridir.
- Ofis kategorisi, yaklaşık %46,67 brüt kâr marjıyla satış gelirine oranla en yüksek kârlılığı sağlayan kategoridir.
- Eylül ayı, satış geliri ve toplam brüt kâr açısından yılın en başarılı ayıdır.
- Genel brüt kâr marjı %39,73 olarak hesaplanmıştır.

## Projenin Amacı

Bu proje, e-ticaret sipariş verilerini kullanarak ürün kategorilerinin satış ve kârlılık performanslarını değerlendirmek amacıyla geliştirilmiştir.

Proje kapsamında veri temizleme, keşifsel veri analizi, finansal metriklerin hesaplanması, SQL analizi, veri görselleştirme ve interaktif dashboard geliştirme çalışmaları gerçekleştirilmiştir.

## Araştırma Sorusu

**Satış geliri en yüksek ürün kategorisi, aynı zamanda en yüksek toplam brüt kârı sağlayan kategori midir?**

**Cevap:** Evet. Spor kategorisi hem satış geliri hem de toplam brüt kâr açısından en yüksek performansı göstermektedir.

## Canlı Dashboard

Streamlit ile geliştirilen interaktif dashboard üzerinden kategori ve tarih filtreleri kullanılarak satış ve kârlılık performansı incelenebilir.

[Canlı Dashboard'u Görüntüle](https://nazlican-ecommerce-analysis.streamlit.app/)

Dashboard kapsamında:

- Toplam satış geliri
- Toplam brüt kâr
- Brüt kâr marjı
- Teslim edilen sipariş sayısı
- Kategori bazlı satış ve kârlılık karşılaştırmaları
- Aylık satış ve kâr trendleri
- Filtrelere göre güncellenen analiz sonuçları

sunulmaktadır.

## Veri Seti

Veri seti, eğitim kapsamında bir eğitmen tarafından paylaşılmış e-ticaret sipariş verilerinden oluşmaktadır.

| Özellik                             | Açıklama           |
| ----------------------------------- | ------------------ |
| Veri formatı                        | Excel              |
| Analiz dönemi                       | Ocak – Aralık 2025 |
| Başlangıç kayıt sayısı              | 412                |
| Temizleme sonrası kayıt sayısı      | 392                |
| Analize dahil edilen sipariş sayısı | 323                |
| Ürün kategorisi sayısı              | 4                  |

**Veri kaynağı:** Eğitim kapsamında eğitmen tarafından sağlanan veri seti.

**Kullanım izni:** Eğitmenin paylaşım izni bulunmaktadır. Standart bir açık veri lisansı henüz doğrulanmamıştır.

Ham veri seti ve müşteri kimlik bilgileri içeren temizlenmiş veri dosyası repository dışında tutulmuştur. Dashboard için müşteri ve sipariş kimlik bilgilerini içermeyen ayrı bir veri dosyası hazırlanmıştır.

## Veri Temizleme ve Ön İşleme

Analiz öncesinde aşağıdaki işlemler gerçekleştirilmiştir:

- Veri tipleri ve eksik değerler kontrol edilmiştir.
- Tekrar eden 12 kayıt kaldırılmıştır.
- Eksik indirim oranları, indirim uygulanmadığı varsayımıyla sıfır olarak doldurulmuştur.
- Ürün adedi eksik olan 8 kayıt, finansal hesaplamaların doğruluğunu korumak amacıyla analiz dışında bırakılmıştır.
- Şehir, müşteri adı, ürün kodu ve kategori alanlarındaki yazım farklılıkları standartlaştırılmıştır.
- Ürün adedi tam sayı veri tipine dönüştürülmüştür.
- Fiyat, maliyet ve indirim değerleri kontrol edilmiştir.
- Finansal analiz kapsamında yalnızca teslim edilen siparişler değerlendirilmiştir.

## Finansal Metrikler

Analiz kapsamında dört temel finansal metrik hesaplanmıştır.

| Metrik             | Hesaplama                                |
| ------------------ | ---------------------------------------- |
| Satış Geliri       | Adet × Birim Fiyat × (1 − İndirim Oranı) |
| Toplam Maliyet     | Adet × Birim Maliyet                     |
| Brüt Kâr           | Satış Geliri − Toplam Maliyet            |
| Brüt Kâr Marjı (%) | (Brüt Kâr / Satış Geliri) × 100          |

Kategori bazlı brüt kâr marjı, toplam brüt kârın toplam satış gelirine oranlanmasıyla hesaplanmıştır.

## Analiz Sonuçları

### Kategori Bazlı Satış ve Kârlılık

| Kategori    | Satış Geliri (TL) |  Brüt Kâr (TL) | Brüt Kâr Marjı |
| ----------- | ----------------: | -------------: | -------------: |
| Spor        |        240.068,30 |      94.568,30 |         %39,39 |
| Elektronik  |        168.035,70 |      64.985,70 |         %38,67 |
| Ev ve Yaşam |        164.780,55 |      63.030,55 |         %38,25 |
| Ofis        |         72.083,65 |      33.643,65 |         %46,67 |
| **Toplam**  |    **644.968,20** | **256.228,20** |     **%39,73** |

Spor kategorisi toplam satış geliri ve brüt kâr açısından liderken, Ofis kategorisi brüt kâr marjı açısından liderdir.

Bu sonuç, yüksek satış gelirinin her zaman en yüksek kâr marjı anlamına gelmediğini göstermektedir.

### Aylık Performans

Eylül ayı, 89.869,85 TL satış geliri ve 32.139,85 TL brüt kâr ile yılın en yüksek performans gösteren ayıdır.

Nisan ayı ise satış geliri ve brüt kâr açısından yılın en düşük performans gösteren ayıdır.

## Veri Görselleştirme

Plotly kullanılarak kategori bazlı satış geliri, brüt kâr, brüt kâr marjı ve aylık finansal performans görselleştirilmiştir.

Grafikler, kategoriler arasındaki performans farklılıklarının ve dönemsel değişimlerin daha kolay yorumlanmasını sağlamaktadır.

## SQL Analizi

Pandas ile gerçekleştirilen kategori bazlı satış ve kârlılık analizi, DuckDB kullanılarak SQL sorguları ile de gerçekleştirilmiştir.

SQL analizi ayrı bir Jupyter Notebook içerisinde sunulmuştur.

## Kullanılan Teknolojiler

- Python 3.12
- Pandas
- DuckDB
- Plotly
- Streamlit
- Jupyter Notebook
- uv
- Visual Studio Code
- Git ve GitHub

## Proje Dosyaları

| Dosya                          | Açıklama                                          |
| ------------------------------ | ------------------------------------------------- |
| notebooks/sales_analysis.ipynb | Veri temizleme, finansal analiz ve görselleştirme |
| notebooks/sql_analysis.ipynb   | DuckDB ile SQL analizi                            |
| data/dashboard_data.csv        | Dashboard için hazırlanan veri seti               |
| app.py                         | Streamlit dashboard uygulaması                    |
| requirements.txt               | Dashboard kütüphane bağımlılıkları                |
| pyproject.toml                 | Proje yapılandırması ve bağımlılıklar             |
| uv.lock                        | Bağımlılık sürümlerinin kayıt dosyası             |
| README.md                      | Proje dokümantasyonu                              |

## Kurulum ve Çalıştırma

Repository'yi bilgisayarınıza klonlayın:

```bash
git clone https://github.com/nazlican-engineer/ecommerce-sales-profitability-analysis.git
```

Proje dizinine geçin:

```bash
cd ecommerce-sales-profitability-analysis
```

Proje bağımlılıklarını yükleyin:

```bash
uv sync
```

Streamlit uygulamasını çalıştırın:

```bash
uv run python -m streamlit run app.py
```

Notebook analizlerinin baştan çalıştırılabilmesi için paylaşılmayan ham veri dosyasına erişim gerekmektedir.

## Analizin Sınırlılıkları

- Analiz yalnızca 2025 yılına ait veri setini kapsamaktadır.
- Finansal hesaplamalara yalnızca teslim edilen siparişler dahil edilmiştir.
- Eksik indirim oranlarının sıfır kabul edilmesi bir varsayımdır.
- Ürün adedi eksik olan kayıtların çıkarılması analiz sonuçlarını etkileyebilir.
- Brüt kâr hesaplamalarına işletme giderleri, vergiler ve diğer operasyonel giderler dahil edilmemiştir.
- Bulgular mevcut veri setiyle sınırlıdır ve tüm e-ticaret sektörüne genellenemez.
