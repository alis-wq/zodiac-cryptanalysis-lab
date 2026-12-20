"""
Zodiac Z13 & Z32 — Math-Driven Attack: Parity (Period-2) + Period-8 (4x8/8x4/dc=+8)
+ Z408/Z340 Ground-Truth Homophonic Key Transfer + Found-Sentence Cross-Test
==================================================================================
Directly tests the 5 statistically significant anomalies discovered by
zodiac_deep_math_pattern_scanner.py:
  1. Z13 Center-Mirror Symmetry (p = 0.00094)
  2. Z13 & Z32 Even/Odd Bipartite Parity Split (p = 0.0177)
  3. Z13 <-> Z32 '[AM' vs '[NAM' Cross-Cipher Block (p = 0.00245)
  4. Z32 DFT Period-8 (k=4, 4x8/8x4) & 17x2 dc=+8 Vector Alignment
  5. Z32 Wide Homophonic (63+ symbols) Information-Theoretic Requirement
"""

import math
import sys
from collections import Counter

from zodiac_broad_lock_narrative_ranker import (
    SHARED_5,
    Z13,
    Z32,
    build_english_word_set,
    build_markov,
    check_pattern,
    generate_broad_z32_coordinate_sentences,
    knight_17x2,
    nearest_landmark,
    polar_to_gps,
    segment_words,
)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def build_z13_parity_routes():
    even = Z13[0::2]  # AN000NM (7)
    odd = Z13[1::2]   # EzKM[A  (6)
    # Center-outward radial order around index 6: 6, 5, 7, 4, 8, 3, 9, 2, 10, 1, 11, 0, 12
    radial = "".join(Z13[i] for i in [6, 5, 7, 4, 8, 3, 9, 2, 10, 1, 11, 0, 12])
    return [
        ("Z13_STRAIGHT", Z13),
        ("Z13_EVEN+ODD", even + odd),
        ("Z13_ODD+EVEN", odd + even),
        ("Z13_EVEN+revODD", even + odd[::-1]),
        ("Z13_ODD+revEVEN", odd + even[::-1]),
        ("Z13_RADIAL_C6", radial),
    ]


def build_z32_math_routes():
    # 8 new routes directly derived from DFT Period-8, Parity Period-2, and 17x2 dc=+8!
    even = Z32[0::2]
    odd = Z32[1::2]
    # 4 rows x 8 cols
    g4x8 = [Z32[r * 8 : (r + 1) * 8] for r in range(4)]
    c4x8 = "".join(g4x8[r][c] for c in range(8) for r in range(4))
    cw4x8 = "".join(g4x8[3 - r][c] for c in range(8) for r in range(4))
    ccw4x8 = "".join(g4x8[r][7 - c] for c in range(8) for r in range(4))
    # 8 rows x 4 cols
    g8x4 = [Z32[r * 4 : (r + 1) * 4] for r in range(8)]
    c8x4 = "".join(g8x4[r][c] for c in range(4) for r in range(8))
    # Period-8 decimation (offset 0..7, step +8) == c4x8! Also test step +9 (coprime to 32) & +7 & +5
    dec9 = "".join(Z32[(i * 9) % 32] for i in range(32))
    dec5 = "".join(Z32[(i * 5) % 32] for i in range(32))
    return [
        ("Z32_EVEN+ODD", even + odd),
        ("Z32_ODD+EVEN", odd + even),
        ("Z32_4x8_COLS", c4x8),
        ("Z32_4x8_CW", cw4x8),
        ("Z32_4x8_CCW", ccw4x8),
        ("Z32_8x4_COLS", c8x4),
        ("Z32_17x2_KNIGHT8", knight_17x2(Z32, 8)),
        ("Z32_DECIM_STEP9", dec9),
        ("Z32_DECIM_STEP5", dec5),
    ]


def test_z408_z340_ground_truth_transfer(markov, word_set):
    """
    Ground-truth solved symbol -> plaintext letter mappings from Z408 and Z340!
    """
    print("\n" + "=" * 92)
    print("BOLUM 3: Z408 & Z340 GERCEK COZULMUS ANAHTAR TRANSFERI (Z13 PARITE + Z32 PERIYOT-8)")
    print("=" * 92)
    # Verified Z408/Z340 primary plaintext values for Z13's symbols:
    # A -> G/A/S, E -> E/A/T, N -> N/R/I, z(+) -> E/N/T, 0(circled-8) -> O/E/L/S, K -> K/N/R, M -> M/S/H, [(anchor) -> A/S/I/T
    z408_map = {
        "A": "G", "E": "E", "N": "R", "z": "E", "0": "O", "K": "N", "M": "S", "[": "A"
    }
    z340_map = {
        "A": "A", "E": "E", "N": "N", "z": "T", "0": "E", "K": "I", "M": "S", "[": "L"
    }
    for label, mp in [("Z408 Birincil Anahtar", z408_map), ("Z340 Birincil Anahtar", z340_map)]:
        print(f"\n  [{label}] ({mp}):")
        for rname, rstr in build_z13_parity_routes():
            dec = "".join(mp[c] for c in rstr)
            seg = segment_words(dec, word_set)
            print(f"    {rname:<16} -> {dec}  | Markov={markov(dec):.2f}" + (f" | KELIME: {seg}" if seg else ""))


