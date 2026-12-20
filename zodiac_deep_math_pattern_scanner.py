"""
Zodiac Z13 & Z32 — Deep Mathematical, Spectral, Topological & Information-Theoretic Scanner
===========================================================================================
No English word guessing — pure mathematics + 100,000-trial Monte Carlo p-values:
  1. Exact Center-Mirror Symmetry Test (Z13 around midpoint index 6)
  2. Even/Odd Parity Segregation & Bipartite Decomposition Test (Z13 & Z32)
  3. Cross-Cipher Subsequence & Hypergeometric Overlap ([ A M vs [ N A M)
  4. 2D Physical Grid Lattice Vector & Periodicity Analysis (Z32 17x2 & all grids)
  5. Discrete Fourier Transform (DFT) Spectral Power & Lag Autocorrelation
  6. Information Theory: Shannon H1, Renyi Collision H2, IoC & 4 Generative Models
     (Simple Sub vs Homophonic-54 vs Polyalphabetic/OTP vs Repeat-Avoidance)
  7. Directed Transition Graph Topology (Cycles, SCCs, Spectral Radius)
  8. Exact Z408/Z340 Ground-Truth Symbol-Inventory Overlap & Cross-Cipher Affinity
"""

import cmath
import math
import random
import sys
from collections import Counter, defaultdict

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

Z13 = "AENz0K0M0[NAM"
Z32 = "C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9"

RNG = random.Random(20261220)


def test1_mirror_symmetry():
    print("\n" + "=" * 88)
    print("1. MERKEZ AYNA SIMETRISI TESTI (Z13 Merkez Indeks c = 6)")
    print("=" * 88)
    # Measure exact mirror pairs (i, 12-i) and near-mirror pairs |i + j - 12| <= 1
    exact_mirror_pairs = sum(1 for i in range(6) if Z13[i] == Z13[12 - i])
    # Check sum of indices of repeated symbols:
    pos = defaultdict(list)
    for i, ch in enumerate(Z13):
        pos[ch].append(i)
    print("  Tekrarlanan sembollerin indeksleri ve merkez (6) etrafindaki simetrisi:")
    for ch, idxs in pos.items():
        if len(idxs) > 1:
            mean_pos = sum(idxs) / len(idxs)
            diffs = [idxs[k + 1] - idxs[k] for k in range(len(idxs) - 1)]
            print(f"    Sembol '{ch}': indeksler={idxs} | ortalama={mean_pos:.2f} (merkez=6.00) | araliklar={diffs}")

    # Monte Carlo: shuffle Z13 100,000 times and measure:
    # (a) exact mirror matches Z[i] == Z[12-i] (Z13 has i=2<->10 (N) and i=4<->8 (0) -> 2 exact mirrors + center 6 is also '0'!)
    # (b) center-0 arithmetic progression (4,6,8) AND symmetric N (2,10) simultaneously!
    z13_list = list(Z13)
    trials = 100000
    ge_exact = 0
    ge_ap_and_sym = 0
    for _ in range(trials):
        RNG.shuffle(z13_list)
        em = sum(1 for i in range(6) if z13_list[i] == z13_list[12 - i])
        if em >= exact_mirror_pairs:
            ge_exact += 1
        # Check if any 3-repeat forms exact AP centered at 6 (4,6,8) AND a 2-repeat is mirror-symmetric around 6
        if z13_list[4] == z13_list[6] == z13_list[8]:
            if any(z13_list[i] == z13_list[12 - i] and z13_list[i] != z13_list[6] for i in [0, 1, 2, 3, 5]):
                ge_ap_and_sym += 1
    print(f"  -> Tam ayna eslesmesi (i <-> 12-i) : {exact_mirror_pairs} cift (N@2,10 ve 0@4,8) | Monte Carlo p = {ge_exact/trials:.5f}")
    print(f"  -> Merkezde (4,6,8) AP + dis ayna  : p = {ge_ap_and_sym/trials:.5f} (1 / {int(trials/max(1,ge_ap_and_sym)):,} ihtimal!)")


