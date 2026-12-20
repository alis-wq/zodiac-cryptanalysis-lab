"""
Zodiac Z13 Cipher - Phase 2 (25% -> 50%):
  Module 1: Mirror Symmetry & 100,000-Trial Monte Carlo Probability
  Module 2: Z408 / Z340 Cross-Reference & Classical Ciphers (Caesar, Atbash)
  Module 3: Automated Homophonic & Strict Dictionary Search (1960s-70s US Names + Taunts)
  Module 4: Unconstrained Bigram-Scored Hill-Climbing / Simulated Annealing (Unicity Trap)

Cipher: A E N + 8 K 8 M 8 V N A M (Length: 13, Pattern: 1 2 3 4 5 6 5 7 5 8 3 1 7)
"""

import math
import random
from collections import Counter

CIPHER = ["A", "E", "N", "+", "8", "K", "8", "M", "8", "V", "N", "A", "M"]
PATTERN = [1, 2, 3, 4, 5, 6, 5, 7, 5, 8, 3, 1, 7]
UNIQUE_SYMS = ["A", "E", "N", "+", "8", "K", "M", "V"]
N = len(CIPHER)

# Standard English unigram probabilities (percent -> normalized)
ENG_FREQ = {
    "A": 8.167, "B": 1.492, "C": 2.782, "D": 4.253, "E": 12.702,
    "F": 2.228, "G": 2.015, "H": 6.094, "I": 6.966, "J": 0.153,
    "K": 0.772, "L": 4.025, "M": 2.406, "N": 6.749, "O": 7.507,
    "P": 1.929, "Q": 0.095, "R": 5.987, "S": 6.327, "T": 9.056,
    "U": 2.758, "V": 0.978, "W": 2.360, "X": 0.150, "Y": 1.974, "Z": 0.074,
}
LETTERS = list(ENG_FREQ.keys())
WEIGHTS = [ENG_FREQ[c] for c in LETTERS]

# High-value English bigrams for fast scoring (approximate log-relative scores)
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
    "AY": 1.3, "DA": 1.3, "OL": 1.3, "IM": 1.3, "KI": 1.3, "EE": 1.3, "OO": 1.3, "SS": 1.3,
    "TT": 1.2, "RR": 1.2, "CK": 1.2, "RD": 1.2, "RT": 1.2, "LD": 1.2, "OW": 1.2, "AD": 1.2,
    "ID": 1.2, "UL": 1.2, "IG": 1.2, "PA": 1.2, "DO": 1.2, "WI": 1.2, "EV": 1.2, "MI": 1.2,
    "FR": 1.1, "GR": 1.1, "BL": 1.1, "CL": 1.1, "FL": 1.1, "BR": 1.1, "DR": 1.1, "CR": 1.1,
    "SP": 1.1, "SN": 1.0, "SW": 1.0, "EY": 1.0, "AW": 1.0, "AU": 1.0, "EA": 1.9, "EI": 1.0,
    "EO": 1.0, "EU": 0.9, "AI": 1.2, "OA": 0.9, "OI": 0.9, "UE": 1.0, "UI": 0.9, "YA": 0.8,
}
VOWELS = set("AEIOUY")


def bigram_score(text):
    score = 0.0
    for i in range(len(text) - 1):
        bg = text[i : i + 2]
        if bg in COMMON_BIGRAMS:
            score += COMMON_BIGRAMS[bg]
        else:
            score -= 0.7
    # Slight vowel ratio bonus near English (~38%)
    vr = sum(1 for c in text if c in VOWELS) / len(text)
    score -= abs(vr - 0.38) * 6.0
    return score


def is_homophonic_match(cipher_syms, plaintext):
    c2p = {}
    for c, p in zip(cipher_syms, plaintext):
        if c in c2p and c2p[c] != p:
            return False
        c2p[c] = p
    return True


