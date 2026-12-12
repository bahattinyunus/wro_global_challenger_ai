# 🏎️ WRO Global Challenger AI - Otonom Geleceğin, Sibernetik Zekanın ve Mühendislik Sanatının Mimarisi

![Project Banner](https://img.shields.io/badge/WRO-Future%20Engineers-0056D2?style=for-the-badge&logo=robot&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10%2B-FFD43B?style=for-the-badge&logo=python&logoColor=blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Torch](https://img.shields.io/badge/PyTorch-Deep%20Learning-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-000000?style=for-the-badge&logo=open-source-initiative&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active%20Development-success?style=for-the-badge)

---

## 🌟 1. Vizyon, Misyon ve Felsefi Temeller

**WRO Global Challenger AI** repository'si, World Robot Olympiad (WRO) Future Engineers kategorisinin zorlu parkurlarında yarışan otonom araçlar için geliştirilmiş, yalnızca bir kod bütünü değil; son teknoloji yapay zeka (AI), bilgisayarlı görü (computer vision) ve ileri robotik kontrol teorilerinin bir araya geldiği kapsamlı bir **Sibernetik Ar-Ge Platformudur**.

### Felsefi Yaklaşımımız
Bu projenin temel varoluş amacı, standart bir yarışma robotu kodlamanın çok ötesine geçmektir. Bizim vizyonumuz, **Endüstri 4.0** ve **Otonom Mobil Robotlar (AMR)** çağında, karmaşık sensör verilerini işleyip anlamlandıran, belirsizlik altında optimal kararlar alabilen ve çevresiyle dinamik bir etkileşim kuran "akıllı makineler" geliştirmektir. Kod tabanımız; yazılım mühendisliğinin "Clean Architecture" prensiplerine sadık kalınarak, sürdürülebilirlik, modülerlik ve milisaniyelerle yarışan yüksek performans (low-latency computing) ilkeleri gözetilerek bir sanat eseri titizliğinde inşa edilmiştir.

> **"Gerçek mühendislik, kaosun içinden düzeni; karmaşıklığın içinden zarafeti ve sadeliği çıkarabilme sanatıdır. Biz kodu sadece yazmıyor, onu bir heykeltıraş gibi yontuyoruz."**

---

## 🚀 2. Derinlemesine Teknik Özellikler ve Mimari Analiz

Bu repository, otonom bir aracın algı (perception), planlama (planning) ve kontrol (control) katmanlarını oluşturan, birbirleriyle sıkı entegre edilmiş şu modülleri barındırır:

### 🔍 2.1 İleri Seviye Görüntü İşleme Hattı (Advanced Vision Pipeline)
OpenCV kütüphanesinin sınırlarını zorlayarak geliştirdiğimiz görüntü işleme algoritmaları, robotun dünyayı algılama biçimini belirler.
*   **Adaptif Şerit Takibi:** Basit renk eşiklemenin ötesinde, HSL ve LAB renk uzaylarında çalışan, ışık değişimlerine (gölge, parlama) dayanıklı dinamik filtreler.
*   **Inverse Perspective Mapping (IPM):** Kameradan alınan 2D görüntünün, kuş bakışı (Bird-Eye View) düzleme izdüşürülerek geometrik bozulmaların giderilmesi ve gerçek dünya koordinatlarına (metrik sistem) dönüştürülmesi.
*   **Sliding Window Algoritması:** Şerit eğriliklerini (curvature) hesaplamak için kullanılan, yolun gidişatını 2. veya 3. dereceden polinomlarla modelleyen matematiksel analiz altyapısı.

### 🧠 2.2 Yapay Zeka Destekli Anlamsal Algı (AI Powered Semantic Perception)
Geleneksel algoritmaların yetersiz kaldığı durumlarda derin öğrenme devreye girer.
*   **YOLOv8 Entegrasyonu:** Engel tespiti (kırmızı/yeşil duba) ve trafik işaretleri için optimize edilmiş, TensorRT veya ONNX Runtime üzerinde koşan, yüksek FPS değerlerine sahip nesne tanıma modelleri.
*   **Sensör Füzyonu:** Kamera verilerinin, ultrasonik veya Lidar sensörlerinden gelen derinlik bilgisiyle birleştirilerek (Kalman Filtresi vb.) engellerin 3B uzaydaki konumunun hassas tespiti.

### 🗺️ 2.3 Otonom Navigasyon ve Stratejik Rota Planlama
Robotun "A noktasından B noktasına" en güvenli ve hızlı şekilde gitmesini sağlayan beyni.
*   **A\* (A-Star) & RRT Algoritmaları:** Parkur haritası üzerinde dinamik olarak en kısa yolu hesaplayan grafik tabanlı arama algoritmaları.
*   **Potansiyel Alanlar (Artificial Potential Fields):** Engelleri "itici", hedefleri "çekici" kuvvetler olarak modelleyen ve robotun akışkan bir şekilde engellerden kaçınmasını sağlayan fizik tabanlı seyrüsefer yaklaşımı.

### ⚡ 2.4 Gerçek Zamanlı Deterministik Kontrol (Real-Time Control)
Algalgılanan verinin fiziksel harekete dönüştüğü kritik katman.
*   **PID Kontrol Mimarisi:** Oransal (Proportional), İntegral (Integral) ve Türevsel (Derivative) bileşenlerin hassas bir şekilde kalibre edildiği, hatayı minimize eden kapalı döngü (closed-loop) kontrol sistemi.
*   **Pure Pursuit & Stanley Controller:** Robotun referans rotayı takip ederken oluşan yanal hatayı (cross-track error) sönümleyen geometrik takip algoritmaları.

---

## 🛠️ 3. Kapsamlı Kurulum ve Konfigürasyon Rehberi

Projenin yerel geliştirme ortamınızda (Local Environment) stabil ve performanslı çalışması için aşağıdaki adımları titizlikle uygulayınız.

### Sistem Ön Gereksinimleri
*   **İşletim Sistemi:** Windows 10/11, Ubuntu 20.04+, veya macOS Ventura+
*   **Python:** Sürüm 3.10 veya üzeri (Type hinting ve pattern matching özellikleri için kritiktir).
*   **Donanım:** Görüntü işleme testleri için Webcam, derin öğrenme eğitimi için tercihen NVIDIA GPU (CUDA destekli).

### Adım Adım "Masterclass" Kurulumu

1.  **Repository'yi Klonlayın ve Dizine Geçin:**
    ```bash
    git clone https://github.com/bahattinyunus/wro_global_challenger_ai.git
    cd wro_global_challenger_ai
    ```

2.  **İzole Python Ortamı (Virtual Environment) Oluşturun:**
    Bağımlılık karmaşasını (Dependency Hell) önlemek için her zaman sanal ortam kullanın.
    ```bash
    # Sanal ortamı oluştur
    python -m venv .venv
    
    # Ortamı aktif et
    # Windows (PowerShell) için:
    .\.venv\Scripts\activate
    # macOS/Linux için:
    source .venv/bin/activate
    ```

3.  **Bağımlılıkları Yükleyin (Dependency Installation):**
    Proje, `requirements.txt` dosyasında belirtilen, özenle seçilmiş kütüphaneleri kullanır.
    ```bash
    pip install --upgrade pip
    pip install -r requirements.txt
    ```
    *Not: Torch kurulumunda GPU desteği için sisteminize uygun CUDA sürümünü seçtiğinizden emin olun.*

---

## 💻 4. Kullanım Klavuzu ve Operasyonel Detaylar

Sistemi başlatmak ve robotu "uyandırmak" için modüler CLI (Command Line Interface) yapımızı kullanın.

### Temel Başlatma Komutu
```bash
python src/main.py --mode autonomous --debug
```

### Parametrelerin Derinlemesine Analizi
*   `--mode [autonomous | manual | calibration]`:
    *   **autonomous:** Robotun tüm kararları kendi algoritmalarıyla verdiği tam otonom mod.
    *   **manual:** Geliştiricinin klavye veya gamepad ile robotu yönettiği, veri toplama amaçlı tele-operasyon modu.
    *   **calibration:** Kamera lens distorsiyonunu gidermek veya renk eşik değerlerini (HSV Thresholding) ayarlamak için kullanılan interaktif arayüz modu.
*   `--debug`: Algoritmaların "ne düşündüğünü" görmek için görselleştirme pencerelerini (maskelenmiş görüntüler, çizilmiş rotalar, tespit kutuları) açar. Geliştirme aşamasında hayati önem taşır.
*   `--log-level [INFO | DEBUG | WARNING]`: Terminal çıktılarının detay seviyesini belirler.

---

## 🏗️ 5. Proje Mimarisi ve Yazılım Tasarım Desenleri

Projemiz, sürdürülebilirlik ve okunabilirlik açısından endüstri standardı **Yazılım Tasarım Desenleri (Design Patterns)** ile örülmüştür.

```plaintext
wro_global_challenger_ai/
│
├── src/                    # 🧠 SİSTEMİN BEYNİ (Source Code)
│   ├── main.py             # Giriş Noktası (Application Facade)
│   ├── utils.py            # Yardımcılar (Utility Belt)
│   ├── core/               # Çekirdek Sistemler
│   │   ├── config_manager.py # Singleton Pattern ile Konfigürasyon Yönetimi
│   │   └── event_bus.py    # Modüller arası asenkron iletişim
│   ├── vision/             # Görüntü İşleme Katmanı
│   │   ├── lane_detector.py # Factory Pattern ile Şerit Algılayıcılar
│   │   └── object_rec.py   # Nesne Tanıma Stratejileri
│   └── control/            # Motor ve Sürüş Kontrolü
│       ├── pid_controller.py # PID Uygulaması
│       └── motion_planner.py # Hareket Planlama
│
├── tests/                  # 🧪 KALİTE GÜVENCE (Unit & Integration Tests)
├── config/                 # ⚙️ KONFİGÜRASYON (JSON/YAML Parametreleri)
├── models/                 # 🤖 AI MODELLERİ (YOLO .pt dosyaları)
├── requirements.txt        # 📦 BAĞIMLILIK ENVANTERİ
├── LICENSE                 # ⚖️ YASAL ZEMİN (MIT)
└── README.md               # 📘 KUTSAL KİTAP (Documentation)
```

---

## 🧑‍💻 6. Geliştirici: Zanaatkar ve Mimar Hakkında

Bu projenin mimari tasarımı, kodlanması ve vizyonu, teknolojiyi bir araçtan öte bir yaşam biçimi olarak benimseyen **Bahattin Yunus Çetin** tarafından ortaya konulmuştur.

### **Bahattin Yunus Çetin**

*   **Profesyonel Kimlik:** **IT Architect & Full-Stack Mühendis**. Karmaşık sistemlerin mimari tasarımı, bulut bilişim entegrasyonları ve ölçeklenebilir yazılım çözümleri konularında derinleşmiş bir teknoloji lideri adayı.
*   **Akademik Durum:** **Trabzon Of Teknoloji Fakültesi** bünyesinde üniversite öğrencisi. Akademik teoriyi pratik saha uygulamalarıyla birleştirerek, "Alaylı ve Mektepli" sentezini en iyi şekilde temsil etmektedir.
*   **Teknik Yetkinlikler (Tech Stack):**
    *   **Yapay Zeka:** TensorFlow, PyTorch, Computer Vision, NLP.
    *   **Robotik:** ROS/ROS2, Embedded C/C++, Sensor Fusion, SLAM.
    *   **Yazılım Mimarisi:** Microservices, Clean Code, Design Patterns, DevOps (CI/CD).
*   **Dijital Ayak İzi:**
    *   🐙 **GitHub:** [bahattinyunus](https://github.com/bahattinyunus) - Kodun konuştuğu yer.
    *   💼 **LinkedIn:** [Bahattin Yunus Çetin](https://www.linkedin.com/in/bahattinyunus/) - Profesyonel ağ ve kariyer yolculuğu.

Bahattin Yunus, kodlamayı sadece bir iş olarak değil, dünyayı değiştirme ve geleceği inşa etme aracı olarak görür. Her satır kod, bu büyük vizyonun bir tuğlasıdır.

---

## 📜 7. Lisans ve Feragatname

Bu proje, bilginin özgürleşmesi ve kolektif gelişimin desteklenmesi amacıyla **MIT Lisansı** altında açık kaynak olarak sunulmuştur. Bu, yazılımı özgürce kullanabileceğiniz, değiştirebileceğiniz ve dağıtabileceğiniz anlamına gelir. Ancak, otonom sistemlerin doğası gereği oluşabilecek fiziksel hasarlardan geliştiriciler sorumlu tutulamaz.

> *"Geleceği tahmin etmenin en iyi yolu, onu icat etmektir."* - Alan Kay

---
*Architected and Documented by Bahattin Yunus Çetin | Powered by Antigravity AI*
ਊ瀼愠楬湧∽散瑮牥㸢 㰠畳㹢敄楳湧戠⁹猼牴湯㹧牁瑡䐠湹浡捩㱳猯牴湯㹧⼼畳㹢㰊瀯ਾ

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<a href="https://github.com/ARAT-DYNAMICS">
  <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING%20%26%20OPEN%20SOURCE-0B1F3A?style=for-the-badge" alt="Arat Dynamics" />
</a>

<br/><br/>

<img src="https://img.shields.io/badge/PROJECT%20FOCUS-YAPAY%20ZEKA-163A5F?style=for-the-badge" alt="Project focus: YAPAY ZEKA" />
<img src="https://img.shields.io/badge/OPEN%20SOURCE-ARAT%20DYNAMICS-8B6F47?style=for-the-badge" alt="Open source by Arat Dynamics" />

<br/><br/>

<sub><strong>BUILDING WHAT COMES NEXT</strong></sub><br/>
<sub>Designed &amp; engineered by</sub><br/>
<a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a>
&nbsp;&middot;&nbsp;
<strong>Bahattin Yunus ÇETİN</strong>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
