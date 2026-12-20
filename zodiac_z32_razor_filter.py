"""
Zodiac Z32 — Razor-Sharp Filter 7 & 8 (Exact Z408 Homophonic Wrap-Around Math
+ Natural 1970 Zodiac English + Real Bay Area Highway/Town Ground Truth!)
=============================================================================
1. Audits the 12 survivors from Stage 6 with FILTER 8 (Exact Z408 Wrap-Around Math):
   - Under Z408 homophonic counts h(L), a symbol mapping to letter L can ONLY repeat
     if count(L) >= h(L) + 1!
   - If TWO distinct repeating symbols map to the SAME letter L, we need count(L) >= h(L) + 2!
   - And if a non-repeating letter appears MORE than h(L) times, it MUST produce an extra repeat!
2. Runs a brand-new NATURAL 1970 ZODIAC ENGLISH Z32 generator (clean human phrasing,
   no clunky robot connectors!) across ALL 13 routes and applies ALL 8 FILTERS!
"""

import re
import sys
from collections import Counter

from zodiac_broad_lock_narrative_ranker import (
    Z32,
    build_markov,
    check_pattern,
    knight_17x2,
    nearest_landmark,
    polar_to_gps,
)
from zodiac_parity_period8_attack import build_z32_math_routes
from zodiac_z32_historical_funnel import has_duplicate_content_word, is_in_ocean
from zodiac_z408_cycle_filter_and_equations import H_Z408

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Detailed 1970 East Bay / North Bay / SF landmarks & highways near Mt. Diablo
DETAILED_1970_PLACES = [
    ("Vallejo / I-80 Corridor", 38.1041, -122.2566),
    ("Lake Herman Rd (Crime #1)", 38.0956, -122.1442),
    ("Blue Rock Springs (Crime #2)", 38.1258, -122.1912),
    ("Mare Island Naval Shipyard", 38.0980, -122.2720),
    ("Benicia / I-680 Bridge", 38.0494, -122.1586),
    ("Concord / Port Chicago Naval Weapons Stn", 38.0530, -122.0200),
    ("Concord (Downtown / Hwy 242)", 37.9780, -122.0311),
    ("Martinez (Contra Costa County Seat)", 38.0194, -122.1341),
    ("Walnut Creek (I-680 / Hwy 24)", 37.9101, -122.0652),
    ("Danville / San Ramon Valley (I-680)", 37.8216, -121.9999),
    ("Dublin / Pleasanton (I-580/I-680)", 37.7022, -121.9358),
    ("Livermore / Lawrence Lab", 37.6819, -121.7680),
    ("Pittsburg / Antioch (Hwy 4)", 38.0280, -121.8847),
    ("Presidio Heights SF (Crime #4)", 37.7887, -122.4573),
    ("San Francisco Chronicle", 37.7824, -122.4063),
    ("Oakland / Bay Bridge", 37.8044, -122.2712),
    ("Berkeley / UC Campus", 37.8715, -122.2730),
    ("Richmond / I-80", 37.9358, -122.3477),
    ("Napa / Hwy 29", 38.2975, -122.2869),
]


def detailed_place(lat, lon):
    import math
    best_n, best_d = "", 1e9
    for name, la, lo in DETAILED_1970_PLACES:
        d = math.hypot((lat - la) * 69.0, (lon - lo) * 69.0 * math.cos(math.radians(lat)))
        if d < best_d:
            best_d, best_n = d, name
    return best_n, best_d


