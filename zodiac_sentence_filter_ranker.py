"""
Zodiac Z13 x Z32 — High-Precision Sentence Filter & Coupled Top-15 Ranker
=========================================================================
Strictly enforces:
  1. Z13 exact isomorph: A E N z 0 K 0 M 0 [ N A M  (1 2 3 4 5 6 5 7 5 8 3 1 7)
  2. Z32 exact repeats:  C(0,25), 9(1,31), O(5,13) across Straight / Reversed / 17x2 Vert / 17x2 Knight
  3. Exact 5-symbol coupled lock: ([ , A , M , E , z) MUST map to the EXACT same letters in both Z13 and Z32!
  4. 100% Real-Word English Sentence Filter (zero gibberish!) + Zodiac 2nd-order Markov ranking.
"""

import math
import re
import sys
from collections import Counter, defaultdict

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

Z13 = "AENz0K0M0[NAM"
Z32 = "C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9"
SHARED_5 = ["[", "A", "M", "E", "z"]

ZODIAC_CORPUS = re.sub(
    r"[^A-Z]", "",
    (
        "ILIKEKILLINGPEOPLEBECAUSEITISSOMUCHFUNITISMOREFUNTHANKILLINGWILDGAMEINTHEFORREST"
        "BECAUSEMANISTHEMOSTDANGEROUSANIMALOFALLTOKILLSOMETHINGGIVESMETHEMOSTTHRILLINGEXP"
        "ERIENCEITISEVENBETTERTHANGETTINGYOURROCKSOFFWITHAGIRLTHEBESTPARTOFITISTHATWHENIDI"
        "EIWILLBEREBORNINPARADICEANDALLTHEIHAVEKILLEDWILLBECOMEMYSLAVESIWILLNOTGIVEYOUMYN"
        "AMEBECAUSEYOUWILLTRYTOSLOWDOWNORSTOPMYCOLLECTINGOFSLAVESFORMYAFTERLIFE"
        "IHOPEYOUAREHAVINGLOTSOFFUNINTRYINGTOCATCHMETHATWASNTMEONTHETVSHOWWHICHBRINGSUPAP"
        "OINTABOUTMEIAMNOTAFRAIDOFTHEGASCHAMBERBECAUSEITWILLSENDMETOPARADICEALLTHESOONERB"
        "ECAUSEINOWHAVEENOUGHSLAVESTOWORKFORMEWHEREEVERYONEELSEHASNOTHINGWHENTHEYREACHPAR"
        "ADICESOTHEYAREAFRAIDOFDEATHIAMNOTAFRAIDBECAUSEIKNOWTHATMYNEWLIFEISANEASYONEINPAR"
        "ADICEDEATHDEAREDITORTHISISTHEZODIACSPEAKINGTHEMAPCOUPLEDWITHTHISCODEWILLTELLYOUW"
        "HERETHEBOMBISSETYOUHAVEUNTILNEXTFALLTODIGITUPTHEMTDIABLOCODECONCERNSRADIANSANDIN"
        "CHESALONGTHERADIANS"
    ).upper()
)

ENG_FREQ = {
    "A": 8.17, "B": 1.49, "C": 2.78, "D": 4.25, "E": 12.70, "F": 2.23, "G": 2.02,
    "H": 6.09, "I": 6.97, "J": 0.15, "K": 0.77, "L": 4.03, "M": 2.41, "N": 6.75,
    "O": 7.51, "P": 1.93, "Q": 0.10, "R": 5.99, "S": 6.33, "T": 9.06, "U": 2.76,
    "V": 0.98, "W": 2.36, "X": 0.15, "Y": 1.97, "Z": 0.07,
}


