# Proje Günlüğü — Yorum Duygu Analizi

---

## 24.05.2026

**Ne yaptım?**
Proje konusuna karar verdim: sosyal medya verisi üzerinde duygu analizi. Kaggle'dan `Twitter_Data.csv` veri setini indirdim ve ilk incelemeyi yaptım. Veri setinde `clean_text` ve `category` sütunlarının olduğunu gördüm.

**Kullandığım AI aracı / kaynak:**
Claude'a "duygu analizi için hangi Kaggle veri seti uygun?" diye sordum. Ayrıca pandas `df.head()` ve `df.columns` ile veriyi tanıdım.

**Karşılaştığım sorun ve çözüm:**
Veri setinde bazı satırlar NaN içeriyordu, model hata verdi. `df.dropna()` ile eksik verileri temizleyerek çözdüm.

**Sonraki adım:** TF-IDF vektörleştirme ve modeli kurmak.

---

## 25.05.2026

**Ne yaptım?**
`TfidfVectorizer` ile metinleri sayısal vektörlere dönüştürdüm. `train_test_split` ile veriyi %80 eğitim, %20 test olarak böldüm.

**Kullandığım AI aracı / kaynak:**
Claude'a "TF-IDF nedir, nasıl kullanılır?" diye sordum ve örnek kod istedim. scikit-learn dokümantasyonunu da inceledim.

**Karşılaştığım sorun ve çözüm:**
İlk denemede `X = vectorizer.fit_transform(df["clean_text"])` satırında hata aldım çünkü `dropna()` işlemini sonradan yaptım. Sırayı düzelterek (önce dropna, sonra vektörleştirme) sorunu çözdüm.

**Sonraki adım:** Logistic Regression modelini eğitmek ve accuracy'i ölçmek.

---

## 26.05.2026

**Ne yaptım?**
`LogisticRegression` modelini `max_iter=1000` parametresiyle eğittim. `accuracy_score` ile test seti üzerinde %83.7 doğruluk elde ettim. Ardından canlı test yaptım: kendi yazdığım cümleler üzerinde model tahmin yürüttüm.

**Kullandığım AI aracı / kaynak:**
ChatGPT'ye "max_iter parametresi ne işe yarar?" diye sordum. Stack Overflow'da `ConvergenceWarning` hatasının çözümünü araştırdım.

**Karşılaştığım sorun ve çözüm:**
`ConvergenceWarning` aldım çünkü varsayılan `max_iter=100` yetmiyordu. `max_iter=1000` yaparak çözdüm.

**Sonraki adım:** Kategori dağılımını grafik ile görselleştirmek.

---

## 27.05.2026

**Ne yaptım?**
`matplotlib` ile `df["category"].value_counts().plot(kind="bar")` kullanarak veri setindeki pozitif/nötr/negatif dağılımını bar grafikle görselleştirdim. Grafiğe başlık ve eksen etiketleri ekledim.

**Kullandığım AI aracı / kaynak:**
Claude'a "matplotlib bar chart nasıl oluşturulur, başlık ve etiket nasıl eklenir?" diye sordum.

**Karşılaştığım sorun ve çözüm:**
İlk grafikte eksen etiketleri yoktu ve grafik ham görünüyordu. `plt.title()`, `plt.xlabel()`, `plt.ylabel()` ekleyerek daha okunabilir hale getirdim.

**Sonraki adım:** Streamlit arayüzünü yazmak, README.md ve requirements.txt dosyalarını hazırlamak.

---

## 28.05.2026

**Ne yaptım?**
Streamlit ile bir web arayüzü yazdım. Kullanıcı metin girip "Tahmin Et" butonuna basınca model sonucu ekranda gösteriyor. Model her çalıştırmada sıfırdan eğitilmesin diye `joblib` ile kayıt edilmiş `model.pkl` ve `vectorizer.pkl` dosyalarını yükleyecek şekilde düzenledim. Ayrıca boş veya sadece boşluk içeren girişler için uyarı mesajı ekledim. README.md ve requirements.txt dosyalarını oluşturdum, projeyi GitHub'a yükledim.

**Kullandığım AI aracı / kaynak:**
Claude'a "Streamlit ile basit bir tahmin arayüzü nasıl yapılır?" diye sordum. GitHub dokümantasyonuna bakarak repo'yu public yaptım.

**Karşılaştığım sorun ve çözüm:**
`app.py` her çalışmada modeli baştan eğitiyordu. `joblib.load()` kullanarak önceden kaydedilmiş modeli yükler hale getirdim. Ayrıca boşluk girişini `.strip()` kontrolüyle engelledim.

**Sonraki adım:** Sunumu hazırlamak ve sözlü anlatım pratiği yapmak.