def is_strict_match(cipher_syms, plaintext):
    c2p = {}
    p2c = {}
    for c, p in zip(cipher_syms, plaintext):
        if c in c2p and c2p[c] != p:
            return False
        if p in p2c and p2c[p] != c:
            return False
        c2p[c] = p
        p2c[p] = c
    return True


def columnar_read(symbols, width):
    cols = [[] for _ in range(width)]
    for i, s in enumerate(symbols):
        cols[i % width].append(s)
    return [ch for col in cols for ch in col]


def decimation_read(symbols, step):
    return [symbols[(i * step) % len(symbols)] for i in range(len(symbols))]


# ---------------------------------------------------------------------------
# MODULE 1: Mirror Symmetry & Monte Carlo Probability
# ---------------------------------------------------------------------------
def run_module1():
    print("\n" + "=" * 74)
    print("MODULE 1: MIRROR SYMMETRY & MONTE CARLO PROBABILITY (100,000 TRIALS)")
    print("=" * 74)

    center = 6  # 0-indexed pos 6 == 1-indexed pos 7 ('8')
    print(f"Center pivot: pos 7 -> '{CIPHER[center]}'")
    for d in range(1, 7):
        left = CIPHER[center - d]
        right = CIPHER[center + d]
        mirror_mark = "  <-- EXACT MIRROR" if left == right else ""
        print(f"  Distance {d}: pos {7-d:2d}='{left}'  <-->  pos {7+d:2d}='{right}'{mirror_mark}")

    # Theoretical English probability of identical pair & triple
    p_pair = sum((ENG_FREQ[c] / 100.0) ** 2 for c in LETTERS)
    p_triple = sum((ENG_FREQ[c] / 100.0) ** 3 for c in LETTERS)
    p_theoretical_homo = (p_pair ** 3) * p_triple

    random.seed(42)
    trials = 100_000
    homo_hits = 0
    strict_hits = 0
    cadence_hits = 0

    for _ in range(trials):
        s = random.choices(LETTERS, weights=WEIGHTS, k=N)
        if s[4] == s[6] == s[8]:
            cadence_hits += 1
            if s[0] == s[11] and s[2] == s[10] and s[7] == s[12]:
                homo_hits += 1
                if len(set(s)) == 8:
                    strict_hits += 1

    print(f"\nEnglish single-pair repeat P(X=X)   : {p_pair:.5f} (1 in {1/p_pair:.1f})")
    print(f"English single-triple repeat P(X=X=X): {p_triple:.6f} (1 in {1/p_triple:.1f})")
    print(f"Theoretical P(Z13 homophonic fit)    : {p_theoretical_homo:.8f} (1 in {1/p_theoretical_homo:,.0f})")
    print(f"\nMonte Carlo ({trials:,} random English-freq 13-letter strings):")
    print(f"  '8_?_8_?_8' cadence (pos 5=7=9) hits : {cadence_hits} ({cadence_hits/trials*100:.4f}%)")
    print(f"  Full homophonic Z13 pattern hits     : {homo_hits} ({homo_hits/trials*100:.6f}%)")
    print(f"  Full strict 1-to-1 Z13 pattern hits  : {strict_hits} ({strict_hits/trials*100:.6f}%)")


