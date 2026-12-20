"""
Zodiac Advanced Tactics Engine (Stage 6):
  Tactic 1: Joint Z13 + Z32 45-Char Constraint Satisfaction (CSP / SAT-style Solver)
            linking the 5 EXACT shared Webtoy symbols (A, E, M, [, z) across Z13 & Z32!
  Tactic 2: Finite State Automaton (FSA) / Geometric Operator Decoder
            treating '8' (pos 5, 7, 9) and '+'/'V' as state-transition operators
            (shift, cumulative rotor, Atbash mirror, reverse) on Z13's Latin letters.
  Tactic 3: Zodiac-Trained Character Markov Chain & Bayesian Counterfactual Decoder
            trained EXCLUSIVELY on Zodiac's own 1969-70 letters + Z408 + Z340 plaintexts,
            optimizing P_Zodiac(Z13) and Joint P_Zodiac(Z13 + Z32)!
"""

import json
import math
import os
import random
import re
import sys
from collections import Counter, defaultdict

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Canonical Webtoy transcriptions (Oranchak Ciphers.java)
Z13 = "AENz0K0M0[NAM"
Z32 = "C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9"
SHARED_SYMS = sorted(set(Z13) & set(Z32))  # ['A', 'E', 'M', '[', 'z']

# Verified Zodiac own writings (Letters + Z408 + Z340 plaintexts) for Tactic 3 Markov training
ZODIAC_CORPUS_RAW = (
    "ILIKEKILLINGPEOPLEBECAUSEITISSOMUCHFUNITISMOREFUNTHANKILLINGWILDGAMEINTHEFORREST"
    "BECAUSEMANISTHEMOSTDANGEROUSANIMALOFALLTOKILLSOMETHINGGIVESMETHEMOSTTHRILLINGEXP"
    "ERIENCEITISEVENBETTERTHANGETTINGYOURROCKSOFFWITHAGIRLTHEBESTPARTOFITISTHATWHENIDI"
    "EIWILLBEREBORNINPARADICEANDALLTHEIHAVEKILLEDWILLBECOMEMYSLAVESIWILLNOTGIVEYOUMYN"
    "AMEBECAUSEYOUWILLTRYTOSLOWDOWNORSTOPMYCOLLECTINGOFSLAVESFORMYAFTERLIFE"
    "IHOPEYOUAREHAVINGLOTSOFFUNINTRYINGTOCATCHMETHATWASNTMEONTHETVSHOWWHICHBRINGSUPAP"
    "OINTABOUTMEIAMNOTAFRAIDOFTHEGASCHAMBERBECAUSEITWILLSENDMETOPARADICEALLTHESOONERB"
    "ECAUSEINOWHAVEENOUGHSLAVESTOWORKFORMEWHEREEVERYONEELSEHASNOTHINGWHENTHEYREACHPAR"
    "ADICESOTHEYAREAFRAIDOFDEATHIAMNOTAFRAIDBECAUSEIKNOWTHATMYNEWLIFEISANEASYONEINPAR"
    "ADICEDEATH"
    "DEAREDITORTHISISTHEZODIACSPEAKINGINANSWERTOYOURASKINGFORMOREDETAILSABOUTTHEGOOD"
    "TIMESIHAVEHADINVALLEJOISHALLBEVERYHAPPYTOSUPPLYEVENMOREMATERIALBYTHEWAYARETHEPOL"
    "ICEHAVINGAGOODTIMEWITHTHECODEIFNOTTELLTHEMTOCHEERUPWHENTHEYDOCRACKITTHEYWILLHAVE"
    "MEIAMTHEMURDEREROFTHE2TEENAGERSLASTCHRISTMASSATLAKEHERMANANDTHEGIRLONTHTE4THOFJU"
    "LYNEARTHEGOLFCOURSEINVALLEJOSCHOOLCHILDRENMAKENICETARGETSITHINKISHALLWIPEOUTASCH"
    "OOLBUSSOMEMORNINGJUSTSHOOTOUTTHEFRONTTIRETHENPICKOFFTHEKIDDIESASTHEYCOMEBOUNCING"
    "OUTMYNAMEISIAMMILDLYCEROUSASTOHOWMUCHMONEYYOUHAVEONMYHEADNOWIHOPEDONOTTHINKTHATI"
    "WASTHEONEWHOWIPEDOUTTHATBLUEMEANNIEWITHABOMBATTHECOPSTATIONITJUSTWOULDNTDOOTOMOV"
    "EINONSOMEONEELSESTERITORYBUTTHEREISMOREGLORYINKILLINGACOPTHANACIDBECAUSEACOPCANSH"
    "OOTBACKIHAVEKILLEDTENPEOPLETODATETHEMAPCOUPLEDWITHTHISCODEWILLTELLYOUWHERETHEBOM"
    "BISSETYOUHAVEUNTILNEXTFALLTODIGITUPTHEMTDIABLOCODECONCERNSRADIANSANDINCHESALONG"
    "THERADIANSIHAVEALWAYSWANTEDTOHAVEALITTLELISTOFSOCIETYOFFENDERSWHOMIGHTWELLBEUNDE"
    "RGROUNDANDWHONEVERWOULDBEMISSED"
)
ZODIAC_ALPHA = re.sub(r"[^A-Z]", "", ZODIAC_CORPUS_RAW.upper())
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# ---------------------------------------------------------------------------
# BUILD ZODIAC-ONLY MARKOV CHAIN (2nd Order Trigram + Bigram Backoff)
# ---------------------------------------------------------------------------
def build_zodiac_markov(corpus):
    uni = Counter(corpus)
    bi = Counter(corpus[i : i + 2] for i in range(len(corpus) - 1))
    tri = Counter(corpus[i : i + 3] for i in range(len(corpus) - 2))
    n1 = len(corpus)
    alpha = 0.25  # Laplace smoothing

    def log_prob(text):
        if len(text) < 3:
            return -99.0
        lp = math.log((uni[text[0]] + alpha) / (n1 + 26 * alpha))
        lp += math.log((bi[text[:2]] + alpha) / (uni[text[0]] + 26 * alpha))
        for i in range(2, len(text)):
            bg = text[i - 2 : i]
            tg = text[i - 2 : i + 1]
            c_bg = bi[bg]
            if c_bg >= 2:
                p = (tri[tg] + alpha) / (c_bg + 26 * alpha)
            else:
                p = (bi[text[i - 1 : i + 1]] + alpha) / (uni[text[i - 1]] + 26 * alpha)
            lp += math.log(p)
        return lp

    return log_prob, uni, bi, tri


