# Katılım Bankacılığı Kampanya Analiz Dashboard

Bu proje, katılım bankalarının web sitelerinde yer alan kampanya ve ürün metinlerini Python ile toplayarak finansal bilgileri çıkarmayı, standartlaştırmayı ve karşılaştırmalı olarak sunmayı amaçlayan bir NLP ve veri analizi prototipidir.

Proje kapsamında kampanya metinlerinden kâr payı oranı, vade, finansman tutarı, ödül/puan/avantaj miktarı, masraf bilgisi, hedef kitle ve kampanya türü gibi bilgiler çıkarılır. Elde edilen veriler dashboard ve yerel chatbot aracılığıyla kullanıcıya sunulur.

---

## Proje Amacı

Bu projenin amacı, katılım bankacılığı kampanyalarına ait dağınık ve metin tabanlı bilgileri otomatik olarak analiz etmek ve kullanıcıların farklı bankalara ait kampanyaları daha kolay karşılaştırabilmesini sağlamaktır.

Proje özellikle şu hedeflere odaklanır:

- Katılım bankalarının kampanya sayfalarından veri toplama
- Kampanya metinlerinden finansal bilgileri çıkarma
- Verileri standart tablo formatına dönüştürme
- Banka, kampanya türü, kâr payı, vade ve ödül bilgilerine göre karşılaştırma yapma
- Kullanıcı dostu dashboard oluşturma
- Dış AI API kullanmadan yerel veri seti üzerinden çalışan basit bir chatbot geliştirme
- Kurum içi/on-premise çalışmaya uygun açık kaynaklı Python prototipi sunma

---

## Temel Özellikler

- Python tabanlı veri toplama
- Katılım bankası web sitelerinden kampanya bağlantılarını bulma
- Kampanya metinlerini çekme ve temizleme
- Kâr payı oranı, vade, finansman tutarı ve ödül miktarı çıkarımı
- Kampanya türü sınıflandırması
- Veri kalite filtreleme
- Karşılaştırma veri seti oluşturma
- Streamlit dashboard
- Yerel ve kural tabanlı kampanya chatbotu
- GitHub’a veri dosyası yüklemeden otomatik veri üretme

---

## Sistem Gereksinimleri

### Yazılım Gereksinimleri

- Python 3.10 veya üzeri
- Önerilen Python sürümü: Python 3.11 veya Python 3.12
- Git
- pip
- Web tarayıcısı: Chrome, Edge veya Firefox
- Banka web sitelerinden veri toplayabilmek için internet bağlantısı

### Donanım Gereksinimleri

Minimum:

- 4 GB RAM
- 1 GB boş disk alanı
- Çift çekirdekli işlemci

Önerilen:

- 8 GB RAM veya üzeri
- 2 GB boş disk alanı
- Stabil internet bağlantısı

### İşletim Sistemi

Proje aşağıdaki işletim sistemlerinde çalıştırılabilir:

- Windows 10 / Windows 11
- Linux
- macOS

Proje geliştirme ve test süreci ağırlıklı olarak Windows, VS Code ve PowerShell üzerinde yapılmıştır.

---

## Kullanılan Python Kütüphaneleri

Gerekli Python kütüphaneleri `requirements.txt` dosyasında yer almaktadır.

Başlıca kullanılan kütüphaneler:

- pandas
- requests
- beautifulsoup4
- lxml
- streamlit
- openpyxl
- python-dotenv
- matplotlib

Kurulum için:

```bash
pip install -r requirements.txt
```

---

## Proje Klasör Yapısı

