"""
Zodiac Z13 Cipher - Phase 1: Structural, Statistical & Trial-and-Error Analysis
Cipher: A E N + 8 K 8 M 8 V N A M (Length: 13, Pattern: 1 2 3 4 5 6 5 7 5 8 3 1 7)
Checkpoint: 0% -> 25%
"""

import math
from collections import Counter

CIPHER = ["A", "E", "N", "+", "8", "K", "8", "M", "8", "V", "N", "A", "M"]
PATTERN = [1, 2, 3, 4, 5, 6, 5, 7, 5, 8, 3, 1, 7]
N = len(CIPHER)


def verify_pattern(symbols):
    mapping = {}
    nxt = 1
    out = []
    for s in symbols:
        if s not in mapping:
            mapping[s] = nxt
            nxt += 1
        out.append(mapping[s])
    return out


def index_of_coincidence(symbols):
    counts = Counter(symbols)
    n = len(symbols)
    if n < 2:
        return 0.0
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def shannon_entropy(symbols):
    counts = Counter(symbols)
    n = len(symbols)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())


def repeat_groups(symbols):
    groups = {}
    for idx, s in enumerate(symbols):
        groups.setdefault(s, []).append(idx)
    return {s: idxs for s, idxs in groups.items() if len(idxs) > 1}


def eval_candidate(cipher_syms, plaintext):
    """
    Evaluates a plaintext of length 13 against cipher_syms.
    Returns dict with:
      - strict: True if c[i]==c[j] <=> p[i]==p[j]
      - homophonic: True if c[i]==c[j] => p[i]==p[j] (same symbol -> same letter)
      - satisfied_groups: count of repeat groups satisfied / total repeat groups
      - group_details: list of (symbol, [1-based pos], [letters], ok)
      - mismatches: number of positions that break homophonic consistency
    """
    groups = repeat_groups(cipher_syms)
    c2p = {}
    p2c = {}
    strict = True
    homophonic = True

    for c, p in zip(cipher_syms, plaintext):
        if c in c2p and c2p[c] != p:
            homophonic = False
            strict = False
        c2p[c] = p
        if p in p2c and p2c[p] != c:
            strict = False
        p2c[p] = c

    satisfied = 0
    details = []
    mismatches = 0
    for s, idxs in groups.items():
        letters = [plaintext[i] for i in idxs]
        ok = len(set(letters)) == 1
        if ok:
            satisfied += 1
        else:
            most_common = Counter(letters).most_common(1)[0][1]
            mismatches += len(letters) - most_common
        details.append((s, [i + 1 for i in idxs], letters, ok))

    return {
        "strict": strict,
        "homophonic": homophonic,
        "satisfied": satisfied,
        "total_groups": len(groups),
        "details": details,
        "mismatches": mismatches,
    }


def rail_fence_read(symbols, rails):
    fence = [[] for _ in range(rails)]
    r, dr = 0, 1
    for s in symbols:
        fence[r].append(s)
        if r == 0:
            dr = 1
        elif r == rails - 1:
            dr = -1
        r += dr
    return [ch for row in fence for ch in row]


def columnar_read(symbols, width):
    cols = [[] for _ in range(width)]
    for i, s in enumerate(symbols):
        cols[i % width].append(s)
    return [ch for col in cols for ch in col]


def alternating_ends(symbols):
    out = []
    lo, hi = 0, len(symbols) - 1
    while lo <= hi:
        out.append(symbols[lo])
        if lo != hi:
            out.append(symbols[hi])
        lo += 1
        hi -= 1
    return out


def generate_transpositions(symbols):
    trans = [("identity", list(symbols))]
    trans.append(("reversed", list(reversed(symbols))))
    for step in range(2, 13):
        trans.append((f"decimation_step_{step}", [symbols[(i * step) % N] for i in range(N)]))
    for rails in (2, 3, 4):
        trans.append((f"rail_fence_{rails}", rail_fence_read(symbols, rails)))
    for width in (2, 3, 4, 5):
        trans.append((f"columnar_w{width}", columnar_read(symbols, width)))
    trans.append(("alternating_ends", alternating_ends(symbols)))
    return trans