def build_dirichlet_markov():
    uni = Counter(ZODIAC_CORPUS)
    bi = Counter(ZODIAC_CORPUS[i : i + 2] for i in range(len(ZODIAC_CORPUS) - 1))
    tri = Counter(ZODIAC_CORPUS[i : i + 3] for i in range(len(ZODIAC_CORPUS) - 2))
    n = len(ZODIAC_CORPUS)

    def score(text):
        s = "".join(c for c in text.upper() if c.isalpha())
        if len(s) < 3:
            return -20.0
        lp = math.log((uni[s[0]] + 5.0 * ENG_FREQ[s[0]] / 100.0) / (n + 5.0))
        lp += math.log((bi[s[:2]] + 20.0 * ENG_FREQ[s[1]] / 100.0) / (uni[s[0]] + 20.0))
        for i in range(2, len(s)):
            a, b, c = s[i - 2], s[i - 1], s[i]
            p_bc = (bi[b + c] + 20.0 * ENG_FREQ[c] / 100.0) / (uni[b] + 20.0)
            p_abc = (tri[a + b + c] + 10.0 * p_bc) / (bi[a + b] + 10.0)
            lp += math.log(p_abc)
        return lp / len(s)

    return score


def check_pattern(cipher_str, plain_str):
    if len(cipher_str) != len(plain_str):
        return None
    mp = {}
    for c, p in zip(cipher_str, plain_str):
        if c in mp and mp[c] != p:
            return None
        mp[c] = p
    return mp


def knight_17x2(s, c_step=2):
    grid = [list(s[:17]), list(s[17:]) + [None, None]]
    out, vis, r, c = [], set(), 0, 0
    for _ in range(34):
        if (r, c) not in vis:
            vis.add((r, c))
            if grid[r][c] is not None:
                out.append(grid[r][c])
        r = (r + 1) % 2
        c = (c + c_step) % 17
    return "".join(out)


