"""
Zodiac Z13 Cipher - Phase 4A: Historical, Military & Academic Dossier Test
Tests 1969-1970 California military-linked suspects (Mare Island USN, Travis AFB USAF,
US Army), Dr. Donald C. B. Marsh (ACA President Oct 1969 challenge), academic proposals
(Prof. Craig Bauer's ALFRED E NEUMAN), April 20 1970 letter context, and TM 11-485
military null/interruptor ('8' stripped -> 10-char) doctrine across all 21 routes.

Cipher: A E N + 8 K 8 M 8 V N A M (Length: 13, Pattern: 1 2 3 4 5 6 5 7 5 8 3 1 7)
"""

from collections import Counter

CIPHER = ["A", "E", "N", "+", "8", "K", "8", "M", "8", "V", "N", "A", "M"]
CIPHER_NO8 = [s for s in CIPHER if s != "8"]  # Length 10: A E N + K M V N A M
N = len(CIPHER)


def get_repeat_groups(syms):
    g = {}
    for i, s in enumerate(syms):
        g.setdefault(s, []).append(i)
    return [(s, tuple(idxs)) for s, idxs in g.items() if len(idxs) > 1]


def eval_fit(syms, text):
    groups = get_repeat_groups(syms)
    mismatches = 0
    satisfied = 0
    fails = []
    for sym, idxs in groups:
        chars = [text[i] for i in idxs]
        if len(set(chars)) == 1:
            satisfied += 1
        else:
            mc = Counter(chars).most_common(1)[0][1]
            mismatches += len(chars) - mc
            fails.append(f"{sym}:{''.join(chars)}")
    c2p, p2c = {}, {}
    strict = (mismatches == 0)
    for c, p in zip(syms, text):
        if (c in c2p and c2p[c] != p) or (p in p2c and p2c[p] != c):
            strict = False
        c2p.setdefault(c, p)
        p2c.setdefault(p, c)
    return mismatches, satisfied, len(groups), strict, fails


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


def build_transpositions(symbols):
    n = len(symbols)
    trans = [("identity", list(symbols)), ("reversed", list(reversed(symbols)))]
    for step in range(2, n):
        if n == 13 or step in (3, 7, 9):  # coprime steps
            trans.append((f"decim_step{step}", [symbols[(i * step) % n] for i in range(n)]))
    for rails in (2, 3, 4):
        trans.append((f"rail_fence_{rails}", rail_fence_read(symbols, rails)))
    for width in (2, 3, 4, 5):
        trans.append((f"columnar_w{width}", columnar_read(symbols, width)))
    trans.append(("alt_ends", alternating_ends(symbols)))
    return trans


DOSSIER_13 = [
    # Military-linked / FBI FOIA / California 1969-1970 Suspects (Exact 13 chars)
    ("Military/Suspect", "Ross Todd Sullivan (Navy/Riverside)", "ROSSTSULLIVAN"),
    ("Military/Suspect", "Dick Gaikowski (US Army medic)", "DICKGAIKOWSKI"),
    ("Military/Suspect", "William J. Grant (Vallejo/USAF)", "WILLIAMJGRANT"),
    ("Military/Suspect", "Earl Van Best Jr. (SF)", "EARLVANBESTJR"),
    ("Military/Suspect", "Edward Edwards (USMC/serial)", "EDWARDEDWARDS"),
    ("Military/Suspect", "Dr. George Hodel (LA/MD)", "DRGEORGEHODEL"),
    ("Military/Suspect", "C. Clark Klingel (SF suspect)", "CCLARKKLINGEL"),
    ("Military/Suspect", "Rick R. Marshall (US Navy/SF)", "RICKRMARSHALL"),
    ("Military/Suspect", "Gary Poste USAF (USAF veteran)", "GARYPOSTEUSAF"),
    ("Military/Suspect", "A1C Gary F. Poste (USAF rank)", "A1CGARYFPOSTE"),
    ("Military/Suspect", "Leigh Allen USN (Navy/Vallejo)", "LEIGHALLENUSN"),
    ("Military/Suspect", "Larry Kane USNR (Navy Reserve)", "LARRYKANEUSNR"),
    ("Military/Suspect", "Paul Doerr USNR (Mare Island)", "PAULDOERRUSNR"),
    ("Military/Suspect", "Alfred Doerr Jr. (Mare Island)", "ALFREDDOERRJR"),
    ("Military/Suspect", "Paul A. Doerr USN (Mare Island)", "PAULADOERRUSN"),
    # Dr. Donald C. B. Marsh (ACA Oct 1969 Challenge) & Academic Proposals
    ("ACA Challenge", "Donald C. B. Marsh (ACA Pres.)", "DONALDCBMARSH"),
    ("ACA Challenge", "Dr. Donald Marsh (ACA Pres.)", "DRDONALDMARSH"),
    ("ACA Challenge", "None Are Donald (ACA taunt)", "NONEAREDONALD"),
    ("Academic/Bauer", "Alfred E. Neuman (MAD Magazine)", "ALFREDENEUMAN"),
    ("April 20 Letter", "My Name Is No One (Taunt)", "MYNAMEISNOONE"),
    ("April 20 Letter", "A Blue Meannie X (Letter ref)", "ABLUEMEANNIEX"),
    ("Military Base", "Mare Island USN (Vallejo)", "MAREISLANDUSN"),
    ("Military Base", "Travis AFB USAF (Fairfield)", "TRAVISAFBUSAF"),
    ("Forensic Clue", "Wing Walker USN (Berryessa boot)", "WINGWALKERUSN"),
]