def main():
    print("=" * 72)
    print("ZODIAC Z13 — PHASE 1: STRUCTURAL, STATISTICAL & TRIAL-AND-ERROR REPORT")
    print("=" * 72)

    computed_pattern = verify_pattern(CIPHER)
    assert computed_pattern == PATTERN, f"Pattern mismatch: {computed_pattern} != {PATTERN}"
    print(f"Cipher (N={N}): {' '.join(CIPHER)}")
    print(f"Pattern Key  : {' '.join(map(str, computed_pattern))} (Verified Exact Match)")

    counts = Counter(CIPHER)
    unique_count = len(counts)
    ioc = index_of_coincidence(CIPHER)
    entropy = shannon_entropy(CIPHER)
    max_entropy = math.log2(unique_count)
    full_entropy = math.log2(26)

    print(f"\n--- STATISTICAL METRICS ---")
    print(f"Unique symbols        : {unique_count} / {N} (ratio: {unique_count / N:.4f})")
    print(f"Index of Coincidence  : {ioc:.5f}  (English ~0.0667, Random 1/26 ~0.0385)")
    print(f"Shannon Entropy       : {entropy:.4f} bits (max for 8 syms: {max_entropy:.4f}, English ~4.10, 26-letter max: {full_entropy:.4f})")
    print(f"IoC delta vs English  : {ioc - 0.0667:+.5f}")
    print(f"IoC delta vs Random   : {ioc - 0.0385:+.5f}")

    print(f"\n--- SYMBOL FREQUENCIES & 1-INDEXED POSITIONS ---")
    groups_all = {}
    for idx, s in enumerate(CIPHER):
        groups_all.setdefault(s, []).append(idx + 1)
    for sym, cnt in counts.most_common():
        pos_str = ", ".join(map(str, groups_all[sym]))
        role = "REPEAT" if cnt > 1 else "unique"
        print(f"  {sym:>2} : count={cnt} ({cnt/N*100:5.1f}%) | pos=[{pos_str}] | {role}")

    print(f"\n--- STRUCTURAL SYMMETRY & '8' DELIMITER HYPOTHESIS ---")
    print("Repeat intervals (1-indexed):")
    print("  '8': positions [5, 7, 9] -> differences (+2, +2) [strict period-2 cadence wrapping K(6) and M(8)]")
    print("  'A': positions [1, 12]   -> distance 11 (mirrored outer frame)")
    print("  'N': positions [3, 11]   -> distance 8  (nested inside A at pos 1/12; A_N ... N A)")
    print("  'M': positions [8, 13]   -> distance 5  (anchored inside 8_M_8 and terminal pos 13)")

    no_8_segments = []
    cur = []
    for s in CIPHER:
        if s == "8":
            no_8_segments.append(cur)
            cur = []
        else:
            cur.append(s)
    no_8_segments.append(cur)
    flat_no_8 = [s for seg in no_8_segments for s in seg]
    pat_no_8 = verify_pattern(flat_no_8)
    print(f"\nIf '8' is stripped as NULL / WORD DELIMITER (remaining length={len(flat_no_8)}):")
    print(f"  Segments : {' | '.join(''.join(seg) for seg in no_8_segments)}")
    print(f"  Lengths  : {[len(seg) for seg in no_8_segments]}")
    print(f"  Pattern  : {' '.join(map(str, pat_no_8))}")
    print(f"  IoC (no8): {index_of_coincidence(flat_no_8):.5f}")

    # Curated prime suspects & classic taunts (spaces/punctuation stripped)
    raw_suspects = [
        ("Arthur Leigh Allen", "ARTHURLEIGHALLEN"),
        ("Arthur Allen", "ARTHURALLEN"),
        ("Arthur L Allen", "ARTHURLALLEN"),
        ("Richard Gaikowski", "RICHARDGAIKOWSKI"),
        ("Lawrence Kane", "LAWRENCEKANE"),
        ("Larry Kane", "LARRYKANE"),
        ("Ross Sullivan", "ROSSSULLIVAN"),
        ("Earl Van Best Jr", "EARLVANBESTJR"),
        ("Earl Van Best", "EARLVANBEST"),
        ("Gary Francis Poste", "GARYFRANCISPOSTE"),
        ("Gary F Poste", "GARYFPOSTE"),
        ("Edward Edwards", "EDWARDEDWARDS"),
        ("Edward Wayne", "EDWARDWAYNE"),
        ("William Grant", "WILLIAMGRANT"),
        ("Donald Bujok", "DONALDBUJOK"),
        ("Michael O'Hare", "MICHAELOHARE"),
        ("Paul Doerr", "PAULDOERR"),
        ("Fred Manalli", "FREDMANALLI"),
        ("Joseph Newton", "JOSEPHNEWTON"),
        ("George Hill Hodel", "GEORGEHILLHODEL"),
    ]

    raw_taunts = [
        ("Alfred E Neuman", "ALFREDENEUMAN"),
        ("No One Will Know", "NOONEWILLKNOW"),
        ("I Am Not Telling", "IAMNOTTELLING"),
        ("The Zodiac Kill", "THEZODIACKILL"),
        ("I Am The Zodiac", "IAMTHEZODIAC"),
        ("My Name Is No One", "MYNAMEISNOONE"),
        ("Dracula The Bad", "DRACULATHEBAD"),
        ("Youll Never Kno", "YOULLNEVERKNO"),
        ("The Mikado Kill", "THEMIKADOKILL"),
        ("Named Zodiac XX", "NAMEDZODIACXX"),
        ("Aryan Brothers", "ARYANBROTHERS"),
        ("The Zodiac Name", "THEZODIACNAME"),
        ("I Am A Killer RR", "IAMAKELLERRRR"),
        ("No Need To Know X", "NONEEDTOKNOWX"),
        ("Guess My Name XX", "GUESSMYNAMEXX"),
        ("I Am The Killer", "IAMTHEKILLER"),
        ("You Cant Catch", "YOUCANTCATCH"),
        ("A Killer Name", "AKILLERNAME"),
        ("Richard Gaikow", "RICHARDGAIKOW"),
        ("A Killer No One", "AKILLERNOONE"),
    ]

    all_candidates = [("Suspect", label, text) for label, text in raw_suspects] + [
        ("Taunt", label, text) for label, text in raw_taunts
    ]

    print(f"\n--- CANDIDATE LENGTH CHECK & DIRECT (IDENTITY) TRIAL-AND-ERROR ---")
    len13_candidates = []
    for kind, label, text in all_candidates:
        if len(text) != N:
            print(f"  [SKIP len={len(text):2d}] {kind:7s} | {label:18s} -> {text}")
            continue
        len13_candidates.append((kind, label, text))
        res = eval_candidate(CIPHER, text)
        tag = "STRICT" if res["strict"] else ("HOMOPHONIC" if res["homophonic"] else f"{res['satisfied']}/{res['total_groups']} groups")
        failed = [f"{s}:{''.join(l)}" for s, _, l, ok in res["details"] if not ok]
        fail_str = ", ".join(failed) if failed else "NONE"
        print(f"  [{tag:10s}] {kind:7s} | {label:18s} -> {text} | mismatches={res['mismatches']} | fail: {fail_str}")

    print(f"\n--- 10-LETTER CANDIDATES ('8' AS DELIMITER, PATTERN 4|1|1|4) ---")
    print("Required segment pattern after stripping '8': [A E N +] [K] [M] [V N A M]")
    print("Shared symbols across segments: pos 1==9 ('A'), pos 3==8 ('N'), pos 6==10 ('M')")
    ten_letter_tests = [
        ("A L E X | T | R | I N A R", "ALEXTRI NAR".replace(" ", "")),
        ("A R N E | K | S | O N A S", "ARNEKSONAS"),
        ("E A R L | V | B | E A R B", "EARLVBEARB"),
        ("N A M E | X | S | I A N S", "NAMEXSIANS"),
        ("K A N E | X | R | I N K R", "KANEXRINKR"),
    ]
    for desc, txt in ten_letter_tests:
        res = eval_candidate(flat_no_8, txt)
        tag = "STRICT" if res["strict"] else ("HOMOPHONIC" if res["homophonic"] else f"{res['satisfied']}/{res['total_groups']} grp")
        print(f"  [{tag:10s}] {desc} -> {txt}")

    print(f"\n--- TRANSPOSITION SEARCH (13-LETTER CANDIDATES x 21 PERMUTATIONS) ---")
    transpositions = generate_transpositions(CIPHER)
    print(f"Testing {len(len13_candidates)} exact 13-letter candidates x {len(transpositions)} transpositions = {len(len13_candidates)*len(transpositions)} trials...")

    exact_strict = []
    exact_homo = []
    near_miss_3of4 = []

    for tname, tciph in transpositions:
        for kind, label, text in len13_candidates:
            res = eval_candidate(tciph, text)
            if res["strict"]:
                exact_strict.append((tname, tciph, kind, label, text, res))
            elif res["homophonic"]:
                exact_homo.append((tname, tciph, kind, label, text, res))
            elif res["satisfied"] >= res["total_groups"] - 1:
                near_miss_3of4.append((tname, tciph, kind, label, text, res))

    print(f"Exact STRICT matches     : {len(exact_strict)}")
    print(f"Exact HOMOPHONIC matches : {len(exact_homo)}")
    print(f"Near-misses (3/4 groups) : {len(near_miss_3of4)}")

    if exact_strict:
        print("\n  STRICT MATCHES:")
        for tname, tciph, kind, label, text, _ in exact_strict:
            print(f"    [{tname}] {''.join(tciph)} == {label} ({text})")
    if exact_homo:
        print("\n  HOMOPHONIC MATCHES:")
        for tname, tciph, kind, label, text, _ in exact_homo:
            print(f"    [{tname}] {''.join(tciph)} == {label} ({text})")
    if near_miss_3of4:
        print("\n  TOP NEAR-MISSES (3/4 repeat groups satisfied, sorted by fewest mismatches):")
        near_miss_3of4.sort(key=lambda x: (x[5]["mismatches"], x[0], x[3]))
        for tname, tciph, kind, label, text, res in near_miss_3of4[:15]:
            failed = [f"{s}({','.join(map(str,p))}):{''.join(l)}" for s, p, l, ok in res["details"] if not ok]
            print(f"    [{tname:18s}] {''.join(tciph)} vs {label:17s} ({text}) | mis={res['mismatches']} | fail={', '.join(failed)}")

    print("\n" + "=" * 72)
    print("CHECKPOINT 25% COMPLETE.")
    print("=" * 72)


if __name__ == "__main__":
    main()
