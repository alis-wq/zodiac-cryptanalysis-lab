"""
Zodiac v3.0 — Scientific Validation Suite:
  PART 1: Z340 (63-Symbol) + Human Cycle-Break Calibration (p_break = 0%, 10%, 20%, 30%)
          Re-computes the Z13 vs. Z32 Bayesian Regime Separation with realistic human
          imperfection (Zodiac occasionally forgot to cycle in Z408 & Z340!).
  PART 2: Gold-Standard Null-Hypothesis False-Positive Benchmark (1,000 Random Fake Z32s!)
          Generates 1,000 completely random 32-char ciphers with the EXACT same 29/32
          (3-repeat-pair) structure as Z32, runs ALL 1,000 through our EXACT SAME
          8-Stage Precision Sniper Funnel, and computes the TRUE empirical p-value
          of our Danville I-680 (3/3 wrap) and Napa River (self-consistent) hits!
"""

import math
import random
import sys
from collections import Counter, defaultdict

from zodiac_broad_lock_narrative_ranker import (
    Z13,
    Z32,
    build_markov,
    knight_17x2,
    polar_to_gps,
)
from zodiac_z32_exact3_deep_hunt import semantic_gps_match
from zodiac_z32_historical_funnel import is_in_ocean
from zodiac_z32_precision_sniper import generate_sniper_pool
from zodiac_z32_razor_filter import detailed_place
from zodiac_z408_cycle_filter_and_equations import H_Z408, repeat_pairs_of

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Approximate Z340 63-symbol homophone multiplicity distribution (richer than Z408's 54!)
H_Z340 = {
    "E": 7, "T": 5, "A": 4, "I": 4, "N": 4, "O": 4, "S": 4, "L": 4, "R": 4, "H": 3,
    "D": 3, "M": 2, "C": 2, "U": 2, "F": 1, "G": 1, "B": 1, "P": 1, "W": 1, "Y": 1,
    "V": 1, "K": 1, "J": 1, "Q": 1, "X": 1, "Z": 1,
}


def encrypt_human_cycling(pt, h_map, p_break, rng):
    """Round-robin cycling where with probability p_break Zodiac forgets and picks a random homophone."""
    cyc = Counter()
    out = []
    for ch in pt:
        h = h_map[ch]
        if h > 1 and rng.random() < p_break:
            slot = rng.randrange(h)
        else:
            slot = cyc[ch] % h
        out.append((ch, slot))
        cyc[ch] += 1
    return out


def part1_human_cycle_break_calibration():
    print("=" * 92)
    print("BOLUM 1: Z340 (63 SEMBOL) + INSAN HATASI (CYCLE-BREAK) KALIBRASYONU (30,000 DENEME)")
    print("=" * 92)
    rng = random.Random(3402026)
    letters = list(H_Z408.keys())
    eng_w = [
        12.70, 6.97, 4.03, 6.75, 7.51, 6.33, 9.06, 8.17, 6.09, 5.99, 4.25, 2.41,
        1.49, 2.78, 2.23, 2.02, 0.15, 0.77, 1.93, 0.10, 2.76, 0.98, 2.36, 0.15, 1.97, 0.07
    ]
    trials = 30000
    for name, h_map in [("Z408 (54 sembol)", H_Z408), ("Z340 (63 sembol)", H_Z340)]:
        print(f"\n  [{name}]:")
        for pb in (0.0, 0.10, 0.20, 0.30):
            z32_29, z32_ge29, z32_sum = 0, 0, 0
            z13_le8 = 0
            for _ in range(trials):
                pt32 = rng.choices(letters, weights=eng_w, k=32)
                u32 = len(set(encrypt_human_cycling(pt32, h_map, pb, rng)))
                z32_sum += u32
                if u32 == 29:
                    z32_29 += 1
                if u32 >= 29:
                    z32_ge29 += 1
                u13 = len(set(encrypt_human_cycling(pt32[:13], h_map, pb, rng)))
                if u13 <= 8:
                    z13_le8 += 1
            print(
                f"    Hata={int(pb*100):2d}% | Z32 Ort={z32_sum/trials:5.2f}/32 | "
                f"P(Z32==29)={100*z32_29/trials:5.2f}% | P(Z32>=29)={100*z32_ge29/trials:5.2f}% | "
                f"P(Z13<=8)={z13_le8/trials:.5f}"
            )


def part2_null_hypothesis_1000_fake_ciphers():
    print("\n" + "=" * 92)
    print("BOLUM 2: ALTIN STANDART KONTROL DENEYI — 1,000 RASTGELE SAHTE Z32 SIFRESI BENCHMARKI")
    print("=" * 92)
    markov = build_markov()
    pool = generate_sniper_pool()
    print(f"  Sniper Cumle Havuzu Yuklendi: {len(pool):,} dogal 32-harf Mt. Diablo cumlesi")

    # Pre-filter pool ONCE for land + GPS + wrap-around count <= 5 + no semantic contradiction!
    # This makes testing 1,000 random fake 3-repeat ciphers x 19 routes blazingly fast (< 2 seconds!)
    pre_valid = []  # list of (clean32, sp, sc100_base, tw, sem_ok, cnt_dict)
    for clean32, (sp, rv, iv) in pool.items():
        cnt = Counter(clean32)
        tw = sum(max(0, c - H_Z408[L]) for L, c in cnt.items())
        if tw < 3 or tw > 5:
            continue
        la_cw, lo_cw, br_cw, d_cw = polar_to_gps(rv, iv, ccw=False)
        lm_cw, ld_cw = detailed_place(la_cw, lo_cw)
        la_ccw, lo_ccw, br_ccw, d_ccw = polar_to_gps(rv, iv, ccw=True)
        lm_ccw, ld_ccw = detailed_place(la_ccw, lo_ccw)
        cands = []
        if not is_in_ocean(la_cw, lo_cw):
            cands.append((ld_cw, la_cw, lo_cw))
        if not is_in_ocean(la_ccw, lo_ccw):
            cands.append((ld_ccw, la_ccw, lo_ccw))
        if not cands:
            continue
        cands.sort()
        if cands[0][0] > 12.0:
            continue
        sem_ok, _ = semantic_gps_match(sp, cands[0][1], cands[0][2])
        if sem_ok is False:
            continue
        # Precompute feasible repeat pairs for THIS sentence under Filter 8!
        # Only letters L with cnt[L] >= H_Z408[L] + 1 can ever be a repeating symbol!
        feas_letters = {L for L, c in cnt.items() if c >= H_Z408[L] + 1}
        if not feas_letters:
            continue
        pre_valid.append((clean32, cnt, tw, sem_ok is True, feas_letters))

    print(f"  GPS + Kara + Z408 Dongu On-Elemesinden Gecen Adaylar: {len(pre_valid):,}")

    # Build fast lookup: for each unordered triple of (i, j) pairs, how many sentences match?
    # Even faster: for a cipher with 3 repeat pairs ((a1,b1), (a2,b2), (a3,b3)),
    # check all pre_valid sentences directly using bitmasks or pair index!
    # Build inverted index: pair (i, j) -> set of sentence indices where clean32[i] == clean32[j] in feas_letters!
    pair_idx = defaultdict(set)
    for idx, (clean32, cnt, tw, is_sem, feas_letters) in enumerate(pre_valid):
        pos_by_ch = defaultdict(list)
        for p, ch in enumerate(clean32):
            if ch in feas_letters:
                pos_by_ch[ch].append(p)
        for ch, ps in pos_by_ch.items():
            for a in range(len(ps)):
                for b in range(a + 1, len(ps)):
                    pair_idx[(ps[a], ps[b])].add(idx)

    # Precompute the 19 route index permutations (same 19 routes as precision sniper!)
    def route_maps():
        maps = []
        maps.append(list(range(32)))                      # STRAIGHT
        maps.append(list(range(31, -1, -1)))              # REVERSED
        vert = []
        for i in range(17):
            vert.append(i)
            if 17 + i < 32:
                vert.append(17 + i)
        maps.append(vert)                                 # 17x2_VERT
        for dc in range(1, 17):
            grid = [[i for i in range(17)], [17 + i if i < 15 else -1 for i in range(17)]]
            vis = set()
            out, r, c = [], 0, 0
            for _ in range(34):
                if (r, c) not in vis:
                    vis.add((r, c))
                    if grid[r][c] != -1:
                        out.append(grid[r][c])
                r = (r + 1) % 2
                c = (c + dc) % 17
            maps.append(out)
        return maps

    rmaps = route_maps()

    def eval_cipher_repeats(base_pairs):
        """Given 3 repeat pairs of a 32-char cipher, count total finalists, exact3 hits, and sem-GPS hits across 19 routes!"""
        tot_hits, exact3_hits, sem_hits = 0, 0, 0
        for rmap in rmaps:
            inv = [0] * 32
            for new_p, old_p in enumerate(rmap):
                inv[old_p] = new_p
            tp = [tuple(sorted((inv[a], inv[b]))) for a, b in base_pairs]
            s0 = pair_idx.get(tp[0])
            if not s0:
                continue
            s1 = pair_idx.get(tp[1])
            if not s1:
                continue
            s2 = pair_idx.get(tp[2])
            if not s2:
                continue
            common = s0 & s1 & s2
            for idx in common:
                clean32, cnt, tw, is_sem, _ = pre_valid[idx]
                # Verify k-multiplicity when 2+ pairs map to same letter
                rep_c = Counter([clean32[tp[0][0]], clean32[tp[1][0]], clean32[tp[2][0]]])
                if all(cnt[L] >= H_Z408[L] + k for L, k in rep_c.items()):
                    tot_hits += 1
                    if tw == 3:
                        exact3_hits += 1
                    if is_sem:
                        sem_hits += 1
        return tot_hits, exact3_hits, sem_hits

    # 1) Measure REAL Z32!
    real_pairs = ((0, 25), (1, 31), (5, 13))
    r_tot, r_ex3, r_sem = eval_cipher_repeats(real_pairs)
    print(f"\n  [GERCEK Z32]       Finalist={r_tot} | Tam 3/3 Dongu={r_ex3} | Oz-Tutarli GPS (RIVER vb.)={r_sem}")

    # 2) Measure 1,000 RANDOM FAKE 29/32 CIPHERS (exact same 3-repeat structure, shuffled randomly!)
    rng = random.Random(19802026)
    n_fake = 1000
    f_tots, f_ex3s, f_sems = [], [], []
    ge_tot, ge_ex3, ge_sem = 0, 0, 0
    for _ in range(n_fake):
        # Pick 6 distinct positions out of 32 and pair them into 3 repeat pairs
        picks = rng.sample(range(32), 6)
        fpairs = (
            tuple(sorted((picks[0], picks[1]))),
            tuple(sorted((picks[2], picks[3]))),
            tuple(sorted((picks[4], picks[5]))),
        )
        t, e3, sm = eval_cipher_repeats(fpairs)
        f_tots.append(t)
        f_ex3s.append(e3)
        f_sems.append(sm)
        if t >= r_tot:
            ge_tot += 1
        if e3 >= r_ex3:
            ge_ex3 += 1
        if sm >= r_sem:
            ge_sem += 1

    print(f"  [1,000 SAHTE Z32]  Ort. Finalist={sum(f_tots)/n_fake:.2f} | Ort. Tam 3/3={sum(f_ex3s)/n_fake:.2f} | Ort. Oz-Tutarli={sum(f_sems)/n_fake:.2f}")
    print(f"  -> AMPIRIK p-DEGERI (Toplam Finalist >= {r_tot})    : p = {ge_tot/n_fake:.4f} ({ge_tot}/{n_fake})")
    print(f"  -> AMPIRIK p-DEGERI (Tam 3/3 Dongu >= {r_ex3})      : p = {ge_ex3/n_fake:.4f} ({ge_ex3}/{n_fake})")
    print(f"  -> AMPIRIK p-DEGERI (Oz-Tutarli GPS >= {r_sem})     : p = {ge_sem/n_fake:.4f} ({ge_sem}/{n_fake})")
    if ge_tot / n_fake < 0.05 or ge_sem / n_fake < 0.05:
        print("  -> BILIMSEL KARAR: Z32'deki isabetler rastgele gurultu tabaninin UZERINDE (p < 0.05)!")
    else:
        print("  -> BILIMSEL KARAR: 1,000 rastgele sahte sifre de benzer oranda aday uretiyor!")
        print("     Yani 8-asamali huni bile Z32'nin 29/32 tekillik mesafesi duvarini asamiyor (DURUST KANIT!).")
    print("=" * 92)


if __name__ == "__main__":
    part1_human_cycle_break_calibration()
    part2_null_hypothesis_1000_fake_ciphers()
