
import pandas as pd
import requests
from datetime import datetime, timezone

semboller = {
    "ASELSAN": "ASELS.IS",
    "ALTIN": "GC=F",
    "EURO_TL": "EURTRY=X"
}

baslangic = int(datetime(2021, 1, 1, tzinfo=timezone.utc).timestamp())
bitis = int(datetime(2026, 1, 1, tzinfo=timezone.utc).timestamp())

headers = {
    "User-Agent": "Mozilla/5.0"
}

veriler = {}

print("Yahoo Finance verileri indiriliyor...")

for isim, sembol in semboller.items():

    print("\nIndiriliyor:", isim)

    url = (
        "https://query1.finance.yahoo.com/v8/finance/chart/"
        + sembol
    )

    parametreler = {
        "period1": baslangic,
        "period2": bitis,
        "interval": "1d"
    }

    try:
        cevap = requests.get(
            url,
            params=parametreler,
            headers=headers,
            timeout=30
        )

        cevap.raise_for_status()
        sonuc = cevap.json()["chart"]

        if sonuc.get("error") is not None:
            raise ValueError(str(sonuc["error"]))

        veri = sonuc["result"][0]

        tarihler = pd.to_datetime(
            veri["timestamp"],
            unit="s",
            utc=True
        ).tz_convert(None)
        tarihler = tarihler.normalize()

        fiyatlar = veri["indicators"]["adjclose"][0]["adjclose"]

        print(isim, "Tarih sayisi:", len(tarihler))
        print(isim, "Ilk tarihler:", tarihler[:5])

        seri = pd.Series(
            fiyatlar,
            index=tarihler,
            name=isim
        )

        veriler[isim] = seri

        print(isim, "basariyla indirildi.")

    except Exception as hata:
        print(isim, "indirilemedi:", hata)

if len(veriler) == 3:

    kapanis = pd.concat(veriler.values(), axis=1)
    kapanis = kapanis.dropna()

    kapanis.to_csv(
        "kapanis.csv",
        index_label="Tarih"
    )

    print("\nVERI INDIRME TAMAMLANDI!")
    print("Ortak islem gunu:", len(kapanis))
    print("\nIlk bes gozlem:")
    print(kapanis.head())

    print("\nSon bes gozlem:")
    print(kapanis.tail())

    print("\nkapanis.csv kaydedildi.")

else:
    print("\nTum varliklar indirilemedi.")
    print("CSV dosyasi olusturulmadi.")