```text
katilim-finans-nlp/
│
├── app/
│   └── streamlit_app.py
│
├── src/
│   ├── __init__.py
│   ├── banka_listesi.py
│   ├── manuel_linkler.py
│   ├── kampanya_linkleri.py
│   ├── veri_toplama.py
│   ├── kampanya_veri_seti.py
│   ├── kampanya_siniflandirma.py
│   ├── bilgi_cikarimi.py
│   ├── veri_temizleme.py
│   ├── veri_isleme.py
│   ├── veri_kalite.py
│   ├── karsilastirma_verisi.py
│   └── chatbot.py
│
├── pipeline_calistir.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Veri Dosyaları Hakkında Önemli Not

Bu projede `data/` klasörü GitHub’a yüklenmemektedir.

Veri dosyaları proje çalıştırıldığında otomatik olarak oluşturulur. Bu tercih sayesinde GitHub deposunda sadece kod dosyaları tutulur.

GitHub’a yüklenmeyen dosya ve klasörler:

```text
data/
.venv/
__pycache__/
*.csv
*.xlsx
```

Veri klasörü ve CSV/Excel dosyaları `pipeline_calistir.py` çalıştırıldığında otomatik oluşturulur.

---

## Kurulum

### 1. Projeyi bilgisayara indirin

GitHub üzerinden projeyi indirin veya klonlayın.

```bash
git clone <repository-url>
```

Proje klasörüne girin:

```bash
cd katilim-finans-nlp
```

---

### 2. Sanal ortam oluşturun

Windows için:

```bash
python -m venv .venv
```

Sanal ortamı aktif edin:

```bash
.venv\Scripts\activate
```

Linux / macOS için:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

### 3. Gerekli kütüphaneleri yükleyin

```bash
pip install -r requirements.txt
```

---

## Veri Setini Oluşturma

Dashboard’u çalıştırmadan önce veri setinin oluşturulması gerekir.

Aşağıdaki komut, banka listesini oluşturur, kampanya bağlantılarını toplar, kampanya metinlerini çeker, veriyi temizler, finansal bilgileri çıkarır ve karşılaştırma veri setini üretir.

```bash
python pipeline_calistir.py
```

Bu komut çalıştıktan sonra proje içinde otomatik olarak şu klasörler oluşur:

```text
data/raw/
data/processed/
```

Dashboard için ana veri dosyası şu konumda oluşturulur:

```text
data/processed/kampanyalar_karsilastirma.csv
```

---

## Dashboard’u Çalıştırma

Veri seti oluşturulduktan sonra dashboard’u başlatmak için:

```bash
python -m streamlit run app/streamlit_app.py
```

Komut çalıştıktan sonra tarayıcıda aşağıdaki yerel adres açılır:

```text
http://localhost:8501
```

Dashboard üzerinden:

- Banka seçimi yapılabilir
- Kampanya türü filtrelenebilir
- Kâr payı oranı karşılaştırılabilir
- Vade bilgileri incelenebilir
- Ödül ve avantaj miktarları karşılaştırılabilir
- Detaylı kampanya tablosu görüntülenebilir
- Filtrelenmiş veri CSV olarak indirilebilir
- Yerel chatbot üzerinden kampanyalar hakkında soru sorulabilir

---

## Chatbot Kullanımı

Dashboard içinde yer alan chatbot, dış AI API kullanmadan yerel veri seti üzerinden cevap verir.

Örnek sorular:

```text
En düşük kâr payı hangi bankada?
En uzun vade hangi bankada?
En yüksek ödül hangi bankada?
Konut kampanyalarını göster
Taşıt kampanyalarını göster
Kart kampanyalarını listele
Ziraat Katılım kampanyalarını göster
```

Chatbot, veri setindeki mevcut kayıtlar üzerinden cevap üretir.

---

## On-Premise ve Veri Güvenliği Yaklaşımı

Bu proje, bankacılık ve finans sektörünün veri güvenliği ihtiyaçları dikkate alınarak kurum içi çalışmaya uygun şekilde tasarlanmıştır.

Proje:

- Dış AI API kullanımına bağımlı değildir
- Yerel Python kodları ile çalışır
- Veri işleme sürecini kurum içinde gerçekleştirebilir
- Açık kaynak kütüphaneler kullanır
- Dashboard ve chatbot bileşenlerini yerel sunucu üzerinde çalıştırabilir
- Hassas verilerin dış servislere gönderilmesini gerektirmez

Bu yönüyle proje, on-premise kurulum senaryolarına uygun bir prototip olarak tasarlanmıştır.

---

## Pipeline Süreci

`pipeline_calistir.py` dosyası aşağıdaki adımları sırasıyla çalıştırır:

1. Gerekli klasörleri oluşturur
2. Katılım bankaları listesini hazırlar
3. Banka web sitelerinden kampanya link adaylarını toplar
4. Manuel eklenen kampanya linkleriyle otomatik linkleri birleştirir
5. Kampanya sayfalarından metinleri çeker
6. Ham veriyi temizler
7. Kampanya türü ve hedef kitle bilgilerini sınıflandırır
8. Finansal bilgileri çıkarır
9. Veri kalite filtrelemesi yapar
10. Karşılaştırmaya uygun final veri setini oluşturur

---

## Çıktı Dosyaları

Pipeline çalıştırıldığında aşağıdaki dosyalar otomatik olarak oluşturulur:

```text
data/raw/bddk_katilim_bankalari.csv
data/raw/kampanya_link_adaylari_birlesik.csv
data/raw/gercek_kampanyalar_debug.csv

