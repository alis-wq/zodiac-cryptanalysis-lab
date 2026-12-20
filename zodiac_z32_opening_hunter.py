"""
Zodiac Z32 — Razor-Opening Hunter (Targeting pos 0==25, pos 1==31, pos 5==13)
=============================================================================
Focuses specifically on natural 1970 Zodiac English openings whose first 2 letters
satisfy Filter 8 (Z408 Homophonic Wrap-Around Feasibility: count(L) >= h(L) + k),
such as FROM, WHERE, MY, BY, MAP, MAG, HALF, UP, WALK, FIND, DIG, FOUR, FIVE,
BOMB, BAY, PARK, PASS, CHECK, CAMP, FOLLOW, POINT, WEST, MT DIABLO!

Applies ALL 8 FILTERS simultaneously:
  1. Exact Z32 repeat match (C, 9, O)
  2. Explicit Radian + Inch (July 26, 1970 hint)
  3. Zero duplicate content words
  4. Physical 1970 Phillips 66 map range (0.5..6.5 inches)
  5. Land-only (not Ocean) & <= 12 miles of real 1970 Bay Area town/highway
  6. EXACT FILTER 8: Z408 Round-Robin Wrap-Around Feasibility (count(L) >= h(L) + k)
"""

import sys
from collections import Counter