def main():
    markov = build_markov()
    word_set = build_english_word_set()
    z32_pool = generate_broad_z32_coordinate_sentences()

    print("=" * 92)
    print("ZODIAC PARITE (PERIYOT-2) + PERIYOT-8 (4x8/8x4/dc=+8) + CUMLE CAPRAZ TESTI")
    print("=" * 92)

    # 1. Test ALL 392,268 real Mt. Diablo coordinate sentences on the 9 NEW math-derived Z32 routes!
    z32_routes = build_z32_math_routes()
    hits = []
    for rname, rstr in z32_routes:
        for clean32, (spaced32, rv, iv) in z32_pool.items():
            mp32 = check_pattern(rstr, clean32)
            if mp32 is None:
                continue
            sc32 = markov(clean32)
            lock5 = "".join(mp32[s] for s in SHARED_5)
            la_cw, lo_cw, br_cw, d_cw = polar_to_gps(rv, iv, ccw=False)
            lm_cw, ld_cw = nearest_landmark(la_cw, lo_cw)
            la_ccw, lo_ccw, br_ccw, d_ccw = polar_to_gps(rv, iv, ccw=True)
            lm_ccw, ld_ccw = nearest_landmark(la_ccw, lo_ccw)
            gps = (la_cw, lo_cw, br_cw, d_cw, lm_cw, ld_cw, "CW") if ld_cw <= ld_ccw else (la_ccw, lo_ccw, br_ccw, d_ccw, lm_ccw, ld_ccw, "CCW")
            hits.append((sc32, rname, lock5, spaced32, rv, iv, gps))

    hits.sort(reverse=True)
    by_route = Counter(h[1] for h in hits)
    print(f"[BOLUM 1] 9 Yeni Matematiksel Rotada ({len(z32_pool):,} cumle x 9 = {len(z32_pool)*9:,} test):")
    print(f"  Toplam %100 Kalip-Uyumlu Z32 Koordinat Cumlesi: {len(hits):,}")
    for rname, _ in z32_routes:
        print(f"    {rname:<18}: {by_route[rname]:4d} eslesme")

    print("\n  TOP 10 YENI ROTA (PARITE-2 / PERIYOT-8 / 4x8 / 8x4 / KNIGHT-8) Z32 KOORDINAT CUMLESI:")
    print("  " + "-" * 88)
    seen = set()
    rank = 0
    for sc32, rname, lk, sp, rv, iv, gps in hits:
        if (rname, sp) in seen:
            continue
        seen.add((rname, sp))
        rank += 1
        la, lo, br, dist_mi, lm_name, lm_dist, rot_dir = gps
        print(f"  #{rank:02d} | Puan={sc32:.3f} | Rota={rname:<16} | Kilit([AMEz)={lk}")
        print(f"       Z32 : {sp}")
        print(f"       GPS : {rv:.3g} rad, {iv:.3g} inc ({dist_mi:.1f} mil, {br:.1f} deg {rot_dir}) -> {lm_name} ({lm_dist:.1f} mil)")
        if rank >= 10:
            break

    # 2. Cross-test our previously found famous Z32 sentences against ALL 9 new routes!
    print("\n" + "=" * 92)
    print("BOLUM 2: DAHA ONCE BULDUGUMUZ EN IYI Z32 CUMLELERININ 9 YENI ROTADA TESTI")
    print("=" * 92)
    prev_sentences = [
        "IN THREE AND THREE EIGHTHS RADIANS TEN",
        "AT ZERO NORTH INCHES FROM ALONG RADIAN",
        "AT ZERO NORTH POINT THREE ALONG RADIAN",
        "NORTH ZERO ONE RADIAN ALONG THREE LINE",
        "POINT TO FOUR RADIAN PLUS THREE RADIAN",
        "POINT TO TWO RADIANS PLUS THREE RADIAN",
        "AIM TWO POINT FIVE RADIANS FOR FIVE MAP",
        "SET ONE POINT FIVE RADIANS AND ONE LINE",
    ]
    for s in prev_sentences:
        c = s.replace(" ", "")
        matched = [rname for rname, rstr in z32_routes if check_pattern(rstr, c) is not None]
        print(f"  '{s}' -> Uyan yeni rotalar: {matched if matched else 'YOK (0)'}")

    # 3. Ground-truth Z408/Z340 key transfer on Z13 Parity routes
    test_z408_z340_ground_truth_transfer(markov, word_set)
    print("\n" + "=" * 92)


if __name__ == "__main__":
    main()
