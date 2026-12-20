"""
Zodiac Master Roadmap - Stage 1 (%25): Z32 (Mt. Diablo Map & Radian Cipher)
===========================================================================
Primary-source canonical Webtoy transcriptions from David Oranchak's Ciphers.java:
  Z32 (June 26, 1970) : C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9 (17 + 15 = 32 chars)
  Z13 (April 20, 1970): AENz0K0M0[NAM (13 chars)
  Z408 (July 31, 1969): 408 chars + Harden solution (408 chars)

Modules:
  1. Z32 Structural, Repeat, IoC & Shannon Unicity Diagnostics (Mono vs Homo vs Alphanumeric)
  2. Exact Z408 Webtoy Key Extraction & 8-Route Cross-Cipher Decoding of Z32
  3. Mt. Diablo Geospatial Polar Coordinate Engine (1970 Mag. N +17.0 deg, 6.4 mi/in)
  4. Constrained 32-Char Polar-Coordinate & Bomb-Location Template Solver
"""

import math
from collections import Counter, defaultdict

# Exact canonical Webtoy strings from doranchak/zodiac-killer-ciphers (Ciphers.java)
Z32 = "C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9"
Z32_ROW1 = Z32[:17]
Z32_ROW2 = Z32[17:]
Z13 = "AENz0K0M0[NAM"

Z408_CIPHER = (
    r"9%P/Z/UB%kOR=pX=BWV+eGYF69HP@K!qYeMJY^UIk7qTtNQYD5)S(/9#BPORAU%fRlqEk^LMZJdr\pFHVWe8Y@+qGD9KI)6qX85zS(RNt!YElO8qGBTQS#BLd/P#B@XqEHMU^RRkcZKqpI)Wq!85LMr9#BPDR+j=6\N(eEUHkFZcpOVWI5+tL)l^R6HI9DR_TYr\de/@XJQAP5M8RUt%L)NVEKH=GrI!Jk598LMlNA)Z(PzUpkA9#BVW\+VTtOP^=SrlfUe67DzG%%IMNk)ScE/9%%ZfAP#BVpeXqWq_F#8c+@9A9B%OT5RUc+_dYq_^SqWVZeGYKE_TYA9%#Lt_H!FBX9zXADd\7L!=q_ed##6e5PORXQF%GcZ@JTtq_8JI+rBPQW6VEXr9WI6qEHM)=UIk"
)
Z408_SOLUTION = (
    "ilikekillingpeoplebecauseitissomuchfunitismorefunthankillingwildgameintheforrest"
    "becausemanisthemoatdangeroueanamalofalltokillsomethinggivesmethemoatthrillingexp"
    "erenceitisevenbetterthangettingyourrocksoffwithagirlthebestpartofitiathaewhenidi"
    "eiwillbereborninparadicesndalltheihavekilledwillbecomemyslavesiwillnotgiveyoumyn"
    "amebecauseyouwilltrytosloidownorstopmycollectingofslavesformyafterlifeebeorietem"
    "ethhpiti"
).upper()

Z340_CIPHER = (
    r"HER>pl^VPk|1LTG2dNp+B(#O%DWY.<*Kf)By:cM+UZGW()L#zHJSpp7^l8*V3pO++RK2_9M+ztjd|5FP+&4k/p8R^FlO-*dCkF>2D(#5+Kq%;2UcXGV.zL|(G2Jfj#O+_NYz+@L9d<M+b+ZR2FBcyA64K-zlUV+^J+Op7<FBy-U+R/5tE|DYBpbTMKO2<clRJ|*5T4M.+&BFz69Sy#+N|5FBc(;8RlGFN^f524b.cV4t++yBX1*:49CE>VUZ5-+|c.3zBK(Op^.fMqG2RcT+L16C<+FlWB|)L++)WCzWcPOSHT/()p|FkdW<7tB_YOB*-Cc>MDHNpkSzZO8A|K;+"
)