from zodiac_broad_lock_narrative_ranker import (
    Z32,
    build_markov,
    check_pattern,
    knight_17x2,
    polar_to_gps,
)
from zodiac_z32_historical_funnel import has_duplicate_content_word, is_in_ocean
from zodiac_z32_razor_filter import detailed_place, z408_wraparound_feasible

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def generate_razor_opening_pool():
    # Targeted low-homophone openings (FROM, WHERE, MY, BY, MAG, MAP, HALF, UP, WALK, FIND, DIG, BOMB, BAY, FOUR, FIVE, ...)
    openings = [
        "FROM", "FROM DIABLO", "FROM MT DIABLO", "FROM ZERO",
        "WHERE", "WHERE BOMB IS", "WHERE IT IS",
        "MY BOMB", "MY BOMB IS", "MY BOMB AT", "MY CODE", "MY MAP",
        "BY MAP", "BY ROAD", "BY DIABLO", "BY ZERO",
        "MAG NORTH", "MAP SHOWS", "MAP ZERO", "MT DIABLO",
        "UP FROM", "UP TO", "UP AT", "UP BY",
        "WALK", "WALK FROM", "WAY TO", "WEST FROM",
        "FIND", "FIND BOMB", "FIND IT", "FOLLOW", "FALL BOMB",
        "DIG", "DIG AT", "DIG BOMB", "DIG UP", "DOWN",
        "BOMB", "BOMB AT", "BOMB IS", "BOMB SET", "BAY AREA", "BACK AT",
        "PARK AT", "PASS BY", "POINT", "CHECK", "CAMP AT",
        "GO", "GO FROM", "GO TO", "GO BY", "KILL AT",
    ]
    angles = [
        ("HALF RADIAN", 0.5), ("ONE HALF RADIAN", 0.5),
        ("ONE RADIAN", 1.0), ("TWO RADIANS", 2.0), ("THREE RADIANS", 3.0),
        ("FOUR RADIANS", 4.0), ("FIVE RADIANS", 5.0), ("SIX RADIANS", 6.0),
        ("ONE RAD", 1.0), ("TWO RAD", 2.0), ("THREE RAD", 3.0),
        ("FOUR RAD", 4.0), ("FIVE RAD", 5.0), ("SIX RAD", 6.0),
        ("ONE POINT FIVE RADIANS", 1.5), ("TWO POINT FIVE RADIANS", 2.5),
        ("THREE POINT FIVE RADIANS", 3.5), ("FOUR POINT FIVE RADIANS", 4.5),
        ("FIVE POINT FIVE RADIANS", 5.5),
        ("THREE POINT TWO RADIANS", 3.2), ("THREE POINT FOUR RADIANS", 3.4),
        ("FIVE POINT TWO RADIANS", 5.2), ("FIVE POINT FOUR RADIANS", 5.4),
        ("FIVE POINT SIX RADIANS", 5.6), ("FIVE POINT EIGHT RADIANS", 5.8),
        ("THREE EIGHTHS RADIAN", 0.375), ("FIVE EIGHTHS RADIAN", 0.625),
        ("ONE QUARTER RADIAN", 0.25), ("THREE QUARTERS RADIAN", 0.75),
        ("HALF A RADIAN", 0.5), ("TWO HALF RADIANS", 2.5),
        ("THREE HALF RADIANS", 3.5), ("FOUR HALF RADIANS", 4.5),
    ]
    connectors = ["", "AND", "BY", "GO", "AT", "TO", "FOR", "ALONG", "THEN", "IS", "OF", "WITH", "FROM"]
    dists = [
        ("HALF INCH", 0.5), ("ONE INCH", 1.0), ("TWO INCHES", 2.0),
        ("THREE INCHES", 3.0), ("FOUR INCHES", 4.0), ("FIVE INCHES", 5.0),
        ("SIX INCHES", 6.0),
        ("ONE POINT FIVE INCHES", 1.5), ("TWO POINT FIVE INCHES", 2.5),
        ("THREE POINT FIVE INCHES", 3.5), ("FOUR POINT FIVE INCHES", 4.5),
        ("FIVE POINT FIVE INCHES", 5.5),
        ("ONE HALF INCH", 0.5), ("TWO HALF INCHES", 2.5),
        ("THREE HALF INCHES", 3.5), ("FOUR HALF INCHES", 4.5),
        ("ONE IN", 1.0), ("TWO IN", 2.0), ("THREE IN", 3.0),
        ("FOUR IN", 4.0), ("FIVE IN", 5.0), ("SIX IN", 6.0),
    ]
    endings = [
        "", "NORTH", "SOUTH", "EAST", "WEST", "BOMB", "TO BOMB", "AT BOMB", "FOR BOMB",
        "MAP", "ON MAP", "BY MAP", "UP MAP", "ROAD", "BY ROAD", "WAY", "BY WAY",
        "BAY", "BY BAY", "DAY", "NEAR", "FAR", "HERE", "OVER", "FOUR", "FIVE",
        "VALLEJO", "DIABLO", "PARK", "PEAK", "HILL", "CREEK", "RIVER", "CITY",
        "SCHOOL", "BUS", "SCHOOL BUS", "FALL", "NEXT FALL", "IN FALL", "NOW",
        "DIG IT UP", "DIG UP", "FIND IT", "KILL", "DEAD", "ARMY", "NAVY", "BASE",
        "ZERO", "MAG NORTH", "FROM MAP", "FROM TOP", "FROM BAY", "BY BUS",
    ]

    pool = {}
    for op in openings:
        cop = op.replace(" ", "")
        for ang, rv in angles:
            cang = ang.replace(" ", "")
            if len(cop) + len(cang) >= 32:
                continue
            for cn in connectors:
                ccn = cn.replace(" ", "")
                base = len(cop) + len(cang) + len(ccn)
                if base >= 32:
                    continue
                for d, iv in dists:
                    cd = d.replace(" ", "")
                    rem = 32 - base - len(cd)
                    if rem < 0:
                        continue
                    for ed in endings:
                        ced = ed.replace(" ", "")
                        if len(ced) == rem:
                            clean = cop + cang + ccn + cd + ced
                            if clean not in pool:
                                parts = [x for x in (op, ang, cn, d, ed) if x]
                                spaced = " ".join(parts)
                                if not has_duplicate_content_word(spaced):
                                    pool[clean] = (spaced, rv, iv)
    return pool


