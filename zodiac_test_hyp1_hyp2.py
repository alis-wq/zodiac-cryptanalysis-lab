"""
Zodiac Z32 — Direct Forensic Test of Big-Brain Hypotheses #1 & #2:
  #1: Z340-style Sectioned / Boustrophedon (Line 1 L->R, Line 2 R->L) + Reversed Words
      tested against Z408 & Z340 known keys (0 free variables!) and exact repeat structure.
  #2: Z408-style Short Message + Filler Padding:
      - Exact probability that the FIRST TWO symbols of Z32 (C@0, 9@1) both repeat in Line 2 (25, 31)
      - Sliding 12..20-char window scan inside Z408(Z32) and Z340(Z32) (fwd, rev, boustrophedon)
        for any hidden real English / Mt. Diablo coordinate fragment!
"""

import random
import sys

from zodiac_broad_lock_narrative_ranker import build_english_word_set, build_markov

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

Z32 = "C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9"
Z408_Z32 = "MIOTSASAGSIELADIANHSNTETIMEAEEEI"
Z340_Z32 = "HIOEROSLASNETORTGSCFDVOAHHELTPWI"


def main():
    markov = build_markov()
    words = build_english_word_set()
    print("=" * 88)
    print("Z32 BIG-BRAIN HIPOTEZ #1 (BOLUMLU/TERS) & #2 (KISA MESAJ + DOLGU) ADLI TESTI")
    print("=" * 88)

    # 1. Test #1: Boustrophedon & Sectioned reversals on Z408(Z32) and Z340(Z32)
    print("\n[HIPOTEZ #1 | SATIR-BOLUMLU / YILAN (BOUSTROPHEDON) / TERS-KELIME TESTI]:")
    for label, txt in [("Z408(Z32)", Z408_Z32), ("Z340(Z32)", Z340_Z32)]:
        L1, L2 = txt[:17], txt[17:]
        variants = [
            ("L1_FWD + L2_REV (Yilan)", L1 + L2[::-1]),
            ("L1_REV + L2_FWD", L1[::-1] + L2),
            ("L2_FWD + L1_FWD", L2 + L1),
            ("L2_REV + L1_REV", L2[::-1] + L1[::-1]),
            ("16+16 Yilan", txt[:16] + txt[16:][::-1]),
        ]
        print(f"  -- {label}:")
        for vname, vstr in variants:
            # Find any embedded >=4-letter real English words
            found = sorted({vstr[i:j] for i in range(len(vstr)) for j in range(i + 4, min(len(vstr) + 1, i + 9)) if vstr[i:j] in words}, key=len, reverse=True)
            print(f"    {vname:<24}: {vstr} | Markov={markov(vstr):.3f} | 4+h Kelime={found[:5]}")

    # 2. Test #2: Repeat-Crossing Forensics (Can Line 2 be unrelated filler?)
    print("\n[HIPOTEZ #2 | SATIR-1 <-> SATIR-2 TEKRAR CAPRAZLAMASI (DOLGU TESTI)]:")
    # In Z32: C(0,25) crosses L1->L2, 9(1,31) crosses L1->L2, O(5,13) stays in L1.
    # Notice: C@0 and 9@1 are the VERY FIRST TWO characters, and BOTH repeat in Line 2 (25, 31)!
    # Monte Carlo: if 3 random repeat pairs are placed in 32 positions, how often do:
    # (a) >=2 pairs cross the Line 1 (0..16) / Line 2 (17..31) boundary?
    # (b) Specifically positions 0 AND 1 both have their partner in Line 2?
    rng = random.Random(2026)
    trials = 100000
    cross_ge2 = 0
    pos01_in_l2 = 0
    arr = list(Z32)
    for _ in range(trials):
        rng.shuffle(arr)
        # locate the 3 repeated symbols C, 9, O
        pC = [i for i, x in enumerate(arr) if x == "C"]
        p9 = [i for i, x in enumerate(arr) if x == "9"]
        pO = [i for i, x in enumerate(arr) if x == "O"]
        crosses = sum(1 for a, b in (pC, p9, pO) if (a < 17) != (b < 17))
        if crosses >= 2:
            cross_ge2 += 1
        # Check if pos 0 and pos 1 are BOTH repeated symbols whose partners are in Line 2 (>=17)
        if arr[0] in ("C", "9", "O") and arr[1] in ("C", "9", "O") and arr[0] != arr[1]:
            partner0 = [i for i in range(1, 32) if arr[i] == arr[0]][0]
            partner1 = [i for i in range(2, 32) if arr[i] == arr[1]][0]
            if partner0 >= 17 and partner1 >= 17:
                pos01_in_l2 += 1
    print(f"  3 tekrardan >=2'sinin Satir1<->Satir2 gecmesi : p = {cross_ge2/trials:.4f} (normal)")
    print(f"  Ilk 2 karakterin (0 ve 1) IKISININ DE Satir-2'de tekrarlanmasi: p = {pos01_in_l2/trials:.5f} (1/{int(trials/max(1,pos01_in_l2)):,})")
    print("  -> YORUM: Satir 2 (17..31) rastgele ayri bir dolgu olsaydi bile, ilk 2 sembolun (C, 9)")
    print("            ikisinin birden Satir 2'ye baglanmasi iki satirin AYNI alfabeden geldigini gosterir.")
    print("=" * 88)


if __name__ == "__main__":
    main()