assert len(Z32) == 32, f"Z32 len={len(Z32)}"
assert len(Z408_CIPHER) == 408, f"Z408_CIPHER len={len(Z408_CIPHER)}"
assert len(Z408_SOLUTION) == 408, f"Z408_SOLUTION len={len(Z408_SOLUTION)}"
assert len(Z340_CIPHER) == 340, f"Z340_CIPHER len={len(Z340_CIPHER)}"

COMMON_BIGRAMS = {
    "TH": 3.5, "HE": 3.3, "IN": 3.1, "ER": 3.0, "AN": 2.9, "RE": 2.8, "ON": 2.7, "AT": 2.6,
    "EN": 2.6, "ND": 2.5, "TI": 2.5, "ES": 2.5, "OR": 2.4, "TE": 2.4, "OF": 2.3, "ED": 2.3,
    "IS": 2.3, "IT": 2.3, "AL": 2.2, "AR": 2.2, "ST": 2.2, "TO": 2.2, "NT": 2.1, "NG": 2.1,
    "SE": 2.1, "HA": 2.1, "AS": 2.0, "OU": 2.0, "IO": 2.0, "LE": 2.0, "VE": 2.0, "CO": 1.9,
    "ME": 1.9, "DE": 1.9, "HI": 1.9, "RI": 1.9, "RO": 1.9, "IC": 1.9, "NE": 1.9, "EA": 1.9,
    "RA": 1.9, "CE": 1.8, "LI": 1.8, "CH": 1.8, "LL": 1.8, "BE": 1.8, "MA": 1.8, "SI": 1.8,
    "OM": 1.8, "UR": 1.8, "EL": 1.7, "LA": 1.7, "NS": 1.7, "DI": 1.7, "NA": 1.7, "SA": 1.7,
    "TA": 1.7, "NO": 1.6, "SH": 1.6, "GE": 1.6, "PE": 1.6, "CA": 1.6, "LY": 1.6, "RS": 1.6,
    "IA": 1.5, "IL": 1.5, "EM": 1.5, "PR": 1.5, "SO": 1.5, "HO": 1.5, "KE": 1.5, "AM": 1.5,
    "WA": 1.4, "TR": 1.4, "WE": 1.4, "UN": 1.4, "IE": 1.4, "US": 1.4, "OT": 1.4, "NI": 1.4,
    "AD": 1.3, "CH": 1.8, "BO": 1.2, "MB": 1.2, "IG": 1.2, "FO": 1.3, "FI": 1.3, "TW": 1.2,
    "WO": 1.3, "SI": 1.8, "IX": 1.1, "AG": 1.2, "AB": 1.2, "BL": 1.2, "LO": 1.3, "MT": 1.0,
}

HIGH_FREQ_ENG = set("ETAOINSRHLDCU")


def bigram_score(text):
    alpha = "".join(c for c in text if c.isalpha())
    if len(alpha) < 2:
        return -99.0
    sc = sum(COMMON_BIGRAMS.get(alpha[i : i + 2], -0.7) for i in range(len(alpha) - 1))
    return sc / (len(alpha) - 1)


def ioc(s):
    cnt = Counter(s)
    n = len(s)
    return sum(c * (c - 1) for c in cnt.values()) / (n * (n - 1))