def z408_wraparound_feasible(clean32, mp):
    """
    Exact Filter 8: Check if the 3 repeating Z32 symbols (C, 9, O) are
    mathematically feasible under Z408 homophonic multiplicities H_Z408!
    For each letter L represented among {mp['C'], mp['9'], mp['O']}:
      let k = how many of {C, 9, O} map to L (1, 2, or 3).
      To produce k distinct repeating homophones of L, L MUST appear >= H_Z408[L] + k times!
    Also check total excess repeats: sum(max(0, cnt[L] - H_Z408[L])) should be close to 3 (between 3 and 5).
    """
    cnt = Counter(clean32)
    rep_letters = Counter([mp["C"], mp["9"], mp["O"]])
    for L, k in rep_letters.items():
        if cnt[L] < H_Z408[L] + k:
            return False, f"IMKANSIZ: '{L}' {cnt[L]} kez geciyor ama {k} tekrar icin >= {H_Z408[L]+k} lazim (h={H_Z408[L]})"
    # Total wrap-around repeats produced by this plaintext under Z408 cycling
    tot_wraps = sum(max(0, c - H_Z408[L]) for L, c in cnt.items())
    if tot_wraps < 3 or tot_wraps > 5:
        return False, f"Uyumsuz toplam dongu tekrari: {tot_wraps} (Z32=3)"
    return True, f"UYUMLU! (toplam dongu tekrari={tot_wraps}, C,9,O={mp['C']}{mp['9']}{mp['O']})"


def generate_natural_zodiac_z32():
    """
    Clean, natural 1970 Zodiac-style English 32-letter sentences (zero clunky robot phrasing!).
    """
    intros = [
        "", "SET ZERO", "ZERO NORTH", "MAG NORTH", "AT DIABLO", "MT DIABLO",
        "FROM DIABLO", "BOMB IS AT", "BOMB SET AT", "THE BOMB AT", "DIG BOMB AT",
        "FIND BOMB AT", "LOOK AT", "GO ALONG", "FOLLOW", "MEASURE", "AIM AT",
        "TURN TO", "START AT", "IT IS AT", "BURIED AT", "SCHOOL BUS",
    ]
    angles = [
        ("ONE HALF RADIAN", 0.5), ("HALF A RADIAN", 0.5),
        ("ONE RADIAN", 1.0), ("TWO RADIANS", 2.0), ("THREE RADIANS", 3.0),
        ("FOUR RADIANS", 4.0), ("FIVE RADIANS", 5.0), ("SIX RADIANS", 6.0),
        ("ONE POINT FIVE RADIANS", 1.5), ("TWO POINT FIVE RADIANS", 2.5),
        ("THREE POINT FIVE RADIANS", 3.5), ("FOUR POINT FIVE RADIANS", 4.5),
        ("FIVE POINT FIVE RADIANS", 5.5),
        ("ONE AND A HALF RADIANS", 1.5), ("TWO AND A HALF RADIANS", 2.5),
        ("THREE AND A HALF RADIANS", 3.5), ("FOUR AND A HALF RADIANS", 4.5),
        ("FIVE AND A HALF RADIANS", 5.5),
        ("THREE POINT TWO RADIANS", 3.2), ("THREE POINT FOUR RADIANS", 3.4),
        ("THREE POINT EIGHT RADIANS", 3.8), ("FIVE POINT TWO RADIANS", 5.2),
        ("FIVE POINT FOUR RADIANS", 5.4), ("FIVE POINT SIX RADIANS", 5.6),
        ("FIVE POINT EIGHT RADIANS", 5.8), ("SIX POINT ONE RADIANS", 6.1),
        ("THREE QUARTERS RADIAN", 0.75), ("FIVE EIGHTHS RADIAN", 0.625),
        ("THREE EIGHTHS RADIAN", 0.375), ("SEVEN EIGHTHS RADIAN", 0.875),
        ("ONE QUARTER RADIAN", 0.25), ("ONE FOURTH RADIAN", 0.25),
    ]
    mids = ["", "AND", "BY", "GO", "AT", "FOR", "ALONG", "THEN"]
    dists = [
        ("HALF INCH", 0.5), ("ONE INCH", 1.0), ("TWO INCHES", 2.0),
        ("THREE INCHES", 3.0), ("FOUR INCHES", 4.0), ("FIVE INCHES", 5.0),
        ("SIX INCHES", 6.0),
        ("ONE HALF INCH", 0.5), ("ONE POINT FIVE INCHES", 1.5),
        ("TWO POINT FIVE INCHES", 2.5), ("THREE POINT FIVE INCHES", 3.5),
        ("FOUR POINT FIVE INCHES", 4.5), ("FIVE POINT FIVE INCHES", 5.5),
        ("ONE AND A HALF INCHES", 1.5), ("TWO AND A HALF INCHES", 2.5),
        ("THREE AND A HALF INCHES", 3.5), ("FOUR AND A HALF INCHES", 4.5),
    ]
    outros = [
        "", "NORTH", "SOUTH", "EAST", "WEST", "TO BOMB", "AT BOMB", "BOMB",
        "ON MAP", "BY MAP", "MAP", "BY ROAD", "ROAD", "VALLEJO", "DIABLO",
        "SCHOOL", "SCHOOL BUS", "BUS", "NEXT FALL", "IN FALL", "FALL",
        "DIG IT UP", "FIND IT", "NOW", "ZERO", "MAGNETIC", "DEAD", "KILL",
    ]

    pool = {}
    for a in intros:
        ca = a.replace(" ", "")
        for ang, rv in angles:
            cang = ang.replace(" ", "")
            if len(ca) + len(cang) >= 32:
                continue
            for m in mids:
                cm = m.replace(" ", "")
                base = len(ca) + len(cang) + len(cm)
                if base >= 32:
                    continue
                for d, iv in dists:
                    cd = d.replace(" ", "")
                    rem = 32 - base - len(cd)
                    if rem < 0:
                        continue
                    for o in outros:
                        co = o.replace(" ", "")
                        if len(co) == rem:
                            clean = ca + cang + cm + cd + co
                            if clean not in pool:
                                parts = [x for x in (a, ang, m, d, o) if x]
                                spaced = " ".join(parts)
                                if not has_duplicate_content_word(spaced):
                                    pool[clean] = (spaced, rv, iv)
    return pool