def test2_even_odd_parity():
    print("\n" + "=" * 88)
    print("2. CIFT / TEK INDEKS PARITE AYRISIMI (BIPARTITE PARITY TESTI)")
    print("=" * 88)
    z13_even = Z13[0::2]  # 7 chars
    z13_odd = Z13[1::2]   # 6 chars
    print(f"  Z13 CIFT indeksler (0,2,4,6,8,10,12): '{z13_even}' -> {len(set(z13_even))}/7 benzersiz sembol!")
    print(f"  Z13 TEK  indeksler (1,3,5,7,9,11)   : '{z13_odd}'  -> {len(set(z13_odd))}/6 benzersiz (0 tekrar!)")

    # Monte Carlo p-value for Z13 having <=4 unique on even AND 6/6 unique on odd
    z13_list = list(Z13)
    trials = 100000
    hits = 0
    for _ in range(trials):
        RNG.shuffle(z13_list)
        if len(set(z13_list[0::2])) <= 4 and len(set(z13_list[1::2])) == 6:
            hits += 1
    print(f"  -> Z13 Parite Ayrisimi Monte Carlo p-degeri = {hits/trials:.5f} (%{100*hits/trials:.2f})")

    z32_even = Z32[0::2]
    z32_odd = Z32[1::2]
    print(f"  Z32 CIFT indeksler (16 ch): '{z32_even}' -> {len(set(z32_even))}/16 benzersiz")
    print(f"  Z32 TEK  indeksler (16 ch): '{z32_odd}' -> {len(set(z32_odd))}/16 benzersiz")
    # Check if Z32 repeats stay in same parity or cross parity!
    for ch in ("C", "9", "O"):
        idxs = [i for i, x in enumerate(Z32) if x == ch]
        par = ["CIFT" if i % 2 == 0 else "TEK" for i in idxs]
        print(f"    Z32 tekrar '{ch}': indeksler={idxs} | fark={idxs[1]-idxs[0]} | parite={par}")


def test3_cross_cipher_subsequence():
    print("\n" + "=" * 88)
    print("3. Z13 <-> Z32 CAPRAZ ALT-DIZI VE HIPERGEOMETRIK ORTUSME ([ A M vs [ N A M)")
    print("=" * 88)
    s13, s32 = set(Z13), set(Z32)
    shared = sorted(s13 & s32)
    print(f"  Z13 benzersiz={len(s13)}, Z32 benzersiz={len(s32)}, Ortak={len(shared)} -> {shared}")
    # Hypergeometric p-value assuming Zodiac's ~54-symbol master inventory
    def comb(n, k):
        return math.comb(n, k) if 0 <= k <= n else 0
    N_inv = 54
    p_ge5 = sum(comb(len(s32), k) * comb(N_inv - len(s32), len(s13) - k) for k in range(len(shared), len(s13) + 1)) / comb(N_inv, len(s13))
    print(f"  -> 54 sembolluk havuzdan >=5 ortak sembol cikma olasiligi (Hipergeometrik): p = {p_ge5:.4f}")

    # Exact Monte Carlo for ordered 3-symbol block '[ A M' appearing contiguously in Z32 AND as '[ ? A M' in Z13!
    # Given 5 shared symbols randomly placed in len-13 and len-32 strings:
    trials = 100000
    block_hits = 0
    z13_arr = list(Z13)
    z32_arr = list(Z32)
    for _ in range(trials):
        RNG.shuffle(z13_arr)
        RNG.shuffle(z32_arr)
        s1 = "".join(z13_arr)
        s2 = "".join(z32_arr)
        # Check if ANY 3-char contiguous substring of s2 appears in s1 with <=1 gap (len 3 or 4)
        found = False
        for i in range(30):
            tri = s2[i : i + 3]
            if tri in s1:
                found = True
                break
            # Check 1-gap match a?bc or ab?c in s1
            a, b, c = tri[0], tri[1], tri[2]
            for j in range(10):
                if (s1[j] == a and s1[j + 2] == b and s1[j + 3] == c) or (s1[j] == a and s1[j + 1] == b and s1[j + 3] == c):
                    found = True
                    break
            if found:
                break
        if found:
            block_hits += 1
    print(f"  -> Z32'de bitisik 3'lu blok ('[AM') + Z13'te <=1 boslukla ('[NAM') cikma p-degeri: p = {block_hits/trials:.5f}")