# ---------------------------------------------------------------------------
# MODULE 1: Z32 STRUCTURAL, REPEAT & UNICITY DIAGNOSTICS
# ---------------------------------------------------------------------------
def run_module1():
    print("=" * 80)
    print("MODULE 1: Z32 STRUCTURAL, REPEAT & SHANNON UNICITY DIAGNOSTICS")
    print("=" * 80)
    print(f"Z32 Row 1 (17 chars): {Z32_ROW1}")
    print(f"Z32 Row 2 (15 chars): {Z32_ROW2}")
    counts = Counter(Z32)
    unique_cnt = len(counts)
    z32_ioc = ioc(Z32)
    z32_ent = -sum((c / 32) * math.log2(c / 32) for c in counts.values())

    print(f"\nLength               : {len(Z32)} (17-col grid identical to Z408 & Z340)")
    print(f"Unique symbols       : {unique_cnt} / 32 ({unique_cnt/32*100:.1f}%)")
    print(f"Index of Coincidence : {z32_ioc:.5f}  (English ~0.0667, Random 1/26 ~0.0385)")
    print(f"  -> Z32 is {0.0667/z32_ioc:.1f}x FLATTER than English and {0.0385/z32_ioc:.1f}x flatter than random!")
    print(f"Shannon Entropy      : {z32_ent:.4f} bits (max for 32 chars = 5.0000)")

    print("\nExact Repeat Pairs (ONLY 3 in all 32 positions, 1-indexed):")
    pos_map = defaultdict(list)
    for i, ch in enumerate(Z32, 1):
        pos_map[ch].append(i)
    for sym, idxs in sorted(pos_map.items()):
        if len(idxs) > 1:
            print(f"  Symbol '{sym}' : positions {idxs} (distance = {idxs[1] - idxs[0]})")

    # Cross-cipher symbol overlap
    s32, s408, s340, s13 = set(Z32), set(Z408_CIPHER), set(Z340_CIPHER), set(Z13)
    print(f"\nWebtoy Symbol Overlap:")
    print(f"  Z32 symbols in Z408 : {len(s32 & s408)} / {len(s32)} ({''.join(sorted(s32 & s408))})")
    print(f"  Z32 symbols in Z340 : {len(s32 & s340)} / {len(s32)} ({''.join(sorted(s32 & s340))})")
    print(f"  Z32 symbols in Z13  : {len(s32 & s13)} / {len(s32)} ({''.join(sorted(s32 & s13))})")
    print(f"  Z32-ONLY symbols    : {''.join(sorted(s32 - s408 - s340 - s13))}")

    # Shannon Unicity Distance for Z32
    d_long = math.log2(26) - 1.50
    h_homo_29 = 29 * math.log2(26)
    u_homo_29 = h_homo_29 / d_long
    h_alnum_29 = math.log2(math.perm(36, 29))
    print(f"\nShannon Unicity Distance for Z32 (N = 32):")
    print(f"  1) Strict 1-to-1 A-Z (26 letters)       : IMPOSSIBLE (29 unique symbols > 26 letters!)")
    print(f"  2) Homophonic A-Z (29 active symbols)   : H(K)={h_homo_29:.2f} bits -> U = {u_homo_29:.1f} chars (10.6 chars short alone)")
    print(f"  3) Strict 1-to-1 Alphanumeric (A-Z+0-9) : POSSIBLE! (29 <= 36; matches 'Radians & # inches'!)")
    print(f"  4) Map/Coordinate Grammar Constrained   : Plaintext space drops to ~20-35 bits -> TESTABLE!")


