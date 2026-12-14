<div align="center">

# 🎨 Paint Formulation AI

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)]()

*Where Chemical Engineering meets Data Science - Kimya Mühendisliği ve Veri Biliminin Buluştuğu Yer*

[English](#english) | [Türkçe](#türkçe)

</div>

---

<br>

## <a name="english"></a> 🇬🇧 English

### 📋 About

**Paint Formulation AI** is a desktop application designed for paint and coatings R&D engineers. It streamlines the formulation development process by combining traditional recipe management with machine learning-powered predictions.

Built with Python and Tkinter, this tool helps reduce development cycles by intelligently analyzing historical data to predict coating performance before physical testing. It can work fully offline or in hybrid mode.

### ✨ Features

| Feature | Description |
|---------|-------------|
| 📊 **Smart Dashboard** | Real-time monitoring of R&D metrics and statistics |
| 🧪 **Formulation Editor** | Excel-style grid with real-time cost & solid content calculations |
| 🤖 **ML Predictions** | ML-powered predictions for quality, viscosity, and other tests |
| 💰 **Cost Analysis** | Automatic cost calculation based on material prices |
| 📁 **Project Management** | Hierarchical organization: Projects → Concepts → Trials |
| 📈 **Variation Comparison** | Side-by-side comparison of formulation variations |

### 🖼️ Screenshots

<div align="center">

| **Dashboard** | **Material Management** |
|:---:|:---:|
| <img src="screenshot_dashboard.png" width="800"> | <img src="screenshot_materials.png" width="800"> |

| **Formulation Editor** | **Test Results & Training** |
|:---:|:---:|
| <img src="screenshot_formulations.png" width="800"> | <img src="screenshot_test_results.png" width="800"> |

| **ML Center (AI Assistant)** | **Optimization & Comparison** |
|:---:|:---:|
| <img src="screenshot_ml_center.png" width="800"> | <img src="screenshot_optimization.png" width="800"> |

</div>

### 🚀 Installation & Setup

**Users (Windows, nothing to install):** download **[PaintFormulationAI.exe](https://github.com/kadirayana/PaintsCoatingsML/releases/latest/download/PaintFormulationAI.exe)**
from the [latest release](https://github.com/kadirayana/PaintsCoatingsML/releases/latest) and double-click it.
Python is bundled inside the EXE. If SmartScreen warns, choose *More info → Run anyway* (the EXE is unsigned).
Data, models, settings and logs live in `%LOCALAPPDATA%\PaintFormulationAI`, so replacing the EXE with a new
version keeps your data.

**Developers (Windows):** install Python 3.10+, run `scripts\setup_windows.bat` once, start with
`scripts\run_windows.bat`, build the EXE locally with `scripts\build_exe_windows.bat`.
Releases: bump `VERSION` in `src/version.py`, push to main, then push a tag `v<VERSION>`; GitHub Actions
builds, tests (`--self-test` inside the packaged EXE) and publishes the release.

**Manual (any platform):**
```bash
python -m venv venv
venv\Scripts\activate          # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python app/main.py
```

**Workflow:** Project → Concept (formula name) → Variation (formula code) → recipe + test results.
Every save retrains the model in the background on recipe composition → test results (needs ≥ 3 tested
variations); the Optimization tab then suggests recipes for target properties. See the Turkish section
for a step-by-step guide.

---

<br>

## <a name="türkçe"></a> 🇹🇷 Türkçe

### 📋 Hakkında

**Paint Formulation AI**, boya ve kaplama Ar-Ge mühendisleri için tasarlanmış modern bir masaüstü uygulamasıdır. Geleneksel reçete yönetimini makine öğrenimi destekli tahminlerle birleştirerek formülasyon geliştirme sürecini kolaylaştırır.

Python ve Tkinter kullanılarak geliştirilen bu araç, fiziksel testlerden önce kaplama performansını tahmin etmek için geçmiş verileri akıllıca analiz ederek geliştirme döngülerini ve maliyetleri azaltmaya yardımcı olur. İnternet olmadan da (offline mod) tam yetkiyle çalışabilir.

### ✨ Özellikler

| Özellik | Açıklama |
|---------|-------------|
| 📊 **Akıllı Kontrol Paneli** | Ar-Ge metriklerinin ve istatistiklerinin gerçek zamanlı takibi |
| 🧪 **Formülasyon Editörü** | Gerçek zamanlı maliyet ve katı madde hesaplamalı Excel tarzı tablo |
| 🤖 **ML Tahminleri** | Kalite, viskozite ve parlaklık gibi değerler için Makine öğrenmesi desteği |
| 💰 **Maliyet Analizi** | hammadde fiyatlarına göre otomatik toplam maliyet hesaplaması |
| 📁 **Proje Yönetimi** | Hiyerarşik organizasyon: Projeler → Konseptler → Denemeler |
| 📈 **Varyasyon Karşılaştırması** | Formülasyon varyasyonlarının yan yana karşılaştırılması ve analizi |

### 🖼️ Ekran Görüntüleri

<div align="center">

| **Kontrol Paneli (Dashboard)** | **Hammadde Yönetimi** |
|:---:|:---:|
| <img src="screenshot_dashboard.png" width="800"> | <img src="screenshot_materials.png" width="800"> |

| **Formülasyon Editörü** | **Test Sonuçları ve Eğitim** |
|:---:|:---:|
| <img src="screenshot_formulations.png" width="800"> | <img src="screenshot_test_results.png" width="800"> |

| **ML Merkezi (Makine Öğrenmesi)** | **Optimizasyon ve Karşılaştırma** |
|:---:|:---:|
| <img src="screenshot_ml_center.png" width="800"> | <img src="screenshot_optimization.png" width="800"> |

</div>

### 🚀 Kurulum

#### Kullanıcılar için (Windows, hiçbir şey kurmanız gerekmez)

1. **[PaintFormulationAI.exe](https://github.com/kadirayana/PaintsCoatingsML/releases/latest/download/PaintFormulationAI.exe)** dosyasını [son sürüm sayfasından](https://github.com/kadirayana/PaintsCoatingsML/releases/latest) indirin.
2. İstediğiniz bir klasöre koyup çift tıklayın. Python uygulamanın içinde gömülüdür.
3. Windows "Bilgisayarınız korundu" uyarısı gösterirse **Ek bilgi → Yine de çalıştır** (EXE dijital imzalı değil).

İlk açılış 10–20 saniye sürebilir; bu sırada açılış ekranı görünür. Veriler (veritabanı, modeller, ayarlar,
loglar) EXE'nin yanına değil `%LOCALAPPDATA%\PaintFormulationAI` klasörüne yazılır; EXE'yi yeni sürümle
değiştirmek verilerinizi silmez. Hata durumunda ayrıntılar oradaki `logs\` klasöründedir.

#### Geliştiriciler için (Windows)

1. [Python 3.10+](https://www.python.org/downloads/) kurun (**"Add python.exe to PATH"** işaretli).
2. `scripts\setup_windows.bat` (bir kez) → `scripts\run_windows.bat` ile çalıştırın.
3. EXE'yi yerelde derlemek: `scripts\build_exe_windows.bat` → `dist\PaintFormulationAI.exe`.
4. **Yeni sürüm yayınlamak:** `src/version.py` içindeki `VERSION`'ı artırıp main'e gönderin, ardından
   `git tag v<VERSION>` ve `git push origin v<VERSION>`. GitHub Actions EXE'yi derler, paketlenmiş EXE içinde
   `--self-test` ile ML dahil çekirdeği dener ve sürümü Releases'te yayınlar.

#### Elle kurulum (tüm platformlar)

```bash
python -m venv venv
venv\Scripts\activate          # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python app/main.py
```

### 🧭 Uygulama Nasıl Çalışır

Veriler şu hiyerarşide tutulur: **Proje → Konsept → Varyasyon → Reçete + Test sonuçları**

1. **Proje oluşturun:** Sol paneldeki "Yeni Proje" ya da editördeki proje butonu.
2. **Hammaddeleri girin** (Hammaddeler sekmesi): kategori, birim fiyat ve varsa fiziksel/kimyasal özellikler
   (OH değeri, Tg, yağ absorpsiyonu…). Özellikler ne kadar dolu olursa ML o kadar iyi öğrenir.
3. **Formülasyon kaydedin** (Formülasyonlar sekmesi): proje seçin, **formül adı = konsept**, **formül kodu =
   varyasyon**. Aynı adla kaydedilen kodlar aynı konseptin varyasyonlarıdır. Aynı kodu tekrar kaydederken
   üzerine yazmayı veya yeni revizyon (`-REV1`) açmayı seçebilirsiniz. Sol ağaçta bir konsepte sağ tıklayıp
   "Yeni Varyasyon" ile o konsepte hazır başlayabilirsiniz.
4. **Test sonuçlarını girin** (Test Sonuçları sekmesi): formül kodunu seçip ölçümleri yazın. Kalite skoru
   otomatik hesaplanır; skor ≥ 70 ✅, < 50 ❌ olarak ağaçta görünür.
5. **ML otomatik öğrenir:** Her kayıttan sonra model arka planda, reçete bileşimi (bağlayıcı/pigment oranı,
   P/B, katı madde…) → test sonuçları ilişkisini öğrenir. En az 3 test sonucu gerekir.
6. **Karşılaştırma:** Ağaçta bir konsepte tıklayın; varyasyonların reçete ve sonuçları yan yana, farklar
   vurgulu gösterilir.
7. **Optimizasyon:** Hedef değerleri (parlaklık, maliyet…) seçin; genetik algoritma eğitilmiş modelle
   uygun reçeteler önerir. "Bu Reçeteyi Uygula" ile editöre aktarıp kaydedebilirsiniz.

### 🧪 Testler

```bash
pytest                                  # birim testleri
python tests/workflow_harness.py        # arayüzü baştan sona süren akış testi (ekran gerekir)
```

---

<br>

## 📦 Tech Stack / Teknoloji Yığını

- **Language:** Python 3.10+
- **GUI:** Tkinter / ttk
- **Database:** SQLite
- **Machine Learning:** XGBoost, Scikit-learn
- **Data Processing:** Pandas, NumPy
- **Excel Support:** openpyxl, xlsxwriter

## 📄 License / Lisans

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details. / Bu proje MIT Lisansı altında lisanslanmıştır - detaylar için [LICENSE](LICENSE) dosyasına bakabilirsiniz.

## 👤 Author / Geliştirici

**Kadir AYANA**
- LinkedIn: [www.linkedin.com/in/kadirayana](https://www.linkedin.com/in/kadirayana)
- Email: ayanakadir@hotmail.com

<div align="center">
Made with ❤️ for the Paint & Coatings Industry <br>
Boya ve Kaplama Endüstrisi için ❤️ ile yapılmıştır
</div>