# TM 11-485 Military Null/Interruptor ('8' stripped -> 10 chars: A E N + K M V N A M)
DOSSIER_10_TM11485 = [
    ("TM11-485 10ch", "Paul A. Doerr (Mare Island)", "PAULADOERR"),
    ("TM11-485 10ch", "Gary F. Poste (USAF)", "GARYFPOSTE"),
    ("TM11-485 10ch", "Mare Island (Vallejo Navy)", "MAREISLAND"),
    ("TM11-485 10ch", "Travis Base (Fairfield USAF)", "TRAVISBASE"),
    ("TM11-485 10ch", "USN Vallejo (Navy Base)", "USNVALLEJO"),
    ("TM11-485 10ch", "Wing Walker (Berryessa)", "WINGWALKER"),
    ("TM11-485 10ch", "Leigh Allen (Vallejo)", "LEIGHALLEN"),
    ("TM11-485 10ch", "Blue Meanie (Apr 20 letter)", "BLUEMEANIE"),
    ("TM11-485 10ch", "Donald Marsh (short)", "DONALDMARS"),
    ("TM11-485 10ch", "Arthur Allen (no R)", "ARTHURALEN"),
    ("TM11-485 10ch", "Sean [K] H Nash (4|1|1|4)", "SEANKHNASH"),
    ("TM11-485 10ch", "Neil [K] G King (4|1|1|4)", "NEILKGKING"),
]


def main():
    print("=" * 80)
    print("ZODIAC Z13 — PHASE 4A: HISTORICAL, MILITARY & ACADEMIC DOSSIER VERIFICATION")
    print("=" * 80)

    trans_13 = build_transpositions(CIPHER)
    print(f"\n[1] 13-CHARACTER HISTORICAL / MILITARY / ACADEMIC CANDIDATES (x{len(trans_13)} ROUTES)")
    print("-" * 80)
    print(f"{'Category':16s} | {'Candidate':32s} | {'IdErr':5s} | {'BestRoute':12s} | {'MinErr':6s} | {'Fail (Best)'}")
    print("-" * 80)

    results_13 = []
    for cat, label, raw in DOSSIER_13:
        txt = "".join(ch for ch in raw.upper() if ch.isalnum())
        if len(txt) != 13:
            print(f"  [SKIP len={len(txt)}] {label} -> {txt}")
            continue
        id_err, id_sat, id_tot, id_strict, id_fails = eval_fit(CIPHER, txt)
        best = (id_err, "identity", id_sat, id_tot, id_strict, id_fails)
        for tname, tsyms in trans_13[1:]:
            err, sat, tot, strict, fails = eval_fit(tsyms, txt)
            if err < best[0]:
                best = (err, tname, sat, tot, strict, fails)
        results_13.append((best[0], id_err, cat, label, txt, best))

    results_13.sort(key=lambda x: (x[0], x[1], x[3]))
    for min_err, id_err, cat, label, txt, best in results_13:
        fail_str = ", ".join(best[5]) if best[5] else "EXACT (0 err)"
        print(f"{cat:16s} | {label:32s} | {id_err:2d}/5  | {best[1]:12s} | {min_err:2d}/5   | {fail_str}")

    print(f"\n[2] TM 11-485 MILITARY NULL/INTERRUPTOR DOCTRINE ('8' STRIPPED -> 10 CHARS)")
    print("Remaining 10-char ciphertext: A E N + K M V N A M (IoC = 0.06667 = exact English)")
    print("Repeat constraints (3 groups): A(1,9), N(3,8), M(6,10)")
    print("-" * 80)
    trans_10 = build_transpositions(CIPHER_NO8)
    for cat, label, raw in DOSSIER_10_TM11485:
        txt = "".join(ch for ch in raw.upper() if ch.isalpha())
        if len(txt) != 10:
            continue
        id_err, id_sat, id_tot, id_strict, id_fails = eval_fit(CIPHER_NO8, txt)
        best = (id_err, "identity", id_fails)
        for tname, tsyms in trans_10[1:]:
            err, sat, tot, strict, fails = eval_fit(tsyms, txt)
            if err < best[0]:
                best = (err, tname, fails)
        f_str = ", ".join(best[2]) if best[2] else "EXACT (0 err)"
        print(f"  {label:30s} | IdErr={id_err}/3 | Best={best[1]:12s} ({best[0]}/3) | {f_str}")

    print("\n[3] APRIL 20, 1970 LETTER FORENSIC POLYPHONE / MISSPELLING CONTEXT")
    print("  Misspellings in the exact April 20, 1970 Z13 letter (6 verified):")
    print("    'cerous' (curious), 'doo' (do), 'teritory' (territory),")
    print("    'cid' (kid), 'circut' (circuit), 'fiygure' (figure).")
    print("  Historical precedent in Z408: solid triangle mapped to BOTH A and S/I (polyphone).")
    print("  In Z13: ALFRED E NEUMAN requires ONLY 1 polyphone (N -> {F, M}) with 0 transpositions.")
    print("=" * 80)


if __name__ == "__main__":
    main()