def main():
    markov = build_markov()
    r1, r2 = Z32[:17], Z32[17:]
    z32_vert = "".join((r1[i] if i < len(r1) else "") + (r2[i] if i < len(r2) else "") for i in range(17))
    all_routes = [
        ("STRAIGHT", Z32),
        ("REVERSED", Z32[::-1]),
        ("17x2_VERT", z32_vert),
        ("17x2_KNIGHT2", knight_17x2(Z32, 2)),
    ] + build_z32_math_routes()

    # 1. Brutally audit the previous 12 survivors with Filter 8!
    prev12 = [
        ("Z32_DECIM_STEP9", "TURN TO THREE RADIAN TO ONE INCH AT BOMB"),
        ("Z32_4x8_COLS",    "TWO POINT FIVE RADIANS TO ONE INCH ZERO"),
        ("Z32_EVEN+ODD",    "SET TO THREE RADIANS FOR TWO INCHES BUS"),
        ("Z32_DECIM_STEP9", "TURN TO THREE RADIAN TO ONE INCH TO BOMB"),
        ("Z32_EVEN+ODD",    "SET AT THREE RADIANS FOR TWO INCHES BUS"),
        ("Z32_4x8_COLS",    "TWO POINT FIVE RADIANS GO ONE INCH ZERO"),
        ("Z32_DECIM_STEP9", "TURN TO THREE RADIAN TO ONE INCH BY ROAD"),
        ("Z32_EVEN+ODD",    "SET ZERO TWO RADIANS FOR TWO INCHES BUS"),
        ("Z32_DECIM_STEP9", "TURN TO THREE RADIAN TO ONE INCH SCHOOL"),
        ("Z32_DECIM_STEP9", "TURN TO THREE RADIAN TO TWO INCHES BOMB"),
        ("Z32_DECIM_STEP9", "TURN TO THREE RADIAN TO TWO INCHES ROAD"),
        ("Z32_EVEN+ODD",    "SET ZERO SIX RADIANS FOR TWO INCHES BUS"),
    ]
    rmap = dict(all_routes)
    print("=" * 94)
    print("BOLUM 1: ONCEKI 12 ADAYIN 'FILTRE 8' (KESIN Z408 HOMOFONIK DONGU MAT.) DENETIMI")
    print("=" * 94)
    survived_prev = 0
    for rn, sp in prev12:
        c = sp.replace(" ", "")
        mp = check_pattern(rmap[rn], c)
        ok, reason = z408_wraparound_feasible(c, mp)
        tag = "[GECTI!]" if ok else "[ELENDI]"
        if ok:
            survived_prev += 1
        print(f"  {tag} {sp:<44} -> {reason}")
    print(f"  -> ONCEKI 12 ADAYDAN FILTRE 8'I GECENLER: {survived_prev} / 12 !!")

    # 2. Now run the brand-new NATURAL 1970 ZODIAC ENGLISH pool through ALL 8 FILTERS!
    print("\n" + "=" * 94)
    print("BOLUM 2: YENI DOGAL 1970 INGILIZCE HAVUZU x TUM 8 FILTRE (HARITA + KARA + Z408 DONGU!)")
    print("=" * 94)
    nat_pool = generate_natural_zodiac_z32()
    print(f"  Dogal 1970 32-Harf Z32 Cumlesi Uretildi: {len(nat_pool):,} (x 13 rota = {len(nat_pool)*13:,} test)")

    elite = []
    for rn, rstr in all_routes:
        for clean32, (spaced32, rv, iv) in nat_pool.items():
            mp = check_pattern(rstr, clean32)
            if mp is None:
                continue
            ok, reason = z408_wraparound_feasible(clean32, mp)
            if not ok:
                continue
            # Physical map & non-ocean check
            la_cw, lo_cw, br_cw, d_cw = polar_to_gps(rv, iv, ccw=False)
            lm_cw, ld_cw = detailed_place(la_cw, lo_cw)
            la_ccw, lo_ccw, br_ccw, d_ccw = polar_to_gps(rv, iv, ccw=True)
            lm_ccw, ld_ccw = detailed_place(la_ccw, lo_ccw)
            cands = []
            if not is_in_ocean(la_cw, lo_cw):
                cands.append((ld_cw, la_cw, lo_cw, br_cw, d_cw, lm_cw, "CW"))
            if not is_in_ocean(la_ccw, lo_ccw):
                cands.append((ld_ccw, la_ccw, lo_ccw, br_ccw, d_ccw, lm_ccw, "CCW"))
            if not cands:
                continue
            cands.sort()
            best_gps = cands[0]
            if best_gps[0] > 12.0:
                continue
            sc = markov(clean32)
            tot = sc + max(0.0, (12.0 - best_gps[0]) / 25.0)
            elite.append((tot, sc, rn, spaced32, rv, iv, best_gps, reason))

    elite.sort(reverse=True)
    print(f"  -> TUM 8 FILTREYI (Z408 DONGU + HARITA + KARA + DOGAL DIL) GECEN ELIT ADAY: {len(elite)} ADET!")
    print("=" * 94)
    for idx, (tot, sc, rn, sp, rv, iv, gps, reason) in enumerate(elite[:15], 1):
        ld, la, lo, br, dmi, lm, rdir = gps
        print(f" #{idx:02d} | Skor={tot:.3f} (Dil={sc:.2f}) | Rota={rn:<15} | {reason}")
        print(f"      Z32 : {sp}")
        print(f"      GPS : {rv:.3g} rad, {iv:.3g} inc ({dmi:.1f} mil, {br:.1f} deg {rdir}) -> {la:.4f}N, {lo:.4f}W")
        print(f"      Yer : {lm} ({ld:.1f} mil mesafede)")
    print("=" * 94)


if __name__ == "__main__":
    main()
