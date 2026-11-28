#  Lojistik & Tedarik Zinciri Sevkiyat Gecikme Riski Karar Destek Sistemi

Sipariş verildiği anda sevkiyatın planlanan teslimat süresini aşma olasılığını tahmin eden ve operasyonel darboğazları önceden tespit etmeye yardımcı olan **uçtan uca Makine Öğrenmesi ve Web Karar Destek Uygulaması**.

## Proje Amacı ve İş Değeri
Liman operasyonları, konteyner taşımacılığı ve tedarik zinciri yönetiminde gecikmelerin sipariş anında öngörülmesi; taşıma modu optimizasyonu, öncelikli elleçleme planlaması ve müşteri memnuniyeti açısından kritik öneme sahiptir. Bu sistem, **180.519 tarihsel sevkiyat kaydını** analiz ederek yeni siparişler için gerçek zamanlı gecikme riski skoru üretir.

## Kullanılan Teknolojiler
* **Veri İşleme & Veritabanı:** Python, Pandas, NumPy, SQLite, SQL
* **Makine Öğrenmesi:** Scikit-Learn (Random Forest Classifier, Pipeline, ColumnTransformer), Joblib
* **Backend & Web Arayüzü:** Flask, HTML5, CSS3 (Responsive Grid & Custom Properties)

## Proje Mimarisi
```text
limanproje/
├── data/               
├── models/           
├── sql/                
├── src/               
├── static/
│   └── style.css       
├── templates/
│   └── index.html      
├── app.py             
└── requirements.txt    