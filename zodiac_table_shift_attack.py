"""
Zodiac Z32 & Z13 — Table-Shift Attack (Testing ALL 3 Table-Shift Mechanisms!)
=============================================================================
1. Shift Type 1: Split-Row Shift (Z32 Line 1 [0..16] shifted by k1, Line 2 [17..31] by k2: 26x26=676)
2. Shift Type 2: Progressive Shift on Z408/Z340 decoded letters: (val[i] + a*i + b) mod 26 (26x26=676)
3. Shift Type 3: Keyword Shift (Vigenere/Beaufort) on top of Z408/Z340 table using 40 Zodiac keywords!
4. Shift Type 4: Symbol-Inventory Cyclic Shift (shifting Z408/Z340's 54-symbol list by k=1..53!)
"""

import math
import sys
from collections import Counter

from zodiac_broad_lock_narrative_ranker import build_markov

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

Z408_Z32 = "MIOTSASAGSIELADIANHSNTETIMEAEEEI"
Z340_Z32 = "HIOEROSLASNETORTGSCFDVOAHHELTPWI"
Z408_Z13 = "GEREONOSOARGS"
Z340_Z13 = "AENTEIESELNAS"

KEYWORDS = [
    "ZODIAC", "DIABLO", "MTDIABLO", "RADIAN", "RADIANS", "INCHES", "VALLEJO",
    "PARADICE", "PARADISE", "SLAVE", "SLAVES", "BOMB", "SCHOOL", "BUS", "KILL",
    "DEATH", "NORTH", "MAGNETIC", "ZERO", "MAP", "CODE", "MIKADO", "GAME",
    "HUNTER", "KILLER", "FALL", "OCTOBER", "JUNE", "APRIL", "BENICIA", "NAPA",
    "PRESIDIO", "CHRONICLE", "EDITOR", "NAME", "MYNAMEIS", "ALLEN", "DOERR",
    "KANE", "SULLIVAN", "GAIKOWSKI", "POSTE", "ALFRED", "NEUMAN",
]

TARGETS = [
    "RADIAN", "INCHES", "DIABLO", "VALLEJO", "NORTH", "SOUTH", "EAST", "WEST",
    "BOMB", "ZERO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE",
    "TEN", "POINT", "SCHOOL", "SLAVE", "KILL", "DEAD", "PARADICE", "ZODIAC",
    "NAME", "HERE", "ALONG", "MILES", "DEGREES", "MAP",
]


def word_hits(s):
    return [w for w in TARGETS if len(w) >= 4 and w in s]


def shift_char(c, k):
    return chr((ord(c) - 65 + k) % 26 + 65)


def main():
    markov = build_markov()
    print("=" * 90)
    print("ZODIAC Z32 & Z13 — TABLO KAYDIRMA SALDIRISI (4 FARKLI KAYDIRMA MEKANIZMASI)")
    print("=" * 90)

    # 1. Split-Row Shift (Line 1: 0..16 shift k1, Line 2: 17..31 shift k2)
    best_split = []
    for label, base in [("Z408", Z408_Z32), ("Z340", Z340_Z32)]:
        for k1 in range(26):
            p1 = "".join(shift_char(c, k1) for c in base[:17])
            for k2 in range(26):
                p2 = "".join(shift_char(c, k2) for c in base[17:])
                full = p1 + p2
                wh = word_hits(full)
                sc = markov(full) + 0.25 * len(wh)
                best_split.append((sc, f"{label} L1+{k1}/L2+{k2}", full, wh))
    best_split.sort(reverse=True)
    print("\n[1. SATIR-BAZLI TABLO KAYDIRMA (Satir 1 +k1, Satir 2 +k2 | 1,352 test)]:")
    for sc, tag, txt, wh in best_split[:4]:
        print(f"  Puan={sc:.3f} | {tag:<18} -> {txt} | Kelimeler={wh}")

    # 2. Progressive Shift: (val[i] + a*i + b) mod 26 (26x26 = 676 per base)
    best_prog = []
    for label, base in [("Z408", Z408_Z32), ("Z340", Z340_Z32)]:
        for a in range(1, 26):
            for b in range(26):
                full = "".join(shift_char(c, a * i + b) for i, c in enumerate(base))
                wh = word_hits(full)
                sc = markov(full) + 0.25 * len(wh)
                best_prog.append((sc, f"{label} +{a}*i+{b}", full, wh))
    best_prog.sort(reverse=True)
    print("\n[2. PROGRESIF KAYDIRMA (Her harfte +a*i+b kayma | 1,300 test)]:")
    for sc, tag, txt, wh in best_prog[:4]:
        print(f"  Puan={sc:.3f} | {tag:<18} -> {txt} | Kelimeler={wh}")

    # 3. Keyword-Shifted Z408/Z340 Table (Vigenere & Beaufort with 44 Zodiac keywords)
    best_kw = []
    for label, base in [("Z408-Z32", Z408_Z32), ("Z340-Z32", Z340_Z32), ("Z408-Z13", Z408_Z13), ("Z340-Z13", Z340_Z13)]:
        for kw in KEYWORDS:
            for sign, mname in [(-1, "VigDec"), (1, "VigEnc")]:
                full = "".join(shift_char(c, sign * (ord(kw[i % len(kw)]) - 65)) for i, c in enumerate(base))
                wh = word_hits(full)
                sc = markov(full) + 0.25 * len(wh)
                best_kw.append((sc, f"{label} {mname}({kw})", full, wh))
    best_kw.sort(reverse=True)
    print("\n[3. ZODIAC ANAHTAR KELIMELI TABLO KAYDIRMA (44 Kelime x Z408/Z340 | Z32 & Z13)]:")
    for sc, tag, txt, wh in best_kw[:6]:
        print(f"  Puan={sc:.3f} | {tag:<30} -> {txt} | Kelimeler={wh}")

    # 4. Pure Atbash (Mirrored Alphabet: A<->Z, B<->Y, ...) on Z408/Z340 Z32 & Z13
    print("\n[4. AYNA ALFABE (ATBASH: A<->Z) KAYDIRMASI]:")
    for label, base in [("Z408-Z32", Z408_Z32), ("Z340-Z32", Z340_Z32), ("Z408-Z13", Z408_Z13), ("Z340-Z13", Z340_Z13)]:
        atb = "".join(chr(90 - (ord(c) - 65)) for c in base)
        print(f"  {label:<10} -> {atb} | Puan={markov(atb):.3f} | Kelimeler={word_hits(atb)}")
    print("=" * 90)


if __name__ == "__main__":
    main()
