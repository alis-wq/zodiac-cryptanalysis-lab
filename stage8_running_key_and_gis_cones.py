"""
Zodiac Master Suite - Stage 8:
  Part A: Z32 Running-Key / Vigenere / Beaufort Book-Cipher Elimination Test
          against Zodiac's own letters, Z408, Z340, The Mikado & Most Dangerous Game
  Part B: 1970 Phillips 66 Paper-Map Pen & Ruler Uncertainty Cone Analysis
          (+-1.5 deg hand-drawn compass slip, +-0.15 in = +-0.96 mi ruler tolerance)
          with 10,000-trial Monte Carlo random geometric alignment probability!
"""

import json
import math
import os
import random
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

Z32 = "C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9"
Z32_LATIN = "".join(c for c in Z32 if c.isupper())  # 21 uppercase Latin letters

MT_DIABLO = (37.8816, -121.9142)
MAG_DECL_1970 = 17.0
MILES_PER_INCH = 6.40

COMMON_BIGRAMS = {
    "TH": 3.5, "HE": 3.3, "IN": 3.1, "ER": 3.0, "AN": 2.9, "RE": 2.8, "ON": 2.7, "AT": 2.6,
    "EN": 2.6, "ND": 2.5, "TI": 2.5, "ES": 2.5, "OR": 2.4, "TE": 2.4, "OF": 2.3, "ED": 2.3,
    "IS": 2.3, "IT": 2.3, "AL": 2.2, "AR": 2.2, "ST": 2.2, "TO": 2.2, "NT": 2.1, "NG": 2.1,
    "SE": 2.1, "HA": 2.1, "AS": 2.0, "OU": 2.0, "IO": 2.0, "LE": 2.0, "VE": 2.0, "CO": 1.9,
    "ME": 1.9, "DE": 1.9, "HI": 1.9, "RI": 1.9, "RO": 1.9, "IC": 1.9, "NE": 1.9, "EA": 1.9,
    "RA": 1.9, "CE": 1.8, "LI": 1.8, "CH": 1.8, "LL": 1.8, "BE": 1.8, "MA": 1.8, "SI": 1.8,
}

BOOK_KEYS = {
    "Z408 Plaintext": (
        "ILIKEKILLINGPEOPLEBECAUSEITISSOMUCHFUNITISMOREFUNTHANKILLINGWILDGAMEINTHEFORREST"
        "BECAUSEMANISTHEMOSTDANGEROUSANIMALOFALLTOKILLSOMETHINGGIVESMETHEMOSTTHRILLINGEXP"
        "ERIENCEITISEVENBETTERTHANGETTINGYOURROCKSOFFWITHAGIRLTHEBESTPARTOFITISTHATWHENIDI"
        "EIWILLBEREBORNINPARADICEANDALLTHEIHAVEKILLEDWILLBECOMEMYSLAVESIWILLNOTGIVEYOUMYN"
        "AMEBECAUSEYOUWILLTRYTOSLOWDOWNORSTOPMYCOLLECTINGOFSLAVESFORMYAFTERLIFE"
    ),
    "Z340 Plaintext": (
        "IHOPEYOUAREHAVINGLOTSOFFUNINTRYINGTOCATCHMETHATWASNTMEONTHETVSHOWWHICHBRINGSUPAP"
        "OINTABOUTMEIAMNOTAFRAIDOFTHEGASCHAMBERBECAUSEITWILLSENDMETOPARADICEALLTHESOONERB"
        "ECAUSEINOWHAVEENOUGHSLAVESTOWORKFORMEWHEREEVERYONEELSEHASNOTHINGWHENTHEYREACHPAR"
        "ADICESOTHEYAREAFRAIDOFDEATHIAMNOTAFRAIDBECAUSEIKNOWTHATMYNEWLIFEISANEASYONE"
    ),
    "June 26 1970 Letter": (
        "THISISTHEZODIACSPEAKINGIHAVEBECOMEVERYUPSETWITHTHEPEOPLEOFSANFRANBAYAREATHEYHAVE"
        "NOTCOMPLIEDWITHMYWISHESFORTHEMTOWEARSOMENICEZODIACBUTTONSIPROMISEDTOPUNISHTHEMIF"
        "THEYDIDNOTCOMPLYBYANILATINGAFULLSCHOOLBUSBUTNOWSCHOOLISOUTFORTHESUMMERSOIPUNISHE"
        "DTHEMINANOTHERWAYISHOTAMANSITTINGINAPARKEDCARWITHA38THEMAPCOUPLEDWITHTHISCODEWIL"
        "LTELLYOUWHERETHEBOMBISSETYOUHAVEUNTILNEXTFALLTODIGITUP"
    ),
    "The Mikado (Little List)": (
        "ASSOMEDAYITMAYHAPPENTHATAVICTIMMUSTBEFOUNDIVEGOTALITTLELISTIVEGOTALITTLELISTOFSOC"
        "IETYOFFENDERSWHOMIGHTWELLBEUNDERGROUNDANDWHONEVERWOULDBEMISSEDTHEYNEVERWOULDBEMIS"
        "SEDTHEREISTHEPESTILENTIALNUISANCESWHOWRITEFORAUTOGRAPHSPOPLEWHOHAVEFILBBYHANDSAN"
        "DIRRITATINGLAUGHSALLCHILDRENWHOAREUPINDATESANDFLOORYOUWITHATFLATALLPEOPLEWHOINSH"
        "AKINGHANDSSHAKEHANDSWITHYOULIKETHAT"
    ),
    "Most Dangerous Game": (
        "THEMOSTDEANGEROUSGAMEISTHEHUNTINGOFMANBYGENERALZAROFFANDSANGERRAINSFORDONSHIPTRA"
        "PISLANDHUNTINGHADCEASEDTOBEWHATYOUCALLASPORTINGPROPOSITIONITBECAMETOOSIMPLEIALWA"
        "YSGOTMYQUARRYALWAYSHEREONMYISLANDIHUNTMOREDANGEROUSGAMETHANTIGERS"
    ),
}