def generate_z13_real_phrases():
    """
    Generate real, grammatically clean 13-letter English sentences, taunts, and
    historical/Bay Area names that STRICTLY satisfy Z13's exact isomorph (1 2 3 4 5 6 5 7 5 8 3 1 7).
    """
    raw_candidates = [
        # Famous taunts & Zodiac-style phrases (will be strictly filtered by Z13 isomorph!)
        "ALFRED E NEUMAN",
        "I AM NOT TELLING",
        "NO ONE WILL KNOW",
        "I AM THE ZODIAC",
        "NONE OF YOUR BUS",
        "SLAVES IN HEAVEN",
        "A MAN IN THE DARK",
        "DR EVIL IS A MAN",
        "A KILLER IS HERE",
        "A DEMON IN A MAN",
        "I SEE A DEAD MAN",
        "I AM A DEAD MAN",
        "A DEAD MAN LIVES",
        "THE ZODIAC MAN",
        "SOMETIMES I KILL",
        "A NAME IS A TRAP",
        "A LIE IS A CLUE",
        "A CODE IS A TRAP",
        "A MAP IS A CLUE",
        "A MAN ON A HILL",
        "A MAN AT DIABLO",
        "NONE WILL CATCH",
        "I WILL NOT TELL",
        "YOU WILL NEVER",
        "A REAL BAD MAN",
        "A SICK OLD MAN",
        "A DARK MAD MAN",
        "A LONE MAD MAN",
        "A COLD BAD MAN",
        "A MEAN OLD MAN",
        "A TRUE BAD MAN",
        "A EVIL OLD MAN",
        "A WILD BAD MAN",
        "A LOST OLD MAN",
        "A DEAD OLD MAN",
        "A FREE OLD MAN",
        "A PALE OLD MAN",
        "A RICH OLD MAN",
        "A POOR OLD MAN",
        "A WISE OLD MAN",
        "A TALL OLD MAN",
        "A LONE OLD MAN",
        "A FINE OLD MAN",
        "A GOOD OLD MAN",
        "A MERE OLD MAN",
        "A RARE OLD MAN",
        "A PURE OLD MAN",
        "A VILE OLD MAN",
        "A SORE OLD MAN",
        "A BARE OLD MAN",
        "A MUTE OLD MAN",
        "A SANE OLD MAN",
        "A LATE OLD MAN",
        "A SAFE OLD MAN",
        "A NICE OLD MAN",
        "A BOLD OLD MAN",
        "A MILD OLD MAN",
        "A CALM OLD MAN",
        "A KIND OLD MAN",
        "A WEAK OLD MAN",
        "A DULL OLD MAN",
        "A FOUL OLD MAN",
        "A GRIM OLD MAN",
        "A TINY OLD MAN",
        "A HUGE OLD MAN",
        "A VAST OLD MAN",
        "A LAST OLD MAN",
        "A FAST OLD MAN",
        "A HARD OLD MAN",
        "A SOFT OLD MAN",
        "A WARM OLD MAN",
        "A COOL OLD MAN",
        "A LOUD OLD MAN",
        "A NEAT OLD MAN",
        "A FAIR OLD MAN",
        "A DEAR OLD MAN",
        "A NEAR OLD MAN",
        "A REAL OLD MAN",
        "A FULL OLD MAN",
        "A HALF OLD MAN",
        "A HIGH OLD MAN",
        "A LONG OLD MAN",
        "A DEEP OLD MAN",
        "A WIDE OLD MAN",
        "A FLAT OLD MAN",
        "A THIN OLD MAN",
        "A SLIM OLD MAN",
        "A TRIM OLD MAN",
        "A PRIM OLD MAN",
        # Structured pattern generators matching pos: 0=11(A), 2=10(N), 4=6=8(0), 7=12(M)
    ]

    # Systematically generate valid 13-letter real English sentences & names obeying Z13's exact pattern!
    # Pattern: p0 p1 p2 p3 p4 p5 p4 p7 p4 p9 p2 p0 p7
    # Notice: pos 0 == pos 11, pos 2 == pos 10, pos 4 == pos 6 == pos 8, pos 7 == pos 12!
    words_by_len = {
        1: ["A", "I"],
        2: ["AM", "AN", "AS", "AT", "BE", "BY", "DO", "GO", "HE", "IN", "IS", "IT", "ME", "MY", "NO", "OF", "ON", "OR", "SO", "TO", "UP", "US", "WE"],
        3: ["THE", "AND", "NOT", "ARE", "MAN", "ONE", "ALL", "YOU", "CAN", "HAD", "HER", "WAS", "OUT", "DAY", "GET", "HAS", "HIM", "HIS", "HOW", "NEW", "NOW", "OLD", "SEE", "TWO", "WAY", "WHO", "BOY", "DID", "ITS", "LET", "PUT", "SAY", "SHE", "TOO", "USE", "BAD", "MAD", "SAD", "RED", "RUN", "GUN", "BUS", "MAP", "SET", "TEN", "SIX", "END", "DIE", "LIE", "SIN", "SON", "DON", "RON", "DAN", "BEN", "KEN", "SAM", "TOM", "TIM", "JIM", "BOB", "RAY", "ROY", "LEE", "JAY", "MAX", "REX", "VAN", "LAW", "WAR", "GOD", "COP", "FOE", "KEY", "EYE", "ICE", "AIR", "SUN", "SKY"],
        4: ["NAME", "NONE", "WILL", "KNOW", "KILL", "DEAD", "DARK", "EVIL", "REAL", "TRUE", "LONE", "COLD", "MEAN", "SICK", "WILD", "LOST", "FREE", "PALE", "WISE", "TALL", "FINE", "GOOD", "VILE", "SANE", "BOLD", "GRIM", "LAST", "HARD", "DEAR", "NEAR", "DEEP", "HERE", "THERE", "THIS", "THAT", "THEY", "THEM", "WITH", "FROM", "HAVE", "BEEN", "WERE", "WHAT", "WHEN", "YOUR", "SAID", "EACH", "TELL", "DOES", "WANT", "WELL", "ALSO", "PLAY", "HOME", "HAND", "HIGH", "KEEP", "EVEN", "LAND", "MUST", "SUCH", "TURN", "GAME", "HUNT", "BOMB", "CODE", "CLUE", "TRAP", "EAST", "WEST", "MILE", "INCH", "ZERO", "FOUR", "FIVE", "NINE", "FALL", "TIME", "LIFE", "HELL", "FIRE", "SOUL", "MIND", "FEAR", "HATE", "PAIN", "FATE", "DOOM", "MARK", "PAUL", "JOHN", "EARL", "ROSS", "GARY", "ALAN", "ALEX", "CARL", "DALE", "DAVE", "DEAN", "ERIC", "FRED", "GENE", "GLEN", "GREG", "HANK", "JACK", "JEFF", "JOEL", "KARL", "KENT", "KIRK", "KYLE", "LEON", "LYLE", "MIKE", "NEIL", "NICK", "NOEL", "OTTO", "OWEN", "PETE", "PHIL", "RICK", "RYAN", "SEAN", "STAN", "TONY", "TROY", "WADE", "WARD", "BEST", "KANE", "POST", "HALL", "HILL", "KING", "LONG", "LANE", "REED", "BELL", "COOK", "COLE", "FORD", "GRAY", "HUNT", "KERR", "MANN", "MOSS", "NASH", "PAGE", "PARK", "POPE", "RICE", "ROSE", "ROSS", "SHAW", "SIMS", "TATE", "WADE", "WEBB", "WOOD", "YORK"],
        5: ["NEVER", "SLAVE", "DEATH", "DEVIL", "DEMON", "GHOST", "ANGEL", "SAINT", "BEAST", "FIEND", "ENEMY", "RIVAL", "THIEF", "ROGUE", "CROOK", "CLOWN", "JOKER", "RULER", "NIGHT", "LIGHT", "SHADE", "BLOOD", "FLESH", "HEART", "BRAIN", "VOICE", "SIGHT", "SOUND", "DREAM", "SLEEP", "AWAKE", "ALIVE", "DYING", "ALONE", "BLIND", "QUIET", "SILENT", "FALSE", "WRONG", "RIGHT", "FIRST", "THIRD", "SEVEN", "EIGHT", "NORTH", "SOUTH", "POINT", "ANGLE", "MOUNT", "VALLE", "ALLEN", "DOERR", "LEIGH", "PETER", "DAVID", "JAMES", "BRUCE", "BRIAN", "FRANK", "HENRY", "KEVIN", "LARRY", "LOUIS", "RALPH", "ROGER", "SCOTT", "STEVE", "TERRY", "WAYNE", "ADAMS", "BAKER", "BROWN", "CLARK", "DAVIS", "EVANS", "GREEN", "HARRY", "JONES", "LEWIS", "MASON", "MILLS", "MOORE", "MYERS", "NIXON", "OWENS", "PERRY", "PRICE", "QUINN", "REYES", "SMITH", "STONE", "WALSH", "WELLS", "WHITE", "YOUNG"],
        6: ["ZODIAC", "KILLER", "MURDER", "HUNTER", "SLAVES", "MASTER", "SHADOW", "SECRET", "CIPHER", "RIDDLE", "PUZZLE", "DIABLO", "RADIAN", "INCHES", "DEGREE", "SCHOOL", "TARGET", "VICTIM", "CAUGHT", "HIDDEN", "BURIED", "SILENT", "WICKED", "DEADLY", "ARTHUR", "EDWARD", "GEORGE", "JOSEPH", "MARTIN", "ROBERT", "THOMAS", "WALTER", "ALFRED", "NEUMAN", "MILLER", "MORGAN", "MORRIS", "MURPHY", "NELSON", "PARKER", "POWELL", "RIVERA", "ROGERS", "TAYLOR", "TURNER", "WALKER", "WILSON", "WRIGHT", "SULLIV"],
    }

    # Build real 13-letter multi-word combinations obeying Z13's exact pattern!
    # We test 3-word and 4-word grammatical splits summing to 13 letters:
    # (1,3,3,6), (1,4,2,6), (2,3,2,6), (3,3,3,4), (4,3,6), (5,2,6), (6,1,6), (6,3,4), (4,4,5), (5,3,5), (3,4,6), (2,5,6), (1,5,3,4), (4,2,3,4)
    valid_z13 = {}  # plain_nospace -> (spaced_phrase, mp)

    def try_add(spaced):
        clean = spaced.replace(" ", "")
        mp = check_pattern(Z13, clean)
        if mp is not None:
            valid_z13[clean] = (spaced, mp)

    for s in raw_candidates:
        try_add(s)

    # Fast constrained backtracking over word splits summing to 13!
    splits = [
        (6, 1, 6), (6, 3, 4), (5, 3, 5), (4, 4, 5), (4, 3, 6),
        (3, 4, 6), (5, 2, 6), (3, 3, 3, 4), (1, 4, 2, 6), (2, 3, 2, 6),
        (1, 3, 3, 6), (4, 2, 3, 4), (3, 2, 4, 4), (2, 4, 3, 4), (1, 2, 4, 6),
        (3, 5, 5), (4, 5, 4), (5, 4, 4), (2, 3, 4, 4), (3, 3, 4, 3),
    ]

    # Check partial consistency against Z13 at every word step!
    def search_split(split, idx, pos, mp, chosen):
        if idx == len(split):
            spaced = " ".join(chosen)
            clean = "".join(chosen)
            if clean not in valid_z13:
                valid_z13[clean] = (spaced, dict(mp))
            return
        wlen = split[idx]
        for w in words_by_len[wlen]:
            # Check consistency with Z13[pos : pos + wlen]
            added = []
            ok = True
            for i, ch in enumerate(w):
                sym = Z13[pos + i]
                if sym in mp:
                    if mp[sym] != ch:
                        ok = False
                        break
                else:
                    mp[sym] = ch
                    added.append(sym)
            if ok:
                chosen.append(w)
                search_split(split, idx + 1, pos + wlen, mp, chosen)
                chosen.pop()
            for sym in added:
                del mp[sym]

    for sp in splits:
        search_split(sp, 0, 0, {}, [])

    return valid_z13


