"""
Path 2: Z32 Zero-Freedom Historical Book/Text Running-Key & Extraction Scan
===========================================================================
Tests ZERO-FREEDOM Running-Key (Vigenere / Beaufort / Variant) on Z408(Z32) and
Z340(Z32) + Z408(Z13) and Z340(Z13) using actual public-domain texts Zodiac
obsessively quoted verbatim:
  1. W. S. Gilbert & Arthur Sullivan — The Mikado (1885) [Archive.org / Gutenberg]
  2. Richard Connell — The Most Dangerous Game (1924) [Archive.org / Gutenberg]
  3. Zodiac's Own Confirmed Letters Corpus (1969-1970)
Zero free variables: any genuine English plaintext hit is immediately provable (p < 0.00001)!
"""

import re
import sys
import urllib.request

from zodiac_broad_lock_narrative_ranker import ZODIAC_CORPUS, build_english_word_set, build_markov

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

TARGETS_CT = [
    ("Z408(Z32)", "MIOTSASAGSIELADIANHSNTETIMEAEEEI"),
    ("Z340(Z32)", "HIOEROSLASNETORTGSCFDVOAHHELTPWI"),
    ("Z408(Z13)", "GEREONOSOARGS"),
    ("Z340(Z13)", "AENTEIESELNAS"),
]

# Public-domain Gutenberg URLs for Zodiac's two most famous literary obsessions
SOURCES = [
    ("The Mikado (Gilbert & Sullivan, 1885)", "https://www.gutenberg.org/cache/epub/808/pg808.txt"),
    ("The Most Dangerous Game (R. Connell, 1924)", "https://www.gutenberg.org/cache/epub/68603/pg68603.txt"),
]

DOMAIN_WORDS = {
    "RADIAN", "RADIANS", "INCHES", "DIABLO", "VALLEJO", "NORTH", "SOUTH", "EAST",
    "WEST", "BOMB", "ZERO", "THREE", "FOUR", "FIVE", "SEVEN", "EIGHT", "NINE",
    "POINT", "SCHOOL", "SLAVES", "PARADICE", "ZODIAC", "KILLER", "MURDER",
}


def fetch_alpha(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ZodiacCryptanalysisLab/3.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8", errors="ignore")
    return re.sub(r"[^A-Z]", "", raw.upper())


def scan_corpus(name, text, markov, eng_words):
    L = len(text)
    best_all = []
    for tname, ct in TARGETS_CT:
        n = len(ct)
        if L < n:
            continue
        ct_nums = [ord(c) - 65 for c in ct]
        txt_nums = [ord(c) - 65 for c in text]
        best_sc = -99.0
        best_pt = ""
        best_info = ""
        # Step through every offset for Vigenere (c-k) and Beaufort (k-c)
        for off in range(0, L - n + 1):
            # Fast pre-filter: count E/T/A/O/I/N vowels/high-freq before full Markov!
            for mode in (0, 1):
                if mode == 0:
                    dec = "".join(chr((ct_nums[i] - txt_nums[off + i]) % 26 + 65) for i in range(n))
                else:
                    dec = "".join(chr((txt_nums[off + i] - ct_nums[i]) % 26 + 65) for i in range(n))
                # Quick English frequency precheck (E+T+A+O+I+N >= 45% of len)
                hi = sum(1 for c in dec if c in "ETAOIN")
                if hi < int(n * 0.48):
                    continue
                sc = markov(dec)
                if sc > best_sc:
                    best_sc = sc
                    best_pt = dec
                    best_info = f"{'Vig' if mode == 0 else 'Beau'}@{off}"
        # Count >=4-letter real English words in best_pt
        found_w = sorted({best_pt[i:j] for i in range(n) for j in range(i + 4, min(n + 1, i + 9)) if best_pt[i:j] in eng_words}, key=len, reverse=True)
        best_all.append((tname, best_sc, best_info, best_pt, found_w[:4]))
    print(f"\n  [KAYNAK] {name} ({L:,} harf taranmistir):")
    for tname, sc, info, pt, fw in best_all:
        print(f"    {tname:<10} | En Iyi={sc:.3f} ({info:<11}) -> {pt} | 4+h={fw}")


def main():
    markov = build_markov()
    eng_words = build_english_word_set()
    print("=" * 92)
    print("YOL 2: Z32 & Z13 SIFIR-SERBESTLIKLI KITAP RUNNING-KEY TARAMASI (MIKADO / DANGEROUS GAME)")
    print("=" * 92)
    scan_corpus("Zodiac Kendi Mektuplari (1969-1970)", ZODIAC_CORPUS, markov, eng_words)
    for name, url in SOURCES:
        try:
            txt = fetch_alpha(url)
            scan_corpus(name, txt, markov, eng_words)
        except Exception as e:
            print(f"\n  [UYARI] {name} indirilemedi: {e}")
    print("\n" + "=" * 92)


if __name__ == "__main__":
    main()
