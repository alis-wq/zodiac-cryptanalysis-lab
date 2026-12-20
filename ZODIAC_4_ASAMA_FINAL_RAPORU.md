# Zodiac Killer (Z13 & Z32) — 4 Aşamalı Veri Madenciliği, Kriptanaliz & Adli Dilbilim Final Raporu

**Çalışma Klasörü:** `d:\zodiacsifreleri\`  
**Toplam İndirilen & İşlenen Gerçek Archive.org Verisi:** `18 veri seti` | `40.09 MB` | `2.301.095 satır`  
**Birincil Kriptografi Kaynağı:** David Oranchak Resmi `Ciphers.java` (Z408, Z340, Z13, Z32)

---

## Aşama 1 (%25) — Z32 ("Mt. Diablo Bomba Haritası") & Jeo-Uzamsal Radyan Motoru
* **Şifre Metni (17+15 = 32 karakter):** `C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9`
* **Yapısal Keşif:** `29 / 32` benzersiz sembol (`IoC = 0.00605`, İngilizceden 11× daha düz). Yalnızca 3 çift tekrar eder: `C(1,26)`, `9(2,32)`, `O(6,14)`.
* **Matematiksel Kırılım:** Saf 26 harflik alfabede 1’e 1 şifre imkânsız (`29 > 26`), ancak Zodiac’ın *"Radians & # inches"* ipucuna uygun **Alfanümerik (`A–Z + 0–9 = 36`)** alfabede 1’e 1 şifre mümkündür.
* **Z408 / Z340 Sembol Örtüşmesi:** Z32’deki 29 sembolün **27’si Z340’ta, 25’i Z408’de** vardır; ancak Z408 anahtarı 8 farklı rotada doğrudan uygulanınca anlamlı metin vermez.
* **Mt. Diablo 1970 Manyetik Kuzey (`+17.0°`, `1 inç = 6.4 mil`) Vuruşları:**
  * **Travis AFB (USAF):** `5.959 rad (~6 RAD TAM)`, `4.12 inç (~4 İNÇ)`
  * **Mare Island Deniz Tersanesi (USN):** `5.072 rad (~5 RAD TAM)`, `3.83 inç`
  * **Diablo Valley College:** `5.030 rad (~5 RAD TAM)`
  * **Port Chicago Naval Magazine:** `5.508 rad (~5.5 RAD)`, `2.12 inç (~2 İNÇ)`
* **Akademik `dstampher` (`IN THREE AND THREE EIGHTHS RADIANS TEN`) Testi:** Z32’nin 3 tekrar kilidine uyar (`C=I, 9=N, O=E`), ancak `3.375 rad, 10 inç (64 mil)` gerçek haritada Santa Cruz açıklarında Pasifik Okyanusu’na düşer (Praetorian ekibinin harita eleştirisini doğrular).

---

## Aşama 2 (%50) — Archive.org Canlı Veri Avı (18 Gerçek Veri Seti, 40.09 MB)
İndirilen ve [manifest.json](file:///d:/zodiacsifreleri/datasets/manifest.json) içine işlenen gerçek açık arşivler:
1. **Polk’s San Francisco City Directory** (`25.00 MB`, `1.604.421 satır`)
2. **Polk’s Oakland & Alameda City Directory** (`12.82 MB`, `573.733 satır`)
3. **California State/County/City Officials Roster** (`1.33 MB`, `67.030 satır`)
4. **FBI FOIA Zodiac Killer Dosyaları — 4 Cilt** (`Zodiac1..4_djvu.txt`, `26.418 satır`)
5. **Paul Alfred Doerr Birincil Arşivleri — 5 Dosya** (*Fortean*, *Living Free #124*, *APA-Filk #27, #36, #41*, `7.063 satır`)
6. **Mare Island/Bay Area Radyo Mühendisleri (1965)** + **CA Marine & Vocational Rehberleri** (`21.039 satır`)
7. **1965–68 Bilim Kurgu Fanzin Kontrol Grubu** (*Valhalla #1*, *Wild n Wooly #82*, *Trantor #12*, `1.391 satır`)

---

## Aşama 3 (%75) — Adli Dilbilim / Stylometry (Zodiac vs Paul Doerr vs 5 Kontrol Grubu)
* **Wurzburg Kosinüs Delta (Top 50 Fonksiyon Kelimesi):**
  * 1. `APA-Filk Fanzinleri`: `+0.1961` (500 Bootstrap #1: `%97.4`)
  * 2. **`Paul Doerr (LivingFree #124 + Fortean)`**: **`-0.0782`** (aynı dergideki diğer yazarları `-0.1579` ve 3 diğer kontrol grubunu geçti; Bootstrap #1: `%2.6`)
* **Keskin Örtüşmeler:** `&` kullanımı (Zodiac `6.0/1k`, Paul Doerr `11.7/1k`, Kontrol `1.3–4.6/1k`), idam/öldürme sözcükleri (Zodiac `8.6/1k`, Doerr `3.9/1k`, Kontrol `0.0–0.6/1k`), bomba/patlayıcı sözcükleri (Zodiac `6.9/1k`, Doerr `3.1/1k`, Kontrol `0.0–0.5/1k`).
* **Bilimsel Fren:** Paul Doerr bu metinde Zodiac’ın imza kipi `"shall"` (`6.9/1k`) sözcüğünü hiç (`0.0/1k`) kullanmamış ve ortalama kelime uzunluğu (`4.65`) Zodiac’tan (`3.91`) belirgin biçimde yüksektir.

---

## Aşama 4 (%100) — Zodiac Hata Algoritması + 2 Ek Veri Madenciliği Eleme Motoru

### Motor 1: Z408 & Z340 "Zodiac Hata Yapma Algoritması" (Poisson Modeli)
* Z408 gövdesindeki (`390 karakter`) gerçek hata oranı: **`%2.82 / karakter`** (`11 hata`: `%1.54` şifreleme/anahtar kayması + `%1.28` yazım/eksik harf).
* Zodiac aynı homofon sembolünü art arda tekrar etmekten aktif olarak kaçınmıştır (`T, N, S, R` harflerinde `0` art arda tekrar).
* **Poisson Hata Öngörüsü:**
  * **Z13 (`N=13`):** `P(0 hata) = %69.3` | **`P(1 hata) = %25.4`** | `P(>=2 hata) = %5.3` (**~%30.7** olasılıkla en az 1 hata içerir → `ALFRED E NEUMAN` gibi 1-hata adaylarını matematiksel olarak meşrulaştırır!).
  * **Z32 (`N=32`):** `P(0 hata) = %40.6` | **`P(1 hata) = %36.6`** | `P(>=2 hata) = %22.8` (**~%59.4** olasılıkla en az 1 Zodiac hatası içerir!).

### Ek Eleme Motoru #1: Tüm 18 Arşiv Dosyasında Kör TF-IDF Veri Madenciliği
* Zodiac mektuplarıyla **en yüksek TF-IDF benzerliği** gösteren arşiv belgeleri:
  1. `[fbi_foia] Zodiac1_djvu.txt` (`0.0662`) — FBI’ın doğrudan Zodiac dosyası
  2. **`[paul_doerr] LivingFree124__LivingFree_djvu.txt` (`0.0393`)** — FBI Cilt 2, 3, 4’ü ve tüm diğer fanzinleri geride bıraktı! Ortak yüksek-IDF kelimeleri: **`children, money, code, bomb, inches`**.

### Ek Eleme Motoru #2: 4 Katmanlı Körfez Bölgesi Erkek Sakin Eleme Hunisi (192.566 Gerçek Kişi)
* Katman 0 — Ayıklanan benzersiz gerçek SF / Oakland / Kaliforniya sakini: **`192.566`**
* Katman 1 — Tam 13 harfli isim formları: **`42.997`**
* Katman 2 — Erkek filtresi sonrası: **`36.198`**
* Katman 3 — Poisson 0 veya 1 hatalı Z13 eşleşmesi: **`1` kişi** (`EILEEN DREXLER` — kadın ismi) → **GERÇEK ERKEK SAKİN SAYISI: `0 / 36.198`!**
* **Nihai Ampirik Kanıt:** 2,26 milyon satırlık gerçek Körfez Bölgesi şehir rehberlerinde **ne 0 hatayla ne de 1 hata toleransıyla** Z13’e uyan tek bir gerçek erkek sakin çıkmaması, Z13’ün düz bir yerel ad-soyad olmadığı tezini çok güçlü biçimde kanıtlar.
