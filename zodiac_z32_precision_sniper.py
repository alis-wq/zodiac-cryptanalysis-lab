"""
Zodiac Z32 — Final Precision Sniper:
Hunts for ANY clean 32-letter Mt. Diablo coordinate sentence that beats 72.3/100
by achieving:
  - Full natural wording (preferring full INCH/INCHES & RADIANS)
  - EXACT 3/3 Z408 round-robin wrap-around (tot_wraps == 3!) OR 4
  - Semantic-to-GPS self-consistency (text landmark == actual 1970 GPS landing!)
  - Tested across STRAIGHT, REVERSED, 17x2_VERT, and ALL 16 Z340 17x2 Knight slopes!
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
from zodiac_z32_exact3_deep_hunt import semantic_gps_match
from zodiac_z32_historical_funnel import has_duplicate_content_word, is_in_ocean
from zodiac_z32_razor_filter import detailed_place, z408_wraparound_feasible
from zodiac_z408_cycle_filter_and_equations import H_Z408

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def generate_sniper_pool():
    # Ultra-clean, natural human English coordinate phrases (zero clunky words!)
    openings = [
        "FROM MT DIABLO", "FROM DIABLO", "MT DIABLO", "AT MT DIABLO",
        "GO FROM DIABLO", "AIM FROM DIABLO", "DIG AT DIABLO",
        "SET ZERO NORTH", "ZERO MAG NORTH", "SET MAG NORTH",
        "BOMB IS SET", "BOMB SET AT", "THE BOMB IS", "MY BOMB IS",
        "FIND BOMB AT", "DIG BOMB AT", "FOLLOW", "WALK", "GO", "AT", "IN", "BY",
    ]
    angles = [
        ("HALF RADIAN", 0.5), ("ONE RADIAN", 1.0), ("TWO RADIANS", 2.0),
        ("THREE RADIANS", 3.0), ("FOUR RADIANS", 4.0), ("FIVE RADIANS", 5.0),
        ("SIX RADIANS", 6.0),
        ("ONE POINT FIVE RADIANS", 1.5), ("TWO POINT FIVE RADIANS", 2.5),
        ("THREE POINT FIVE RADIANS", 3.5), ("FOUR POINT FIVE RADIANS", 4.5),
        ("FIVE POINT FIVE RADIANS", 5.5),
        ("THREE POINT TWO RADIANS", 3.2), ("THREE POINT FOUR RADIANS", 3.4),
        ("FIVE POINT TWO RADIANS", 5.2), ("FIVE POINT FOUR RADIANS", 5.4),
        ("FIVE POINT SIX RADIANS", 5.6), ("FIVE POINT EIGHT RADIANS", 5.8),
        ("ONE HALF RADIAN", 0.5), ("THREE QUARTERS RADIAN", 0.75),
        ("FIVE EIGHTHS RADIAN", 0.625), ("THREE EIGHTHS RADIAN", 0.375),
        ("ONE RAD", 1.0), ("TWO RAD", 2.0), ("THREE RAD", 3.0),
        ("FOUR RAD", 4.0), ("FIVE RAD", 5.0), ("SIX RAD", 6.0),
    ]
    mids = ["", "AND", "BY", "AT", "TO", "FOR", "ALONG", "GO", "THEN"]
    dists = [
        ("HALF INCH", 0.5), ("ONE INCH", 1.0), ("TWO INCHES", 2.0),
        ("THREE INCHES", 3.0), ("FOUR INCHES", 4.0), ("FIVE INCHES", 5.0),
        ("SIX INCHES", 6.0),
        ("ONE HALF INCH", 0.5), ("TWO HALF INCHES", 2.5),
        ("ONE POINT FIVE INCHES", 1.5), ("TWO POINT FIVE INCHES", 2.5),
        ("THREE POINT FIVE INCHES", 3.5), ("FOUR POINT FIVE INCHES", 4.5),
        ("FIVE POINT FIVE INCHES", 5.5),
        ("ONE IN", 1.0), ("TWO IN", 2.0), ("THREE IN", 3.0),
        ("FOUR IN", 4.0), ("FIVE IN", 5.0), ("SIX IN", 6.0),
    ]
    # Focus heavily on real 1970 geographic features that can SELF-VERIFY against GPS!
    endings = [
        "RIVER", "BY RIVER", "AT RIVER", "IN RIVER", "TO RIVER",
        "CREEK", "BY CREEK", "AT CREEK", "TO CREEK",
        "BAY", "BY BAY", "AT BAY", "TO BAY",
        "LAKE", "BY LAKE", "AT LAKE", "TO LAKE",
        "BRIDGE", "BY BRIDGE", "AT BRIDGE",
        "VALLEJO", "AT VALLEJO", "TO VALLEJO", "BY VALLEJO",
        "NAPA", "AT NAPA", "TO NAPA", "BY NAPA",
        "CONCORD", "AT CONCORD", "BY CONCORD",
        "BENICIA", "AT BENICIA", "BY BENICIA",
        "SCHOOL", "SCHOOL BUS", "ROAD", "BY ROAD", "BOMB", "AT BOMB", "",
    ]

    pool = {}
    for op in openings:
        cop = op.replace(" ", "")
        for ang, rv in angles:
            cang = ang.replace(" ", "")
            if len(cop) + len(cang) >= 32:
                continue
            for m in mids:
                cm = m.replace(" ", "")
                base = len(cop) + len(cang) + len(cm)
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
                            clean = cop + cang + cm + cd + ced
                            if clean not in pool:
                                sp = " ".join(x for x in (op, ang, m, d, ed) if x)
                                if not has_duplicate_content_word(sp):
                                    pool[clean] = (sp, rv, iv)
    return pool


def main():
    markov = build_markov()
    pool = generate_sniper_pool()

    r1, r2 = Z32[:17], Z32[17:]
    z32_vert = "".join((r1[i] if i < len(r1) else "") + (r2[i] if i < len(r2) else "") for i in range(17))
    routes = [("STRAIGHT", Z32), ("REVERSED", Z32[::-1]), ("17x2_VERT", z32_vert)]
    for dc in range(1, 17):
        routes.append((f"17x2_KNIGHT{dc}", knight_17x2(Z32, dc)))

    print("=" * 94)
    print("ZODIAC Z32 — SON NOKTA ATISI TARAMASI (TUM 16 Z340 KNIGHT EGIMI + OZ-TUTARLI GPS + 3/3)")
    print("=" * 94)
    print(f"  Sniper Havuzu: {len(pool):,} dogal cumle x {len(routes)} rota = {len(pool)*len(routes):,} test")

    hits = []
    exact3 = 0
    for rn, rstr in routes:
        for clean32, (sp, rv, iv) in pool.items():
            mp = check_pattern(rstr, clean32)
            if mp is None:
                continue
            ok, _ = z408_wraparound_feasible(clean32, mp)
            if not ok:
                continue
            cnt = Counter(clean32)
            tw = sum(max(0, c - H_Z408[L]) for L, c in cnt.items())
            if tw == 3:
                exact3 += 1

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
                continue

            mk = markov(clean32)
            full_unit_bonus = 5.0 if ("INCH" in sp and "RADIAN" in sp) else 0.0
            s_lang = max(0.0, min(28.0, (mk + 3.2) * 23.0))
            s_wrap = 30.0 if tw == 3 else (22.0 if tw == 4 else 14.0)
            s_gps = max(0.0, min(17.0, (12.0 - best_gps[0]) * (17.0 / 12.0)))
            s_sem = 15.0 if sem_ok is True else 4.0
            s_route = 5.0 if rn in ("17x2_KNIGHT2", "STRAIGHT") else 3.0
            sc100 = s_lang + s_wrap + s_gps + s_sem + s_route + full_unit_bonus
            hits.append((sc100, tw, mk, rn, sp, rv, iv, best_gps, sem_msg, f"{mp['C']}{mp['9']}{mp['O']}"))

    hits.sort(reverse=True)
    print(f"  -> Tam 3/3 Dongu (tot_wraps == 3) Bulunan : {exact3}")
    print(f"  -> Tum 8 Filtre + Oz-Tutarli Finalist     : {len(hits)}")
    print("=" * 94)
    seen = set()
    shown = 0
    for sc100, tw, mk, rn, sp, rv, iv, gps, sem_msg, c9o in hits:
        if (rn, sp) in seen:
            continue
        seen.add((rn, sp))
        shown += 1
        ld, la, lo, br, dmi, lm, rdir = gps
        print(f" #{shown:02d} | SKOR: {sc100:5.1f}/100 | Dongu={tw} (Z32=3) | Rota={rn:<13} | C,9,O={c9o}")
        print(f"      Z32 : {sp}")
        print(f"      GPS : {rv:.3g} rad, {iv:.3g} inc ({dmi:.1f} mil, {br:.1f} deg {rdir}) -> {la:.4f}N, {lo:.4f}W")
        print(f"      Yer : {lm} ({ld:.1f} mil) | {sem_msg}")
        if shown >= 10:
            break
    print("=" * 94)


if __name__ == "__main__":
    main()
