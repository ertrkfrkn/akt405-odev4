
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Kapanis fiyatlarini oku
kapanis = pd.read_csv("kapanis.csv", index_col=0, parse_dates=True)

# Gunluk basit getiriler
basit_getiri = kapanis.pct_change().dropna()

# Gunluk logaritmik getiriler
log_getiri = np.log(kapanis / kapanis.shift(1)).dropna()

# Yilliklandirilmis ortalama log getiri
yillik_ortalama = 252 * log_getiri.mean()

# Yilliklandirilmis volatilite
yillik_volatilite = np.sqrt(252) * log_getiri.std()

# Sonuclari tek tabloda birlestir
sonuclar = pd.DataFrame({
    "Yillik Ortalama Log Getiri": yillik_ortalama,
    "Yillik Volatilite": yillik_volatilite
})

print("\nYILLIK GETIRI VE VOLATILITE TABLOSU")
print(sonuclar)

# Basit getiri ve log getiri iliskisini kontrol et
varlik = "ASELSAN"

ilk_fiyat = kapanis[varlik].iloc[0]
son_fiyat = kapanis[varlik].iloc[-1]

toplam_basit_getiri = son_fiyat / ilk_fiyat - 1
toplam_log_getiri = np.exp(log_getiri[varlik].sum()) - 1

print("\nGETIRI ESITLIGI KONTROLU")
print("Varlik:", varlik)
print("Fiyatlardan hesaplanan toplam getiri:", toplam_basit_getiri)
print("Log getirilerden hesaplanan toplam getiri:", toplam_log_getiri)

# 100 bazli fiyat grafigi
endeksli_fiyatlar = kapanis / kapanis.iloc[0] * 100

plt.figure(figsize=(12, 6))

for varlik in endeksli_fiyatlar.columns:
    plt.plot(endeksli_fiyatlar.index, endeksli_fiyatlar[varlik], label=varlik)

plt.title("Varliklarin 100 Bazli Fiyat Performansi")
plt.xlabel("Tarih")
plt.ylabel("Endeks (Baslangic = 100)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("fiyatlar.png", dpi=300)
plt.show()

# Gunluk basit getirilerin korelasyon matrisi
korelasyon = basit_getiri.corr()

print("\nGUNLUK BASIT GETIRILERIN KORELASYON MATRISI")
print(korelasyon)