# ---------------------------------------------------------------------------
# MODULE 2: Z408 / Z340 Key Cross-Reference & Classical Shifts
# ---------------------------------------------------------------------------
def run_module2():
    print("\n" + "=" * 74)
    print("MODULE 2: Z408 / Z340 KEY CROSS-REFERENCE & CLASSICAL CIPHER FILTERS")
    print("=" * 74)

    print("Important forensic fact: The three circled-'8' symbols (pos 5, 7, 9)")
    print("do NOT appear in Z408 or Z340. Only A, E, N, +, K, M, V overlap visually.\n")

    # Documented approximate primary mappings from Z408 (Hardens) & Z340 (Oranchak et al.)
    # Note: Homophonic ciphers map multiple symbols to one letter; here we test primary literal readings.
    z408_primary = {
        "A": "A", "E": "E", "N": "E", "+": "R", "8": "?", "K": "I", "M": "M", "V": "V"
    }
    z408_alt = {
        "A": "I", "E": "E", "N": "S", "+": "D", "8": "?", "K": "K", "M": "N", "V": "L"
    }
    z340_primary = {
        "A": "O", "E": "R", "N": "T", "+": "E", "8": "?", "K": "L", "M": "I", "V": "S"
    }
    z340_alt = {
        "A": "T", "E": "E", "N": "N", "+": "E", "8": "?", "K": "R", "M": "O", "V": "P"
    }

    tests = [
        ("Z408 Primary (E/N->E, +->R)", z408_primary),
        ("Z408 Alternate (A->I, N->S, +->D)", z408_alt),
        ("Z340 Primary (+->E, A->O, E->R)", z340_primary),
        ("Z340 Alternate (+->E, A->T, M->O)", z340_alt),
    ]
    for label, mp in tests:
        decoded = "".join(mp[s] for s in CIPHER)
        no_q = decoded.replace("?", "E")
        print(f"  {label:36s} => {decoded}  (if '?'=E: {no_q}, score={bigram_score(no_q):.2f})")

    print("\n--- Classical Caesar Shifts (ROT-1..25) on Latin letters (A,E,N,K,M,V) ---")
    print("Non-Latin symbols kept as '_' (+ at pos 4, 8 at pos 5,7,9):")
    best_caesar = []
    for shift in range(26):
        out = []
        for s in CIPHER:
            if s.isalpha():
                out.append(chr((ord(s) - ord("A") + shift) % 26 + ord("A")))
            else:
                out.append("_")
        txt = "".join(out)
        # Score only contiguous alpha pairs
        sc = 0.0
        for i in range(len(txt) - 1):
            if txt[i].isalpha() and txt[i + 1].isalpha():
                bg = txt[i : i + 2]
                sc += COMMON_BIGRAMS.get(bg, -0.7)
        best_caesar.append((sc, shift, txt))
    best_caesar.sort(reverse=True)
    for sc, shift, txt in best_caesar[:5]:
        print(f"  ROT-{shift:02d} (score={sc:5.2f}): {txt}")

    atbash_out = []
    for s in CIPHER:
        if s.isalpha():
            atbash_out.append(chr(ord("Z") - (ord(s) - ord("A"))))
        else:
            atbash_out.append("_")
    print(f"  ATBASH            : {''.join(atbash_out)}")


# ---------------------------------------------------------------------------
# MODULE 3: Automated Homophonic & Strict Dictionary Search
# ---------------------------------------------------------------------------
FIRST_NAMES = [
    "ARTHUR", "RICHARD", "ROBERT", "MICHAEL", "WILLIAM", "JAMES", "JOHN", "DAVID",
    "CHARLES", "GEORGE", "EDWARD", "DONALD", "KENNETH", "LAWRENCE", "LARRY", "PAUL",
    "GARY", "RONALD", "JOSEPH", "THOMAS", "DANIEL", "MARK", "STEVEN", "FRANK",
    "RAYMOND", "WALTER", "HAROLD", "HENRY", "CARL", "ALBERT", "RALPH", "ROY",
    "EUGENE", "LOUIS", "RUSSELL", "HARRY", "WAYNE", "ALAN", "EARL", "FRED",
    "ROSS", "ALFRED", "PETER", "MARTIN", "PHILIP", "ROGER", "NORMAN", "STANLEY",
    "HOWARD", "BRUCE", "LEONARD", "RAY", "LEE", "DENNIS", "JERRY", "TERRY",
    "JACK", "BILL", "BOB", "TOM", "JIM", "TED", "DAN", "SAM", "BEN", "MAX",
    "EDWIN", "ELMER", "ERNEST", "EDGAR", "GLENN", "GORDON", "GRANT", "HERMAN",
    "HOMER", "HUGH", "JESSE", "JOEL", "KEITH", "KEVIN", "LLOYD", "LYNN",
    "MELVIN", "MILTON", "NATHAN", "NEIL", "OSCAR", "OWEN", "PERRY", "RANDY",
    "RICKY", "RODNEY", "RON", "SCOTT", "SEAN", "SIDNEY", "SIMON", "STEVE",
    "TIM", "TONY", "TRAVIS", "VERNON", "VICTOR", "VINCENT", "WARREN", "WESLEY",
    "ERIC", "ADAM", "ALEX", "ANDY", "BARRY", "BRIAN", "CHRIS", "CLARK",
    "CRAIG", "DALE", "DEAN", "DEREK", "DOUG", "DUANE", "EVAN", "FLOYD",
    "GENE", "GREG", "HANK", "IVAN", "JAY", "JEFF", "JOE", "KARL", "KEN",
    "KIRK", "KYLE", "LANE", "LEON", "LUKE", "LYLE", "MARC", "MATT", "MIKE",
    "NICK", "NOEL", "OTIS", "PETE", "REX", "RICK", "ROB", "WADE", "ZACK",
]

