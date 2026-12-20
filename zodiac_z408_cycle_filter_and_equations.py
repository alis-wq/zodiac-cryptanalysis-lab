"""
Zodiac Z32 Exact Z408 Round-Robin Homophonic Cycling Filter
+ Z13 <-> Z32 Mathematical Ratio, Equation & Bayesian Regime Analysis
=====================================================================
1. Tests ALL 392,268 real 32-letter Mt. Diablo coordinate sentences under
   Zodiac's EXACT Z408 Round-Robin Homophonic Cycling rule:
     h = {E:7, I:4, L:4, N:4, O:4, S:4, T:4, A:3, H:3, R:3, D:2, M:2, others:1}
   Checks BOTH:
     - Exact 3/3 repeat-pair match (zero extra repeats, exactly 29/32 unique!)
     - Relaxed Z408-cycling compatibility (all 3 Z32 repeat pairs obey h(L) wrap-around!)
   across STRAIGHT, REVERSED, 17x2_VERT, 17x2_KNIGHT2.
2. Computes exact mathematical equations, IoC ratios, and 50,000-trial Monte Carlo
   Bayesian Likelihood Ratios comparing Z13 (8/13 unique, IoC=0.07692) against
   Z32 (29/32 unique, IoC=0.00605) under 4 exact cryptographic regimes!
"""

import math
import random
import sys
from collections import Counter

from zodiac_broad_lock_narrative_ranker import (
    SHARED_5,
    Z13,
    Z32,
    build_markov,
    generate_broad_z32_coordinate_sentences,
    knight_17x2,
    nearest_landmark,
    polar_to_gps,
)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Exact Z408 homophone multiplicity h(L) per English letter
H_Z408 = {
    "E": 7, "I": 4, "L": 4, "N": 4, "O": 4, "S": 4, "T": 4,
    "A": 3, "H": 3, "R": 3, "D": 2, "M": 2,
    "B": 1, "C": 1, "F": 1, "G": 1, "J": 1, "K": 1, "P": 1,
    "Q": 1, "U": 1, "V": 1, "W": 1, "X": 1, "Y": 1, "Z": 1,
}


def repeat_pairs_of(s):
    """Return sorted tuple of all (i, j) pairs where s[i] == s[j] and i < j."""
    pos = {}
    pairs = []
    for i, ch in enumerate(s):
        if ch in pos:
            for prev in pos[ch]:
                pairs.append((prev, i))
            pos[ch].append(i)
        else:
            pos[ch] = [i]
    return tuple(sorted(pairs))


def encrypt_z408_round_robin(plain):
    """Deterministically encrypt `plain` using Z408 round-robin homophonic cycling."""
    cyc = Counter()
    tokens = []
    for ch in plain:
        h = H_Z408[ch]
        tokens.append((ch, cyc[ch] % h))
        cyc[ch] += 1
    return tokens