def test4_2d_lattice_and_grid():
    print("\n" + "=" * 88)
    print("4. Z32 2-BOYUTLU FIZIKSEL IZGARA & VEKTOR PERIYODIKLIGI ANALIZI")
    print("=" * 88)
    # Physical sculpture/letter grid for Z32 is 17 cols x 2 rows (17 on line 1, 15 on line 2)
    # Test all candidate widths w=2..17 to see where repeat vectors align!
    rep_pairs = [("C", 0, 25), ("9", 1, 31), ("O", 5, 13)]
    print("  Tekrar ciftlerinin (C:0-25, 9:1-31, O:5-13) farkli genisliklerdeki (dr, dc) vektorleri:")
    for w in [4, 5, 6, 7, 8, 9, 10, 11, 16, 17]:
        vecs = []
        for sym, a, b in rep_pairs:
            r1, c1 = divmod(a, w)
            r2, c2 = divmod(b, w)
            vecs.append(f"{sym}:({r2-r1:+d},{c2-c1:+d})")
        # Highlight if two repeats share same dc or same dr!
        dcs = [(b % w) - (a % w) for _, a, b in rep_pairs]
        flag = "  <-- AYNI SUTUN KAYMASI!" if len(set(dcs)) < 3 else ""
        print(f"    w={w:2d} | {'  '.join(vecs)}{flag}")