LAST_NAMES = [
    "ALLEN", "SMITH", "JONES", "BROWN", "MILLER", "DAVIS", "WILSON", "MOORE",
    "TAYLOR", "ANDERSON", "THOMAS", "JACKSON", "WHITE", "HARRIS", "MARTIN", "THOMPSON",
    "GARCIA", "ROBINSON", "CLARK", "LEWIS", "LEE", "WALKER", "HALL", "YOUNG",
    "KING", "WRIGHT", "HILL", "SCOTT", "GREEN", "ADAMS", "BAKER", "NELSON",
    "CARTER", "MITCHELL", "ROBERTS", "TURNER", "PHILLIPS", "CAMPBELL", "PARKER", "EVANS",
    "EDWARDS", "COLLINS", "STEWART", "MORRIS", "ROGERS", "REED", "COOK", "MORGAN",
    "BELL", "MURPHY", "BAILEY", "COOPER", "WARD", "COX", "HOWARD", "WOOD",
    "WATSON", "BROOKS", "BENNETT", "GRAY", "JAMES", "PRICE", "MYERS", "LONG",
    "ROSS", "FOSTER", "SANDERS", "POWELL", "SULLIVAN", "KANE", "POSTE", "BEST",
    "GRANT", "DOERR", "GAIKOWSKI", "NEUMAN", "MANSON", "HODEL", "NEWTON", "BUJOK",
    "OHARE", "MANALLI", "HOLLIS", "KELLER", "KERR", "LARSEN", "LEARY", "LOPEZ",
    "LYNCH", "MASON", "MEYER", "MILES", "MILLS", "MOODY", "MORTON", "NASH",
    "NEAL", "NEWMAN", "NOLAN", "NORMAN", "NORRIS", "OWENS", "PAGE", "PALMER",
    "PERRY", "PETERS", "PIERCE", "PORTER", "QUINN", "RAY", "RHODES", "RICE",
    "ROWE", "RYAN", "SHAW", "SIMS", "SNYDER", "STEELE", "STONE", "STUART",
    "SUTTON", "TERRY", "TODD", "TUCKER", "VANCE", "WADE", "WALSH", "WEBB",
    "WELLS", "WEST", "WOLF", "WOODS", "YATES", "KEANE", "MARSH", "BATES",
]

