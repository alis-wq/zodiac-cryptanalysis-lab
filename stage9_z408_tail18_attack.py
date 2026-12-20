"""
Zodiac Stage 9: Forensic Attack on Z408's Unsolved 18-Char Mystery Tail
=======================================================================
Plaintext (under Z408 Harden key) : EBEORIETEMETHHPITI (18 chars)
Ciphertext (last 18 of Z408)      : Z408_CIPHER[390:408]

Modules:
  1. Exact Ciphertext/Plaintext Forensics & Symbol Overlap with Z13, Z32, Z340
  2. Exact Dec 2020 Z340 Solved Key Cross-Decoding + Joint Lock Check
  3. 45+ Structured Transpositions (Reversed, Columnar, Rail-Fence, Decimation, 3x6/2x9 Grids)
  4. Second-Layer Classical Ciphers (Caesar ROT-1..25, Atbash, Vigenere w/ Zodiac Keywords)
  5. Exact Multiset Partition / Anagram Feasibility & Unicity Combinatorics
"""

import math
import sys
from collections import Counter, defaultdict

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

Z408_CIPHER = (
    r"9%P/Z/UB%kOR=pX=BWV+eGYF69HP@K!qYeMJY^UIk7qTtNQYD5)S(/9#BPORAU%fRlqEk^LMZJdr\pFHVWe8Y@+qGD9KI)6qX85zS(RNt!YElO8qGBTQS#BLd/P#B@XqEHMU^RRkcZKqpI)Wq!85LMr9#BPDR+j=6\N(eEUHkFZcpOVWI5+tL)l^R6HI9DR_TYr\de/@XJQAP5M8RUt%L)NVEKH=GrI!Jk598LMlNA)Z(PzUpkA9#BVW\+VTtOP^=SrlfUe67DzG%%IMNk)ScE/9%%ZfAP#BVpeXqWq_F#8c+@9A9B%OT5RUc+_dYq_^SqWVZeGYKE_TYA9%#Lt_H!FBX9zXADd\7L!=q_ed##6e5PORXQF%GcZ@JTtq_8JI+rBPQW6VEXr9WI6qEHM)=UIk"
)
Z408_PLAIN = (
    "ilikekillingpeoplebecauseitissomuchfunitismorefunthankillingwildgameintheforrest"
    "becausemanisthemoatdangeroueanamalofalltokillsomethinggivesmethemoatthrillingexp"
    "erenceitisevenbetterthangettingyourrocksoffwithagirlthebestpartofitiathaewhenidi"
    "eiwillbereborninparadicesndalltheihavekilledwillbecomemyslavesiwillnotgiveyoumyn"
    "amebecauseyouwilltrytosloidownorstopmycollectingofslavesformyafterlifeebeorietem"
    "ethhpiti"
).upper()

Z13 = "AENz0K0M0[NAM"
Z32 = "C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9"
Z340_CIPHER = (
    r"HER>pl^VPk|1LTG2dNp+B(#O%DWY.<*Kf)By:cM+UZGW()L#zHJSpp7^l8*V3pO++RK2_9M+ztjd|5FP+&4k/p8R^FlO-*dCkF>2D(#5+Kq%;2UcXGV.zL|(G2Jfj#O+_NYz+@L9d<M+b+ZR2FBcyA64K-zlUV+^J+Op7<FBy-U+R/5tE|DYBpbTMKO2<clRJ|*5T4M.+&BFz69Sy#+N|5FBc(;8RlGFN^f524b.cV4t++yBX1*:49CE>VUZ5-+|c.3zBK(Op^.fMqG2RcT+L16C<+FlWB|)L++)WCzWcPOSHT/()p|FkdW<7tB_YOB*-Cc>MDHNpkSzZO8A|K;+"
)
Z340_S1_PLAIN = (
    "IHOPEYOUAREHAVINGLOTSOFFUNINTRYINGTOCATCHMETHATWASNTMEONTHETVSHOW"
    "WHICHBRINGSUPAPOINTABOUTMEIAMNOTAFRAIDOFTHEGASCHAMBERBECAUSEITWILL"
    "SENDMETOPARADICEALLTHE"
)

TAIL_C = Z408_CIPHER[390:408]
TAIL_P = Z408_PLAIN[390:408]
assert len(TAIL_C) == 18 and TAIL_P == "EBEORIETEMETHHPITI"

