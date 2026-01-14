# ============================================================================
# 📚 BOOK RECOMMENDER SYSTEM - Kitap Öneri Sistemi
# ============================================================================
# Bu proje, Collaborative Filtering (İşbirlikçi Filtreleme) ve 
# Popularity Based (Popülerlik Tabanlı) algoritmaları kullanarak
# kullanıcılara kitap önerileri sunan bir makine öğrenmesi projesidir.
# 
# Geliştirici: Mustafa Kocaman
# Canlı Demo: https://book-recommender-7yhj.onrender.com
# GitHub: https://github.com/MustafaKocamann/book-recommender
# ============================================================================

# ============================================================================
# 1. KÜTÜPHANELER (Libraries)
# ============================================================================
# NumPy: Sayısal hesaplamalar ve matris işlemleri için
# Pandas: Veri manipülasyonu ve analizi için

import numpy as np
import pandas as pd

# ============================================================================
# 2. VERİ YÜKLEME (Data Loading)
# ============================================================================
# Book-Crossing Dataset kullanılmaktadır
# - Books.csv: 271,360 kitap bilgisi (ISBN, Başlık, Yazar, Yayıncı, Kapak URL)
# - Users.csv: 278,858 kullanıcı bilgisi (User-ID, Lokasyon, Yaş)
# - Ratings.csv: 1,149,780 değerlendirme (User-ID, ISBN, Book-Rating)

books = pd.read_csv('books.csv', low_memory=False)
users = pd.read_csv('users.csv')
ratings = pd.read_csv('ratings.csv')

# ============================================================================
# 3. VERİ KEŞFİ (Exploratory Data Analysis - EDA)
# ============================================================================
# Veri setlerinin boyutlarını, yapılarını ve kalitesini inceliyoruz

# Örnek veri görüntüleme
books['Image-URL-M'].iloc[1]
users.head()    
ratings.head()
books.head()

# Veri seti boyutları
print("=" * 50)
print("VERİ SETİ BOYUTLARI")
print("=" * 50)
print(f"Books:   {books.shape[0]:,} satır, {books.shape[1]} sütun")
print(f"Ratings: {ratings.shape[0]:,} satır, {ratings.shape[1]} sütun")
print(f"Users:   {users.shape[0]:,} satır, {users.shape[1]} sütun")

# ============================================================================
# 4. VERİ KALİTESİ KONTROLÜ (Data Quality Check)
# ============================================================================
# Eksik değerler (Missing Values) ve tekrarlayan kayıtlar (Duplicates)

print("\n" + "=" * 50)
print("EKSİK DEĞER ANALİZİ")
print("=" * 50)
print("Books eksik değerler:")
print(books.isnull().sum())
print("\nUsers eksik değerler:")
print(users.isnull().sum())
print("\nRatings eksik değerler:")
print(ratings.isnull().sum())

print("\n" + "=" * 50)
print("TEKRARLAYAN KAYIT ANALİZİ")
print("=" * 50)
print(f"Books tekrar:   {books.duplicated().sum()}")
print(f"Ratings tekrar: {ratings.duplicated().sum()}")
print(f"Users tekrar:   {users.duplicated().sum()}")

# ============================================================================
# 5. POPÜLARİTE TABANLI ÖNERİ SİSTEMİ (Popularity Based Recommender)
# ============================================================================
# Bu yöntem, en çok oy alan ve en yüksek puana sahip kitapları önerir.
# Yeni kullanıcılar için idealdir (Cold Start Problem çözümü)
# 
# Algoritma:
# 1. Kitapları değerlendirme sayısına göre grupla
# 2. Her kitabın ortalama puanını hesapla
# 3. En az 250 değerlendirme alan kitapları filtrele
# 4. Ortalama puana göre sırala

print("\n" + "=" * 50)
print("POPÜLARİTE TABANLI ÖNERİ SİSTEMİ")
print("=" * 50)

# Ratings ve Books tablolarını ISBN üzerinden birleştir (MERGE OPERATION)
ratings_with_name = ratings.merge(books, on='ISBN')

# Her kitabın toplam değerlendirme sayısını hesapla (AGGREGATION)
num_rating_df = ratings_with_name.groupby('Book-Title')['Book-Rating'].count().reset_index()
num_rating_df.rename(columns={'Book-Rating': 'num_ratings'}, inplace=True)

