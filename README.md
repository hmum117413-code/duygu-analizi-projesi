# Sosyal Medya Yorum Duygu Analizi

**Öğrenci:** Hasan Mum
**Öğrenci No:** 25380101012
**Ders:** Yapay Zeka Temelleri — 2025-2026 Bahar Dönemi

---

> 📢 **Hocam için not:**
> Projede kullanılan iki CSV veri seti (Twitter_Data.csv ~47 MB, turkish_movie_sentiment_dataset.csv ~95 MB) GitHub'ın 25 MB dosya boyutu sınırını aştığı için repoya eklenememiştir. Her iki veri seti de Kaggle'da herkese açık olup aşağıdaki tabloda linkleri verilmiştir. Veri setleri indirildikten sonra proje klasörüne atılıp notebook çalıştırıldığında model sıfırdan eğitilebilmektedir. Hazır eğitilmiş model (`model.pkl`) ve vektörleştirici (`vectorizer.pkl`) repoda mevcuttur, Streamlit arayüzü bu dosyaları kullanarak direkt çalışmaktadır.

**Özet:** Sosyal medya yorumlarını pozitif / nötr / negatif olarak sınıflandıran 3 sınıflı makine öğrenmesi modeli.

---

## Problem Tanımı

Sosyal medya platformlarında kullanıcıların yazdığı yorumların otomatik olarak duygusal eğilimini (pozitif / nötr / negatif) belirlemek, ürün değerlendirmeleri, müşteri geri bildirimleri ve kamuoyu analizi gibi alanlarda büyük önem taşımaktadır. Bu proje, sosyal medya verisi üzerinde duygu analizi yaparak metin tabanlı sınıflandırma tekniklerini uygulamaktadır.

---

## Kullanılan Veri Seti

> ⚠️ **Not:** Veri setleri dosya boyutu nedeniyle repoya eklenmemiştir. Aşağıdaki linklerden indirip proje klasörüne atmanız yeterlidir.

| Veri Seti | İndirme Linki | Dosya Adı |
|-----------|--------------|-----------|
| Twitter Sentiment Analysis (İngilizce) | [Kaggle →](https://www.kaggle.com/datasets/saurabhshahane/twitter-sentiment-dataset) | `Twitter_Data.csv` |
| Turkish Movie Sentiment (Türkçe) | [Kaggle →](https://www.kaggle.com/datasets/metinkus/turkish-movie-sentiment-dataset) | `turkish_movie_sentiment_dataset.csv` |

- **Toplam:** ~245.410 yorum (birleşik)
- **Özellikler:** `clean_text` (temizlenmiş yorum metni)
- **Etiketler:** -1 = Negatif, 0 = Nötr, 1 = Pozitif

---

## Kullanılan Model / Yöntem

| Adım | Yöntem |
|------|--------|
| Metin vektörleştirme | TF-IDF (TfidfVectorizer) |
| Sınıflandırma modeli | Logistic Regression (max_iter=1000) |
| Veri bölme | train_test_split (%80 eğitim, %20 test) |
| Değerlendirme | Accuracy Score, Classification Report |
| Kütüphane | scikit-learn, pandas, matplotlib, joblib |

---

## Nasıl Çalıştırılır

### 1. Gereksinimleri Kur

```bash
pip install -r requirements.txt
```

### 2. Veri Setlerini İndir

Yukarıdaki tablodan her iki CSV dosyasını indirip proje klasörüne koy:
```
duygu-analizi-projesi/
├── Twitter_Data.csv                      ← buraya
├── turkish_movie_sentiment_dataset.csv   ← buraya
├── proje.ipynb
├── app.py
...
```

### 3. Notebook ile Çalıştır

```bash
jupyter notebook proje.ipynb
```
Hücreleri sırayla çalıştır (`Run All`). Notebook sonunda `model.pkl` ve `vectorizer.pkl` otomatik oluşur.

### 4. Web Arayüzünü Başlat

```bash
python -m streamlit run app.py
```

Tarayıcıda açılan arayüze herhangi bir yorum yaz, model sana pozitif mi, nötr mü, negatif mi olduğunu söylesin.

---

## Sonuçlar

- **Accuracy:** %83.7 (Logistic Regression + TF-IDF, 245.410 yorum)
- Model "Bu telefon aşırı güzel" → **Pozitif 😀** olarak doğru tahmin etti
- Model "Bu ürün berbat sakın almayın" → **Negatif 😡** olarak doğru tahmin etti
- Model "Fiyat performans iyi sayılır" → **Nötr 😐** olarak doğru tahmin etti
- Veri seti dağılımı bar grafik ile görselleştirildi

---

## Sınırlılıklar ve Geliştirme Önerileri

- **Sınırlılık:** Model argo, karma dil veya alaycı ifadelerde hata payı artıyor.
- **Geliştirme:** BERTurk gibi Türkçe transformer modeli kullanılarak doğruluk artırılabilir.
- **Geliştirme:** Farklı sosyal medya platformlarından (Instagram, YouTube, Ekşi Sözlük vb.) veri eklenerek model genişletilebilir.