def main():
    markov = build_markov()
    pool = generate_razor_opening_pool()

    r1, r2 = Z32[:17], Z32[17:]
    z32_vert = "".join((r1[i] if i < len(r1) else "") + (r2[i] if i < len(r2) else "") for i in range(17))
    g4x8 = [Z32[r * 8 : (r + 1) * 8] for r in range(4)]
    c4x8 = "".join(g4x8[r][c] for c in range(8) for r in range(4))
    ccw4x8 = "".join(g4x8[r][7 - c] for c in range(8) for r in range(4))
    dec9 = "".join(Z32[(i * 9) % 32] for i in range(32))

    routes = [
        ("STRAIGHT", Z32),
        ("REVERSED", Z32[::-1]),
        ("17x2_VERT", z32_vert),
        ("17x2_KNIGHT2", knight_17x2(Z32, 2)),
        ("Z32_EVEN+ODD", Z32[0::2] + Z32[1::2]),
        ("Z32_4x8_COLS", c4x8),
        ("Z32_4x8_CCW", ccw4x8),
        ("Z32_DECIM_STEP9", dec9),
    ]

    print("=" * 94)
    print("ZODIAC Z32 — JILET ACILIS AVCISI (FROM / WHERE / MY / BY / MAP / HALF / UP x TUM 8 FILTRE)")
    print("=" * 94)
    print(f"  Uretilen Hedefli 32-Harf Cumle: {len(pool):,} (x {len(routes)} rota = {len(pool)*len(routes):,} test)")

    # Track funnel counts!
    c_pat, c_wrap, c_land = 0, 0, 0
    survivors = []

    for rn, rstr in routes:
        for clean32, (spaced32, rv, iv) in pool.items():
            mp = check_pattern(rstr, clean32)
            if mp is None:
                continue
            c_pat += 1
            ok, reason = z408_wraparound_feasible(clean32, mp)
            if not ok:
                continue
            c_wrap += 1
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
            c_land += 1
            sc = markov(clean32)
            # Extra bonus if exact wrap-around count == 3 (matches Z32's exact 3 repeats!)
            exact3_bonus = 0.25 if "tekrari=3," in reason else 0.0
            crime_bonus = 0.20 if any(k in best_gps[5] for k in ("Vallejo", "Lake Herman", "Blue Rock", "Presidio", "Chronicle", "Mare Island", "Benicia", "Port Chicago")) else 0.0
            tot = sc + max(0.0, (12.0 - best_gps[0]) / 25.0) + exact3_bonus + crime_bonus
            survivors.append((tot, sc, rn, spaced32, rv, iv, best_gps, reason))

    survivors.sort(reverse=True)
    print(f"  [ELEME 1] Z32 Tekrar Kalibina Uyan           : {c_pat:,}")
    print(f"  [ELEME 2] FILTRE 8 (Z408 Dongu Mat.) Gecen   : {c_wrap:,}")
    print(f"  [ELEME 3] 1970 Harita + Kara Koridoru (<=12m): {c_land:,}")
    print("=" * 94)
    print("TUM 8 FILTREDEN SAG CIKAN EN YUKSEK PUANLI ELIT ADAYLAR:")
    print("=" * 94)
    seen = set()
    shown = 0
    for tot, sc, rn, sp, rv, iv, gps, reason in survivors:
        if (rn, sp) in seen:
            continue
        seen.add((rn, sp))
        shown += 1
        ld, la, lo, br, dmi, lm, rdir = gps
        print(f" #{shown:02d} | TOPLAM PUAN={tot:.3f} (Dil={sc:.2f}) | Rota={rn:<15} | {reason}")
        print(f"      Z32 : {sp}")
        print(f"      GPS : {rv:.3g} rad, {iv:.3g} inc ({dmi:.1f} mil, {br:.1f} deg {rdir}) -> {la:.4f}N, {lo:.4f}W")
        print(f"      Yer : {lm} ({ld:.1f} mil mesafede)")
        if shown >= 15:
            break
    print("=" * 94)


if __name__ == "__main__":
    main()