# Her kitabın ortalama puanını hesapla (MEAN CALCULATION)
avg_rating_df = ratings_with_name.groupby('Book-Title')['Book-Rating'].mean().reset_index()
avg_rating_df.rename(columns={'Book-Rating': 'avg_rating'}, inplace=True)

# İki DataFrame'i birleştir
popular_df = num_rating_df.merge(avg_rating_df, on='Book-Title')

# Filtreleme: En az 250 değerlendirme + En yüksek ortalama puan (THRESHOLD FILTERING)
# Threshold seçimi: Güvenilir öneriler için yeterli oy sayısı gerekli
popular_df = popular_df[popular_df['num_ratings'] >= 250].sort_values('avg_rating', ascending=False).head(50)

# Kitap detaylarını ekle (Yazar, Kapak resmi vb.) (FEATURE ENGINEERING)
popular_df = popular_df.merge(books, on='Book-Title').drop_duplicates('Book-Title')[
    ['Book-Title', 'Book-Author', 'Image-URL-M', 'num_ratings', 'avg_rating']
]

print(f"En popüler {len(popular_df)} kitap seçildi.")

# ============================================================================
# 6. İŞBİRLİKÇİ FİLTRELEME ÖNERİ SİSTEMİ (Collaborative Filtering)
# ============================================================================
# Bu yöntem, benzer tercihlere sahip kullanıcıların beğendiği kitapları önerir.
# "Siz X kitabını beğendiyseniz, Y kitabını da beğenebilirsiniz" mantığı
#
# Algoritma:
# 1. Aktif kullanıcıları filtrele (200+ değerlendirme yapanlar)
# 2. Popüler kitapları filtrele (50+ değerlendirme alanlar)
# 3. Kullanıcı-Kitap pivot tablosu oluştur
# 4. Cosine Similarity ile benzerlik matrisi hesapla
# 5. Benzer kitapları bul ve öner

print("\n" + "=" * 50)
print("İŞBİRLİKÇİ FİLTRELEME ÖNERİ SİSTEMİ")
print("=" * 50)

# Adım 1: Aktif kullanıcıları filtrele (USER FILTERING)
# 200'den fazla kitap değerlendiren kullanıcılar = güvenilir tercihler
x = ratings_with_name.groupby('User-ID')['Book-Rating'].count() > 200
padhe_likhe_users = x[x].index  # Aktif kullanıcıların ID'leri
print(f"Aktif kullanıcı sayısı (200+ değerlendirme): {len(padhe_likhe_users)}")

# Adım 2: Sadece aktif kullanıcıların değerlendirmelerini al
filtered_rating = ratings_with_name[ratings_with_name['User-ID'].isin(padhe_likhe_users)]

# Adım 3: Popüler kitapları filtrele (ITEM FILTERING)
# En az 50 değerlendirme alan kitaplar = yeterli veri noktası
y = filtered_rating.groupby('Book-Title')['Book-Rating'].count() >= 50
famous_books = y[y].index
print(f"Popüler kitap sayısı (50+ değerlendirme): {len(famous_books)}")

# Adım 4: Final veri seti
final_ratings = filtered_rating[filtered_rating['Book-Title'].isin(famous_books)]
print(f"Final veri seti boyutu: {final_ratings.shape}")

# ============================================================================
# 7. PİVOT TABLO OLUŞTURMA (User-Item Matrix)
# ============================================================================
# Satırlar: Kitaplar (Book-Title)
# Sütunlar: Kullanıcılar (User-ID)
# Değerler: Puanlar (Book-Rating)
# 
# Bu matris, her kitabın her kullanıcı tarafından nasıl değerlendirildiğini gösterir
# NaN değerler 0 ile doldurulur (kullanıcı o kitabı değerlendirmemiş)

pt = final_ratings.pivot_table(index='Book-Title', columns='User-ID', values='Book-Rating')
pt.fillna(0, inplace=True)  # MISSING VALUE IMPUTATION
print(f"\nPivot tablo boyutu: {pt.shape}")

