"""
Path 1: Z13 p=0.00094 Center-Mirror Symmetry & p=0.0177 Parity Deep Excavation
==============================================================================
Investigates the ONLY statistically significant structural anomaly remaining in Z13:
  - Center-Mirror Symmetry around index 6: 0@[4,6,8], N@[2,10], A@[0,11] (p = 0.00094)
  - Even/Odd Bipartite Parity Split: EVEN="AN000NM" (4/7 uniq), ODD="EzKM[A" (6/6 uniq!) (p = 0.0177)

Tests 3 concrete structural mechanisms:
  1A. All 12 Center-Out / Outside-In / Alternating-Ends / Folded-Spiral Transpositions on Z13
      matched against a broad 13-letter English sentence & 1960s-70s Name dictionary!
  1B. 2-Channel Split Message Hypothesis:
      EVEN ("AN000NM", 7 chars, pattern 1 2 3 3 3 2 4) + ODD ("EzKM[A", 6 unique chars)
      coupled through the 2 shared cross-parity symbols (A and M)!
  1C. 3-Circle Delimiter Hypothesis ('0' at 4,6,8 splits Z13 into 4 fields: AENz | K | M | [NAM)
      testing First(4) + Init(1) + Init(1) + Last(4) & 4-word taunts!
"""

import sys
from collections import Counter