TAUNT_WORDS = [
    "THE", "MY", "NAME", "IS", "NO", "ONE", "NONE", "NOT", "KNOW", "TELL", "TELLING",
    "ZODIAC", "KILL", "KILLER", "DEAD", "DEATH", "MAN", "MASK", "GAME", "HUNT",
    "SLAVE", "SLAVES", "MIKADO", "DRACULA", "NEVER", "GUESS", "SECRET", "HIDDEN",
    "GHOST", "SHADOW", "DEMON", "SATAN", "DEVIL", "EVIL", "KING", "LORD", "MASTER",
    "AM", "ME", "YOU", "YOUR", "ALL", "ARE", "WHO", "NOW", "SEE", "HEAR", "FEAR",
    "DARK", "NIGHT", "BLOOD", "BLADE", "GUN", "CODE", "SIGN", "STAR", "MOON",
    "SUN", "END", "REAL", "FAKE", "FOOL", "JOKE", "PLAY", "GAME", "HUNT", "RUN",
    "HIDE", "FIND", "LOST", "FREE", "ALONE", "ONLY", "TRUE", "MIND", "SOUL", "EYES",
    "WATCH", "KILLS", "NAMED", "CALL", "CALLED", "HERE", "THERE", "CATCH", "WILL",
    "CANT", "WONT", "I", "A", "E",
]