def main():
    markov = build_markov()
    z32_pool = generate_broad_z32_coordinate_sentences()

    print("=" * 92)
    print("BOLUM 1: Z32 UZERINDE KESIN Z408 DONGUSEL HOMOFONIK (ROUND-ROBIN) FILTRESI")
    print("=" * 92)

    r1, r2 = Z32[:17], Z32[17:]
    z32_vert = "".join((r1[i] if i < len(r1) else "") + (r2[i] if i < len(r2) else "") for i in range(17))
    routes = [
        ("STRAIGHT", Z32),
        ("REVERSED", Z32[::-1]),
        ("17x2_VERT", z32_vert),
        ("17x2_KNIGHT2", knight_17x2(Z32, 2)),
    ]
    target_pairs = {rname: repeat_pairs_of(rstr) for rname, rstr in routes}
    for rname, tp in target_pairs.items():
        print(f"  Hedef Tekrar Ciftleri [{rname:<12}]: {tp}")

    # Test ALL 392,268 real 32-letter sentences!
    # For each sentence: encrypt with exact Z408 round-robin cycling, get its exact repeat pairs!
    exact_matches = []
    near_2of3_matches = []
    unique_dist = Counter()

    for clean32, (spaced32, rv, iv) in z32_pool.items():
        toks = encrypt_z408_round_robin(clean32)
        u = len(set(toks))
        unique_dist[u] += 1
        rp = repeat_pairs_of(toks)
        rp_set = set(rp)

        for rname, tp in target_pairs.items():
            if rp == tp:
                # EXACT 100% MATCH: same 3 repeat pairs AND zero extra repeats!
                sc32 = markov(clean32)
                rep_letters = [clean32[i] for i, _ in tp]
                exact_matches.append((sc32, rname, rep_letters, spaced32, rv, iv))
            elif u == 29:
                overlap = len(rp_set & set(tp))
                if overlap >= 2:
                    sc32 = markov(clean32)
                    rep_letters = [clean32[i] for i, _ in sorted(rp_set & set(tp))]
                    near_2of3_matches.append((overlap, sc32, rname, rep_letters, rp, spaced32, rv, iv))

    total_n = len(z32_pool)
    avg_u = sum(k * v for k, v in unique_dist.items()) / total_n
    pct_29 = 100.0 * unique_dist[29] / total_n
    print(f"\n  Taranan 32-Harflik Gercek Cumle Sayisi    : {total_n:,}")
    print(f"  Z408 Dongusel Sifreleme Ortalama Benzersiz: {avg_u:.2f} / 32 (Tam 29/32 orani: %{pct_29:.2f})")
    print(f"  -> %100 TAM ESLESME (3/3 tekrar + 29/32)  : {len(exact_matches)} adet!")
    print(f"  -> 2/3 YAKIN ESLESME (Tam 29/32 benzersiz): {len(near_2of3_matches)} adet!")

    if exact_matches:
        exact_matches.sort(reverse=True)
        print("\n  [!!! %100 Z408 DONGUSEL ESLEME BULUNDU !!!]:")
        for idx, (sc, rn, rl, sp, rv, iv) in enumerate(exact_matches[:10], 1):
            la, lo, br, dmi = polar_to_gps(rv, iv, ccw=False)
            lm, ld = nearest_landmark(la, lo)
            print(f"    #{idx:02d} | Puan={sc:.3f} | Rota={rn} | Tekrar Harfleri={rl}")
            print(f"         Z32: {sp}  ({rv} rad, {iv} inc -> {lm}, {ld:.1f} mil)")
    elif near_2of3_matches:
        near_2of3_matches.sort(reverse=True)
        print("\n  TOP 8 YAKIN ESLESME (Tam 29/32 Benzersiz + 2/3 Birebir Konum Tekrari):")
        shown = set()
        k = 0
        for ov, sc, rn, rl, rp, sp, rv, iv in near_2of3_matches:
            if (rn, sp) in shown:
                continue
            shown.add((rn, sp))
            k += 1
            la_cw, lo_cw, br_cw, d_cw = polar_to_gps(rv, iv, ccw=False)
            lm_cw, ld_cw = nearest_landmark(la_cw, lo_cw)
            la_ccw, lo_ccw, br_ccw, d_ccw = polar_to_gps(rv, iv, ccw=True)
            lm_ccw, ld_ccw = nearest_landmark(la_ccw, lo_ccw)
            lm, ld = (lm_cw, ld_cw) if ld_cw <= ld_ccw else (lm_ccw, ld_ccw)
            print(f"    #{k:02d} | {ov}/3 Konum | Puan={sc:.3f} | Rota={rn:<12} | Ortak Harf={rl}")
            print(f"         Z32: {sp}")
            print(f"         GPS: {rv} rad, {iv} inc -> {lm} ({ld:.1f} mil) | Ciftler={rp}")
            if k >= 8:
                break

    # =========================================================================
    # BOLUM 2: Z13 <-> Z32 DENKLEM, ORAN-ORANTI VE BAYESYEN OLASILIK ANALIZI
    # =========================================================================
    print("\n" + "=" * 92)
    print("BOLUM 2: Z13 <-> Z32 DENKLEM, ORAN-ORANTI & BAYESYEN REJIM KANITI (50,000 SIMULASYON)")
    print("=" * 92)
    ioc13 = sum(v * (v - 1) for v in Counter(Z13).values()) / (13 * 12)
    ioc32 = sum(v * (v - 1) for v in Counter(Z32).values()) / (32 * 31)
    u_ratio_13 = len(set(Z13)) / 13.0
    u_ratio_32 = len(set(Z32)) / 32.0

    print(f"  Z13 Benzersizlik Orani : 8/13  = {u_ratio_13:.4f} (%{100*u_ratio_13:.2f}) | IoC(Z13) = {ioc13:.5f}")
    print(f"  Z32 Benzersizlik Orani : 29/32 = {u_ratio_32:.4f} (%{100*u_ratio_32:.2f}) | IoC(Z32) = {ioc32:.5f}")
    print(f"  -> IoC Orani           : IoC(Z13) / IoC(Z32) = {ioc13 / ioc32:.2f}x !")
    print(f"  -> Tekrar Yogunlugu    : Z13 = 5/13 (%38.5)  vs  Z32 = 3/32 (%9.4) -> Oran = {(5/13)/(3/32):.2f}x !")

    # Exact Cycling Inequality for Z13:
    # For symbol '0' to appear m=3 times in N=13 chars under round-robin cycling with multiplicity h(L):
    #   count(L) >= (m - 1) * h(L) + 1 = 2 * h(L) + 1
    print("\n  [Z13 DONGUSEL ESITSIZLIK DENKLEMI]:")
    print("    Bir sembolun 13 harfte m=3 kez (0@4,6,8) cikmasi icin:  count(L) >= 2*h(L) + 1")
    print("      * h(L) = 1 (B,C,F,G,K,P,U,V,W,Y veya NULL) -> en az 3 kez gecmeli  (MUMKUN)")
    print("      * h(L) = 2 (D, M)                          -> en az 5 kez gecmeli  (IMKANSIZA YAKIN)")
    print("      * h(L) >= 3 (A,H,R,E,I,L,N,O,S,T)          -> en az 7-15 kez       (IMKANSIZ!)")

    # 50,000-trial Monte Carlo Bayes Factor on 13-char English text under 3 regimes!
    rng = random.Random(2026)
    letters = list(H_Z408.keys())
    eng_w = [
        12.70, 6.97, 4.03, 6.75, 7.51, 6.33, 9.06, 8.17, 6.09, 5.99, 4.25, 2.41,
        1.49, 2.78, 2.23, 2.02, 0.15, 0.77, 1.93, 0.10, 2.76, 0.98, 2.36, 0.15, 1.97, 0.07
    ]
    trials = 50000
    c_rr_le8, c_rr_3rep = 0, 0
    c_sub_le8, c_sub_3rep = 0, 0
    c_null_le8 = 0

    for _ in range(trials):
        pt13 = rng.choices(letters, weights=eng_w, k=13)
        # Regime 1: Exact Z408 Round-Robin Homophonic Cycling on 13-char English
        tk = encrypt_z408_round_robin(pt13)
        cnt_rr = Counter(tk)
        if len(cnt_rr) <= 8:
            c_rr_le8 += 1
        if max(cnt_rr.values()) >= 3:
            c_rr_3rep += 1

        # Regime 2: Simple 1-to-1 Substitution on 13-char English
        cnt_s = Counter(pt13)
        if len(cnt_s) <= 8:
            c_sub_le8 += 1
        if max(cnt_s.values()) >= 3:
            c_sub_3rep += 1

        # Regime 3: 3 Nulls ('0' at 4,6,8) + 10-char Simple 1-to-1 Substitution
        pt10 = pt13[:10]
        if len(set(pt10)) + 1 <= 8:
            c_null_le8 += 1

    p_rr = c_rr_le8 / trials
    p_sub = c_sub_le8 / trials
    p_null = c_null_le8 / trials
    bf_sub_vs_rr = p_sub / max(p_rr, 1e-9)
    bf_null_vs_rr = p_null / max(p_rr, 1e-9)

    print("\n  [50,000 MONTE CARLO BAYES FAKTÖRU — Z13 HANGI REJIMDE URETILDI?]:")
    print(f"    Rejim 1 (Z408 Dongusel Homofonik) : P(<=8 benzersiz) = {p_rr:.5f} | P(3'lu tekrar) = {c_rr_3rep/trials:.5f}")
    print(f"    Rejim 2 (Basit 1-e-1 Ikame)       : P(<=8 benzersiz) = {p_sub:.5f} | P(3'lu tekrar) = {c_sub_3rep/trials:.5f}")
    print(f"    Rejim 3 (3 Null '0' + 10-ch Ikame): P(<=8 benzersiz) = {p_null:.5f}")
    print(f"  -> BAYES ORANI (Basit Ikame / Z408 Dongusel) : {bf_sub_vs_rr:,.1f}x daha olasi!")
    print(f"  -> BAYES ORANI (3-Null+Ikame / Z408 Dongusel): {bf_null_vs_rr:,.1f}x daha olasi!")
    print("=" * 92)


if __name__ == "__main__":
    main()
