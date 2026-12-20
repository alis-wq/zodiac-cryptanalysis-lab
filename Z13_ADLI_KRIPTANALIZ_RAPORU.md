# Zodiac Killer Z13 ("My Name Is") — Nihai Adli Kriptanaliz & Tarihsel Dosya Raporu

**Tarih:** 20 Nisan 1970 Mektubu (*San Francisco Chronicle*)  
**Şifre Metni (N = 13):** `A E N + 8 K 8 M 8 V N A M`  
**İzomorf Desen Anahtarı:** `1 2 3 4 5 6 5 7 5 8 3 1 7` (8 benzersiz sembol)

---

## 1. Faz 1 — Yapısal & İstatistiksel Analiz
* **Çakışma İndeksi (IoC):** `0.07692` (İngilizce `~0.0667`, Rastgele `~0.0385`)
* **Shannon Entropisi:** `2.8731 bit`
* **Merkez Aynalama Simetrisi (Pivot = Pozisyon 7 `8`):**
  * Pozisyon `5` ve `9` (`8 ↔ 8`) **tam ayna**
  * Pozisyon `3` ve `11` (`N ↔ N`) **tam ayna**
* **100.000 Denemelik Monte Carlo Olasılığı:**
  * `8 _ 8 _ 8` ritminin rastgele oluşması: **%0.48** (`480 / 100.000`)
  * 4 tekrar grubunun (`A, N, 8, M`) rastgele tutması: **665.253’te 1** (`0 / 100.000`)
* **`TM 11-485` Askerî Null/Ayraç Testi (`8` sembolleri çıkarılırsa):**
  * Kalan 10 karakter: `AEN+ | K | M | VNAM` (`4|1|1|4` blokları)
  * Yeni **IoC = `0.06667`** — standart İngilizce doğal değeri (`~0.0667`) ile birebir örtüşür.

---

## 2. Shannon (1949) Tekillik Mesafesi (*Unicity Distance*) Kanıtı
$U = H(K) / D$ ($R_0 = 4.7004$ bit/karakter; uzun metin $D \approx 3.20$, kısa boşluksuz metin $D_{\text{short}} \approx 2.40$):

| Model | $H(K)$ | Tekillik Mesafesi $U$ | $N=13$ Beklenen Sahte Pozitif |
| :--- | :---: | :---: | :---: |
| Tam Basit Yerine Koyma (`26!`) | `88.38 bit` | `27.6` karakter | Z13 **14.6 karakter kısa** |
| Aktif 8 Sembol Katı (`P(26,8)`) | `35.87 bit` | `14.9` karakter | `~25.4` |
| Aktif 8 Sembol Homofonik (`26^8`) | `37.60 bit` | `15.7` karakter | `~84.3` (`+1.73 bit`) |
| Z340 Tarzı 63 Sembol Homofonik | `296.13 bit` | `92.5` karakter | Tek başına doğrulanamaz |
| + 21 Yapısal Transpozisyon | `+4.39 bit` | — | `~1.771` |
| + 1 Hata Payı (Zodiac Kayması) | `+8.34 bit` | — | `~27.404` |
| + Serbest Anagram (`13!`) | `+32.54 bit` | — | `5.25 × 10^11` (**Geçersiz**) |

---

## 3. Faz 3 — Z408 & Z340 Çaprazlama ve Akademik/Askerî Belgeler
* **Z408 & Z340 Çaprazlama:** Üç adet yuvarlak içine alınmış **`8`** sembolü **ne Z408’de ne de Z340’ta** bulunur. Ortak görünen `A, E, N, +, K, M, V` sembollerine Z408/Z340 anahtarları doğrudan uygulandığında anlamlı metin çıkmaz (`AEEREIEMEVEAM`, `ORTEELEIESTOI` vb.).
* **20 Nisan 1970 Mektubu ve Dr. Donald C. B. Marsh (ACA):**
  * Ekim 1969’da Amerikan Kriptogram Derneği (ACA) Başkanı **Dr. Donald C. B. Marsh**, basında Zodiac’a meydan okuyarak gerçek adını şifrelemeye cesaret edemeyeceğini söyledi. Z13 bu meydan okumaya doğrudan alaycı yanıt olarak gönderildi.
  * 20 Nisan 1970 mektubunun kendisinde **6 yazım hatası** bulunur (`cerous`, `doo`, `teritory`, `cid`, `circut`, `fiygure`) ve fotoelektrik güneş enerjili ANFO okul otobüsü bombası şeması içerir.