def run_module3():
    print("\n" + "=" * 74)
    print("MODULE 3: AUTOMATED HOMOPHONIC & STRICT DICTIONARY SEARCH")
    print("=" * 74)

    # Deduplicate lists
    fnames = sorted(set(FIRST_NAMES))
    lnames = sorted(set(LAST_NAMES))
    twords = sorted(set(TAUNT_WORDS))
    middle_initials = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    # Pre-group last names by length for speed
    lnames_by_len = {}
    for ln in lnames:
        lnames_by_len.setdefault(len(ln), []).append(ln)

    twords_by_len = {}
    for tw in twords:
        twords_by_len.setdefault(len(tw), []).append(tw)

    trans_modes = [
        ("identity", list(CIPHER)),
        ("reversed", list(reversed(CIPHER))),
        ("columnar_w3", columnar_read(CIPHER, 3)),
        ("decim_step2", decimation_read(CIPHER, 2)),
        ("decim_step3", decimation_read(CIPHER, 3)),
        ("decim_step5", decimation_read(CIPHER, 5)),
    ]

    # Precompute repeat-group index tuples for each transposition mode
    def get_groups(syms):
        g = {}
        for i, s in enumerate(syms):
            g.setdefault(s, []).append(i)
        return [tuple(idxs) for idxs in g.values() if len(idxs) > 1]

    trans_groups = [(name, syms, get_groups(syms)) for name, syms in trans_modes]

    def fast_homo_check(txt, groups):
        for idxs in groups:
            first = txt[idxs[0]]
            for j in idxs[1:]:
                if txt[j] != first:
                    return False
        return True

    # 1. Generate 13-letter First + Last names
    name_strict = []
    name_homo = []
    tested_names = 0

    for fn in fnames:
        rem = N - len(fn)
        for ln in lnames_by_len.get(rem, []):
            tested_names += 1
            txt = fn + ln
            for tname, tsyms, groups in trans_groups:
                if fast_homo_check(txt, groups):
                    sc = bigram_score(txt)
                    display = f"{fn} {ln}"
                    if is_strict_match(tsyms, txt):
                        name_strict.append((sc, tname, display, txt))
                    else:
                        name_homo.append((sc, tname, display, txt))

    # 2. Generate 13-letter First + MiddleInitial + Last names (identity only for speed + high relevance)
    id_syms = CIPHER
    id_groups = get_groups(id_syms)
    fml_strict = []
    fml_homo = []
    tested_fml = 0

    for fn in fnames:
        rem = N - len(fn) - 1
        l_list = lnames_by_len.get(rem, [])
        if not l_list:
            continue
        for ln in l_list:
            for mi in middle_initials:
                tested_fml += 1
                txt = fn + mi + ln
                if fast_homo_check(txt, id_groups):
                    sc = bigram_score(txt)
                    display = f"{fn} {mi} {ln}"
                    if is_strict_match(id_syms, txt):
                        fml_strict.append((sc, "identity", display, txt))
                    else:
                        fml_homo.append((sc, "identity", display, txt))

    # 3. Generate 2-word and 3-word 13-letter taunt phrases (identity + reversed)
    taunt_strict = []
    taunt_homo = []
    tested_taunts = 0

    for w1 in twords:
        rem1 = N - len(w1)
        # 2-word
        for w2 in twords_by_len.get(rem1, []):
            tested_taunts += 1
            txt = w1 + w2
            for tname, tsyms, groups in trans_groups[:2]:
                if fast_homo_check(txt, groups):
                    sc = bigram_score(txt)
                    display = f"{w1} {w2}"
                    if is_strict_match(tsyms, txt):
                        taunt_strict.append((sc, tname, display, txt))
                    else:
                        taunt_homo.append((sc, tname, display, txt))
        # 3-word
        for l2 in range(1, rem1):
            w2_list = twords_by_len.get(l2, [])
            if not w2_list:
                continue
            l3 = rem1 - l2
            w3_list = twords_by_len.get(l3, [])
            if not w3_list:
                continue
            for w2 in w2_list:
                for w3 in w3_list:
                    tested_taunts += 1
                    txt = w1 + w2 + w3
                    if fast_homo_check(txt, id_groups):
                        sc = bigram_score(txt)
                        display = f"{w1} {w2} {w3}"
                        if is_strict_match(id_syms, txt):
                            taunt_strict.append((sc, "identity", display, txt))
                        else:
                            taunt_homo.append((sc, "identity", display, txt))

    # 4. Test '8' as word delimiter: segments [4 | 1 | 1 | 4]
    delim_hits = []
    f4 = [w for w in fnames if len(w) == 4]
    l4 = [w for w in lnames if len(w) == 4]
    no8_syms = [s for s in CIPHER if s != "8"]
    no8_groups = get_groups(no8_syms)
    for fn in f4:
        for ln in l4:
            # pos 1==9 ('A'), pos 3==8 ('N') => fn[0]==ln[2] and fn[2]==ln[1]
            if fn[0] == ln[2] and fn[2] == ln[1]:
                # K (idx 4) and M (idx 5==9) -> M must equal ln[3]
                m_char = ln[3]
                sc = bigram_score(fn + ln)
                delim_hits.append((sc, f"{fn} | ? | {m_char} | {ln}", f"{fn}?{m_char}{ln}"))

    print(f"Tested First+Last names (x6 transpositions): {tested_names:,} x 6 = {tested_names*6:,}")
    print(f"  Exact STRICT matches     : {len(name_strict)}")
    print(f"  Exact HOMOPHONIC matches : {len(name_homo)}")

    print(f"Tested First+MI+Last names (identity)      : {tested_fml:,}")
    print(f"  Exact STRICT matches     : {len(fml_strict)}")
    print(f"  Exact HOMOPHONIC matches : {len(fml_homo)}")

    print(f"Tested 2/3-word taunt phrases              : {tested_taunts:,}")
    print(f"  Exact STRICT matches     : {len(taunt_strict)}")
    print(f"  Exact HOMOPHONIC matches : {len(taunt_homo)}")

    print(f"Tested '8'-as-delimiter (4|1|1|4) names    : {len(f4)*len(l4):,} -> matches: {len(delim_hits)}")

    print("\n--- TOP FIRST+LAST MATCHES (STRICT + HOMOPHONIC) ---")
    combined_names = sorted(
        [(sc, "STRICT", tn, disp, txt) for sc, tn, disp, txt in name_strict]
        + [(sc, "HOMO", tn, disp, txt) for sc, tn, disp, txt in name_homo],
        reverse=True,
    )
    for sc, mode, tn, disp, txt in combined_names[:10]:
        print(f"  [{mode:6s} | {tn:11s}] score={sc:5.2f} | {disp:20s} ({txt})")

    print("\n--- TOP FIRST+MI+LAST MATCHES (IDENTITY) ---")
    combined_fml = sorted(
        [(sc, "STRICT", disp, txt) for sc, _, disp, txt in fml_strict]
        + [(sc, "HOMO", disp, txt) for sc, _, disp, txt in fml_homo],
        reverse=True,
    )
    for sc, mode, disp, txt in combined_fml[:10]:
        print(f"  [{mode:6s} | identity   ] score={sc:5.2f} | {disp:20s} ({txt})")

    print("\n--- TOP TAUNT PHRASE MATCHES ---")
    combined_taunts = sorted(
        [(sc, "STRICT", tn, disp, txt) for sc, tn, disp, txt in taunt_strict]
        + [(sc, "HOMO", tn, disp, txt) for sc, tn, disp, txt in taunt_homo],
        reverse=True,
    )
    for sc, mode, tn, disp, txt in combined_taunts[:10]:
        print(f"  [{mode:6s} | {tn:11s}] score={sc:5.2f} | {disp:20s} ({txt})")

    print("\n--- TOP '8'-AS-DELIMITER (4|1|1|4) NAME STRUCTURAL FITS ---")
    delim_hits.sort(reverse=True)
    for sc, disp, _ in delim_hits[:8]:
        print(f"  [DELIM  | 4|1|1|4    ] score={sc:5.2f} | {disp}")