# ---------------------------------------------------------------------------
# MODULE 2: EXACT Z408 KEY EXTRACTION & 8-ROUTE CROSS-DECODING OF Z32
# ---------------------------------------------------------------------------
def run_module2():
    print("\n" + "=" * 80)
    print("MODULE 2: EXACT Z408 WEBTOY KEY EXTRACTION & 8-ROUTE CROSS-DECODING")
    print("=" * 80)

    sym_counts = defaultdict(Counter)
    for c, p in zip(Z408_CIPHER, Z408_SOLUTION):
        sym_counts[c][p] += 1

    z408_key = {}
    polyphones = []
    for c, cnt in sym_counts.items():
        top_p, top_n = cnt.most_common(1)[0]
        z408_key[c] = top_p
        if len(cnt) > 1:
            polyphones.append((c, dict(cnt)))

    print(f"Extracted exact Z408 key: {len(z408_key)} symbols ({len(polyphones)} polyphones/errors in Z408)")

    def decode_with_z408(s):
        return "".join(z408_key.get(ch, "?") for ch in s)

    # 8 Grid / Route readings of Z32 (17 x 2)
    r1, r2 = Z32_ROW1, Z32_ROW2
    vertical = "".join((r1[i] if i < len(r1) else "") + (r2[i] if i < len(r2) else "") for i in range(17))
    boustro = r1 + r2[::-1]
    diag_step3 = "".join(Z32[(i * 3) % 32] for i in range(32))
    diag_step5 = "".join(Z32[(i * 5) % 32] for i in range(32))
    even_odd = Z32[0::2] + Z32[1::2]
    alt_ends = "".join(Z32[i // 2] if i % 2 == 0 else Z32[31 - i // 2] for i in range(32))

    routes = [
        ("Straight (L->R)", Z32),
        ("Reversed (R->L)", Z32[::-1]),
        ("17x2 Vertical Cols", vertical),
        ("17x2 Boustrophedon", boustro),
        ("Decimation step=3", diag_step3),
        ("Decimation step=5", diag_step5),
        ("Even then Odd", even_odd),
        ("Alternating Ends", alt_ends),
    ]
    print("\nZ32 Decoded with Exact Z408 Key ('?' = symbol absent from Z408):")
    for name, s in routes:
        dec = decode_with_z408(s)
        sc = bigram_score(dec)
        known = 32 - dec.count("?")
        print(f"  {name:20s} | known={known:2d}/32 | bg={sc:5.2f} | {dec}")

    # Literal ASCII letters inside Z32 (Caesar check)
    lit_alpha = "".join(c for c in Z32 if c.isupper())
    best_rot = []
    for sh in range(26):
        shifted = "".join(chr((ord(c) - 65 + sh) % 26 + 65) for c in lit_alpha)
        best_rot.append((bigram_score(shifted), sh, shifted))
    best_rot.sort(reverse=True)
    print(f"\nTop 3 Caesar Shifts on Z32's 21 Uppercase Latin Letters ({lit_alpha}):")
    for sc, sh, txt in best_rot[:3]:
        print(f"  ROT-{sh:02d} (bg={sc:5.2f}): {txt}")


# ---------------------------------------------------------------------------
# MODULE 3: MT. DIABLO GEOSPATIAL POLAR COORDINATE ENGINE
# ---------------------------------------------------------------------------
MT_DIABLO = (37.8816, -121.9142)  # Summit GPS
MAG_DECL_1970_DEG = 17.0          # 1970 USGS Magnetic Declination at Mt. Diablo (+17 deg East)
MILES_PER_INCH = 6.40             # Printed on 1970 Phillips 66 SF Bay Area map

BAY_AREA_LOCATIONS = [
    ("Crime Scene", "Presidio Heights (Paul Stine, SF)", 37.7887, -122.4567),
    ("Crime Scene", "Blue Rock Springs (Vallejo)", 38.1257, -122.1920),
    ("Crime Scene", "Lake Herman Road (Benicia)", 38.0947, -122.1444),
    ("Crime Scene", "Lake Berryessa (Napa)", 38.5638, -122.2314),
    ("Military Base", "Concord Naval Weapons Station", 38.0066, -122.0225),
    ("Military Base", "Port Chicago Naval Magazine", 38.0558, -122.0289),
    ("Military Base", "Mare Island Naval Shipyard (USN)", 38.0977, -122.2719),
    ("Military Base", "Travis Air Force Base (USAF)", 38.2627, -121.9275),
    ("Military Base", "Alameda Naval Air Station (USN)", 37.7859, -122.3080),
    ("Military Base", "Presidio of San Francisco (Army)", 37.7989, -122.4662),
    ("Military Base", "Oakland Army Base", 37.8130, -122.3090),
    ("Military Base", "Benicia Arsenal", 38.0525, -122.1430),
    ("Military Base", "Hamilton Air Force Base (Novato)", 38.0566, -122.5133),
    ("Military Base", "Moffett Field NAS (Mountain View)", 37.4152, -122.0499),
    ("Media / Police", "SF Chronicle HQ (5th & Mission)", 37.7815, -122.4063),
    ("Media / Police", "SF Park Police Station (1970 Bomb)", 37.7678, -122.4552),
    ("Media / Police", "Vallejo Police Dept / City Hall", 38.1041, -122.2566),
    ("School / Campus", "Diablo Valley College (Pleasant Hill)", 37.9688, -122.0711),
    ("School / Campus", "Vallejo High School", 38.1118, -122.2449),
    ("School / Campus", "UC Berkeley (Sather Tower)", 37.8721, -122.2578),
    ("School / Campus", "Mt. Diablo High School (Concord)", 37.9774, -122.0369),
    ("School / Campus", "Stanford University", 37.4275, -122.1697),
    ("Landmark / City", "Golden Gate Bridge", 37.8199, -122.4783),
    ("Landmark / City", "Mt. Tamalpais Peak", 37.9235, -122.5965),
    ("Landmark / City", "San Quentin State Prison", 37.9396, -122.4878),
    ("Landmark / City", "Napa State Hospital", 38.2816, -122.2664),
    ("Landmark / City", "Walnut Creek Downtown", 37.9101, -122.0652),
    ("Landmark / City", "Martinez (Contra Costa Seat)", 38.0194, -122.1341),
    ("Landmark / City", "Pittsburg CA", 38.0280, -121.8847),
    ("Landmark / City", "Antioch CA", 38.0049, -121.8058),
    ("Landmark / City", "Livermore (LLNL Lab)", 37.6860, -121.7095),
    ("Landmark / City", "San Francisco Int. Airport (SFO)", 37.6213, -122.3790),
]


def haversine_and_bearing(lat1, lon1, lat2, lon2):
    r_miles = 3958.7613
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    dist = 2 * r_miles * math.asin(math.sqrt(a))
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    bearing_deg = (math.degrees(math.atan2(y, x)) + 360.0) % 360.0
    return dist, bearing_deg


def run_module3():
    print("\n" + "=" * 80)
    print("MODULE 3: MT. DIABLO POLAR COORDINATE ENGINE (1970 MAG. N +17.0 deg, 6.4 mi/in)")
    print("=" * 80)

    geo_rows = []
    for cat, name, lat, lon in BAY_AREA_LOCATIONS:
        dist_mi, true_brg = haversine_and_bearing(MT_DIABLO[0], MT_DIABLO[1], lat, lon)
        inches = dist_mi / MILES_PER_INCH
        mag_deg = (true_brg - MAG_DECL_1970_DEG) % 360.0
        mag_rad = math.radians(mag_deg)
        # Measure closeness to clean 0.5-radian & 0.5-inch increments
        rad_err = min(abs(mag_rad - round(mag_rad * 2) / 2), abs(mag_rad - round(mag_rad)))
        int_rad_err = abs(mag_rad - round(mag_rad))
        in_err = abs(inches - round(inches * 2) / 2)
        clean_score = rad_err * 2.0 + in_err
        geo_rows.append((clean_score, int_rad_err, cat, name, dist_mi, inches, true_brg, mag_deg, mag_rad))

    geo_rows.sort(key=lambda x: x[0])
    print(f"{'Category':15s} | {'Location':36s} | {'Miles':5s} | {'Inch':4s} | {'MagDeg':6s} | {'MagRad':6s} | {'Note'}")
    print("-" * 96)
    for _, int_re, cat, name, mi, inch, tdeg, mdeg, mrad in geo_rows[:18]:
        note = ""
        if int_re < 0.08:
            note = f"~{round(mrad)} RAD EXACT!"
        elif abs(mrad - round(mrad * 2) / 2) < 0.08:
            note = f"~{round(mrad*2)/2:.1f} RAD"
        if abs(inch - round(inch)) < 0.12:
            note += f" | ~{round(inch)} IN"
        elif abs(inch - round(inch * 2) / 2) < 0.12:
            note += f" | ~{round(inch*2)/2:.1f} IN"
        print(f"{cat:15s} | {name:36s} | {mi:5.1f} | {inch:4.2f} | {mdeg:6.1f} | {mrad:6.3f} | {note.strip(' |')}")
    return geo_rows


# ---------------------------------------------------------------------------
# MODULE 4: CONSTRAINED 32-CHAR POLAR-COORDINATE & BOMB TEMPLATE SOLVER
# ---------------------------------------------------------------------------
def check_z32_fit(text):
    """
    Z32 repeat constraints (0-indexed):
      'C': pos 0 == pos 25
      '9': pos 1 == pos 31
      'O': pos 5 == pos 13
    """
    if len(text) != 32:
        return None
    if text[0] != text[25] or text[1] != text[31] or text[5] != text[13]:
        return None
    unique_plain = len(set(text))
    # Count how many non-high-freq letters would need homophones
    cnt = Counter(text)
    rare_homophones = 0
    for ch, c in cnt.items():
        # If ch appears more times than its repeat group allows, it needs homophones
        if ch.isalpha() and ch not in HIGH_FREQ_ENG and c > 1:
            rare_homophones += (c - 1)
    is_strict_alnum = (unique_plain == 29)
    return {
        "txt": text,
        "unique_plain": unique_plain,
        "strict_alnum": is_strict_alnum,
        "rare_homo": rare_homophones,
        "bg": bigram_score(text),
    }


def run_module4():
    print("\n" + "=" * 80)
    print("MODULE 4: CONSTRAINED 32-CHAR COORDINATE & BOMB TEMPLATE SOLVER")
    print("=" * 80)

    # Generate rich 32-char coordinate & bomb templates (English + Alphanumeric)
    prefixes = [
        "SETMAGN", "MAGNORTH", "FROMMTDIABLO", "MTDIABLO", "DIGBOMB", "BOMBAT",
        "BOMBISAT", "GO", "MOVE", "WALK", "DIGAT", "FINDIT", "LOOKAT", "POINT",
        "SETZERO", "ZEROMAGN", "MAGN", "DIABLO", "THEBOMB", "SCHOOLBUS", "BUS",
        "FOURRADIANS", "FIVERADIANS", "SIXRADIANS", "TWORADIANS", "THREERADIANS",
        "ONERADIAN", "4RADIANS", "5RADIANS", "6RADIANS", "3RADIANS", "2RADIANS",
        "5.0RADIANS", "4.5RADIANS", "5.5RADIANS", "6.0RADIANS", "4.4RADIANS",
        "NORTH", "EAST", "WEST", "SOUTH", "AT", "IN", "TO", "BY", "ON", "NEAR",
        "LABORATORY", "PRESIDIO", "VALLEJO", "CONCORD", "TRAVIS", "MAREISLAND",
    ]
    mids = [
        "FOURRADIANS", "FIVERADIANS", "SIXRADIANS", "TWORADIANS", "ONERADIAN",
        "THREERADIANS", "4RADIANS", "5RADIANS", "6RADIANS", "3RADIANS", "2RADIANS",
        "4.5RAD", "5.5RAD", "4.4RAD", "5.1RAD", "6.0RAD", "5.0RAD", "3.1RAD",
        "4RAD", "5RAD", "6RAD", "3RAD", "2RAD", "1RAD", "RADIANS", "RADIAN", "RAD",
        "ANDFOURINCHES", "ANDFIVEINCHES", "ANDTWOINCHES", "ANDTHREEINCHES",
        "ANDSIXINCHES", "ANDONEINCH", "FOURINCHES", "FIVEINCHES", "THREEINCHES",
        "TWOINCHES", "SIXINCHES", "ONEINCH", "4INCHES", "5INCHES", "3INCHES",
        "2INCHES", "6INCHES", "1INCH", "4.7INCHES", "3.8INCHES", "4.1INCHES",
        "2.1INCHES", "4.9INCHES", "1.6INCHES", "3.0INCHES", "5.0INCHES",
        "ALONGRADIAN", "ALONGRADIANS", "FROMMAGNORTH", "FROMDIABLO", "MAGNORTH",
        "INCHESALONG", "INCHESFROM", "INCHESNORTH", "INCHESWEST", "BOMBISSET",
        "DIGFOUR", "DIGFIVE", "DIGTHREE", "DIGTWO", "DIGAT", "SETAT", "ISAT",
    ]
    suffixes = [
        "INCHES", "INCHESNORTH", "INCHESWEST", "INCHESAWAY", "ALONGRADIAN",
        "ALONGRADIANS", "VALLEJO", "PRESIDIO", "CONCORD", "DIABLO", "BERKELEY",
        "MAREISLAND", "TRAVISAFB", "SCHOOLBUS", "BOMBSET", "DIGHERENOW", "FINDTHEBOMB",
        "ATVALLEJO", "ATCONCORD", "INSF", "BYTHEBAY", "BYTHEROAD", "ATTHEPARK",
        "FROMDIABLO", "FROMMAGN", "TOMAGNORTH", "INCHESDIG", "INCHESBOMB",
        "FOURINCHES", "FIVEINCHES", "THREEINCHES", "TWOINCHES", "SIXINCHES",
        "4INCHES", "5INCHES", "3INCHES", "2INCHES", "4.7INCHES", "3.8INCHES",
        "4.1INCHES", "4.9INCHES", "2.1INCHES", "1.6INCHES", "3.0INCHES",
        "SANQUENTIN", "PORTCHICAGO", "ALAMEDA", "OAKLAND", "MARTINEZ", "BENICIA",
        "MOFFETT", "STANFORD", "GOLDEN", "TAMALPAIS", "PLEASANTHILL", "COLLEGE",
        "HIGHSCHOOL", "NAVALBASE", "AIRBASE", "SHIPYARD", "MAGNORTH", "RADIANS",
        "RADIAN", "NORTH", "WEST", "EAST", "SOUTH", "HERE", "NOW", "DIG", "BOMB",
        "BUS", "SCHOOL", "ROAD", "LAKE", "HILL", "PEAK", "PARK", "SITE", "SPOT",
    ]

    # Pre-index suffixes by length for O(1) lookup
    suf_by_len = defaultdict(list)
    for s in set(suffixes):
        suf_by_len[len(s)].append(s)

    tested = 0
    hits = []
    seen = set()

    # 1. Structured 3-part coordinate phrases (O(1) suffix length lookup)
    for p in set(prefixes):
        lp = len(p)
        for m in set(mids):
            lm = lp + len(m)
            if lm >= 32:
                continue
            for s in suf_by_len.get(32 - lm, ()):
                txt = p + m + s
                if txt in seen:
                    continue
                seen.add(txt)
                tested += 1
                res = check_z32_fit(txt)
                if res:
                    res["display"] = f"{p} | {m} | {s}"
                    hits.append(res)

    # 2. 4-part structured templates: Prefix + Rad + Inch + Target (pre-filtered by C(0)==25, 9(1)==31, O(5)==13)
    rad_parts = ["4RAD", "5RAD", "6RAD", "3RAD", "4.5RAD", "5.5RAD", "5.0RAD", "4.4RAD", "FOURRAD", "FIVERAD", "SIXRAD", "TWORAD"]
    in_parts = ["2IN", "3IN", "4IN", "5IN", "1.6IN", "2.1IN", "3.8IN", "4.1IN", "4.7IN", "4.9IN", "FOURIN", "FIVEIN", "TWOIN", "THREEIN"]
    tgt_parts = ["VALLEJO", "PRESIDIO", "CONCORD", "MAREISLAND", "TRAVISAFB", "SANQUENTIN", "PORTCHICAGO", "DIABLO", "SCHOOLBUS", "BERKELEY", "ALAMEDA", "BENICIA", "MARTINEZ", "OAKLAND", "COLLEGE", "SHIPYARD", "DIGBOMB", "BOMBSET", "MAGNORTH"]
    tgt_by_len = defaultdict(list)
    for t in tgt_parts:
        tgt_by_len[len(t)].append(t)

    for p in set(prefixes):
        for r in rad_parts:
            pr = p + r
            if len(pr) >= 24:
                continue
            for inp in in_parts:
                pri = pr + inp
                rem = 32 - len(pri)
                if rem <= 0:
                    continue
                for t in tgt_by_len.get(rem, ()):
                    txt = pri + t
                    if txt in seen:
                        continue
                    seen.add(txt)
                    tested += 1
                    res = check_z32_fit(txt)
                    if res:
                        res["display"] = f"{p} | {r} | {inp} | {t}"
                        hits.append(res)

    # 2. Explicit 32-char historical/forensic coordinate hypotheses (exact length 32)
    explicit = [
        ("Alphanumeric Polar", "SET0MAGN4.4RAD4.7INCHESPRESIDIOX"),
        ("Alphanumeric Polar", "MAGN5.1RAD3.0INCHESVALLEJOBOMBXX"),
        ("Alphanumeric Polar", "DIGAT4.38RAD4.75INCHESPRESIDIOST"),
        ("English Coordinate", "FOURRADIANSANDFIVEINCHESFROMMAGN"),
        ("English Coordinate", "FIVERADIANSANDTHREEINCHESVALLEJO"),
        ("English Coordinate", "BOMBISATFOURRADIANSFIVEINCHESMAG"),
        ("English Coordinate", "SETZEROTOMAGNORTHFIVERADIANSDIGT"),
        ("English Coordinate", "ALONGTHERADIANFOURINCHESCONCORDO"),
        ("English Coordinate", "MTDIABLOFOURRADIANSFIVEINCHESDIG"),
        ("English Coordinate", "BOMBSETATCONCORDTWOINCHESNORTHAT"),
        ("English Coordinate", "DIGFOURINCHESALONGFIVERADIANSSFT"),
        ("English Coordinate", "MAGNORTHFIVERADIANSANDTHREEINCHS"),
        # Known published historical Z32 proposal (for objective mathematical check!)
        ("Published (C.Bauer/Net)", "LABORATORYSITESIXRADIANSFOURINCH"),
        ("Published (Net-Radian)", "C9J_TEST_PLACEHOLDER_SKIP"),
    ]
    for kind, txt in explicit:
        if len(txt) == 32 and txt not in seen:
            seen.add(txt)
            tested += 1
            res = check_z32_fit(txt)
            if res:
                res["display"] = f"[{kind}] {txt}"
                hits.append(res)

    # Rank: prefer higher unique_plain (closer to 29 = flatter homophonic/alphanumeric),
    # fewer rare_homophones, and higher English bigram fluency
    hits.sort(key=lambda x: (-int(x["strict_alnum"]), x["rare_homo"], -x["unique_plain"], -x["bg"]))

    print(f"Total 32-char coordinate/bomb templates tested : {tested:,}")
    print(f"Exact Z32 repeat-pattern matches (C, 9, O)     : {len(hits)}")
    print("\nTop 10 Mathematically Valid Z32 Coordinate/Bomb Fits (Ranked by Flatness + Fluency):")
    for i, h in enumerate(hits[:10], 1):
        tag = "STRICT-ALNUM" if h["strict_alnum"] else f"HOMO ({h['unique_plain']:2d} ch)"
        print(f"  #{i:02d} [{tag:12s} | rareH={h['rare_homo']} | bg={h['bg']:5.2f}] {h['display']}")
        print(f"       Verify C(1,26)={h['txt'][0]}/{h['txt'][25]}, 9(2,32)={h['txt'][1]}/{h['txt'][31]}, O(6,14)={h['txt'][5]}/{h['txt'][13]}")

    print("\n" + "=" * 80)
    print("STAGE 1 (Z32 CRYPTANALYSIS & MT. DIABLO SOLVER) COMPLETE — CHECKPOINT 25%.")
    print("=" * 80)


if __name__ == "__main__":
    run_module1()
    run_module2()
    run_module3()
    run_module4()
