## Projenin Amacı
Proje; veri çekme, log üretme, log çözümleme ve raporlama işlemlerini otomatik hale getirir. Üretilen loglar analiz edilerek seviye bazında istatistikler, kullanıcı bazında özetler ve en uzun hata mesajları raporlanır.

## Kurulum Adımları 
1. Proje klasörüne gidin.
2. Sanal ortam oluşturun:
    python -m venv venv
3. Sanal ortamı etkinleştirin:
    venv\Scripts\activate
4. Gerekli paketleri yükleyin:
    pip install -r requirements.txt
5. Proje çalışmaya hazırdır. Gerekirse `data` ve `reports` klasörleri otomatik oluşturulur.

## Örnek Komutlar

API’den veri çekmek:
    python -m src.main --fetch

Log dosyası üretmek:
    python -m src.main --generate

Logları analiz ederek rapor oluşturmak:
    python -m src.main --analyze


Proje çalıştırıldığında aşağıdaki dosyalar oluşturulur:

- `data/raw_posts.json`
- `data/app.log`
- `reports/summary.csv`
- `reports/summary.json`

**CSV örneği:**
    level,count
    INFO,60
    WARNING,25
    ERROR,15

**JSON örneği:**
{
    "total_logs": 100,
    "by_level": {"INFO": 60, "WARNING": 25, "ERROR": 15},
    "by_user": {"1": {"total": 10, "errors": 2}},
    "top_error_messages": ["mesaj 1", "mesaj 2"]
}


## Ekran Görüntüleri

![Klasör Yapısı Ekran Görüntüsü](<images/Ekran görüntüsü 2025-12-10 205908.png>)

![Çıktının Ekran Görüntüsü](<images/Ekran görüntüsü 2025-12-10 205737.png>)

1) python3 -m src.main --fetch bu komut ile API’den (veya internet erişimi yoksa offline olarak) post verileri alınmış ve
data/raw_posts.json dosyası başarıyla oluşturulmuştur.

2) python3 -m src.main --generate komutu çalıştırılmış ve alınan post verilerinden sentetik log satırları üretilerek
data/app.log dosyası oluşturulmuştur.

3) python3 -m src.main --analyze omutu çalıştırılmış, log dosyası analiz edilmiş ve analiz sonuçları
reports/summary.csv ve reports/summary.json dosyalarına yazılmıştır.