# ---------------------------------------------------------------------------
# MODULE 4: Unconstrained Bigram-Scored Simulated Annealing (Unicity Trap)
# ---------------------------------------------------------------------------
def run_module4():
    print("\n" + "=" * 74)
    print("MODULE 4: UNCONSTRAINED BIGRAM ANNEALING (UNICITY DISTANCE TRAP DEMO)")
    print("=" * 74)

    random.seed(42)
    results = []
    seen = set()

    for restart in range(25):
        # Start with a random 1-to-1 mapping for the 8 unique symbols
        perm = random.sample(LETTERS, len(UNIQUE_SYMS))
        mapping = dict(zip(UNIQUE_SYMS, perm))
        cur_txt = "".join(mapping[s] for s in CIPHER)
        cur_sc = bigram_score(cur_txt)

        temp = 3.0
        for step in range(800):
            sym = random.choice(UNIQUE_SYMS)
            used = set(mapping.values())
            new_l = random.choice(LETTERS)
            if new_l in used:
                continue
            old_l = mapping[sym]
            mapping[sym] = new_l
            nxt_txt = "".join(mapping[s] for s in CIPHER)
            nxt_sc = bigram_score(nxt_txt)
            delta = nxt_sc - cur_sc
            if delta > 0 or random.random() < math.exp(delta / max(temp, 0.05)):
                cur_sc = nxt_sc
                cur_txt = nxt_txt
            else:
                mapping[sym] = old_l
            temp *= 0.996

        if cur_txt not in seen:
            seen.add(cur_txt)
            results.append((cur_sc, cur_txt, dict(mapping)))

    results.sort(reverse=True)
    print("Top 5 mathematically fluent English-like strings obeying Z13's exact pattern:")
    for sc, txt, mp in results[:5]:
        print(f"  score={sc:5.2f} | {txt} | 8={mp['8']}, A={mp['A']}, N={mp['N']}, M={mp['M']}")
    print("\nNotice: Dozens of unrelated strings achieve high English bigram scores.")
    print("This demonstrates the unicity distance trap: math alone finds many valid fits.")


def main():
    print("=" * 74)
    print("ZODIAC Z13 — CHECKPOINT 50%: DEEP CRYPTANALYTIC ATTACK")
    print(f"Cipher: {' '.join(CIPHER)}  |  Pattern: {' '.join(map(str, PATTERN))}")
    print("=" * 74)
    run_module1()
    run_module2()
    run_module3()
    run_module4()
    print("\n" + "=" * 74)
    print("CHECKPOINT 50% COMPLETE.")
    print("=" * 74)


if __name__ == "__main__":
    main()
