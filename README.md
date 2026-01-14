# BookWise - Kitap Öneri Sistemi

AI destekli kitap öneri sistemi. Collaborative Filtering algoritması kullanarak kişiselleştirilmiş kitap önerileri sunar.

## 🚀 Özellikler

- 📚 270,000+ kitap veritabanı
- ⭐ 1M+ kullanıcı değerlendirmesi
- 🤖 AI tabanlı öneri sistemi
- 🎨 Modern ve responsive tasarım

## 🛠️ Kurulum

```bash
# Sanal ortam oluştur
python -m venv venv

# Aktif et (Windows)
venv\Scripts\activate

# Bağımlılıkları yükle
pip install -r requirements.txt

# Uygulamayı çalıştır
python app.py
```

## 📁 Proje Yapısı

```
books_reccomender/
├── app.py              # Flask uygulaması
├── main.py             # Veri işleme ve model eğitimi
├── requirements.txt    # Python bağımlılıkları
├── Procfile           # Heroku deployment
├── templates/
│   ├── base.html      # Ana şablon
│   ├── index.html     # Ana sayfa
│   ├── recommend.html # Öneri sayfası
│   └── contact.html   # İletişim sayfası
├── Books.csv          # Kitap verileri
├── Users.csv          # Kullanıcı verileri
├── Ratings.csv        # Değerlendirme verileri
└── *.pkl              # Pickle dosyaları
```

## 🌐 Canlı Demo

[BookWise Live](https://your-app-url.com)

## 📝 Lisans

MIT License