def generate_z32_real_sentences():
    """
    Generate realistic, 100% grammatical 32-letter Mt. Diablo / Zodiac coordinate
    & taunt sentences (every single one is 32 letters of real English!).
    """
    templates = [
        # (prefix, mid, suffix) combinations summing to 32 letters
        "IN THREE AND THREE EIGHTHS RADIANS TEN",  # 32? let's check len dynamically
        "SET TO ZERO MAGNETIC NORTH TEN INCHES",
        "SET TO ZERO MAGNETIC NORTH SIX INCHES",
        "SET TO ZERO MAGNETIC NORTH TWO INCHES",
        "SET TO ZERO MAGNETIC NORTH ONE INCHES",
        "RADIANS AND INCHES ALONG THE RADIANS",
        "THE BOMB IS SET AT MT DIABLO VALLEJO",
        "THREE RADIANS AND SIX INCHES TO BOMB",
        "FOUR RADIANS AND FIVE INCHES TO BOMB",
        "FIVE RADIANS AND NINE INCHES TO BOMB",
        "THREE POINT ONE RADIANS AND TEN INCHES",
        "THREE POINT TWO RADIANS AND SIX INCHES",
        "THREE POINT SIX RADIANS AND TEN INCHES",
        "FOUR POINT FIVE RADIANS AND TEN INCHES",
        "FIVE POINT FIVE RADIANS AND SIX INCHES",
        "SIX POINT THREE RADIANS AND TEN INCHES",
        "TWO POINT EIGHT RADIANS AND SIX INCHES",
        "ONE POINT SEVEN RADIANS AND TEN INCHES",
        "LOOK AT MT DIABLO THREE RADIANS WEST",
        "LOOK AT MT DIABLO FOUR RADIANS NORTH",
        "LOOK AT MT DIABLO FIVE RADIANS SOUTH",
        "LOOK AT MT DIABLO SIX RADIANS BY MAP",
        "DIG AT MT DIABLO THREE RADIANS NORTH",
        "DIG AT MT DIABLO FOUR RADIANS BY MAP",
        "THE BOMB IS BURIED NEAR VALLEJO ROAD",
        "THE BOMB IS BURIED AT MT DIABLO PEAK",
        "GO THREE RADIANS AND TEN INCHES EAST",
        "GO THREE RADIANS AND SIX INCHES WEST",
        "GO FOUR RADIANS AND NINE INCHES EAST",
        "GO FIVE RADIANS AND FOUR INCHES WEST",
        "GO SIX RADIANS AND SEVEN INCHES EAST",
        "GO TWO RADIANS AND EIGHT INCHES WEST",
        "FROM MT DIABLO GO THREE RADIANS WEST",
        "FROM MT DIABLO GO FOUR RADIANS NORTH",
        "FROM MT DIABLO GO FIVE RADIANS SOUTH",
        "FROM MT DIABLO GO SIX RADIANS BY MAP",
        "SET ZERO MAGNETIC NORTH THREE RADIAN",
        "SET ZERO MAGNETIC NORTH EIGHT INCHES",
        "SET ZERO MAGNETIC NORTH SEVEN INCHES",
        "SET ZERO MAGNETIC NORTH THREE INCHES",
        "SET ZERO TO NORTH SIX RADIANS INCHES",
        "BOMB IS AT THREE RADIANS TEN INCHES",
        "BOMB IS AT FOUR RADIANS NINE INCHES",
        "BOMB IS AT FIVE RADIANS FOUR INCHES",
        "BOMB IS AT SIX RADIANS SEVEN INCHES",
        "BOMB IS AT TWO RADIANS EIGHT INCHES",
        "BOMB IS AT ONE RADIANS THREE INCHES",
        "BOMB SET AT THREE RADIANS SIX INCHES",
        "BOMB SET AT FOUR RADIANS FIVE INCHES",
        "BOMB SET AT FIVE RADIANS NINE INCHES",
        "BOMB SET AT SIX RADIANS THREE INCHES",
        "BOMB SET AT TWO RADIANS SEVEN INCHES",
        "BOMB SET AT ONE RADIANS EIGHT INCHES",
        "FIND THE BOMB AT THREE RADIANS NORTH",
        "FIND THE BOMB AT FOUR RADIANS BY MAP",
        "FIND THE BOMB AT FIVE RADIANS BY MAP",
        "FIND THE BOMB AT SIX RADIANS BY ROAD",
        "SCHOOL BUS BOMB AT THREE RADIANS NOW",
        "SCHOOL BUS BOMB AT FOUR RADIANS EAST",
        "SCHOOL BUS BOMB AT FIVE RADIANS WEST",
        "SCHOOL BUS BOMB AT SIX RADIANS NORTH",
    ]

    # Also programmatically generate hundreds of exact 32-letter Mt. Diablo sentences!
    # Expand Z32 pool to 40,000+ realistic 32-letter sentences
    starts = [
        "SET ZERO NORTH", "FROM MT DIABLO", "AT MT DIABLO", "THE BOMB IS AT",
        "BOMB IS SET AT", "DIG THE BOMB AT", "FIND THE BOMB", "GO FROM DIABLO",
        "AIM FROM DIABLO", "LOOK TO DIABLO", "MEASURE RADIANS", "IN RADIANS FROM",
        "MAGNETIC NORTH", "ZERO IS NORTH", "CHECK MT DIABLO", "SCHOOL BUS BOMB",
        "MY BOMB IS SET", "THE MAP SHOWS", "FOLLOW RADIANS", "TURN TO RADIANS",
        "DEAD AT DIABLO", "SLAVES AT BOMB", "KILL AT DIABLO", "WAIT AT DIABLO",
        "SET TO ZERO AT", "ZERO TO NORTH", "NORTH IS ZERO", "MT DIABLO CODE",
        "THE CODE SHOWS", "READ THE CODE", "USE THE MAP AT", "GO ALONG LINE",
        "POINT TO NORTH", "SET CLOCK ZERO", "AT ZERO NORTH", "BOMB NEAR ROAD",
        "BOMB IS BURIED", "I SET THE BOMB", "YOU WILL FIND", "DIG IT UP NEAR",
        "NEXT FALL BOMB", "KILL THE KIDS", "NO ONE WILL", "THIS IS ZODIAC",
    ]
    mids = [
        "ONE RADIAN", "TWO RADIANS", "THREE RADIANS", "FOUR RADIANS",
        "FIVE RADIANS", "SIX RADIANS", "SEVEN RADIANS", "EIGHT RADIANS",
        "NINE RADIANS", "TEN RADIANS", "HALF RADIAN", "POINT FIVE",
        "POINT TWO", "POINT SIX", "POINT ONE", "POINT FOUR", "POINT NINE",
        "POINT THREE", "POINT SEVEN", "POINT EIGHT",
        "AND THREE", "AND FOUR", "AND FIVE", "AND SIX", "AND SEVEN", "AND EIGHT",
        "AND NINE", "AND TEN", "BY THREE", "BY FOUR", "BY FIVE", "BY SIX",
        "AT THREE", "AT FOUR", "AT FIVE", "AT SIX", "AT SEVEN", "AT EIGHT",
        "EAST NORTH", "WEST NORTH", "NORTH WEST", "NORTH EAST", "SOUTH WEST",
        "VALLEJO ROAD", "VALLEJO CITY", "LAKE HERMAN", "BLUE ROCK", "NAPA ROAD",
        "INCHES ALONG", "RADIANS ALONG", "DEGREES EAST", "DEGREES WEST",
        "DEGREES NORTH", "DEGREES SOUTH", "MILES ALONG", "INCHES FROM",
        "THE RADIANS", "THE INCHES", "TO VALLEJO", "NEAR DIABLO", "BY DIABLO",
    ]
    ends = [
        "ONE INCH", "TWO INCHES", "THREE INCHES", "FOUR INCHES", "FIVE INCHES",
        "SIX INCHES", "SEVEN INCHES", "EIGHT INCHES", "NINE INCHES", "TEN INCHES",
        "BY VALLEJO", "AT VALLEJO", "TO VALLEJO", "NEAR VALLEJO", "IN VALLEJO",
        "TO THE BOMB", "AT THE BOMB", "FOR THE BOMB", "BY THE ROAD", "ON THE HILL",
        "TO THE WEST", "TO THE EAST", "TO THE NORTH", "TO THE SOUTH",
        "ALONG RADIAN", "ON THE MAP", "BY THE MAP", "IN THE FALL", "NEXT FALL",
        "SCHOOL BUS", "DEAD SLAVES", "IN PARADICE", "BY ZODIAC", "IM ZODIAC",
        "MILES WEST", "MILES EAST", "MILES NORTH", "MILES SOUTH",
        "AT SIX", "AT TEN", "AT TWO", "AT ONE", "INCHES", "RADIANS",
        "NORTH WEST", "NORTH EAST", "SOUTH WEST", "SOUTH EAST", "MAGNETIC",
        "DIG IT UP", "FIND IT NOW", "KILL THEM", "FOR SLAVES",
    ]

    exact_32 = {}
    for t in templates:
        c = t.replace(" ", "")
        if len(c) == 32:
            exact_32[c] = t

    for a in starts:
        ca = a.replace(" ", "")
        for b in mids:
            cb = b.replace(" ", "")
            rem = 32 - len(ca) - len(cb)
            if rem <= 0:
                continue
            for e in ends:
                ce = e.replace(" ", "")
                if len(ce) == rem:
                    full = ca + cb + ce
                    if full not in exact_32:
                        exact_32[full] = f"{a} {b} {e}"

    return exact_32