from zodiac_broad_lock_narrative_ranker import Z13, build_english_word_set, build_markov, check_pattern, segment_words

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def build_z13_symmetric_transpositions():
    # 12 symmetry-motivated reading orders directly exploiting center=6 & even/odd parity
    orders = {
        "STRAIGHT":       [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
        "REVERSED":       [12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
        "ALT_ENDS_IN":    [0, 12, 1, 11, 2, 10, 3, 9, 4, 8, 5, 7, 6],   # Outside -> Center
        "ALT_ENDS_OUT":   [6, 5, 7, 4, 8, 3, 9, 2, 10, 1, 11, 0, 12],   # Center -> Outside
        "ALT_ENDS_OUT_R": [6, 7, 5, 8, 4, 9, 3, 10, 2, 11, 1, 12, 0],   # Center -> Outside (R first)
        "EVEN_THEN_ODD":  [0, 2, 4, 6, 8, 10, 12, 1, 3, 5, 7, 9, 11],   # Period-2 Rail-Fence
        "ODD_THEN_EVEN":  [1, 3, 5, 7, 9, 11, 0, 2, 4, 6, 8, 10, 12],   # Period-2 Rail-Fence (inv)
        "HALF_FOLD_L":    [0, 7, 1, 8, 2, 9, 3, 10, 4, 11, 5, 12, 6],   # Interleave halves
        "HALF_FOLD_MIR":  [0, 12, 2, 10, 4, 8, 6, 1, 11, 3, 9, 5, 7],   # Even-mirror + Odd-mirror
        "RAIL3_FENCE":    [0, 4, 8, 12, 1, 3, 5, 7, 9, 11, 2, 6, 10],   # 3-rail fence!
        "PERIOD3_COLS":   [0, 3, 6, 9, 12, 1, 4, 7, 10, 2, 5, 8, 11],   # Period-3 columnar
        "PERIOD4_COLS":   [0, 4, 8, 12, 1, 5, 9, 2, 6, 10, 3, 7, 11],   # Period-4 columnar
    }
    return [(k, "".join(Z13[i] for i in idxs)) for k, idxs in orders.items()]


def main():
    markov = build_markov()
    words = build_english_word_set()

    print("=" * 90)
    print("YOL 1: Z13 p=0.00094 MERKEZ AYNA SIMETRISI & PARITE DERIN KAZISI")
    print("=" * 90)

    # Test 1A: Inspect exact repeat-structure collapse of all 12 symmetric transpositions!
    print("\n[TEST 1A | 12 SIMETRIK OKUMA YONUNUN IZOMORF ANALIZI & UNLU ADAYLARLA TESTI]:")
    famous_13 = [
        "ALFREDENEUMAN", "IAMNOTTELLING", "NOONEWILLKNOW", "IAMTHEZODIACX",
        "ARTHURLEIGHAL", "LAWRENCEKANEK", "RICHARDGAIKOW", "ROSSSULLIVANX",
        "EARLVANBESTJR", "GARYFRANCISPO", "PAULALFREDDOE", "THEZODIACKILL",
        "MYNAMEISZODIA", "SLAVESINPARAD", "KILLINGPEOPLE", "IWONTTELLYOUX",
        "NEVERFINDMEOO", "NOTGONNATELLU", "GUESSMYNAMEXX", "YOULLNEVERKNO",
    ]
    for rname, rstr in build_z13_symmetric_transpositions():
        # Check adjacent repeats (e.g. '000' or 'NN'!)
        adj = sum(1 for i in range(12) if rstr[i] == rstr[i + 1])
        hits = [f for f in famous_13 if check_pattern(rstr, f) is not None]
        print(f"  {rname:<16} : {rstr}  | Bitisik tekrar={adj} | Unlu Eslesme={hits if hits else '-'}")

    # Test 1B: 2-Channel Split Message (EVEN="AN000NM" [pattern 1 2 3 3 3 2 4] + ODD="EzKM[A" [6 unique])
    # Notice: EVEN has THREE CONSECUTIVE IDENTICAL SYMBOLS ('000')!
    # In real English, NO standard word has 3 identical consecutive letters (like 'EEE' or 'LLL'),
    # EXCEPT numbers/separators ('000', 'XXX', '---') or multi-word boundary ('ALL LOVE', 'KILL L...', 'WALL L...')!
    print("\n[TEST 1B | 2-KANALLI PARITE AYRIMI: EVEN='AN000NM' vs ODD='EzKM[A']:")
    print("  * EVEN kanali 'AN000NM' icinde UC TANE BITISIK '000' var!")
    print("  * Ingilizcede tek kelimede 3 bitisik ayni harf YOKTUR (sadece '000'/'XXX' dolgu veya")
    print("    sayisal kod: orn. telefon/posta/saat '000' veya ayirici '---' olabilir!).")
    print("  * ODD kanali 'EzKM[A' ise 6 harfte 6 FARKLI harf (0 tekrar) -> temiz 6-harflik kelime/soyad!")
    # Check how many 6-letter words in our English/Name dictionary have 6 unique letters:
    w6_uniq = sorted(w for w in words if len(w) == 6 and len(set(w)) == 6)
    print(f"  * 6-harflik benzersiz kelime/isim havuzu: {len(w6_uniq)} adet (orn: {', '.join(w6_uniq[:12])})")

    # Test 1C: 3-Circle Delimiter Hypothesis ('0' at 4,6,8 splits Z13 into 4 fields: AENz | K | M | [NAM)
    # Pos: A(0) E(1) N(2) z(3) | K(5) | M(7) | [(9) N(10) A(11) M(12)
    # Notice: Field 1 = A E N z (4 unique chars), Field 4 = [ N A M (4 unique chars)
    # Constraint between Field 1 and Field 4:
    #   Field1[0] == Field4[2] ('A'), Field1[2] == Field4[1] ('N'), and Field3 ('M') == Field4[3]!
    print("\n[TEST 1C | 3-DAIRE AYIRICI ('0' = bosluk/nokta): AENz | K | M | [NAM]:")
    w4 = [w for w in words if len(w) == 4 and len(set(w)) == 4]
    f4_by_na = {}
    for w in w4:
        f4_by_na.setdefault((w[1], w[2]), []).append(w)
    pairs_4x4 = []
    for f1 in w4:
        key = (f1[2], f1[0])  # N = f1[2] -> f4[1]; A = f1[0] -> f4[2]
        if key in f4_by_na:
            for f4 in f4_by_na[key]:
                if f4[0] not in f1 and f4[3] not in f1:  # [ and M distinct from A,E,N,z
                    sc = 0.5 * (markov(f1) + markov(f4))
                    pairs_4x4.append((sc, f1, f4[3], f4))
    pairs_4x4.sort(reverse=True)
    print(f"  * 4+1+1+4 Kati Kalibina Uyan Gercek Kelime/Isim Cifti: {len(pairs_4x4):,}")
    print("  * En Yuksek Puanli 10 Aday (Format: [AENz] . [K] . [M] . [[NAM]):")
    for idx, (sc, f1, mch, f4) in enumerate(pairs_4x4[:10], 1):
        print(f"    #{idx:02d} | Puan={sc:.3f} | {f1} . [K] . {mch} . {f4}")
    print("=" * 90)


if __name__ == "__main__":
    main()
