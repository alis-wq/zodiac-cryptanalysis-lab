"""
Zodiac Z32 — Deep Hunt: EXACT 3/3 Z408 Wrap-Around + Semantic-to-GPS Self-Consistency
====================================================================================
Tests ALL 4 surviving families + expanded natural 1970 Zodiac phrasings around
FROM MT DIABLO / MY BOMB / BY ROAD / DIG AT / SET ZERO across 17x2_KNIGHT2,
17x2_VERT, STRAIGHT, and REVERSED:
  - Enforces EXACT Z32 repeat match (C, 9, O)
  - Enforces EXACT Filter 8 (Z408 Wrap-Around Feasibility) AND checks for EXACT tot_wraps == 3!
  - Checks Semantic-to-GPS Self-Consistency (e.g., if sentence says RIVER/CREEK/BAY/VALLEJO/NAPA,
    does the actual 1970 GPS coordinate land near that exact real geographic feature?!)
  - Computes a clear 0-100 Within-Model Composite Score!
"""

import math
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
from zodiac_z408_cycle_filter_and_equations import H_Z408

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Specific real 1970 geographic features for Semantic-to-GPS Self-Consistency check
FEATURES = {
    "RIVER":  [("Napa River", 38.2300, -122.2900), ("Sacramento/San Joaquin River", 38.0450, -121.8500)],
    "CREEK":  [("Walnut Creek", 37.9101, -122.0652), ("San Ramon Creek", 37.8216, -121.9999), ("Alhambra Creek", 38.0194, -122.1341)],
    "BAY":    [("Suisun Bay", 38.0600, -122.0400), ("San Pablo Bay", 38.0700, -122.3500), ("SF Bay", 37.8000, -122.3400)],
    "LAKE":   [("Lake Herman", 38.0956, -122.1442), ("Lake Chabot", 37.7300, -122.1100), ("Briones Reservoir", 37.9400, -122.2000)],
    "BRIDGE": [("Benicia-Martinez Bridge", 38.0410, -122.1210), ("Carquinez Bridge", 38.0610, -122.2260), ("Bay Bridge", 37.8000, -122.3600)],
    "VALLEJO":[("Vallejo", 38.1041, -122.2566)],
    "NAPA":   [("Napa", 38.2975, -122.2869)],
    "CONCORD":[("Concord", 37.9780, -122.0311)],
    "BENICIA":[("Benicia", 38.0494, -122.1586)],
}


def dist_mi(lat1, lon1, lat2, lon2):
    return math.hypot((lat1 - lat2) * 69.0, (lon1 - lon2) * 69.0 * math.cos(math.radians(lat1)))


def semantic_gps_match(spaced, lat, lon):
    """Check if a geographic word inside the sentence matches the ACTUAL 1970 GPS coordinate!"""
    for kw, pts in FEATURES.items():
        if kw in spaced.split():
            best_n, best_d = min(((n, dist_mi(lat, lon, la, lo)) for n, la, lo in pts), key=lambda x: x[1])
            if best_d <= 8.0:
                return True, f"OZ-TUTARLI! '{kw}' <-> {best_n} ({best_d:.1f} mil!)"
            return False, f"Celiski: '{kw}' diyor ama {best_n} {best_d:.1f} mil uzakta"
    return None, "Genel kara hedefi"


