# AKT405 - Aktüeryal Yazılımlar Ödev 4

## Proje Hakkında

Bu projede ASELSAN, altın ve EUR/TRY varlıklarının 01.01.2021–31.12.2025 tarihleri arasındaki günlük düzeltilmiş kapanış fiyatları incelenmiştir.

## Kullanılan Varlıklar

- ASELSAN: `ASELS.IS`
- Altın vadeli işlemleri: `GC=F`
- Euro/TL: `EURTRY=X`

## Kullanılan Kütüphaneler

- pandas
- numpy
- matplotlib
- yfinance
- requests

## Proje Dosyaları

- `veri_cek.py`: Yahoo Finance üzerinden fiyat verilerini indirir.
- `kapanis.csv`: Ortak işlem günlerine ait kapanış fiyatlarını içerir.
- `analiz.py`: Getiri, volatilite, grafik ve korelasyon hesaplamalarını yapar.
- `fiyatlar.png`: 100 bazlı fiyat performansı grafiğidir.
- `requirements.txt`: Projede kullanılan Python paketlerini içerir.

## Çalıştırma Sırası

Öncelikle gerekli kütüphaneler yüklenir:

```bash
pip install -r requirements.txt
```

Ardından veri indirme dosyası çalıştırılır:

```bash
python veri_cek.py
```

Son olarak analiz dosyası çalıştırılır:

```bash
python analiz.py
```

## Veri Bilgileri

- Veri kaynağı: Yahoo Finance
- Veri indirme yöntemi: Yahoo Finance Chart API
- Veri indirme tarihi: 08.12.2026
- İncelenen dönem: 01.01.2021–31.12.2025
- Ortak işlem günü sayısı: 1069

## Korelasyon ve Çeşitlendirme Yorumu

ASELSAN ile altın arasındaki korelasyon 0,0363 olup incelenen varlık çiftleri arasındaki en düşük değerdir. Bu nedenle ASELSAN ve altın ikilisi, geçmiş veriler açısından daha iyi çeşitlendirme potansiyeli sunmaktadır. Üç varlık çiftinin de korelasyonunun sıfıra yakın olması, getirilerinin doğrusal ilişkisinin oldukça zayıf olduğunu göstermektedir.

## Yapay Zekâ Kullanımı

Bu ödevin hazırlanması sırasında ChatGPT'den Python kodlarının geliştirilmesi, hata ayıklama ve hesaplamaların açıklanması konularında destek alınmıştır. Kodlar çalıştırılarak sonuçları kontrol edilmiştir.