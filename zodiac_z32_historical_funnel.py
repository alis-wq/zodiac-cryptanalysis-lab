"""
Zodiac Z32 — 6-Stage Historical, Physical & Cryptographic Elimination Funnel
============================================================================
Filters ALL 340 repeat-consistent Z32 sentences (from 392,268 candidates x 13 routes)
using 6 HARD constraints taken directly from Zodiac's June 26 & July 26, 1970 letters
and the physical Phillips 66 "San Francisco and Vicinity" road map:

  Stage 1: Must explicitly contain BOTH "RADIAN(S)" AND "INCH(ES)" (July 26, 1970 PS hint!)
  Stage 2: No template artifacts (no duplicate keywords like RADIAN..RADIAN, INCHES..INCHES, DIABLO..DIABLO)
  Stage 3: Physical Phillips 66 Map Scale Constraint (0.5 <= inches <= 6.5 -> 3.2 to 41.6 miles from Mt. Diablo!)
  Stage 4: Land / Bay Area Corridor Constraint (must land within <= 12 miles of a real 1970 Bay Area city/road, NOT Ocean!)
  Stage 5: Z408 Round-Robin Cycling Compatibility (the 3 repeating Z32 symbols C, 9, O MUST NOT be 'E' [h=7]!)
  Stage 6: Zodiac Stylometric & Natural-English Grammar Ranking!
"""

import re
import sys
from collections import Counter

from zodiac_broad_lock_narrative_ranker import (
    Z32,
    build_markov,
    check_pattern,
    generate_broad_z32_coordinate_sentences,
    knight_17x2,
    nearest_landmark,
    polar_to_gps,
)
from zodiac_parity_period8_attack import build_z32_math_routes

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Approximate San Francisco Bay / Pacific Ocean exclusion check
def is_in_ocean(lat, lon):
    # West of Golden Gate / Marin / Peninsula coastline
    if lon < -122.52 and lat < 38.05:
        return True
    if lon < -122.70:
        return True
    return False


def has_duplicate_content_word(spaced):
    ws = [re.sub(r"S$", "", w) for w in spaced.split()]
    cnt = Counter(ws)
    for w in ("RADIAN", "INCH", "DIABLO", "NORTH", "SOUTH", "EAST", "WEST", "BOMB", "MAP", "ZERO", "VALLEJO"):
        if cnt[w] > 1:
            return True
    return False