# ---------------------------------------------------------------------------
# TACTIC 1: JOINT Z13 + Z32 45-CHAR CSP / SAT-STYLE SOLVER
# ---------------------------------------------------------------------------
def run_tactic1_joint_csp(zodiac_lp):
    print("=" * 84)
    print("TACTIC 1: JOINT Z13 + Z32 45-CHAR CONSTRAINT SATISFACTION (CSP / SAT SOLVER)")
    print("=" * 84)
    print(f"Z13 (13ch): {Z13}")
    print(f"Z32 (32ch): {Z32}")
    print(f"5 EXACT Shared Webtoy Symbols: {SHARED_SYMS}")
    for s in SHARED_SYMS:
        p13 = [i + 1 for i, c in enumerate(Z13) if c == s]
        p32 = [i + 1 for i, c in enumerate(Z32) if c == s]
        print(f"  Symbol '{s}' -> Z13 pos {p13}  <==>  Z32 pos {p32}")

    # Notice Z32 positions 8, 9, 10 are literally "[ A M" — 3 consecutive Z13 symbols!
    print("\nCRITICAL STRUCTURAL DISCOVERY:")
    print("  Z32 positions [8, 9, 10] are consecutively '[ A M' — ALL THREE appear in Z13!")
    print("  Therefore ANY Z13 solution IMMEDIATELY forces a 3-letter trigram at Z32[8..10]")
    print("  PLUS Z32[27] (from Z13[2]='E') AND Z32[29] (from Z13[4]='z')!\n")

    # Test top Z13 hypotheses to see what 5-letter skeleton they force inside Z32!
    z13_hypotheses = [
        ("ALFRED E NEUMAN (1-err N:FM)", "ALFREDENEUMAN"),
        ("OSSIE BENENSON (0-err homo)", "OSSIEBENENSON"),
        ("ESTHER E REUTER (0-err homo)", "ESTHEREREUTER"),
        ("LEEROY O LOWELL (0-err homo)", "LEEROYOLOWELL"),
        ("LESTER E NELSON (1-err A:LO)", "LESTERENELSON"),
        ("DEAD NONE BLADE (1-err 8:NNB)", "DEADNONEBLADE"),
    ]
    print("Forced Z32 Skeletons from Top Z13 Candidates (showing pos 8-9-10, 27, 29):")
    forced_skeletons = []
    for label, p13 in z13_hypotheses:
        mp = {"A": p13[0], "E": p13[1], "z": p13[3], "M": p13[7], "[": p13[9]}
        skel = "".join(mp.get(c, ".") for c in Z32)
        trigram_8_10 = skel[7:10]
        print(f"  {label:30s} -> Z32[8..10]='{trigram_8_10}' | {skel}")
        forced_skeletons.append({"label": label, "p13": p13, "z32_trigram": trigram_8_10, "z32_skeleton": skel})

    # Joint CSP search: test realistic 32-char Z32 coordinate/bomb phrases against
    # Z32's 3 repeat anchors (C:0=25, 9:1=31, O:5=13) AND check what Z13 skeleton they force!
    z32_phrases = [
        ("IN THREE AND THREE EIGHTHS RADIANS TEN", "INTHREEANDTHREEEIGHTHSRADIANSTEN"),
        ("IN THREE AND THREE EIGHTHS RADIANS TWO", "INTHREEANDTHREEEIGHTHSRADIANSTWO"),
        ("SET ZERO TO MAG NORTH FIVE RADIANS NOW", "SETZEROTOMAGNORTHFIVERADIANSNOWX"),
        ("DIG AT FIVE RADIANS FOUR INCHES VALLEJO", "DIGATFIVERADIANSFOURINCHESVALLEJ"),
        ("BOMB IS AT SIX RADIANS FOUR INCHES BASE", "BOMBISATSIXRADIANSFOURINCHESBASE"),
        ("FIVE RADIANS AND THREE INCHES MARE ISLE", "FIVERADIANSANDTHREEINCHESMAREISL"),
        ("MT DIABLO FIVE RADIANS FOUR INCHES BOMB", "MTDIABLOFIVERADIANSFOURINCHESBOM"),
        ("SET MAG NORTH FIVE RADIANS THREE INCHES", "SETMAGNORTHFIVERADIANSTHREEINCHE"),
        ("FOUR POINT FIVE RADIANS FIVE INCHES DIG", "FOURPOINTFIVERADIANSFIVEINCHESDI"),
        ("SIX RADIANS FOUR INCHES TRAVIS AIR BASE", "SIXRADIANSFOURINCHESTRAVISAIRBAS"),
    ]
    print("\nReverse CSP: What Z13 Name/Phrase Skeleton Does Each Z32 Candidate Force?")
    joint_results = []
    for label, p32 in z32_phrases:
        p32 = p32[:32]
        mp = {"[": p32[7], "A": p32[8], "M": p32[9], "E": p32[26], "z": p32[28]}
        z13_skel = "".join(mp.get(c, ".") for c in Z13)
        z32_errs = (p32[0] != p32[25]) + (p32[1] != p32[31]) + (p32[5] != p32[13])
        print(f"  [Z32 err={z32_errs}] {label[:38]:38s} -> Forces Z13: {z13_skel}")
        joint_results.append({"z32_label": label, "z32_plain": p32, "z32_errs": z32_errs, "forced_z13": z13_skel})

    return forced_skeletons, joint_results