* **Askerî Kriptografi (`TM 11-485` / `FM 34-40`) & Bölgesel Üsler:**
  * Lake Berryessa’daki **Wing Walker** askerî bot izleri, Vallejo’daki **Mare Island Deniz Tersanesi (USN)** ve Fairfield’daki **Travis Hava Üssü (USAF)** personeli bağlantısını güçlendirir.
  * `TM 11-485` talimnamesindeki **"null / interruptor"** (frekans bozucu dolgu sembolü) tekniği, 3 adet `8` sembolünün 5-7-9 konumlarına düzenli yerleştirilip çıkarıldığında kalan 10 karakterin `IoC = 0.06667` vermesini teknik olarak açıklar.
* **Akademik Literatür (Oranchak, Blake, Van Eycke arXiv / FBI CRRU; Prof. Craig Bauer; Kevin Knight; Ryan Garlick):**
  * FBI CRRU ve Z340’ı çözen Oranchak ekibi, Z13’ün tekillik mesafesi nedeniyle tek başına kanıtlanamaz olduğunu vurgular.
  * Kriptoloji tarihçisi **Prof. Craig Bauer** (*Unsolved!*), MAD Dergisi maskotu **`ALFRED E. NEUMAN`** adayını öne çıkarır: Z408’deki katı üçgen polifonu gibi yalnızca **1 adet polifon (`N -> {F, M}`)** ile sıfır transpozisyonda Z13’e oturur.
* **1969–70 Askerî & Resmi Şüpheli Testleri (24 Aday × 21 Rota):**
  * `Alfred E. Neuman`: **1/5 hata** (`identity`, `N:FM`)
  * `None Are Donald`: **2/5 hata** (`decim_step10`)
  * `Paul A. Doerr USN` (Mare Island), `Dick Gaikowski` (US Army), `Leigh Allen USN`, `Gary Poste USAF`, `Ross Todd Sullivan`, `William J. Grant`, `Larry Kane USNR`, `Rick R. Marshall`, `Earl Van Best Jr.`, `Edward Edwards`, `Dr. George Hodel`: **3/5 – 5/5 hata** (hem 13 harfte hem `TM 11-485` 10 harfte elendi).

---

## 4. Faz 2 — Tekillik Cezalı En Yüksek Olasılıklı İlk 10 Aday
1. **`ESTHER E REUTER`** (0 hata, Homofonik, Düz) — *Tekillik tuzağı örneği*
2. **`ESTHER E RITTER`** (1 hata, Düz)
3. **`ESTHER E RECTOR`** (1 hata, Düz)
4. **`OSSIE BENENSON`** (0 hata, Homofonik, Düz) — *En güçlü 0-hata erkek isim kalıbı*
5. **`ALFRED E NEUMAN`** (1 hata `N:FM`, Düz) — *Tarihsel/psikolojik en güçlü alaycı aday (Prof. Bauer)*
6. **`LANE ALEXANDER`** (0 hata, `decim_step10` Z340 tarzı) — *En güçlü 0-hata transpozisyon erkek ismi*
7. **`DEAD NONE BLADE`** (1 hata, Düz)
8. **`STEVEN EVERETT`** (1 hata, Ters okuma)
9. **`THAT [8] I [8] E [8] HATE`** (0 hata, `8` = Ayraç `4|1|1|4`)
10. **`GLENN STEPHENS`** (1 hata, `decim_step3`)

---

## 5. Faz 4 — Yerel Dev Nüfus & Askerî Kayıt Brute-Force Aracı Kullanımı
`z13_census_military_bruteforcer.py` betiği **$O(1)$ cebirsel imza indeksleme** ile 1.265.898 kombinasyonu **2.90 milisaniyede** tarar.

### Örnek Komutlar
```powershell
# 1. Dahili 1960-70 demo verisiyle anında test:
python d:\zodiacsifreleri\z13_census_military_bruteforcer.py --demo --transpositions --top 15

# 2. Dev ABD Nüfus (SSA 1920-1950 Erkek İsimleri + US Census Soyadları) taraması ve CSV kaydı:
python d:\zodiacsifreleri\z13_census_military_bruteforcer.py --first ssa_male_names.txt --last census_surnames.csv --mode all --transpositions --out z13_hits.csv

# 3. Askerî Yoklama Listesi (Mare Island / Travis AFB / FBI FOIA ham isim dosyası) taraması:
python d:\zodiacsifreleri\z13_census_military_bruteforcer.py --roster military_muster_1969.txt --transpositions --allow-1err --out z13_military_hits.csv
```