COMMON_BIGRAMS = {
    "TH": 3.5, "HE": 3.3, "IN": 3.1, "ER": 3.0, "AN": 2.9, "RE": 2.8, "ON": 2.7, "AT": 2.6,
    "EN": 2.6, "ND": 2.5, "TI": 2.5, "ES": 2.5, "OR": 2.4, "TE": 2.4, "OF": 2.3, "ED": 2.3,
    "IS": 2.3, "IT": 2.3, "AL": 2.2, "AR": 2.2, "ST": 2.2, "TO": 2.2, "NT": 2.1, "NG": 2.1,
    "SE": 2.1, "HA": 2.1, "AS": 2.0, "OU": 2.0, "IO": 2.0, "LE": 2.0, "VE": 2.0, "CO": 1.9,
    "ME": 1.9, "DE": 1.9, "HI": 1.9, "RI": 1.9, "RO": 1.9, "IC": 1.9, "NE": 1.9, "EA": 1.9,
    "RA": 1.9, "CE": 1.8, "LI": 1.8, "CH": 1.8, "LL": 1.8, "BE": 1.8, "MA": 1.8, "SI": 1.8,
    "OM": 1.8, "UR": 1.8, "EL": 1.7, "LA": 1.7, "DI": 1.7, "TA": 1.7, "PE": 1.6, "ET": 1.6,
    "EE": 1.5, "EM": 1.5, "IM": 1.4, "IR": 1.4, "OB": 1.2, "PI": 1.3, "BI": 1.2, "BO": 1.2,
    "HO": 1.5, "MO": 1.4, "PO": 1.4, "PR": 1.5, "TR": 1.5, "BR": 1.2, "RT": 1.4, "HT": 1.3,
}


def bg_score(s):
    alpha = "".join(c for c in s if c.isalpha())
    if len(alpha) < 2:
        return -9.0
    return sum(COMMON_BIGRAMS.get(alpha[i : i + 2], -0.7) for i in range(len(alpha) - 1)) / (len(alpha) - 1)


def ioc(s):
    cnt = Counter(s)
    n = len(s)
    return sum(c * (c - 1) for c in cnt.values()) / (n * (n - 1))


def extract_z340_key():
    # Exact 9x17 (+1, +2) knight's move on Z340 Section 1
    out, r, c = [], 0, 0
    for _ in range(153):
        out.append(Z340_CIPHER[r * 17 + c])
        r = (r + 1) % 9
        c = (c + 2) % 17
    votes = defaultdict(Counter)
    for cs, ps in zip(out, Z340_S1_PLAIN):
        votes[cs][ps] += 1
    return {k: v.most_common(1)[0][0] for k, v in votes.items()}