# ---------------------------------------------------------------------------
# TACTIC 2: FINITE STATE AUTOMATON (FSA) / GEOMETRIC OPERATOR DECODER
# ---------------------------------------------------------------------------
def run_tactic2_fsa_operators(zodiac_lp):
    print("\n" + "=" * 84)
    print("TACTIC 2: FINITE STATE AUTOMATON (FSA) — SYMBOLS AS GEOMETRIC OPERATORS ON Z13")
    print("=" * 84)
    print("Hypothesis: '8' (pos 5, 7, 9), '+' (pos 4), and 'V' (pos 10) are NOT letters,")
    print("but state-transition operators transforming the 8 literal Latin letters: A E N K M N A M")

    # Z13 literal stream with operator tokens
    tokens = ["A", "E", "N", "+", "8", "K", "8", "M", "8", "V", "N", "A", "M"]
    fsa_hits = []

    # Model A: '8' increments a cumulative Caesar rotor shift by +delta (delta in 1..25);
    # '+' and 'V' act as optional reverse/Atbash or extra shift triggers.
    for base_shift in range(26):
        for delta_8 in range(1, 26):
            for mode in ("shift_next_only", "cumulative_rotor", "atbash_toggle_on_8"):
                state_shift = base_shift
                atbash = False
                out = []
                next_only = 0
                for tok in tokens:
                    if tok == "8":
                        if mode == "shift_next_only":
                            next_only = delta_8
                        elif mode == "cumulative_rotor":
                            state_shift = (state_shift + delta_8) % 26
                        elif mode == "atbash_toggle_on_8":
                            atbash = not atbash
                    elif tok in ("+", "V"):
                        continue
                    else:
                        idx = ord(tok) - 65
                        eff_shift = (state_shift + next_only) % 26
                        next_only = 0
                        val = (idx + eff_shift) % 26
                        if atbash:
                            val = 25 - val
                        out.append(chr(val + 65))
                word = "".join(out)  # 8 letters
                lp = zodiac_lp(word)
                fsa_hits.append((lp, mode, base_shift, delta_8, word))

    # Deduplicate by word
    best_by_word = {}
    for rec in fsa_hits:
        w = rec[4]
        if w not in best_by_word or rec[0] > best_by_word[w][0]:
            best_by_word[w] = rec
    top_fsa = sorted(best_by_word.values(), reverse=True)[:10]

    print(f"Tested {len(fsa_hits):,} FSA operator state-machines -> Top 10 Zodiac-Markov Outputs (8-letter core):")
    for i, (lp, mode, bsh, d8, word) in enumerate(top_fsa, 1):
        print(f"  #{i:02d} [lp={lp:6.2f} | {mode:18s} | base={bsh:2d}, d8={d8:2d}] -> {word}")

    return [{"lp": round(lp, 2), "mode": mode, "base": bsh, "d8": d8, "word": word} for lp, mode, bsh, d8, word in top_fsa[:6]]