def main():
    markov = build_markov()
    z32_pool = generate_broad_z32_coordinate_sentences()

    # Combine all 4 classic routes + 9 math routes = 13 routes
    r1, r2 = Z32[:17], Z32[17:]
    z32_vert = "".join((r1[i] if i < len(r1) else "") + (r2[i] if i < len(r2) else "") for i in range(17))
    all_routes = [
        ("STRAIGHT", Z32),
        ("REVERSED", Z32[::-1]),
        ("17x2_VERT", z32_vert),
        ("17x2_KNIGHT2", knight_17x2(Z32, 2)),
    ] + build_z32_math_routes()

    # Collect all repeat-consistent Z32 candidates
    raw_hits = []
    for rname, rstr in all_routes:
        for clean32, (spaced32, rv, iv) in z32_pool.items():
            mp = check_pattern(rstr, clean32)
            if mp is not None:
                raw_hits.append((rname, rstr, mp, clean32, spaced32, rv, iv))

    print("=" * 94)
    print("ZODIAC Z32 — 6 ASAMALI TARIHSEL, FIZIKSEL HARITA VE KRIPTOLOJIK ELEME HUNISI")
    print("=" * 94)
    print(f"  [BASLANGIC] 13 Rotada Z32 Tekrar Kalibina %100 Uyan Aday : {len(raw_hits):4d}")

    # Stage 1: Must contain BOTH RADIAN(S) and INCH(ES) (July 26, 1970 PS hint!)
    s1 = [x for x in raw_hits if ("RADIAN" in x[4] and "INCH" in x[4])]
    print(f"  [ASAMA 1]   26 Temmuz 1970 Notu (RADIAN + INCH birlikte) : {len(s1):4d}")

    # Stage 2: No duplicate keyword artifacts (RADIAN..RADIAN, INCHES..INCHES, etc.)
    s2 = [x for x in s1 if not has_duplicate_content_word(x[4])]
    print(f"  [ASAMA 2]   Sablon Tekrar Hatasi Yok (Temiz Cumle)       : {len(s2):4d}")

    # Stage 3: Physical Phillips 66 Road Map Scale (0.5 <= inches <= 6.5 -> 3.2..41.6 mi)
    s3 = [x for x in s2 if 0.5 <= x[6] <= 6.5]
    print(f"  [ASAMA 3]   1970 Phillips 66 Harita Siniri (0.5-6.5 inc) : {len(s3):4d}")

    # Stage 4: Land only (not Pacific Ocean) & within <= 12 miles of real Bay Area target
    s4 = []
    for item in s3:
        rname, rstr, mp, clean32, spaced32, rv, iv = item
        la_cw, lo_cw, br_cw, d_cw = polar_to_gps(rv, iv, ccw=False)
        lm_cw, ld_cw = nearest_landmark(la_cw, lo_cw)
        la_ccw, lo_ccw, br_ccw, d_ccw = polar_to_gps(rv, iv, ccw=True)
        lm_ccw, ld_ccw = nearest_landmark(la_ccw, lo_ccw)
        # Pick best non-ocean landing
        cands = []
        if not is_in_ocean(la_cw, lo_cw):
            cands.append((ld_cw, la_cw, lo_cw, br_cw, d_cw, lm_cw, "CW"))
        if not is_in_ocean(la_ccw, lo_ccw):
            cands.append((ld_ccw, la_ccw, lo_ccw, br_ccw, d_ccw, lm_ccw, "CCW"))
        if not cands:
            continue
        cands.sort()
        best_gps = cands[0]
        if best_gps[0] <= 12.0:
            s4.append((item, best_gps))
    print(f"  [ASAMA 4]   Kara / 1970 Bay Area Hedef Koridoru (<=12m)  : {len(s4):4d}")

    # Stage 5: Z408 Round-Robin Cycling Filter (repeating symbols C, 9, O cannot be 'E' [h=7]!)
    s5 = []
    for item, gps in s4:
        mp = item[2]
        rep_vals = [mp["C"], mp["9"], mp["O"]]
        if "E" not in rep_vals:
            s5.append((item, gps, rep_vals))
    print(f"  [ASAMA 5]   Z408 Dongusel Kural (C, 9, O != 'E')         : {len(s5):4d}")

    # Stage 6: Rank survivors by Zodiac-Markov + GIS proximity!
    ranked = []
    seen = set()
    for (rname, rstr, mp, clean32, spaced32, rv, iv), gps, rep_vals in s5:
        if (rname, spaced32) in seen:
            continue
        seen.add((rname, spaced32))
        sc = markov(clean32)
        ld, la, lo, br, d_mi, lm, rot_dir = gps
        # Boost for Zodiac's actual crime/target cities (Vallejo, Lake Herman, Blue Rock, SF, Benicia, Mare Island)
        crime_bonus = 0.20 if any(k in lm for k in ("Vallejo", "Lake Herman", "Blue Rock", "Presidio", "Chronicle", "Mare Island", "Benicia")) else 0.0
        tot = sc + max(0.0, (12.0 - ld) / 25.0) + crime_bonus
        ranked.append((tot, sc, rname, spaced32, rv, iv, gps, rep_vals))

    ranked.sort(reverse=True)
    print(f"  [FINAL]     Tum 6 Tarihsel & Fiziksel Filtreyi Gecenler  : {len(ranked):4d}")
    print("=" * 94)
    print("6 ASAMALI TARIHSEL & HARITA HUNISINDEN SAG CIKAN ELIT Z32 ADAYLARI:")
    print("=" * 94)
    for idx, (tot, sc, rname, sp, rv, iv, gps, rv_letters) in enumerate(ranked[:15], 1):
        ld, la, lo, br, d_mi, lm, rot_dir = gps
        print(f" #{idx:02d} | Skor={tot:.3f} (Dil={sc:.2f}) | Rota={rname:<15} | C,9,O={''.join(rv_letters)}")
        print(f"      Z32 : {sp}")
        print(f"      GPS : {rv:.3g} rad, {iv:.3g} inc ({d_mi:.1f} mil, {br:.1f} deg {rot_dir}) -> {la:.4f}N, {lo:.4f}W")
        print(f"      Yer : {lm} ({ld:.1f} mil mesafede)")
    print("=" * 94)


if __name__ == "__main__":
    main()