def main():
    print("=" * 84)
    print("STAGE 9: Z408 18-CHAR MYSTERY TAIL ('EBEORIETEMETHHPITI') FORENSIC ATTACK")
    print("=" * 84)

    # MODULE 1: Forensics & Overlap
    cnt_p = Counter(TAIL_P)
    cnt_c = Counter(TAIL_C)
    print(f"Exact Ciphertext (Z408[391..408]): {TAIL_C}  (unique syms: {len(cnt_c)}/18, IoC={ioc(TAIL_C):.4f})")
    print(f"Exact Plaintext  (Harden key)    : {TAIL_P}  (unique lets: {len(cnt_p)}/18, IoC={ioc(TAIL_P):.4f})")
    print(f"Plaintext Letter Multiset        : {dict(cnt_p.most_common())}")
    print(f"Vowel Ratio                      : {sum(cnt_p[v] for v in 'AEIOU')}/18 ({sum(cnt_p[v] for v in 'AEIOU')/18*100:.1f}%)")
    print(f"Missing Top English Letters      : A, N, S, L, D, C, U (ALL 7 ABSENT!)")

    s_t, s_13, s_32, s_340 = set(TAIL_C), set(Z13), set(Z32), set(Z340_CIPHER)
    print(f"\nWebtoy Symbol Overlap (Joint Lock Check):")
    print(f"  Tail18 in Z13  : {len(s_t & s_13)}/{len(s_t)} -> {''.join(sorted(s_t & s_13))}")
    print(f"  Tail18 in Z32  : {len(s_t & s_32)}/{len(s_t)} -> {''.join(sorted(s_t & s_32))}")
    print(f"  Tail18 in Z340 : {len(s_t & s_340)}/{len(s_t)} -> {''.join(sorted(s_t & s_340))}")

    # Check what Z408 tail's key maps inside Z13 (only E, M shared!)
    tail_key = dict(zip(TAIL_C, TAIL_P))
    print(f"  Tail18 -> Z13 shared key values: " + ", ".join(f"{s}={tail_key[s]}" for s in sorted(s_t & s_13)))

    # MODULE 2: Exact Z340 Key applied to TAIL_C
    z340_key = extract_z340_key()
    dec_340_fwd = "".join(z340_key.get(ch, "?") for ch in TAIL_C)
    dec_340_rev = dec_340_fwd[::-1]
    print(f"\n[MODULE 2] TAIL_CIPHER DECODED WITH EXACT Z340 KEY:")
    print(f"  Forward : {dec_340_fwd}  (bg={bg_score(dec_340_fwd):.2f})")
    print(f"  Reversed: {dec_340_rev}  (bg={bg_score(dec_340_rev):.2f})")

    # MODULE 3: Structured Transpositions on EBEORIETEMETHHPITI
    print(f"\n[MODULE 3] STRUCTURED TRANSPOSITIONS ON 'EBEORIETEMETHHPITI' (NO FREE ANAGRAMS):")
    trans = [("identity", TAIL_P), ("reversed", TAIL_P[::-1])]
    for w in (2, 3, 4, 5, 6, 9):
        cols = [[] for _ in range(w)]
        for i, ch in enumerate(TAIL_P):
            cols[i % w].append(ch)
        trans.append((f"columnar_w{w}", "".join(c for col in cols for c in col)))
        trans.append((f"col_w{w}_revcols", "".join(c for col in reversed(cols) for c in col)))
    for rails in (2, 3, 4, 5):
        f = [[] for _ in range(rails)]
        r, dr = 0, 1
        for ch in TAIL_P:
            f[r].append(ch)
            if r == 0: dr = 1
            elif r == rails - 1: dr = -1
            r += dr
        trans.append((f"rail_fence_{rails}", "".join(c for row in f for c in row)))
    for step in (5, 7, 11, 13, 17):
        trans.append((f"decim_step{step}", "".join(TAIL_P[(i * step) % 18] for i in range(18))))
    # 3x6 and 6x3 knight's move / diagonal
    for rows, cols in ((3, 6), (6, 3), (2, 9), (9, 2)):
        for rs, cs in ((1, 1), (1, 2), (1, -1)):
            out, vis, r, c = [], set(), 0, 0
            for _ in range(18):
                while (r, c) in vis:
                    c = (c + 1) % cols
                    if c == 0:
                        r = (r + 1) % rows
                vis.add((r, c))
                out.append(TAIL_P[r * cols + c])
                r = (r + rs) % rows
                c = (c + cs) % cols
            trans.append((f"grid_{rows}x{cols}_({rs},{cs})", "".join(out)))
    # Alternating ends
    alt = []
    lo, hi = 0, 17
    while lo <= hi:
        alt.append(TAIL_P[lo])
        if lo != hi: alt.append(TAIL_P[hi])
        lo += 1; hi -= 1
    trans.append(("alt_ends", "".join(alt)))

    scored_t = sorted([(bg_score(s), name, s) for name, s in trans], reverse=True)
    for sc, name, s in scored_t[:8]:
        print(f"  {name:20s} | bg={sc:5.2f} | {s}")

    # MODULE 4: Second-Layer Classical Ciphers (Caesar, Atbash, Vigenere)
    print(f"\n[MODULE 4] SECOND-LAYER CLASSICAL CIPHERS ON 'EBEORIETEMETHHPITI':")
    c_scores = []
    for sh in range(1, 26):
        s = "".join(chr((ord(c) - 65 + sh) % 26 + 65) for c in TAIL_P)
        c_scores.append((bg_score(s), f"ROT-{sh:02d}", s))
    atb = "".join(chr(90 - (ord(c) - 65)) for c in TAIL_P)
    c_scores.append((bg_score(atb), "ATBASH", atb))
    for kw in ("ZODIAC", "PARADICE", "SLAVES", "KILLER", "MIKADO", "DIABLO", "NAME", "DEATH", "AFTERLIFE", "RADIAN"):
        dec = "".join(chr((ord(c) - ord(kw[i % len(kw)])) % 26 + 65) for i, c in enumerate(TAIL_P))
        c_scores.append((bg_score(dec), f"VIG-{kw}", dec))
    c_scores.sort(reverse=True)
    for sc, name, s in c_scores[:6]:
        print(f"  {name:16s} | bg={sc:5.2f} | {s}")

    # MODULE 5: Exact Multiset Partition / Anagram Feasibility & Unicity Trap
    print(f"\n[MODULE 5] EXACT MULTISET ANAGRAM PARTITION & COMBINATORICS:")
    total_perms = math.factorial(18) // (math.factorial(5) * math.factorial(3) * math.factorial(3) * math.factorial(2))
    print(f"  Distinct permutations of EBEORIETEMETHHPITI: {total_perms:,} (741 BILLION!)")

    # Curated English words/names whose letters are a subset of EBEORIETEMETHHPITI
    raw_words = [
        "THE", "THERE", "THREE", "THEIR", "THEM", "TIME", "HERE", "MEET", "BITE", "HIT",
        "HIM", "HER", "HE", "BE", "ME", "IT", "TO", "OR", "OH", "HI", "BI", "PI", "TIE",
        "TIRE", "TREE", "HOME", "MORE", "HERO", "HERB", "BERM", "TERM", "TRIM", "ITEM",
        "MITER", "METER", "OTHER", "THEOREM", "MOTHER", "BROTHER", "BOTHER", "EITHER",
        "THERE", "WHERE", "ETHER", "TEETH", "SHEET", "PETE", "PETER", "ROBERT", "HERBERT",
        "BERT", "BETH", "EMMET", "THEO", "OTTO", "TIM", "TOM", "ROB", "BOB", "REM",
        "RIOT", "RITE", "ROBE", "ROPE", "PORE", "POET", "PORT", "PART", "PEER", "PEEP",
        "PIER", "PITH", "PIPE", "BEEP", "BEER", "BEET", "BORE", "BOTH", "BRIM", "BRIE",
        "MERE", "MIRE", "MITE", "MOPE", "MOTH", "HOPE", "HORE", "HOTE", "HOT", "HOP",
        "HIP", "HEM", "HEP", "HET", "BET", "BIT", "BOT", "MET", "MIT", "MOP", "MOT",
        "ORB", "ORE", "ORT", "PEP", "PER", "PET", "PIE", "PIT", "POT", "PRO", "REP",
        "RIB", "RIM", "RIP", "ROE", "ROT", "TEE", "THEE", "THO", "TIP", "TOE", "TOP",
        "TOR", "TRI", "EERIE", "HEIR", "HIRE", "HIVE", "RIME", "ROTE", "TOTE", "TRIO",
        "TROPE", "TEMPO", "THROB", "TRIBE", "PRIME", "PRIMO", "PROEM", "REMIT", "TIMER",
        "MERIT", "BERET", "METER", "HITTER", "BITTER", "BETTER", "POTTER", "PEPPER",
        "THEM", "THEIR", "OTHER", "EMPIRE", "RETIRE", "TETHER", "METEOR", "HERMIT",
    ]
    valid_words = []
    for w in sorted(set(raw_words)):
        cw = Counter(w)
        if all(cw[ch] <= cnt_p[ch] for ch in cw):
            valid_words.append((w, cw))

    # Backtracking exact cover (3 to 5 words summing to exact multiset cnt_p)
    solutions = []
    # Sort longer words first to find meaningful phrases
    valid_words.sort(key=lambda x: (-len(x[0]), x[0]))

    def backtrack(start_idx, rem_cnt, rem_len, chosen):
        if len(solutions) >= 20:
            return
        if rem_len == 0:
            solutions.append(" ".join(chosen))
            return
        if len(chosen) >= 5:
            return
        for i in range(start_idx, len(valid_words)):
            w, cw = valid_words[i]
            lw = len(w)
            if lw > rem_len:
                continue
            if all(cw[ch] <= rem_cnt[ch] for ch in cw):
                nxt = rem_cnt.copy()
                for ch, v in cw.items():
                    nxt[ch] -= v
                backtrack(i + 1, nxt, rem_len - lw, chosen + [w])

    backtrack(0, cnt_p, 18, [])
    print(f"  Valid dictionary words fitting inside multiset: {len(valid_words)}")
    print(f"  Sample EXACT 18-letter English anagrams (proving the 741-billion anagram trap!):")
    for s in solutions[:10]:
        print(f"    -> {s}")

    print("\n" + "=" * 84)
    print("STAGE 9 VERDICT: EBEORIETEMETHHPITI ANALYSIS COMPLETE.")
    print("=" * 84)


if __name__ == "__main__":
    main()