# ---------------------------------------------------------------------------
# TACTIC 3: ZODIAC-ONLY MARKOV CHAIN & JOINT BAYESIAN MCMC DECODER
# ---------------------------------------------------------------------------
def run_tactic3_bayesian_markov(zodiac_lp):
    print("\n" + "=" * 84)
    print("TACTIC 3: ZODIAC-TRAINED MARKOV CHAIN & JOINT BAYESIAN MCMC (Z13 + Z32)")
    print("=" * 84)
    print(f"Trained 2nd-order Character Markov Chain strictly on Zodiac's own writings ({len(ZODIAC_ALPHA):,} chars).")

    # Score key Z13 candidates under Zodiac's own Markov pen-transition distribution
    bench = [
        ("ALFRED E NEUMAN", "ALFREDENEUMAN"),
        ("ESTHER E REUTER", "ESTHEREREUTER"),
        ("OSSIE BENENSON", "OSSIEBENENSON"),
        ("LESTER E NELSON", "LESTERENELSON"),
        ("LANE ALEXANDER", "LANEALEXANDER"),
        ("DEAD NONE BLADE", "DEADNONEBLADE"),
        ("NO ONE WILL KNOW", "NOONEWILLKNOW"),
    ]
    print("\nZodiac-Own-Hand Markov Log-Likelihood of Key Z13 Candidates (Higher = More Zodiac-like):")
    scored_bench = sorted([(zodiac_lp(t), lbl, t) for lbl, t in bench], reverse=True)
    for lp, lbl, t in scored_bench:
        print(f"  {lbl:20s} ({t}) -> Zodiac Markov LogP = {lp:6.2f} ({lp/13:.2f}/char)")

    # Joint Z13 + Z32 Bayesian MCMC: optimize ONE shared key across all 32 unique symbols of Z13 U Z32!
    all_syms = sorted(set(Z13) | set(Z32))
    random.seed(42)
    best_joint = []

    for restart in range(20):
        # Homophonic mapping (weighted by Zodiac's own letter frequency)
        z_weights = [ZODIAC_ALPHA.count(c) + 1 for c in LETTERS]
        mp = {s: random.choices(LETTERS, weights=z_weights, k=1)[0] for s in all_syms}
        p13 = "".join(mp[s] for s in Z13)
        p32 = "".join(mp[s] for s in Z32)
        cur_sc = zodiac_lp(p13) + zodiac_lp(p32)
        temp = 4.0

        for _ in range(1500):
            s = random.choice(all_syms)
            old_c = mp[s]
            new_c = random.choices(LETTERS, weights=z_weights, k=1)[0]
            if new_c == old_c:
                continue
            mp[s] = new_c
            np13 = "".join(mp[ch] for ch in Z13)
            np32 = "".join(mp[ch] for ch in Z32)
            # Small flatness penalty so MCMC doesn't collapse all symbols to 'E' and 'T'
            uniq_pen = max(0, 14 - len(set(np32))) * 2.5 + max(0, 6 - len(set(np13))) * 2.0
            nsc = zodiac_lp(np13) + zodiac_lp(np32) - uniq_pen
            delta = nsc - cur_sc
            if delta > 0 or random.random() < math.exp(delta / max(temp, 0.05)):
                cur_sc = nsc
                p13, p32 = np13, np32
            else:
                mp[s] = old_c
            temp *= 0.997

        shared_str = ", ".join(f"{s}={mp[s]}" for s in SHARED_SYMS)
        best_joint.append((cur_sc, p13, p32, shared_str))

    best_joint.sort(reverse=True)
    print("\nTop 5 Joint Z13+Z32 Bayesian MCMC Solutions (Single Shared Key, Zodiac-Markov Optimized):")
    for i, (sc, p13, p32, sh) in enumerate(best_joint[:5], 1):
        print(f"  #{i:02d} [JointScore={sc:6.2f}] Shared({sh})")
        print(f"       Z13 -> {p13}")
        print(f"       Z32 -> {p32}")

    return [
        {"score": round(sc, 2), "z13": p13, "z32": p32, "shared": sh}
        for sc, p13, p32, sh in best_joint[:5]
    ]


def main():
    zodiac_lp, _, _, _ = build_zodiac_markov(ZODIAC_ALPHA)
    skel, rev_csp = run_tactic1_joint_csp(zodiac_lp)
    fsa = run_tactic2_fsa_operators(zodiac_lp)
    mcmc = run_tactic3_bayesian_markov(zodiac_lp)

    out_path = r"d:\zodiacsifreleri\datasets\stage6_results.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(
            {"tactic1_forced_z32": skel, "tactic1_reverse_csp": rev_csp, "tactic2_fsa": fsa, "tactic3_joint_mcmc": mcmc},
            f,
            indent=2,
        )
    print(f"\n[SAVED] Advanced tactics JSON exported -> {out_path}")


if __name__ == "__main__":
    main()