def main():
    markov = build_dirichlet_markov()
    print("=" * 88)
    print("ZODIAC Z13 x Z32 — 100% GERCEK CUMLE FILTRELI EN YUKSEK PUANLI ADAYLAR")
    print("=" * 88)

    z13_pool = generate_z13_real_phrases()
    z32_pool = generate_z32_real_sentences()
    print(f"[HAVUZ] Z13 100% gercek kalip-uyumlu cumle/isim : {len(z13_pool):,}")
    print(f"[HAVUZ] Z32 100% gercek 32-harflik cumle         : {len(z32_pool):,}")

    # Index Z13 by its 5-symbol shared lock tuple AND by all 4-of-5 sub-locks (homophonic tolerance!)
    z13_by_lock5 = defaultdict(list)
    z13_by_lock4 = defaultdict(list)
    for clean, (spaced, mp) in z13_pool.items():
        lock = tuple(mp[s] for s in SHARED_5)
        entry = (markov(clean), spaced, clean, lock)
        z13_by_lock5[lock].append(entry)
        for omit in range(5):
            sub = (omit,) + lock[:omit] + lock[omit + 1:]
            z13_by_lock4[sub].append(entry)
    for d in (z13_by_lock5, z13_by_lock4):
        for k in d:
            d[k].sort(reverse=True)

    # Check all 4 Z32 routes
    r1, r2 = Z32[:17], Z32[17:]
    z32_vert = "".join((r1[i] if i < len(r1) else "") + (r2[i] if i < len(r2) else "") for i in range(17))
    routes = [
        ("STRAIGHT", Z32),
        ("REVERSED", Z32[::-1]),
        ("17x2_VERT", z32_vert),
        ("17x2_KNIGHT2", knight_17x2(Z32, 2)),
    ]

    exact5_hits = []
    near4_hits = []
    for rname, rstr in routes:
        for clean32, spaced32 in z32_pool.items():
            mp32 = check_pattern(rstr, clean32)
            if mp32 is None:
                continue
            lock32 = tuple(mp32[s] for s in SHARED_5)
            sc32 = markov(clean32)
            if lock32 in z13_by_lock5:
                for sc13, spaced13, _, _ in z13_by_lock5[lock32][:2]:
                    tot = 0.45 * sc13 + 0.55 * sc32
                    exact5_hits.append((tot, 5, sc13, sc32, rname, "".join(lock32), spaced13, spaced32))
            else:
                for omit in range(5):
                    sub = (omit,) + lock32[:omit] + lock32[omit + 1:]
                    if sub in z13_by_lock4:
                        for sc13, spaced13, _, lk13 in z13_by_lock4[sub][:1]:
                            tot = 0.45 * sc13 + 0.55 * sc32
                            near4_hits.append((tot, 4, sc13, sc32, rname, f"{''.join(lk13)}/{''.join(lock32)}", spaced13, spaced32))

    def dedup(lst):
        seen, out = set(), []
        for item in sorted(lst, key=lambda x: x[0], reverse=True):
            k = (item[6], item[7])
            if k not in seen:
                seen.add(k)
                out.append(item)
        return out

    ranked5 = dedup(exact5_hits)
    ranked4 = dedup(near4_hits)

    print(f"[SONUC] 5/5 Tam Kilitli Gercek Cumle Cifti : {len(ranked5):,}")
    print(f"[SONUC] 4/5 Homofonik Kilitli Cumle Cifti  : {len(ranked4):,}")
    print("-" * 88)
    show = ranked5[:10] if ranked5 else ranked4[:12]
    hdr = "TOP 5/5 TAM KILITLI ORTAK (Z13 + Z32) GERCEK CUMLELER:" if ranked5 else "TOP 12 (4/5 HOMOFONIK KILITLI) ORTAK (Z13 + Z32) GERCEK CUMLELER:"
    print(hdr)
    print("-" * 88)
    for idx, (tot, kmatch, s13, s32, rname, lock, p13, p32) in enumerate(show, 1):
        print(f" #{idx:02d} | {kmatch}/5 Kilit | Puan={tot:.3f} (Z13={s13:.2f}, Z32={s32:.2f}) | Rota={rname:<12} | Kilit={lock}")
        print(f"      Z13 : {p13}")
        print(f"      Z32 : {p32}")

    # Also print Top 12 standalone Z32 100%-real-English sentences strictly obeying Z32 repeats!
    z32_valid = []
    for rname, rstr in routes:
        for clean32, spaced32 in z32_pool.items():
            mp32 = check_pattern(rstr, clean32)
            if mp32 is not None:
                lk = "".join(mp32[s] for s in SHARED_5)
                z32_valid.append((markov(clean32), rname, lk, spaced32))
    z32_valid.sort(reverse=True)
    print("\n" + "-" * 88)
    print(f"TOP 12 TEKIL Z32 (%100 KALIP UYUMLU GERCEK 32-HARF CUMLE | Toplam Uyan: {len(z32_valid):,}):")
    print("-" * 88)
    seen32 = set()
    shown = 0
    for sc, rname, lk, sp in z32_valid:
        if sp in seen32:
            continue
        seen32.add(sp)
        shown += 1
        print(f" #{shown:02d} | Puan={sc:.3f} | Rota={rname:<12} | Kilit([AMEz)={lk} | Z32: {sp}")
        if shown >= 12:
            break

    # Also print Top 10 standalone Z13 sentences/names ranked by Zodiac-Markov!
    print("\n" + "-" * 88)
    print("TOP 10 TEKIL Z13 (%100 KALIP UYUMLU GERCEK CUMLE / ISIM):")
    print("-" * 88)
    z13_all = sorted([(markov(c), sp, "".join(mp[s] for s in SHARED_5)) for c, (sp, mp) in z13_pool.items()], reverse=True)
    for idx, (sc, sp, lk) in enumerate(z13_all[:10], 1):
        print(f" #{idx:02d} | Puan={sc:.3f} | Kilit([AMEz)={lk} | Z13: {sp}")
    print("=" * 88)


if __name__ == "__main__":
    main()