data/processed/kampanyalar_temiz.csv
data/processed/kampanyalar_islenmis.csv
data/processed/kampanyalar_islenmis.xlsx
data/processed/kampanyalar_final.csv
data/processed/kampanyalar_karsilastirma.csv
data/processed/kampanyalar_karsilastirma.xlsx
```

Bu dosyalar GitHub’a yüklenmez. Kullanıcı projeyi çalıştırdığında kendi bilgisayarında yeniden oluşturulur.

---

## Sorun Giderme

### 1. `ModuleNotFoundError: No module named 'src'`

Bu hata genellikle Streamlit veya Python komutunun proje ana klasöründen çalıştırılmamasından kaynaklanır.

Doğru klasörde olduğunuzdan emin olun:

```bash
cd katilim-finans-nlp
```

Sonra tekrar çalıştırın:

```bash
python -m streamlit run app/streamlit_app.py
```

---

### 2. `requirements.txt bulunamadı` hatası

Terminalde doğru proje klasöründe olduğunuzu kontrol edin:

```bash
dir
```

Aşağıdaki dosyaları görmeniz gerekir:

```text
app/
src/
pipeline_calistir.py
requirements.txt
README.md
```

---

### 3. Dashboard verisi bulunamadı

Bu hata, veri dosyalarının henüz oluşturulmadığını gösterir.

Önce pipeline’ı çalıştırın:

```bash
python pipeline_calistir.py
```

Sonra dashboard’u başlatın:

```bash
python -m streamlit run app/streamlit_app.py
```

---

### 4. Bazı banka siteleri açılmıyor

Bazı banka web siteleri bağlantı, SSL, proxy veya erişim kısıtlamaları nedeniyle her zaman düzgün cevap vermeyebilir.

Bu durumda pipeline ilgili siteyi atlayabilir ve diğer bankalarla devam eder. Daha iyi sonuç için manuel kampanya linkleri `src/manuel_linkler.py` dosyasına eklenebilir.

---

## GitHub Notu

Bu projede GitHub’a sadece kod dosyaları yüklenmelidir.

`.gitignore` dosyasında aşağıdaki kurallar bulunmalıdır:

```gitignore
.venv/
venv/
env/

__pycache__/
*.pyc
*.pyo
*.pyd

data/

.streamlit/
.env

*.csv
*.xlsx

.DS_Store
Thumbs.db
```

Bu sayede sanal ortam, veri dosyaları, CSV/Excel çıktıları ve önbellek dosyaları GitHub’a yüklenmez.

---

## Geliştirme Ortamı

Proje aşağıdaki ortamda geliştirilmiştir:

```text
Python: 3.10+
Editor: Visual Studio Code
Dashboard: Streamlit
Operating System: Windows
Language: Python
```

---

## Gelecek Geliştirmeler

Projede ileride aşağıdaki geliştirmeler yapılabilir:

- Daha gelişmiş NLP modellerinin eklenmesi
- Türkçe metinlerde daha hassas varlık çıkarımı
- Yerel LLM entegrasyonu
- SQLite veya PostgreSQL veri tabanı desteği
- Docker ile kurulum
- Daha gelişmiş kampanya karşılaştırma algoritması
- Kullanıcı dostu arama ve öneri sistemi
- Banka bazlı otomatik güncelleme mekanizması

---

## Proje Ekibi

TMV ManasAI Participation Banking NLP Project

Copyright 2026 TMV ManasAI Team

This project was developed for the TEKNOFEST 2026 Artificial Intelligence Language Agents Competition, Scenario 2.

Project Team:
- Shatlyk Gurdov — Team Captain / ICT Teacher / Technical Development
- Danish Mujeeb — Mathematics Teacher / Analytical Thinking and Comparison Logic
- Abdulhamid Muhammad — ICT Teacher / Technical and Educational Support
- Saima Jabeen — Teacher / Educational, Documentation, and Presentation Support

The project uses open-source Python libraries and is designed as an open-source, on-premise-compatible prototype.

## Veri Politikası

Bu projede üretilen `data/` klasörü GitHub deposuna yüklenmemektedir. Veri dosyaları, `pipeline_calistir.py` çalıştırıldığında katılım bankalarının resmi web sitelerinden otomatik olarak yeniden oluşturulur.

Bu yaklaşım sayesinde repository içinde yalnızca kaynak kodlar, dokümantasyon ve veri üretim süreci paylaşılmaktadır.

## Lisans

Bu proje Apache License 2.0 lisansı ile açık kaynak olarak paylaşılmaktadır.

Proje, TEKNOFEST 2026 Yapay Zeka Dil Ajanları Yarışması 2. Senaryo kapsamında geliştirilmiştir. Kaynak kodlar, dokümantasyon ve proje bileşenleri açık kaynak kullanım yaklaşımına uygun olarak paylaşılmaktadır.

Copyright 2026 TMV ManasAI Team.