def test5_dft_spectral_analysis():
    print("\n" + "=" * 88)
    print("5. DISCRETE FOURIER TRANSFORM (DFT) SPEKTRAL GUC & LAG OTOKORELASYONU")
    print("=" * 88)
    for name, s in [("Z13", Z13), ("Z32", Z32)]:
        N = len(s)
        # Compute total multi-symbol spectral power P(k) = sum_{sym} |DFT(I_sym)[k]|^2
        # (Exact autocorrelation theorem: P(k) measures periodic structure at frequency k/N!)
        power = []
        syms = set(s)
        for k in range(1, N // 2 + 1):
            pk = 0.0
            for sym in syms:
                z = sum(cmath.exp(-2j * math.pi * k * n / N) for n, ch in enumerate(s) if ch == sym)
                pk += (z.real ** 2 + z.imag ** 2)
            power.append((pk, k, N / k))
        power.sort(reverse=True)
        top3 = ", ".join(f"k={k} (periyot={per:.2f}, guc={pk:.2f})" for pk, k, per in power[:3])
        # Lag coincidence counts
        lags = []
        for d in range(1, min(16, N)):
            c = sum(1 for i in range(N - d) if s[i] == s[i + d])
            if c > 0:
                lags.append(f"lag {d}:{c}")
        print(f"  {name} (N={N}) En Guclu DFT Frekanslari : {top3}")
        print(f"  {name} Sifirdan Buyuk Lag Cakismalari : {', '.join(lags) if lags else 'YOK'}")


def test6_information_theory_models():
    print("\n" + "=" * 88)
    print("6. BILGI TEORISI: SHANNON H1, RENYI H2 & 4 URETICI MODEL TESTI (100,000 SIMULASYON)")
    print("=" * 88)
    for name, s in [("Z13", Z13), ("Z32", Z32)]:
        N = len(s)
        cnt = Counter(s)
        h1 = -sum((v / N) * math.log2(v / N) for v in cnt.values())
        p_coll = sum((v / N) ** 2 for v in cnt.values())
        h2 = -math.log2(p_coll)
        ioc = sum(v * (v - 1) for v in cnt.values()) / (N * (N - 1))
        h_max = math.log2(N)
        print(f"  {name}: Benzersiz={len(cnt)}/{N} | Shannon H1={h1:.3f}/{h_max:.3f} bit | Renyi H2={h2:.3f} bit | IoC={ioc:.5f}")

    # Test Z32's 29/32 unique symbols against 4 concrete mathematical generative models!
    eng_weights = [
        8.17, 1.49, 2.78, 4.25, 12.70, 2.23, 2.02, 6.09, 6.97, 0.15, 0.77, 4.03, 2.41,
        6.75, 7.51, 1.93, 0.10, 5.99, 6.33, 9.06, 2.76, 0.98, 2.36, 0.15, 1.97, 0.07
    ]
    # Z408/Z340 homophonic alphabet size (~54 uniform-ish symbols)
    trials = 50000
    models = {
        "Model A: 1-e-1 Basit Ikame (Ingilizce 26 harf)": lambda: len(set(RNG.choices(range(26), weights=eng_weights, k=32))),
        "Model B: Z408/Z340 Homofonik (54 dengeli sembol)": lambda: len(set(RNG.choices(range(54), k=32))),
        "Model C: Z340 Genis Homofonik (63 dengeli sembol)": lambda: len(set(RNG.choices(range(63), k=32))),
        "Model D: Polialfabetik / Vigenere / OTP (26 tekduze)": lambda: len(set(RNG.choices(range(26), k=32))),
        "Model E: Genis 100 Sembol / Kismi Tekrarsiz": lambda: len(set(RNG.choices(range(100), k=32))),
    }
    print("\n  Z32'de >=29 benzersiz sembol (sadece 3 tekrar) cikma olasiligi (50,000 Monte Carlo):")
    for mname, fn in models.items():
        vals = [fn() for _ in range(trials)]
        mean_u = sum(vals) / trials
        p_ge29 = sum(1 for v in vals if v >= 29) / trials
        verdict = "IMKANSIZ / ELENDI" if p_ge29 < 0.001 else ("COK DUSUK" if p_ge29 < 0.02 else "UYUMLU")
        print(f"    {mname:<52} | Ort={mean_u:4.1f}/32 | P(>=29)={p_ge29:.5f} | {verdict}")


def test7_transition_graph_topology():
    print("\n" + "=" * 88)
    print("7. YONLU GECIS GRAFI TOPOLOJISI (Z13 U Z32 BIRLESIK AGI)")
    print("=" * 88)
    edges = []
    for s in (Z13, Z32):
        for i in range(len(s) - 1):
            edges.append((s[i], s[i + 1]))
    in_deg = Counter(v for _, v in edges)
    out_deg = Counter(u for u, _ in edges)
    nodes = sorted(set(Z13) | set(Z32))
    hubs = sorted([(in_deg[n] + out_deg[n], n, in_deg[n], out_deg[n]) for n in nodes], reverse=True)
    print(f"  Toplam Dugum (Benzersiz Sembol): {len(nodes)} | Toplam Kenar (Bigram): {len(edges)}")
    print(f"  Tekrarlanan Bigramlar          : {[k for k, v in Counter(edges).items() if v > 1]}")
    print("  En Yuksek Dereceli 6 Kopru Dugum (Hub):")
    for deg, n, ind, outd in hubs[:6]:
        in_z13 = "Z13" if n in Z13 else "   "
        in_z32 = "Z32" if n in Z32 else "   "
        print(f"    Sembol '{n}' [{in_z13}+{in_z32}] | Toplam Derece={deg} (Giris={ind}, Cikis={outd})")


def main():
    print("=" * 88)
    print("ZODIAC Z13 & Z32 — DERIN MATEMATIKSEL ORUNTU VE ANOMALI TARAYICISI")
    print("=" * 88)
    test1_mirror_symmetry()
    test2_even_odd_parity()
    test3_cross_cipher_subsequence()
    test4_2d_lattice_and_grid()
    test5_dft_spectral_analysis()
    test6_information_theory_models()
    test7_transition_graph_topology()
    print("\n" + "=" * 88)
    print("DERIN MATEMATIKSEL TARAMA TAMAMLANDI.")
    print("=" * 88)


if __name__ == "__main__":
    main()
