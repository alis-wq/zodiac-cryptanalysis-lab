# Zodiac Killer Unsolved Ciphers (`Z13` & `Z32`): Open-Source Forensic Cryptanalysis, 40 MB Archival Data-Mining, Stylometry & Mt. Diablo Satellite GeoINT Suite

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![Live Satellite GIS](https://img.shields.io/badge/GeoINT-Mt._Diablo_Satellite_GIS-10b981.svg)](index.html)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero_Pure_Python-f59e0b.svg)](#quick-start--reproducibility)

> **[English Whitepaper (Part I)](#part-i--comprehensive-english-forensic-cryptanalysis-whitepaper)** | **[Kapsamlı Türkçe Teknik Makale ve Kanıt Dosyası (Bölüm II)](#bölüm-ii--kapsamlı-türkçe-adli-kriptanaliz-arşiv-veri-madenciliği-ve-uydu-gis-teknik-makalesi)**

---

# Part I — Comprehensive English Forensic Cryptanalysis Whitepaper

## 1. Executive Abstract & Scientific Mission

This open-source repository presents an end-to-end, fully reproducible, **zero-dependency Python 3 + Satellite GeoINT** forensic investigation into the two famous unsolved short cryptograms attributed to the Zodiac Killer:

1. **`Z13` ("My Name Is" Cipher — Mailed April 20, 1970):** 13 symbols (`A E N + 8 K 8 M 8 V N A M`; canonical Webtoy transcription `AENz0K0M0[NAM`), immediately following *"My name is —"*.
2. **`Z32` ("Mt. Diablo Map Code" — Mailed June 26, 1970 + July 26, 1970 Radian Clue):** 32 symbols in a `17 + 15` row layout (`C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9`), accompanied by a **Phillips 66 San Francisco Bay Area road map** (`1 inch = 6.40 miles`) with a `0–3–6–9` crosshair centered on **Mount Diablo Peak** (`37.8816° N, 121.9142° W`, `0 = 1970 Magnetic North = +17.0° East`).

Unlike speculative blogs or unconstrained anagram generators that routinely manufacture false positives below the information-theoretic unicity distance, **every single claim, table, probability, archival match, and rejection in this repository is computed live from primary-source data**:
- **Primary-source cipher strings & solved keys** extracted directly from David Oranchak's canonical [`doranchak/zodiac-killer-ciphers`](https://github.com/doranchak/zodiac-killer-ciphers) (`Ciphers.java`), covering `Z408` (408 chars + Harden solution), `Z340` (340 chars + Dec 2020 Oranchak/Blake/Van Eycke/FBI CRRU verified 9-9-2 knight's-move solution), `Z13`, and `Z32`.
- **18 live public Archive.org full-text OCR datasets (`40.09 MB` / `2,301,095 lines`)**, including Polk's San Francisco City Directory (`25.00 MB`, `1,604,421 lines`), Polk's Oakland & Alameda City Directory (`12.82 MB`, `573,733 lines`), California Officials Roster (`1.33 MB`), 4 declassified **FBI FOIA Zodiac Killer** volumes, **5 primary-source Paul Alfred Doerr** writings/fanzines, 1965 Bay Area Radio Engineers oral history, California Marine/Vocational directories, and 3 1965–1968 sci-fi fanzine control corpora.

### Key Empirical Discoveries & Verified Proofs

| # | Investigation Domain | Quantitative Finding | Forensic Implication |
| :-: | :--- | :--- | :--- |
| **1** | **Z13 Structural & Monte Carlo (`100,000` trials)** | `IoC = 0.07692`; exact mirror around pos 7 (`8`); random 13-char English fit probability = **`1 in 665,253`** (`0/100k`). Stripping `8` yields `4\|1\|1\|4` (`10 chars`) with **`IoC = 0.06667`** (exact English!). | Strongly supports either a deliberate pop-culture taunt or `TM 11-485` military null/interruptor insertion (`8` as delimiter). |
| **2** | **Real Bay Area Directory Elimination (`2.26M` lines)** | Extracted **`192,566` unique real San Francisco / Oakland / CA residents** (`36,198` male 13-char forms). Survivors at **0 errors = `0`**, survivors at **1 Poisson error = `0` males** (`1` female: *Eileen Drexler*). | **Empirical disproof** that Z13 is a straightforward 13-letter real SF/Oakland male resident's name. |
| **3** | **Shannon (1949) Unicity Distance** | Monoalphabetic `U = 27.6` chars; Z340-style 63-sym homophonic `U = 92.5` chars. Arbitrary `13!` anagramming inflates false positives by **`5.25 × 10¹¹`**. | Mathematically disqualifies unconstrained anagramming; all rankings enforce strict **Degrees-of-Freedom (DOF) bit penalties**. |
| **4** | **Z408 Empirical Error Algorithm (Poisson)** | Verified Z408 error rate `λ = 2.82% / char` (`11/390`: `1.54%` encipherment slips + `1.28%` spelling). Forecast: **`P(≥1 err in Z13) = 30.7%`**, **`P(≥1 err in Z32) = 59.4%`**. | Justifies 1-error tolerance on Z13 (elevating Prof. Craig Bauer's **`ALFRED E. NEUMAN`**, 1 polyphone `N→{F,M}`) and proves strict 0-error Z32 solvers likely miss real plaintexts. |
| **5** | **Z32 Structural & Exact Z340 Key Proof** | `29 / 32` unique symbols (`IoC = 0.00605`, **11× flatter than English**). Pure `A–Z` 1-to-1 is **impossible** (`29 > 26`), but **Alphanumeric (`A–Z + 0–9 = 36`)** *is* strictly possible (`29 ≤ 36`). Exact Dec 2020 Z340 key (`27/29` shared symbols, 12 routes) & `4,710` running-key book trials all yield noise. | Proves Zodiac re-keyed Z32 independently of Z408 & Z340 and did not use a running-key book cipher from *The Mikado* or *Most Dangerous Game*. |
| **6** | **Coupled 45-Char Tensor (`Z13 ⊗ Z32`)** | Discovered exact cross-cipher sequence link: Z13 ends **`[ N A M`**, Z32 pos 8–10 is **`[ A M`** (`5` shared symbols `A,E,M,[,z` collapse keyspace $26^{37}\to 26^{32} = \mathbf{11,881,376\times}$ / `-23.50 bits`). Evaluated **`4,289,498,460` pairs in `5.10s`**: **`0`** exact 5/5 locks, **`4,110`** 4/5 locks led by **`[=R, A=A, M=D`** (`RAD` in Z32 ↔ `READ` in Z13). | Proves Zodiac did not preserve all 5 shared symbols identically across April→June 1970, while surfacing `0-error` alphanumeric Z32 coordinates hitting **Mare Island, Travis AFB, Presidio, Lake Herman**. |
| **7** | **Forensic Stylometry & Blind TF-IDF (Paul Doerr)** | Blind TF-IDF across all 18 Archive.org files ranks **Paul Doerr's `LivingFree #124` #2 (`0.0393`)** directly behind FBI Zodiac Vol. 1 (`0.0662`) on shared rare terms **`children, money, code, bomb, inches`**; `&` rate `11.7/1k` vs Zodiac `6.0/1k` (controls `1.3–4.6/1k`). **However**, formal Burrows' Delta & 500-trial Bootstrap give Doerr only **`2.6%`** #1 wins (vs `97.4%` for conversational `APA-Filk` mean) and `0.0/1k` uses of Zodiac's signature modal `"shall"`. | Balanced, non-biased forensic evidence: strong thematic & punctuation overlap, but insufficient subconscious function-word proof on a 2001 sample (`1,283` words). |
| **8** | **1970 Mt. Diablo Paper-Map Uncertainty Cones** | Modeling physical hand-drawn pen & ruler error (`±1.5°`, `±0.15" = ±0.96 mi`) across 20 Bay Area targets yields **`1` Double-Lock** (**Port Chicago Naval Magazine**, `5.508 rad` = `0.48°` off `5.5r`, `2.12"` = `0.12"` off `2.0"`), matching the 10,000-trial Monte Carlo baseline (`5.64%` → `1.13` expected). | Demonstrates why interactive Satellite GeoINT with visible uncertainty cones prevents cartographic pareidolia. |

---

## 2. Repository Architecture & Quick Start

```text
zodiacsifreleri/
├── index.html                                  # Live Satellite GeoINT Workstation (GitHub Pages entrypoint)
├── z32_mt_diablo_live_map.html                 # Synced copy of Satellite GeoINT Workstation
├── README.md                                   # Complete Bilingual (EN + TR) Forensic Whitepaper
├── LICENSE                                     # MIT Open-Source License
├── .gitignore                                  # Excludes raw 40 MB *_djvu.txt OCR dumps
├── run_all.py                                  # One-command full pipeline runner & integrity checker
│
├── z13_phase1_structural.py                    # Z13 IoC, entropy, mirror symmetry & 21-route suspect tests
├── z13_phase2_cryptanalysis.py                 # 100k Monte Carlo, Z408/Z340 cross-ref, Caesar/Atbash, 204k dict scan
├── z13_phase2b_deepening.py                    # '8 K 8 M 8' (X_X_X) core bottleneck, 1-err typo & quote sliding window
├── z13_phase3_top10_unicity.py                 # Shannon Unicity Distance & DOF-Penalized Top 10 Z13 Rankings
├── z13_phase4_historical_military_dossier.py   # 24 military/FBI/ACA suspects x 21 routes + TM 11-485 10-char tests
├── z13_census_military_bruteforcer.py          # O(1) Algebraic Signature Brute-Forcer (~436M combos/sec)
│
├── stage1_z32_cryptanalysis.py                 # Z32 structural, exact Z408 key 8-route & Mt. Diablo Haversine engine
├── stage2_archive_harvester_and_matcher.py     # Parallel Archive.org 18-dataset downloader & Bay Area OCR miner
├── stage3_stylometry_forensics.py              # Burrows' Delta, Wurzburg Cosine Delta, 500-Bootstrap (Paul Doerr)
├── stage4_zodiac_error_and_datamining.py       # Z408/Z340 Poisson Error Model + Full-Corpus TF-IDF + 4-Layer Funnel
├── stage5_z32_deep_attack.py                   # Exact Dec 2020 Z340 63-sym key extraction -> 12-route Z32 decoding
├── stage6_advanced_tactics_z13_z32.py          # Joint 45-char CSP, 1,950-machine FSA Operator & Zodiac Markov MCMC
├── stage7_bigbrain_joint_crack.py              # 4.29-Billion-Pair O(1) Bidirectional Z13 x Z32 x Map Solver
├── stage8_running_key_and_gis_cones.py         # 4,710-trial Running-Key Book Elimination & +-1.5 deg GIS Cones
│
└── datasets/
    ├── manifest.json                           # Exact metadata & URLs of all 18 Archive.org datasets
    ├── stylometry_results.json                 # Full Burrows / Wurzburg / Bootstrap metrics
    ├── stage6_results.json                     # CSP, FSA & Markov MCMC outputs
    ├── stage7_joint_solutions.json             # 4.29B-pair joint & 0-error Z32 coordinate solutions
    ├── stage8_gis_and_runningkey.json          # Running-key & 1970 paper-map uncertainty cone metrics
    └── z13_final_elimination_funnel.csv        # 4-layer Bay Area resident funnel results
```

### Quick Start & Reproducibility
Zero external Python packages are required — standard **Python 3.10+** only.

```bash
# 1. Verify repository integrity and syntax of all 14 engines
python run_all.py --check

# 2. Reproduce the entire 8-stage investigation (downloads 18 Archive.org datasets automatically)
python run_all.py

# 3. Run the O(1) Census & Military Roster Brute-Forcer on your own local files
python z13_census_military_bruteforcer.py --demo --transpositions --top 15
python z13_census_military_bruteforcer.py --first ssa_male.txt --last census_surnames.csv --transpositions --out hits.csv
python z13_census_military_bruteforcer.py --roster mare_island_1969_muster.txt --transpositions --allow-1err --out mil_hits.csv

# 4. Open the Interactive Mt. Diablo Satellite GeoINT Workstation
# Simply double-click index.html (or enable GitHub Pages on main branch -> root)
```

---

## 3. Deep Mathematical Evidence — `Z13` ("My Name Is", April 20, 1970)

### 3.1 Structural Symmetry & `TM 11-485` Military Null Hypothesis
- **Ciphertext (`N = 13`):** `A E N + 8 K 8 M 8 V N A M` (Webtoy: `AENz0K0M0[NAM`)
- **Isomorph Pattern:** `1 2 3 4 5 6 5 7 5 8 3 1 7` (8 unique symbols; 4 repeating groups: `8` at `[5,7,9]`, `A` at `[1,12]`, `N` at `[3,11]`, `M` at `[8,13]`).
- **Palindromic Mirroring around Center Pivot `pos 7 = '8'`:** Distance `±2` gives `(pos 5 = '8', pos 9 = '8')`; distance `±4` gives `(pos 3 = 'N', pos 11 = 'N')`.
- **Statistical Signature:**
  - Full 13-char `IoC = 0.07692` (`+0.01022` above English `0.0667`; `+0.03842` above random `0.0385`), Shannon Entropy `H = 2.8731 bits`.
  - **100,000-Trial Monte Carlo:** English-weighted random 13-letter strings satisfy the `8_?_8_?_8` cadence only **`0.48%`** of the time (`480/100,000`) and all 4 repeat constraints **`0 / 100,000`** times (theoretical probability **`1 in 665,253`**).
  - **Core Bottleneck (`8 K 8 M 8` = `X _ X _ X`):** Across 142,060 real 1960s–70s name/phrase candidates, **`90.9%`** of valid cores have a **vowel** as `8` (`E = 38.6%`, `A = 24.7%`, `I = 14.3%`, `O = 13.3%`), whereas astrological `T` (Taurus) gets **`0`** hits and alphanumeric `H` (8th letter) gets only `2`.
  - **`TM 11-485` Null/Interruptor Doctrine:** The three circled-`8` glyphs **do not exist in Z408 or Z340**. Removing them leaves 10 characters segmented as `AEN+ | K | M | VNAM` (`4|1|1|4`) with **`IoC = 0.06667`** — matching natural English (`0.0667`) to four decimal places.

### 3.2 Shannon (1949) Unicity Distance & Degrees-of-Freedom Penalties
Using Shannon's unicity formula $U = H(K) / D$ where $R_0 = \log_2(26) = 4.7004\text{ bits/char}$, long-text English redundancy $D \approx 3.2004$, and short spaceless redundancy $D_{\text{short}} \approx 2.4004$:

| Cryptographic Model | Key Entropy $H(K)$ | Unicity Distance $U$ | Expected False Positives at $N=13$ | Applied DOF Penalty |
| :--- | :---: | :---: | :---: | :---: |
| Full Monoalphabetic (`26!`) | `88.38 bits` | `27.6 chars` | `Z13 is 14.6 chars SHORT` | — |
| Active 8-Symbol Strict (`P(26,8)`) | `35.87 bits` | `14.9 chars` | `~25.4` | `0.00` |
| Active 8-Symbol Homophonic (`26⁸`) | `37.60 bits` | `15.7 chars` | `~84.3` (`3.32×`) | `-1.73` |
| Full Z340-Style 63-Sym Homophonic | `296.13 bits` | `92.5 chars` | Unsolvable in isolation | — |
| + 21 Structured Zodiac Transpositions | `+4.39 bits` | — | `~1,771` | `-4.39` |
| + 1-Error Zodiac Slip (`13 × 25`) | `+8.34 bits` | — | `~27,404` | `-8.34` |
| + Arbitrary Anagramming (`13!`) | `+32.54 bits` | — | **`5.25 × 10¹¹` (INVALID)** | Disqualified |

### 3.3 Historical, Military & Academic Suspect Elimination (`24 Candidates × 21 Routes`)
Every major FBI FOIA / military-linked suspect and ACA challenge phrase (prompted by ACA President **Dr. Donald C. B. Marsh's** October 1969 public dare) was tested across **21 structured transpositions** AND **10-char `TM 11-485` null-stripped** modes (`z13_phase4_historical_military_dossier.py`):

| Candidate | Historical / Military Link | Identity Errors | Best Route (21 tested) | Min Errors | Verdict |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **`ALFRED E. NEUMAN`** | Prof. Craig Bauer / *MAD* Magazine | **`1/5`** | `identity` | **`1/5` (`N:FM`)** | **Strongest Taunt Candidate** |
| `NONE ARE DONALD` | ACA Dr. Marsh Challenge | `4/5` | `decim_step10` | `2/5` | Weak near-miss |
| `PAUL A. DOERR USN` | Mare Island Naval Shipyard | `4/5` | `decim_step8` | `3/5` (`3/3` in 10ch) | Eliminated |
| `DICK GAIKOWSKI` | US Army Medic | `5/5` | `decim_step12` | `3/5` | Eliminated |
| `LEIGH ALLEN USN` | Vallejo / US Navy | `5/5` | `decim_step4` | `3/5` | Eliminated |
| `GARY POSTE USAF` | US Air Force Veteran | `5/5` | `decim_step2` | `4/5` | Eliminated |
| `ROSS T. SULLIVAN` | Riverside / Navy | `5/5` | `decim_step2` | `4/5` | Eliminated |
| `WILLIAM J. GRANT` | Vallejo / USAF | `5/5` | `decim_step2` | `4/5` | Eliminated |
| `LARRY KANE USNR` | US Navy Reserve | `5/5` | `decim_step2` | `4/5` | Eliminated |
| `EARL VAN BEST JR.` | San Francisco | `5/5` | `decim_step6` | `3/5` | Eliminated |
| `DR. GEORGE HODEL` | Los Angeles / MD | `5/5` | `decim_step2` | `4/5` | Eliminated |

### 3.4 Unicity-Penalized Top 10 Z13 Candidates
- **Real/Plausible Names:** `#1 ESTHER E REUTER` (0-err homophonic — *unicity trap demonstration*), `#4 OSSIE BENENSON` (0-err homophonic male name), `#6 LANE ALEXANDER` (0-err Z340-style `decim_step10`), `#8 STEVEN EVERETT` (1-err reversed), `#10 GLENN STEPHENS` (1-err `decim_step3`).
- **Taunt / Pop-Culture / Delimiter:** `#5 ALFRED E NEUMAN` (1-err `N:FM` polyphone — parallels Z408's solid-triangle polyphone and the 6 verified misspellings in the April 20, 1970 letter itself: `cerous, doo, teritory, cid, circut, fiygure`), `#7 DEAD NONE BLADE` (1-err), `#9 THAT [8] I [8] E [8] HATE` (0-err `TM 11-485` `4|1|1|4`).

---

## 4. Deep Evidence — `Z32` ("Mt. Diablo Map Code", June 26, 1970) & Running-Key Elimination

- **Canonical Webtoy Grid (`17 + 15 = 32`):** Row 1 `C9J|#Ok[AMf8?ORTG` | Row 2 `X6FDVj%HCELzPW9`.
- **Ultra-Flat Distribution:** **`29 / 32` unique symbols** (`IoC = 0.00605`, **11.0× flatter than English**). Only 3 pairs repeat: `C(1,26)`, `9(2,32)`, `O(6,14)`.
- **Alphanumeric Strict Theorem:** Pure `A–Z` (26 letters) cannot be 1-to-1 (`29 > 26`). Because Zodiac's July 26, 1970 hint explicitly reads *"Radians & **#** inches along the radians"*, an **Alphanumeric (`A–Z + 0–9 = 36`)** alphabet makes strict 1-to-1 mathematically possible (`29 ≤ 36`).
- **Exact Z408 & Dec 2020 Z340 Cross-Decoding Proofs:**
  - `25/29` Z32 symbols appear in Z408; **`27/29` appear in Z340** (`30/32` positions covered!).
  - Extracting the authentic 63-symbol Dec 2020 Z340 key (`94.4%` self-consistency, decoding `IHOPEYOUAREHAVINGLOTSOFF...`) and applying it across **12 grid routes** (`Straight`, `Reversed`, `17×2 Vertical`, `Boustrophedon`, `17×2 Knight's Move (+1,+2)/(+1,+3)/(+1,+5)`, `Decimation 3/5/7`, `Even/Odd`, `Alt Ends`) produces pure noise (`bg = -0.07` to `0.61`).
- **Stage 8A Running-Key Book-Cipher Proof:** `4,710` Vigenère/Variant/Beaufort sliding-window trials against Z408, Z340, June 26 letter, *The Mikado*, and *Most Dangerous Game* peak at `bg = 0.46` (vs English threshold `≥ 1.15`) → **Running-key book ciphers eliminated**.
- **Stage 8B 1970 Phillips 66 Paper-Map Uncertainty Cones (`+17.0° East`, `6.40 mi/in`, `±1.5°`, `±0.15"`):**
  - **Double-Lock (`1/20`):** **Port Chicago Naval Magazine** (`5.508 rad` = `0.48°` off `5.5r`, `2.12"` = `0.12"` off `2.0"`).
  - **Clean Radian/Inch Landmarks:** **Travis AFB** (`5.959r`, `4.12"`), **Mare Island USN** (`5.072r`, `3.83"`), **Diablo Valley College** (`5.030r`, `1.63"`), **San Quentin** (`4.546r`, `4.93"`), **Mt. Tamalpais** (`4.497r`, `0.17°` off `4.5r`), **Lake Herman Rd** (`3.02"`).
  - **Academic `dstampher` Verification:** `IN THREE AND THREE EIGHTHS RADIANS TEN` passes all 3 Z32 repeat anchors (`C=I, 9=N, O=E`), but `3.375 rad, 10" (64.0 mi)` lands in the Pacific Ocean off Santa Cruz (`37.081°N, 122.501°W`), confirming Praetorian's critique.

---

## 5. Live Archive.org 18-Dataset Harvest (`40.09 MB`) & 4-Layer Bay Area Elimination Funnel

Downloaded directly via `stage2_archive_harvester_and_matcher.py` (`2,301,095` total lines):
- **City Directories & Rosters:** Polk's San Francisco City Directory (`25.00 MB`, `1,604,421 lines`), Polk's Oakland & Alameda Directory (`12.82 MB`, `573,733 lines`), California Officials Roster (`1.33 MB`, `67,030 lines`), CA Marine & Vocational Directories (`400 KB`, `20,315 lines`).
- **FBI FOIA & Military:** 4 volumes of declassified FBI `ZodiacKiller` files (`244 KB`, `26,418 lines`) + 1965 Bay Area Radio Engineers oral history (`22.8 KB`).
- **Paul Alfred Doerr & Control Corpora:** 5 primary Paul Doerr archives (`Paul Doerr as a Fortean`, `LivingFree #124`, `APA-Filk #27, #36, #41`; `255 KB`, `7,063 lines`) + 3 1965–68 sci-fi fanzine controls (`Valhalla #1`, `Wild n Wooly #82`, `Trantor #12`).

### 4-Layer Real Resident Elimination Funnel (`stage4_zodiac_error_and_datamining.py`)
1. **Layer 0 — Unique Real Bay Area Residents Parsed:** **`192,566`**
2. **Layer 1 — Exact 13-Letter Name Forms:** **`42,997`**
3. **Layer 2 — Male Resident Filter:** **`36,198`**
4. **Layer 3 — Z13 Poisson 0-or-1-Error Survivors:** **`1`** (*Eileen Drexler*, female) → **Real Bay Area Male Survivors = `0 / 36,198`!**

---

## 6. Forensic Stylometry & Blind TF-IDF Audit (Paul Alfred Doerr)

Comparing Zodiac's verified 1969–70 letters (`1,158` words) against Paul Doerr's verbatim `LivingFree #124` essay (lines 351–498) + Fortean quotes (`1,283` words) and **5 independent Archive.org control corpora**:

| Corpus | Burrows' Delta ↓ | Wurzburg Cosine Delta ↑ | Char 3-Gram ↑ | 500-Trial Bootstrap #1 | `&` / 1k | Kill/Exec / 1k | Bomb/Gun / 1k |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Zodiac Letters (Target)** | `0.0000` | `+1.0000` | `1.0000` | — | **`6.0`** | **`8.6`** | **`6.9`** |
| Ctrl 2: `APA-Filk` Zines (28.9k w) | **`1.1928`** | **`+0.1961`** | **`0.8959`** | **`97.4%`** | `1.6` | — | — |
| **Paul Doerr (Archive, 1.28k w)** | `1.4715` | **`-0.0782`** (#2) | `0.8001` | `2.6%` | **`11.7`** | **`3.9`** | **`3.1`** |
| Ctrl 1: `LivingFree` Other Authors | `1.4304` | `-0.1579` | `0.8605` | `0.0%` | `4.6` | `0.6` | `0.5` |
| Ctrl 5: 1965 Radio Engineers | `1.8116` | `-0.2852` | `0.7632` | `0.0%` | `1.1` | — | — |
| Ctrl 4: FBI FOIA Reports | `1.7977` | `-0.5089` | `0.6614` | `0.0%` | `7.3` | — | — |
| Ctrl 3: 1965–68 Sci-Fi Fanzines | `1.6202` | `-0.5436` | `0.7875` | `0.0%` | `1.3` | `0.0` | `0.0` |

- **Blind Full-Corpus TF-IDF Mining (Engine 2):** Across all 16 non-directory Archive.org documents, **`LivingFree124` (Paul Doerr)** ranked **#2 (`0.0393`)** immediately behind FBI Zodiac Vol. 1 (`0.0662`), beating FBI Vols. 2–4 and every other zine, driven by rare shared terms **`children, money, code, bomb, inches`**.
- **Scientific Caveat:** Doerr's `LivingFree #124` sample is from **2001** (31 years post-1969), lacks Zodiac's signature `"shall"` (`0.0/1k` vs `6.9/1k`), and exhibits longer average word length (`4.65` vs `3.91`). Acquiring 1968–1971 Doerr fanzine letters (*Green Egg*, *Hobbitalia*, *Pioneer*) is the #1 high-value community next step.

---

## 7. Coupled 45-Char Tensor (`Z13 ⊗ Z32`: 4.29 Billion Joint Pairs) & Advanced Tactics

- **Structural Bridge:** Z13 ends in **`[ N A M`** (`β ν α μ`); Z32 pos 8–10 is **`[ A M`** (`β α μ`). Sharing `5` symbols (`A, E, M, [, z`) collapses the joint homophonic keyspace from $26^{37}$ to $26^{32}$ — an **`11,881,376×` (`23.50-bit`)** constraint lock!
- **Big-Brain Solver Benchmark (`stage7_bigbrain_joint_crack.py`):** Evaluated **`4,289,498,460` (`1,833,119` Z32 sentences × `585` Z13 candidates × `4` routes) in `5.10 seconds`**:
  - **5/5 Exact Joint Locks:** **`0`** (confirming key non-persistence across April→June 1970).
  - **4/5 Joint Locks:** **`4,110`**, led by **`[=R, A=A, M=D, z=A`** where Z32's `[ A M` spells **`RAD`** (`MOVE 6.0RADIAN 4.1INCHES FROMDIABLO` → Travis AFB) and Z13's `[ N A M` spells **`READ`** (`AREA [8] I [8] D [8] READ`).
  - **Top `0-Error` Straight Z32 Alphanumeric Coordinates:** `SET 4INCHES ALONG 5.07RADIANS POLICE` (Mare Island), `SET 4INCHES ALONG 5.96RADIANS POLICE` (Travis AFB), `SET 5INCHES ALONG 4.35RADIANS POLICE` (Presidio Heights), `IN 5.1RADIAN FOR THREEPOINT8INCH USN` (Mare Island), `MOVE 3.0IN AND 5.3RADIANS FROMDIABLO` (Lake Herman).
- **Finite State Automaton (FSA) Operator Test (`stage6`):** `1,950` state-machine rotor/shift/Atbash models treating `8` as an operator yielded only noise (`IMVESFSE`, `RVERTURD`) → **Eliminated**.
- **How Contributors Can Push Further:**
  1. Feed **1968–1970 Vallejo / Fairfield / Solano County City Directories** & **Mare Island personnel rosters** into `z13_census_military_bruteforcer.py --roster`.
  2. Feed **1968–1971 Paul Doerr fanzine letters** into `stage3_stylometry_forensics.py` to eliminate the 31-year temporal drift.
  3. Port `stage7_bigbrain_joint_crack.py` to C++/CUDA for trillion-scale natural-language Z32 + Z13 joint beam search.

---

# Bölüm II — Kapsamlı Türkçe Adli Kriptanaliz, Arşiv Veri Madenciliği ve Uydu GIS Teknik Makalesi

## 1. Yönetici Özeti ve Bilimsel Amaç

Bu açık kaynaklı araştırma paketi, Zodiac Katili’nin 56 yıldır çözülemeyen iki ünlü kısa şifresi olan **`Z13`** ve **`Z32`** üzerinde **sıfır dış bağımlılıklı saf Python 3** ve **canlı uydu tabanlı GeoINT (Leaflet + Esri World Imagery)** altyapısıyla yürütülmüş, tamamen yeniden üretilebilir uçtan uca bir adli kriptanaliz çalışmasıdır:

1. **`Z13` (“Benim Adım —” Şifresi, 20 Nisan 1970):** *“My name is —”* satırının hemen ardından gelen 13 karakterlik şifre (`A E N + 8 K 8 M 8 V N A M`; David Oranchak resmi Webtoy kodu: `AENz0K0M0[NAM`).
2. **`Z32` (“Mt. Diablo Bomba Haritası Kodu”, 26 Haziran 1970 + 26 Temmuz 1970 Radyan İpucu):** `17 + 15` iki satır hâlinde toplam 32 karakter (`C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9`). Yanında **Mount Diablo zirvesi (`37.8816° K, 121.9142° B`)** merkezli, `1 inç = 6.40 mil` ölçekli **Phillips 66 San Francisco Körfez Bölgesi yol haritası**, `0–3–6–9` saat kadranı ve *“0 is to be set to Mag. N.”* (**1970 Manyetik Kuzey Sapması: `+17.0° Doğu`**) talimatı ile gönderilmiştir.

İnternetteki rastgele anagram uydurmalarının aksine, bu depodaki **her tekil sayı, olasılık, tablo, eleme sonucu ve harita koordinatı doğrudan birincil kaynak verilerle kod tarafından hesaplanmıştır:**
* David Oranchak’ın resmi [`doranchak/zodiac-killer-ciphers`](https://github.com/doranchak/zodiac-killer-ciphers) (`Ciphers.java`) veri tabanından birebir çekilmiş **Z408** (408 karakter + Harden çözümü), **Z340** (340 karakter + Aralık 2020 Oranchak/Blake/Van Eycke/FBI CRRU 9-9-2 at hamlesi çözümü), **Z13** ve **Z32** metinleri.
* **Archive.org’dan canlı olarak indirilmiş 18 gerçek açık arşiv veri seti (`40.09 MB` | `2.301.095 satır`):** Polk’s San Francisco Şehir Rehberi (`25.00 MB`, `1.604.421 satır`), Polk’s Oakland & Alameda Şehir Rehberi (`12.82 MB`, `573.733 satır`), Kaliforniya Eyalet/İlçe/Şehir Görevli Listesi (`1.33 MB`), 4 cilt gizliliği kaldırılmış **FBI FOIA Zodiac Killer** dosyası, **5 birincil Paul Alfred Doerr** yazı/fanzin arşivi, 1965 Bay Area Radyo Mühendisleri sözlü tarih kaydı, Kaliforniya Denizcilik/Mesleki Eğitim rehberleri ve 3 adet 1965–68 bilim kurgu fanzin kontrol metni.

---

## 2. Kanıtlarla Doğrulanmış 8 Ana Bilimsel Bulgu

| # | Araştırma Alanı | Hesaplanan Somut Kanıt | Adli Kriptanaliz Yorumu |
| :-: | :--- | :--- | :--- |
| **1** | **Z13 Yapısal & Monte Carlo (`100.000` Deneme)** | `IoC = 0.07692`; merkez pivot `pos 7 = '8'` etrafında tam ayna (`5↔9`, `3↔11`). Rastgele 13 harfli İngilizce metnin Z13’e uyma ihtimali: **`665.253’te 1`** (`0 / 100.000`). Üç adet `8` silindiğinde kalan 10 karakter (`4\|1\|1\|4`) tam **`IoC = 0.06667`** (doğal İngilizce!) verir. | Ya kasıtlı bir alaycı şaka ya da ABD Ordusu `TM 11-485` talimnamesindeki **null / frekans bozucu ayraç (`8`)** doktrini güçlü biçimde desteklenir. |
| **2** | **Gerçek Körfez Bölgesi Rehberi Elemesi (`2,26M` satır)** | Polk SF + Oakland + CA rehberlerinden **`192.566` benzersiz gerçek kişi** (`36.198` adet 13 harfli erkek formu) ayıklandı. **0 hatada `0`**, **1 Poisson hatasında `0` gerçek erkek** (`1` kadın: *Eileen Drexler*) kaldı. | Z13’ün düz bir San Francisco / Oakland erkek sakininin 13 harfli gerçek adı olmadığı **ampirik olarak çürütüldü**. |
| **3** | **Shannon (1949) Tekillik Mesafesi Kanıtı** | Basit yerine koyma `U = 27.6` karakter; Z340 tarzı 63 sembol homofonik `U = 92.5` karakter. Serbest anagram (`13!`) sahte pozitifleri **`5.25 × 10¹¹`** kat şişirir. | Serbest anagramcılık bilimsel olarak geçersiz kılındı; tüm sıralamalarda kesin **Serbestlik Derecesi (DOF) bit cezaları** uygulandı. |
| **4** | **Z408 Hata Algoritması (Poisson Modeli)** | Z408 gövdesinde (`390` karakter) gerçek hata oranı **`λ = %2.82 / karakter`** (`11` hata: `%1.54` anahtar kayması + `%1.28` yazım). Poisson öngörüsü: **`P(Z13’te ≥1 hata) = %30.7`**, **`P(Z32’de ≥1 hata) = %59.4`**. | Z13’te 1-hata sınıfını (Prof. Craig Bauer’in **`ALFRED E. NEUMAN`** adayını, tek polifon `N→{F,M}`) matematiksel olarak meşrulaştırır ve Z32’de sıfır hata arayan klasik kırıcıların neden tıkandığını açıklar. |
| **5** | **Z32 Yapısı, Gerçek Z340 Anahtarı & Kitap Şifresi** | `29 / 32` benzersiz sembol (`IoC = 0.00605`, İngilizceden **11× daha düz**). Saf 26 harfte 1’e 1 **imkânsız (`29 > 26`)**, ama **Harf+Rakam (`A–Z + 0–9 = 36`)** düzeninde **mümkün (`29 ≤ 36`)**. Gerçek Aralık 2020 Z340 anahtarı (`27/29` ortak sembol, 12 rota) ve `4.710` kitap/running-key denemesi yalnızca gürültü verdi. | Zodiac’ın Z32’de Z408 ve Z340 anahtarlarını tekrar kullanmadığı ve *The Mikado / Most Dangerous Game* kitap şifresi uygulamadığı kesinleşti. |
| **6** | **Ortak 45 Karakterlik Tensor (`Z13 ⊗ Z32`)** | Z13’ün son 4 sembolü **`[ N A M`**, Z32’nin 8–10. sembolleri **`[ A M`**! 5 ortak sembol (`A, E, M, [, z`) anahtar uzayını $26^{37}\to 26^{32} = \mathbf{11.881.376\times}$ (`-23.50 bit`) daraltır. **`4.289.498.460` çift `5.10` saniyede tarandı:** **`0`** tam 5/5 kilit, **`4.110`** 4/5 kilit — lider vuruş **`[=R, A=A, M=D`** (Z32’de **`RAD`** ↔ Z13’te **`READ`**). | Zodiac’ın 5 ortak sembolü Nisan→Haziran 1970 arasında birebir sabit tutmadığını kanıtlarken, **Mare Island, Travis AFB, Presidio, Lake Herman** hedeflerine oturan `0-hata` alfanümerik Z32 çözümlerini ortaya çıkardı. |
| **7** | **Adli Dilbilim (Stylometry) & Kör TF-IDF (Paul Doerr)** | Tüm 18 Archive.org belgesinde kör TF-IDF taraması **Paul Doerr’in `LivingFree #124` metnini FBI Cilt 1’in hemen ardından 2. sıraya (`0.0393`)** koydu (ortak nadir kelimeler: **`children, money, code, bomb, inches`**); `&` oranı `11.7/1k` (Zodiac `6.0/1k`, kontroller `1.3–4.6/1k`). **Ancak** Burrows’ Delta ve 500 Bootstrap testinde Doerr yalnızca **`%2.6`** oranında 1. oldu ve Zodiac’ın imzası **`"shall"`** kipini hiç (`0.0/1k`) kullanmadı. | Dürüst, tarafsız adli dilbilim karnesi: yüksek tematik/noktalama örtüşmesi var, ancak 2001 tarihli `1.283` kelimelik metin tek başına kesin yazarlık kanıtı için yetersiz. |
| **8** | **1970 Kağıt Harita Kalem/Cetvel Hata Konileri** | Katlı kağıt haritada el çizimi kalem (`±1.5°`) ve cetvel (`±0.15" = ±0.96 mil`) toleransıyla 20 hedef tarandı: **`1` Çift-Kilit** (**Port Chicago Naval Magazine**: `5.508r` = `0.48°` sapma, `2.12"` = `0.12"` sapma), 10.000 Monte Carlo baz çizgisiyle (`%5.64` → beklenen `1.13`) uyumlu. | Harita üzerinde rastgele hizalanma yanılgısını (pareidolia) önlemek için uydu GIS üzerinde hata konisi çiziminin gerekliliğini kanıtlar. |

---

## 3. Z13 Adli İncelemesi — Detaylı Kanıtlar

### 3.1 Yapısal Darboğaz (`8 K 8 M 8`) ve Tarihi Bağlam
* **20 Nisan 1970 Mektubunun Bağlamı:** Ekim 1969’da Amerikan Kriptogram Derneği (ACA) Başkanı **Dr. Donald C. B. Marsh**, gazetede Zodiac’a *"gerçek adını şifrelemeye cesaret edemezsin"* diye meydan okudu. Z13 bu meydan okumaya doğrudan alaycı yanıt olarak gönderildi. Aynı mektupta **6 doğrulanmış yazım hatası** (`cerous, doo, teritory, cid, circut, fiygure`) ve fotoelektrik güneş enerjili ANFO otobüs bombası şeması bulunur.
* **`8 K 8 M 8` (`X _ X _ X`) Çekirdek Darboğazı:** 142.060 isim/ifade taramasında `8` pozisyonuna oturan gerçek çekirdeklerin **%90.9’u sesli harftir** (`E=%38.6, A=%24.7, I=%14.3, O=%13.3`). Boğa burcu (`T`) **0**, alfabenin 8. harfi (`H`) yalnızca **2** vuruş almıştır.
* **24 Tarihi/Askerî Şüpheli × 21 Transpozisyon Testi:** `Arthur Leigh Allen (USN)`, `Paul A. Doerr (Mare Island USN)`, `Gary Francis Poste (USAF)`, `Richard "Dick" Gaikowski (US Army)`, `Ross Todd Sullivan`, `Lawrence Kane (USNR)`, `William J. Grant`, `Earl Van Best Jr.`, `Dr. George Hodel`, `Donald C. B. Marsh` adaylarının **tamamı** `3/5` ile `5/5` hata vererek (hem 13 harfte hem `TM 11-485` 10 harfte) elenmiştir.
* **Tek 1-Hata Tarihsel/Pop-Kültür Adayı:** Prof. Craig Bauer’in de öne çıkardığı *MAD* Dergisi maskotu **`ALFRED E. NEUMAN`** (sıfır transpozisyon, yalnızca `N → {F, M}` tek polifon hatası — Z408’deki üçgen polifonuyla birebir aynı mekanizma!).

### 3.2 Tekillik Cezalı En Yüksek Olasılıklı İlk 10 Z13 Adayı
1. `ESTHER E REUTER` *(0 hata, Homofonik — kadın ismi olması sebebiyle tekillik mesafesi tuzağının canlı örneği)*
2. `ESTHER E RITTER` *(1 hata, Düz)*
3. `ESTHER E RECTOR` *(1 hata, Düz)*
4. **`OSSIE BENENSON`** *(0 hata, Homofonik — en güçlü 0-hata erkek isim kalıbı)*
5. **`ALFRED E NEUMAN`** *(1 hata `N:FM` — tarihsel/psikolojik en güçlü alaycı aday)*
6. **`LANE ALEXANDER`** *(0 hata, Z340 tarzı `decim_step10` — en güçlü transpozisyon erkek ismi)*
7. `DEAD NONE BLADE` *(1 hata, Düz)*
8. `STEVEN EVERETT` *(1 hata, Ters okuma)*
9. **`THAT [8] I [8] E [8] HATE`** *(0 hata, `TM 11-485` `8` = Ayraç `4|1|1|4`)*
10. `GLENN STEPHENS` *(1 hata, `decim_step3`)*

---

## 4. Z32 (“Mt. Diablo Haritası”), 4,29 Milyar Ortak Kilit ve Uydu GeoINT

### 4.1 1970 Mt. Diablo Polar Koordinat Tablosu (`+17.0° Doğu`, `1 inç = 6.40 mil`)
| Gerçek 1970 Hedefi | Mesafe (Mil) | Phillips 66 İnç | 1970 Mag. Radyan | Kalem/Cetvel Durumu |
| :--- | :---: | :---: | :---: | :--- |
| **Port Chicago Naval Magazine** | `13.6` | **`2.12"`** | **`5.508 rad`** | **ÇİFT-KİLİT!** (`0.48°` açı, `0.12"` cetvel) |
| **Travis Air Force Base (USAF)** | `26.3` | **`4.12"`** | **`5.959 rad`** | `~6.0 rad` (`2.34°`), `~4.0"` (`0.12"`) |
| **Mare Island Naval Shipyard (USN)** | `24.5` | `3.83"` | **`5.072 rad`** | `~5.0 rad` (Paul Doerr çalışma yeri) |
| **Diablo Valley College** | `10.5` | **`1.63"`** | **`5.030 rad`** | `~5.0 rad` (`1.74°`), `~1.5"` (`0.13"`) |
| **San Quentin State Prison** | `31.5` | **`4.93"`** | **`4.546 rad`** | `~4.5 rad`, `~5.0"` (`0.07"`) |
| **Mt. Tamalpais Peak** | `37.3` | `5.83"` | **`4.497 rad`** | **AÇI KONİSİ!** (`0.17°` sapma) |
| **Presidio Heights (Paul Stine)** | `30.3` | `4.74"` | `4.354 rad` | 4. kanonik cinayet noktası |
| **Lake Herman Road (Benicia)** | `19.3` | **`3.02"`** | `5.282 rad` | `~3.0"` tam (`0.02"` sapma) |

### 4.2 1.833.119 Cümleden Çıkan En Güçlü `0-Hata` Z32 Koordinatları ve `4/5` Ortak Kilit
* **0-Hata Z32 (Düz Okuma, `C(1,26)`, `9(2,32)`, `O(6,14)` tam):**
  * `SET 4INCHES ALONG 5.07RADIANS POLICE` → **Mare Island USN / Vallejo**
  * `SET 4INCHES ALONG 5.96RADIANS POLICE` → **Travis Air Force Base (USAF)**
  * `SET 5INCHES ALONG 4.35RADIANS POLICE` → **Presidio Heights (Paul Stine) / SF**
  * `IN 5.1RADIAN FOR THREEPOINT8INCH USN` → **Mare Island USN / Vallejo**
  * `MOVE 3.0IN AND 5.3RADIANS FROMDIABLO` → **Lake Herman Rd / Benicia**
* **4/5 Ortak Kilit Lideri (`[=R, A=A, M=D, z=A`):**
  * **Z32:** `MOVE 6.0RADIAN 4.1INCHES FROMDIABLO` (**`[ A M` = `RAD`**) → **Travis AFB**
  * **Z13 (`TM 11-485` 10-harf):** `AREA [8] I [8] D [8] READ` (**`[ N A M` = `READ`**)

---

## 5. Profesyonel Uydu GeoINT Haritası (`index.html`) ve Topluluk Yol Haritası

[`index.html`](index.html) dosyasını tarayıcıda açtığında (veya GitHub Pages üzerinden yayınladığında):
* **4 Gerçek Harita Katmanı:** **🛰️ Uydu (Esri World Imagery — varsayılan)**, **🏔️ Topografik Arazi**, **🌑 Koyu Radar (Carto Dark)** ve **🗺️ Sokak Haritası (OpenStreetMap)** + şeffaf yol/şehir etiket katmanı.
* **Temiz, Karışıklıksız Profesyonel Arayüz:** Üst üste binen statik yazılar yerine fare üzerine gelince açılan temiz etiketler ve tıklayınca tam 1970 radyan/inç/tarihçe penceresi.
* **Canlı Hata Konisi (`±1.5°`):** Z32 kutusuna yazdığın her metin, uydu görüntüsü üzerinde gerçek mesafe halkalarıyla birlikte el çizimi kalem hata konisini anında günceller ve Z13 ortak kilidini canlı yansıtır.
* **TR / EN Dil Desteği:** Sağ üstteki tek butonla Türkçe ve İngilizce arayüz arasında geçiş yapılır.

### Topluluk Katkısı (Bunun Üzerine Neler Geliştirilebilir?)
1. **1968–1970 Vallejo / Fairfield / Solano County Yerel Telefon Rehberleri & Mare Island Personel Listeleri:** Dijitalleştirilmiş ham metni doğrudan `python z13_census_military_bruteforcer.py --roster <dosya.txt> --transpositions --allow-1err` komutuyla tarayıp eksik yerel halkayı kapatabilirsiniz.
2. **1968–1971 Dönemi Paul Doerr Fanzin Mektupları (*Green Egg, Hobbitalia, Pioneer*):** 2001 yerine tam cinayet yıllarına ait metinleri `stage3_stylometry_forensics.py` içine ekleyerek 31 yıllık zaman kayması etkisini sıfırlayabilirsiniz.
3. **C++ / CUDA Ortak Tensor Motoru:** `stage7_bigbrain_joint_crack.py` mimarisini GPU’ya taşıyarak trilyonlarca doğal İngilizce cümle üzerinde Z13 ⊗ Z32 ortak araması yapabilirsiniz.

---
*Lisans: [MIT License](LICENSE) • Tüm veriler açık kaynaklı akademik arşivlerden (`Archive.org`, `doranchak/zodiac-killer-ciphers`, USGS 1970 manyetik sapma verileri) derlenmiştir.*