# ============================================================================
# 8. BENZERLİK MATRİSİ HESAPLAMA (Similarity Matrix - MODEL TRAINING)
# ============================================================================
# Cosine Similarity: İki vektör arasındaki açının kosinüsünü ölçer
# Değer aralığı: -1 ile 1 arası (1 = tamamen benzer, 0 = ilişkisiz)
#
# Formül: cos(θ) = (A · B) / (||A|| × ||B||)
#
# Bu matris her kitabın diğer tüm kitaplarla benzerliğini içerir

from sklearn.metrics.pairwise import cosine_similarity

print("\n" + "=" * 50)
print("MODEL EĞİTİMİ - BENZERLİK MATRİSİ")
print("=" * 50)

similarity_scores = cosine_similarity(pt)
print(f"Similarity matrix boyutu: {similarity_scores.shape}")

# ============================================================================
# 9. ÖNERİ FONKSİYONU (Recommendation Function - PREDICTION)
# ============================================================================
# Girdi: Bir kitap adı
# Çıktı: En benzer 4 kitabın bilgileri
#
# Algoritma:
# 1. Kitabın pivot tablodaki indeksini bul
# 2. O kitabın tüm kitaplarla benzerlik skorlarını al
# 3. Skorları büyükten küçüğe sırala
# 4. İlk 4 benzer kitabı döndür (kendisi hariç)

def recommend(book_name):
    """
    Verilen kitaba benzer kitapları önerir.
    
    Parameters:
    -----------
    book_name : str
        Öneri almak istenen kitabın tam adı
        
    Returns:
    --------
    list : Önerilen kitapların [başlık, yazar, kapak_url] listesi
    """
    # Kitabın indeksini bul (INDEX LOOKUP)
    index = np.where(pt.index == book_name)[0][0]
    
    # Benzerlik skorlarını al ve sırala (SIMILARITY RANKING)
    # enumerate: (indeks, skor) çiftleri oluşturur
    # sorted: skora göre büyükten küçüğe sıralar
    # [1:5]: İlk sonuç kitabın kendisi olduğu için atlıyoruz, sonraki 4'ü alıyoruz
    similar_items = sorted(
        list(enumerate(similarity_scores[index])), 
        key=lambda x: x[1], 
        reverse=True
    )[1:5]
    
    # Benzer kitapların detaylarını topla (RESULT FORMATTING)
    data = []
    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))
        data.append(item)
    
    return data

# ============================================================================
# 10. MODEL TESTİ (Model Evaluation)
# ============================================================================
# George Orwell'in ünlü distopik romanı "1984" için öneriler

print("\n" + "=" * 50)
print("MODEL TESTİ - '1984' İÇİN ÖNERİLER")
print("=" * 50)

recommendations = recommend('1984')
for idx, rec in enumerate(recommendations, 1):
    print(f"{idx}. {rec[0]} - {rec[1]}")

# ============================================================================
# 11. MODEL KAYDETME (Model Serialization / Export)
# ============================================================================
# Pickle: Python objelerini binary formatta saklar
# Bu sayede modeli her seferinde yeniden eğitmek zorunda kalmayız
# Flask uygulaması bu .pkl dosyalarını yükleyerek çalışır

print("\n" + "=" * 50)
print("MODEL KAYDETME (SERIALIZATION)")
print("=" * 50)

import pickle

# Popüler kitaplar DataFrame'i (Ana sayfa için)
pickle.dump(popular_df, open('popular.pkl', 'wb'))
print("✓ popular.pkl kaydedildi")

# Kitaplar DataFrame'i (Kitap detayları için)
books.drop_duplicates('Book-Title')
pickle.dump(books, open('books.pkl', 'wb'))
print("✓ books.pkl kaydedildi")

# Pivot tablo (Öneri sistemi için)
pickle.dump(pt, open('pt.pkl', 'wb'))
print("✓ pt.pkl kaydedildi")

# Benzerlik matrisi (Öneri hesaplaması için)
pickle.dump(similarity_scores, open('similarity_scores.pkl', 'wb'))
print("✓ similarity_scores.pkl kaydedildi")

print("\n" + "=" * 50)
print("✅ TÜM MODELLER BAŞARIYLA KAYDEDİLDİ!")
print("=" * 50)