def generate_deep_family_pool():
    openings = [
        "FROM MT DIABLO", "FROM DIABLO", "MT DIABLO", "FROM ZERO",
        "MY BOMB IS", "MY BOMB AT", "MY BOMB SET", "MY BOMB",
        "BY MT DIABLO", "BY DIABLO", "BY MAP", "BY ROAD",
        "WHERE BOMB IS", "WHERE IT IS", "WHERE",
        "DIG AT", "DIG BOMB", "FIND BOMB", "BOMB IS AT", "BOMB SET AT",
        "WALK FROM", "GO FROM", "UP FROM", "MAG NORTH",
    ]
    angles = [
        ("HALF RADIAN", 0.5), ("ONE RADIAN", 1.0), ("TWO RADIANS", 2.0),
        ("THREE RADIANS", 3.0), ("FOUR RADIANS", 4.0), ("FIVE RADIANS", 5.0),
        ("SIX RADIANS", 6.0), ("ONE RAD", 1.0), ("TWO RAD", 2.0),
        ("THREE RAD", 3.0), ("FOUR RAD", 4.0), ("FIVE RAD", 5.0), ("SIX RAD", 6.0),
        ("ONE HALF RADIAN", 0.5), ("TWO HALF RADIANS", 2.5),
        ("THREE HALF RADIANS", 3.5), ("FOUR HALF RADIANS", 4.5),
        ("ONE POINT FIVE RAD", 1.5), ("TWO POINT FIVE RAD", 2.5),
        ("THREE POINT FIVE RAD", 3.5), ("FOUR POINT FIVE RAD", 4.5),
        ("FIVE POINT FIVE RAD", 5.5),
        ("ONE POINT FIVE RADIANS", 1.5), ("TWO POINT FIVE RADIANS", 2.5),
        ("THREE POINT FIVE RADIANS", 3.5), ("FOUR POINT FIVE RADIANS", 4.5),
        ("FIVE POINT FIVE RADIANS", 5.5),
        ("THREE POINT FOUR RAD", 3.4), ("FIVE POINT FOUR RAD", 5.4),
        ("FIVE POINT TWO RAD", 5.2), ("FIVE POINT SIX RAD", 5.6),
    ]
    connectors = ["", "AND", "BY", "AT", "TO", "FOR", "OF", "FROM", "ALONG", "GO", "THEN"]
    dists = [
        ("HALF INCH", 0.5), ("ONE INCH", 1.0), ("TWO INCHES", 2.0),
        ("THREE INCHES", 3.0), ("FOUR INCHES", 4.0), ("FIVE INCHES", 5.0), ("SIX INCHES", 6.0),
        ("ONE IN", 1.0), ("TWO IN", 2.0), ("THREE IN", 3.0),
        ("FOUR IN", 4.0), ("FIVE IN", 5.0), ("SIX IN", 6.0),
        ("HALF IN", 0.5), ("ONE HALF INCH", 0.5),
        ("TWO POINT FIVE IN", 2.5), ("THREE POINT FIVE IN", 3.5), ("FOUR POINT FIVE IN", 4.5),
    ]
    endings = [
        "", "RIVER", "BY RIVER", "AT RIVER", "CREEK", "BY CREEK", "BAY", "BY BAY",
        "LAKE", "BY LAKE", "BRIDGE", "BY BRIDGE", "ROAD", "BY ROAD", "SCHOOL",
        "SCHOOL BUS", "BUS", "VALLEJO", "NAPA", "CONCORD", "BENICIA", "BOMB",
        "AT BOMB", "TO BOMB", "NORTH", "SOUTH", "EAST", "WEST", "PARK", "HILL",
        "PEAK", "FALL", "NEXT FALL", "MAP", "BY MAP", "ZERO", "NOW", "HERE",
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
                                sp = " ".join(x for x in (op, ang, cn, d, ed) if x)
                                if not has_duplicate_content_word(sp):
                                    pool[clean] = (sp, rv, iv)
    return pool


def main():
    markov = build_markov()
    pool = generate_deep_family_pool()
    r1, r2 = Z32[:17], Z32[17:]
    z32_vert = "".join((r1[i] if i < len(r1) else "") + (r2[i] if i < len(r2) else "") for i in range(17))
    routes = [
        ("STRAIGHT", Z32),
        ("REVERSED", Z32[::-1]),
        ("17x2_VERT", z32_vert),
        ("17x2_KNIGHT2", knight_17x2(Z32, 2)),
    ]
    print("=" * 94)
    print("ZODIAC Z32 — DERIN 3/3 DONGU + ANLAM-GPS OZ-TUTARLILIK TARAMASI (0-100 MODEL SKORU)")
    print("=" * 94)
    print(f"  Taranan Derin Aile Havuzu: {len(pool):,} cumle x 4 rota = {len(pool)*4:,} test")

    results = []
    exact3_count = 0
    for rn, rstr in routes:
        for clean32, (sp, rv, iv) in pool.items():
            mp = check_pattern(rstr, clean32)
            if mp is None:
                continue
            ok, reason = z408_wraparound_feasible(clean32, mp)
            if not ok:
                continue
            cnt = Counter(clean32)
            tot_wraps = sum(max(0, c - H_Z408[L]) for L, c in cnt.items())
            if tot_wraps == 3:
                exact3_count += 1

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

            sem_ok, sem_msg = semantic_gps_match(sp, best_gps[1], best_gps[2])
            if sem_ok is False:
                continue  # Eliminate candidates whose text contradicts their own GPS!

            # 0-100 Within-Model Composite Score (transparent breakdown!)
            mk = markov(clean32)  # typically -2.9 .. -2.1
            s_lang = max(0.0, min(30.0, (mk + 3.2) * 25.0))
            s_wrap = 30.0 if tot_wraps == 3 else (22.0 if tot_wraps == 4 else 14.0)
            s_gps = max(0.0, min(20.0, (12.0 - best_gps[0]) * (20.0 / 12.0)))
            s_sem = 15.0 if sem_ok is True else 5.0
            s_route = 5.0 if rn == "17x2_KNIGHT2" else (4.0 if rn == "STRAIGHT" else 3.0)
            score100 = s_lang + s_wrap + s_gps + s_sem + s_route
            results.append((score100, tot_wraps, mk, rn, sp, rv, iv, best_gps, sem_msg, f"{mp['C']}{mp['9']}{mp['O']}"))

    results.sort(reverse=True)
    print(f"  -> Tam 3/3 Dongu Tekrari (tot_wraps == 3) Verenler: {exact3_count}")
    print(f"  -> Anlam-GPS Celiskisi Olmayan Finalistler        : {len(results)}")
    print("=" * 94)
    seen = set()
    shown = 0
    for sc100, tw, mk, rn, sp, rv, iv, gps, sem_msg, c9o in results:
        if (rn, sp) in seen:
            continue
        seen.add((rn, sp))
        shown += 1
        ld, la, lo, br, dmi, lm, rdir = gps
        print(f" #{shown:02d} | MODEL SKORU: {sc100:5.1f}/100 | Dongu={tw} (Z32=3) | Rota={rn:<12} | C,9,O={c9o}")
        print(f"      Z32 Metin   : {sp}")
        print(f"      1970 GPS    : {rv:.3g} rad, {iv:.3g} inc ({dmi:.1f} mil, {br:.1f} deg {rdir}) -> {la:.4f}N, {lo:.4f}W")
        print(f"      Hedef & Oz  : {lm} ({ld:.1f} mil) | {sem_msg}")
        if shown >= 10:
            break
    print("=" * 94)


if __name__ == "__main__":
    main()