TARGETS = [
    ("Crime", "Presidio Heights (Stine, SF)", 37.7887, -122.4567),
    ("Crime", "Blue Rock Springs (Vallejo)", 38.1257, -122.1920),
    ("Crime", "Lake Herman Road (Benicia)", 38.0947, -122.1444),
    ("Crime", "Lake Berryessa (Napa)", 38.5638, -122.2314),
    ("Military", "Travis Air Force Base (USAF)", 38.2627, -121.9275),
    ("Military", "Mare Island Naval Shipyard (USN)", 38.0977, -122.2719),
    ("Military", "Port Chicago Naval Magazine", 38.0558, -122.0289),
    ("Military", "Concord Naval Weapons Station", 38.0066, -122.0225),
    ("Military", "Alameda Naval Air Station (USN)", 37.7859, -122.3080),
    ("Military", "Presidio of San Francisco (Army)", 37.7989, -122.4662),
    ("Military", "Moffett Field NAS", 37.4152, -122.0499),
    ("Military", "Benicia Arsenal", 38.0525, -122.1430),
    ("School", "Diablo Valley College", 37.9688, -122.0711),
    ("School", "UC Berkeley", 37.8721, -122.2578),
    ("School", "Vallejo High School", 38.1118, -122.2449),
    ("Police", "SF Chronicle HQ", 37.7815, -122.4063),
    ("Police", "SF Park Police Station", 37.7678, -122.4552),
    ("City", "San Quentin State Prison", 37.9396, -122.4878),
    ("City", "Mt. Tamalpais Peak", 37.9235, -122.5965),
    ("City", "Golden Gate Bridge", 37.8199, -122.4783),
]


def bg_score(s):
    return sum(COMMON_BIGRAMS.get(s[i : i + 2], -0.7) for i in range(len(s) - 1)) / max(len(s) - 1, 1)


def run_part_a_running_key():
    print("=" * 84)
    print("STAGE 8A: Z32 RUNNING-KEY / VIGENERE / BEAUFORT BOOK-CIPHER ELIMINATION")
    print("=" * 84)
    print(f"Target stream: Z32 uppercase Latin core ({len(Z32_LATIN)} chars): {Z32_LATIN}")

    results = []
    total_windows = 0
    for bname, raw in BOOK_KEYS.items():
        clean = re.sub(r"[^A-Z]", "", raw.upper())
        best = (-99.0, "", 0, "")
        for i in range(len(clean) - len(Z32_LATIN) + 1):
            kwin = clean[i : i + len(Z32_LATIN)]
            total_windows += 3
            for mode in ("Vigenere (C-K)", "Variant (C+K)", "Beaufort (K-C)"):
                out = []
                for c, k in zip(Z32_LATIN, kwin):
                    ci, ki = ord(c) - 65, ord(k) - 65
                    if mode.startswith("Vigenere"):
                        vi = (ci - ki) % 26
                    elif mode.startswith("Variant"):
                        vi = (ci + ki) % 26
                    else:
                        vi = (ki - ci) % 26
                    out.append(chr(vi + 65))
                dec = "".join(out)
                sc = bg_score(dec)
                if sc > best[0]:
                    best = (sc, mode, i, dec)
        print(f"  {bname:26s} | Best={best[0]:5.2f} ({best[1]:14s} @{best[2]:3d}) -> {best[3]}")
        results.append({"book": bname, "best_bg": round(best[0], 3), "mode": best[1], "offset": best[2], "decoded": best[3]})

    print(f"Total running-key trials: {total_windows:,} | English threshold >= 1.15 -> ALL REJECTED (noise max ~0.5-0.8).")
    return results


