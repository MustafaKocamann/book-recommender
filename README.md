# 📚 BookWise - AI Kitap Öneri Sistemi

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-green?logo=flask&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data-purple?logo=pandas&logoColor=white)
![Render](https://img.shields.io/badge/Deployed-Render-46E3B7?logo=render&logoColor=white)

**Yapay zeka destekli kişiselleştirilmiş kitap öneri sistemi**

[🌐 Canlı Demo](https://book-recommender-7yhj.onrender.com) • [📖 Dokümantasyon](#-nasıl-çalışır) • [🚀 Kurulum](#️-kurulum)

</div>

---

## 🎯 Proje Hakkında

BookWise, **Collaborative Filtering** (İşbirlikçi Filtreleme) ve **Popularity Based** (Popülerlik Tabanlı) algoritmaları kullanarak kullanıcılara kişiselleştirilmiş kitap önerileri sunan bir makine öğrenmesi projesidir.

### ✨ Özellikler

- 📚 **270,000+** kitap veritabanı
- ⭐ **1M+** kullanıcı değerlendirmesi  
- 👥 **278,000+** kullanıcı verisi
- 🤖 **AI tabanlı** öneri sistemi
- 🎨 **Modern & Responsive** tasarım
- ⚡ **Gerçek zamanlı** öneriler

---

## 🌐 Canlı Demo

### 🔗 [https://book-recommender-7yhj.onrender.com](https://book-recommender-7yhj.onrender.com)

| Sayfa | Link |
|-------|------|
| 🏠 Ana Sayfa | [/](https://book-recommender-7yhj.onrender.com) |
| 🔍 Kitap Önerisi | [/recommend](https://book-recommender-7yhj.onrender.com/recommend) |
| 📧 İletişim | [/contact](https://book-recommender-7yhj.onrender.com/contact) |

> ⚠️ **Not:** Ücretsiz Render planında site 15 dakika kullanılmazsa uyku moduna geçer. İlk ziyarette 30-50 saniye bekleyebilirsiniz.

---

## 🧠 Nasıl Çalışır?

### 1️⃣ Popülerlik Tabanlı Öneri (Popularity Based)
- En çok değerlendirme alan kitaplar
- En yüksek ortalama puana sahip kitaplar
- **Cold Start Problem** çözümü (yeni kullanıcılar için)

### 2️⃣ İşbirlikçi Filtreleme (Collaborative Filtering)
```
"X kitabını beğenen kullanıcılar, Y kitabını da beğendi"
```
- **Cosine Similarity** algoritması
- Kullanıcı-Kitap matrisi analizi
- Kişiselleştirilmiş öneriler

### 📊 Algoritma Akışı

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Veri Yükleme  │ ──► │  Veri Temizleme │ ──► │  Pivot Tablo    │
│   (CSV Files)   │     │  (Filtering)    │     │  (User-Item)    │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                                                        │
                                                        ▼
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Öneri Üret    │ ◄── │  Sıralama       │ ◄── │ Cosine Similarity│
│   (Top-N)       │     │  (Ranking)      │     │  (Similarity)   │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

---

## 🛠️ Kurulum

### Gereksinimler
- Python 3.11+
- pip

### Adımlar

```bash
# 1. Repo'yu klonla
git clone https://github.com/MustafaKocamann/book-recommender.git
cd book-recommender

# 2. Sanal ortam oluştur
python -m venv venv

# 3. Aktif et (Windows)
venv\Scripts\activate

# 4. Bağımlılıkları yükle
pip install -r requirements.txt

# 5. Uygulamayı çalıştır
python app.py
```

Tarayıcıda aç: `http://localhost:5000`

---

## 📁 Proje Yapısı

```
book-recommender/
├── 📄 app.py                 # Flask web uygulaması
├── 📄 main.py                # Model eğitimi ve veri işleme
├── 📄 requirements.txt       # Python bağımlılıkları
├── 📄 Procfile              # Render deployment
├── 📄 runtime.txt           # Python versiyonu
│
├── 📂 templates/            # HTML şablonları
│   ├── base.html           # Ana şablon (navbar, footer, CSS)
│   ├── index.html          # Ana sayfa - Popüler kitaplar
│   ├── recommend.html      # Öneri sayfası
│   └── contact.html        # İletişim sayfası
│
├── 📂 data/                 # Veri setleri
│   ├── Books.csv           # 271,360 kitap
│   ├── Users.csv           # 278,858 kullanıcı
│   └── Ratings.csv         # 1,149,780 değerlendirme
│
└── 📂 models/               # Eğitilmiş modeller
    ├── popular.pkl         # Popüler kitaplar
    ├── books.pkl           # Kitap verileri
    ├── pt.pkl              # Pivot tablo
    └── similarity_scores.pkl # Benzerlik matrisi
```

---

## 🔧 Kullanılan Teknolojiler

| Kategori | Teknoloji |
|----------|-----------|
| **Backend** | Flask, Python |
| **ML/AI** | Scikit-learn, NumPy, Pandas |
| **Frontend** | Bootstrap 5, HTML5, CSS3 |
| **Deployment** | Render, Gunicorn |
| **Versiyon Kontrolü** | Git, GitHub |

---

## 📊 Veri Seti

**Book-Crossing Dataset** kullanılmaktadır.

| Dosya | Kayıt Sayısı | Açıklama |
|-------|-------------|----------|
| Books.csv | 271,360 | ISBN, Başlık, Yazar, Yayıncı, Kapak URL |
| Users.csv | 278,858 | User-ID, Lokasyon, Yaş |
| Ratings.csv | 1,149,780 | User-ID, ISBN, Book-Rating (0-10) |

---

## 👨‍💻 Geliştirici

<div align="center">

**Mustafa Kocaman**

[![GitHub](https://img.shields.io/badge/GitHub-MustafaKocamann-181717?logo=github&logoColor=white)](https://github.com/MustafaKocamann)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin&logoColor=white)](https://linkedin.com/in/mustafakocamann)

</div>

---

## 📝 Lisans

Bu proje MIT Lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

---

<div align="center">

⭐ **Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!** ⭐

</div>