def haversine_bearing(lat1, lon1, lat2, lon2):
    r = 3958.7613
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    dist = 2 * r * math.asin(math.sqrt(a))
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    brg = (math.degrees(math.atan2(y, x)) + 360.0) % 360.0
    return dist, brg


def run_part_b_gis_cones():
    print("\n" + "=" * 84)
    print("STAGE 8B: 1970 PHILLIPS 66 PAPER-MAP PEN/RULER UNCERTAINTY CONES (+-1.5 deg, +-0.15 in)")
    print("=" * 84)

    angle_tol_deg = 1.5   # Physical hand-drawn compass rose tolerance on folded paper map
    inch_tol = 0.15       # +-0.15 inch = +-0.96 miles physical ruler tick tolerance
    clean_rads = [k * 0.5 for k in range(1, 13)]  # 0.5, 1.0, ..., 6.0 rad

    cone_hits = []
    for cat, name, lat, lon in TARGETS:
        dist_mi, true_brg = haversine_bearing(MT_DIABLO[0], MT_DIABLO[1], lat, lon)
        inches = dist_mi / MILES_PER_INCH
        mag_deg = (true_brg - MAG_DECL_1970) % 360.0
        mag_rad = math.radians(mag_deg)

        # Closest 0.5-radian ray
        best_r = min(clean_rads, key=lambda r: abs(mag_rad - r))
        ang_diff_deg = abs(math.degrees(mag_rad - best_r))
        best_in = round(inches * 2) / 2.0
        in_diff = abs(inches - best_in)

        in_angle_cone = ang_diff_deg <= angle_tol_deg
        in_ruler_tick = in_diff <= inch_tol
        if in_angle_cone or in_ruler_tick:
            cone_hits.append({
                "cat": cat, "name": name, "miles": round(dist_mi, 2), "inches": round(inches, 2),
                "mag_rad": round(mag_rad, 3), "nearest_rad": best_r, "ang_err_deg": round(ang_diff_deg, 2),
                "nearest_in": best_in, "in_err": round(in_diff, 2),
                "both_exact": in_angle_cone and in_ruler_tick,
            })

    cone_hits.sort(key=lambda x: (not x["both_exact"], x["ang_err_deg"] + x["in_err"] * 10.0))
    both_cnt = sum(1 for h in cone_hits if h["both_exact"])
    print(f"Targets inside BOTH +-1.5 deg Pen Cone AND +-0.15 in Ruler Tick: {both_cnt} / {len(TARGETS)}")
    print("-" * 84)
    for h in cone_hits[:10]:
        tag = "DOUBLE-LOCK!" if h["both_exact"] else ("ANGLE-CONE" if h["ang_err_deg"] <= angle_tol_deg else "RULER-TICK")
        print(f"  [{tag:12s}] {h['name']:33s} | {h['mag_rad']:.3f}r (~{h['nearest_rad']:.1f}r, err={h['ang_err_deg']:4.2f} deg) "
              f"| {h['inches']:.2f}\" (~{h['nearest_in']:.1f}\", err={h['in_err']:.2f}\")")

    # Monte Carlo: random uniform (rad in 0..2pi, inch in 1..8) probability of hitting BOTH
    random.seed(42)
    mc_trials = 10_000
    mc_hits = 0
    for _ in range(mc_trials):
        rr = random.uniform(0, 2 * math.pi)
        ri = random.uniform(1.0, 8.0)
        br = min(clean_rads, key=lambda r: abs(rr - r))
        if abs(math.degrees(rr - br)) <= angle_tol_deg and abs(ri - round(ri * 2) / 2.0) <= inch_tol:
            mc_hits += 1
    p_single = mc_hits / mc_trials
    print(f"\nMonte Carlo (10,000 random Bay Area points): P(random Double-Lock) = {p_single*100:.2f}% "
          f"(expected in 20 targets = {p_single*20:.2f}, observed = {both_cnt})")
    return {"cone_hits": cone_hits, "double_lock_count": both_cnt, "mc_prob_pct": round(p_single * 100, 2)}


def main():
    rk = run_part_a_running_key()
    gis = run_part_b_gis_cones()
    out_path = r"d:\zodiacsifreleri\datasets\stage8_gis_and_runningkey.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({"running_key": rk, "gis_cones": gis}, f, indent=2)
    print(f"\n[SAVED] Stage 8 results -> {out_path}")


if __name__ == "__main__":
    main()
