"""
Zodiac Master Roadmap - Stage 3 (%75): Forensic Stylometry & Authorship Attribution
===================================================================================
Compares canonical Zodiac Killer letters (1969-1970) against:
  1. Paul Alfred Doerr (Primary-Source Archive.org: LivingFree #124 lines 351-498
     + verbatim quoted passages in 'Paul Doerr as a Fortean')
  2. Control 1: LivingFree #124 Other Authors (same magazine & OCR pipeline!)
  3. Control 2: APA-Filk #27, #36, #41 Fanzine Writers
  4. Control 3: 1965-1968 Sci-Fi Fanzines (Valhalla #1, Wild n Wooly #82, Trantor #12)
  5. Control 4: FBI FOIA Official Zodiac Case Reports (Zodiac1..4_djvu.txt)
  6. Control 5: 1965 Bay Area Radio Engineers Oral History (casjhsj_00002t)

Gold-Standard Metrics Computed:
  - Burrows' Delta (Manhattan z-score distance on Top 50 Function Words)
  - Wurzburg Cosine Delta (Eder/Jannidis 2017 — top-performing Delta variant)
  - Character 3-Gram & 4-Gram Cosine Similarity (orthographic/punctuation fingerprint)
  - Structural Rhythm & Punctuation Vector (ampersand '&', avg word/sent len, TTR, contractions)
  - 500-Trial Bootstrap Feature-Subsampling Stability Test
"""

import json
import math
import os
import random
import re
import sys
from collections import Counter

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DATASETS_DIR = r"d:\zodiacsifreleri\datasets"

# Canonical verified Zodiac Killer letters (1969-1970, preserving authentic spelling & punctuation)
ZODIAC_LETTERS = """
Dear Editor This is the murderer of the 2 teenagers last Christmass at Lake Herman & the girl on the 4th of July near the golf course in Vallejo. To prove I killed them I shall state some facts which only I & the police know. Christmass 1. Brand name of ammo Super X 2. 10 shots were fired 3. the boy was on his back with his feet to the car 4. the girl was on her right side feet to the west. 4th July 1. girl was wearing paterned slacks 2. The boy was also shot in the knee. 3. Brand name of ammo was western. Here is part of a cipher the other 2 parts of this cipher are being mailed to the editors of the Vallejo Times and SF Examiner. I want you to print this cipher on the front page of your paper. In this cipher is my idenity. If you do not print this cipher by the afternoon of Fry. 1st of Aug 69, I will go on a kill ram-page Fry. night. I will cruse around all weekend killing lone people in the night then move on to kill again, until I end up with a dozen people over the weekend.

Dear Editor This is the Zodiac speaking. In answer to your asking for more details about the good times I have had in Vallejo, I shall be very happy to supply even more material. By the way, are the police haveing a good time with the code? If not, tell them to cheer up; when they do crack it, they will have me. On the 4th of July I did not open the car door. The window was rolled down all ready. The boy was origionaly sitting in the front seat when I began fireing. When I fired the first shot at his head, he leaped backwards at the same time thus spoiling my aim. He ended up on the back seat then the floor in back thashing out very violently with his legs; that's how I shot him in the knee. I did not leave the cene of the killing with squealling tires + raceing engine as described in the Vallejo paper. I drove away quite slowly so as not to draw attention to my car.

This is the Zodiac speaking. I am the murderer of the taxi driver over by Washington St + Maple St last night, to prove this here is a blood stained piece of his shirt. I am the same man who did in the people in the north bay area. The S.F. Police could have caught me last night if they had searched the park properly instead of holding road races with their motorcicles seeing who could make the most noise. The car drivers should have just parked their cars and sat there quietly waiting for me to come out of cover. School children make nice targets, I think I shall wipe out a school bus some morning. Just shoot out the front tire + then pick off the kiddies as they come bouncing out.

This is the Zodiac speaking. I though you would need a good laugh before you hear the bad news you won't get the news for a while yet. PS could you print this new cipher in your frunt page? I get aufully lonely when I am ignored, so lonely I could do my Thing!

This is the Zodiac speaking. up to the end of Oct I have killed 7 people. I have grown rather angry with the police for their telling lies about me. So I shall change the way the collecting of slaves. I shall no longer announce to anyone. when I committ my murders, they shall look like routine robberies, killings of anger, & a few fake accidents, etc. The police shall never catch me, because I have been too clever for them. 1 I look like the description passed out only when I do my thing, the rest of the time I look entirle different. I shall not tell you what my descise consists of when I kill. 2 As of yet I have left no fingerprints behind me contrary to what the police say in my killings I wear transparent fingertip guards. All it is is 2 coats of airplane cement coated on my fingertips -- quite unnoticible & very efective.

Dear Melvin This is the Zodiac speaking I wish you a happy Christmass. The one thing I ask of you is this, please help me. I cannot reach out for help because of this thing in me won't let me. I am finding it extreamly dificult to hold it in check I am afraid I will loose control again and take my nineth & posibly tenth victom. Please help me I am drownding. At the moment the children are safe from the bomb because it is so massive to dig in & the triger mech requires much work to get it adjusted just right.

This is the Zodiac speaking. By the way have you cracked the last cipher I sent you? My name is -- I am mildly cerous as to how much money you have on my head now. I hope you do not think that I was the one who wiped out that blue meannie with a bomb at the cop station. Even though I talked about killing school children with one. It just wouldn't doo to move in on someone else's teritory. But there is more glory in killing a cop than a cid because a cop can shoot back. I have killed ten people to date. It would have been a lot more except that my bus bomb was a dud. I was swamped out by the rain we had a while back. The new bomb is set up like this. Sun light in early morning. A + B are photoelectric switches when sun beam is broken A closes circut B opens which makes B the cloudy day disconect so the bomb won't go off by accident. P.S. I hope you have fun trying to fiygure out.

This is the Zodiac speaking. I have become very upset with the people of San Fran Bay Area. They have not complied with my wishes for them to wear some nice Zodiac buttons. I promised to punish them if they did not comply, by anilating a full school bus. But now school is out for the summer, so I punished them in an another way. I shot a man sitting in a parked car with a .38. The Map coupled with this code will tell you where the bomb is set. You have until next Fall to dig it up.

This is the Zodiac speaking. Being that this is the last day of the month, I thought I would drop you a line. I have always wanted to have a little list of society offenders who might well be underground and who never would be missed. P.S. The Mt. Diablo code concerns Radians & # inches along the radians.
"""

TOP50_FUNC_WORDS = [
    "the", "of", "to", "and", "a", "in", "is", "it", "you", "that",
    "i", "for", "on", "with", "be", "as", "are", "was", "have", "not",
    "this", "but", "by", "from", "they", "we", "or", "an", "will", "my",
    "would", "there", "their", "what", "so", "up", "out", "if", "about", "who",
    "get", "which", "go", "me", "when", "make", "can", "like", "no", "just",
]

WORD_RE = re.compile(r"[a-zA-Z]+(?:'[a-zA-Z]+)?")
SENT_RE = re.compile(r"[.!?]+")
CONTRACTION_RE = re.compile(r"\b[a-zA-Z]+'[a-zA-Z]+\b")


def load_file(fname):
    p = os.path.join(DATASETS_DIR, fname)
    with open(p, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def extract_corpora():
    # 1. Paul Doerr verbatim prose from LivingFree124 lines 351-498 + verbatim quotes from Fortean doc
    lf_lines = load_file("LivingFree124__LivingFree_djvu.txt").splitlines()
    doerr_start, doerr_end = None, None
    for i, ln in enumerate(lf_lines):
        if "COMMENTS ON LF 122 BY PAUL DOERR" in ln.upper():
            doerr_start = i + 1
        elif doerr_start is not None and "COMMENTS FOR PAUL DOERR" in ln.upper():
            doerr_end = i
            break
    assert doerr_start is not None and doerr_end is not None, "Could not locate Paul Doerr section in LivingFree124"
    doerr_lf = "\n".join(lf_lines[doerr_start:doerr_end])
    lf_other = "\n".join(lf_lines[:doerr_start - 1] + lf_lines[doerr_end:])

    fortean = load_file("paul-doerr-as-a-fortean-from-an-oblique-angle__Paul_Doerr_as_a_Fortean_-_From_an_Oblique_Angle_djvu.txt")
    # Extract verbatim quotes attributed to Doerr (curly or straight quotes > 40 chars)
    doerr_quotes = [m.group(1) for m in re.finditer(r"[\u201c\"]([^\u201d\"]{45,900})[\u201d\"]", fortean)]
    paul_doerr_text = doerr_lf + "\n" + "\n".join(doerr_quotes)

    # 2. Control 2: APA-Filk multi-author fanzines
    apa_text = "\n".join([
        load_file("APA-Filk-August-1985__apa-filk270001_djvu.txt"),
        load_file("APA-Filk-November-1987__apa-filk360001_djvu.txt"),
        load_file("APA-Filk-February-1989__apa-filk410001_djvu.txt"),
    ])

    # 3. Control 3: 1965-1968 Sci-Fi Fanzines
    scifi_text = "\n".join([
        load_file("valhalla_1-1968-04-13__valhalla_1-1968-04-13_djvu.txt"),
        load_file("wild_n_wooly_82-1967-02-12__wild_n_wooly_82-1967-02-12_djvu.txt"),
        load_file("trantor_12-1965-03-21__trantor_12-1965-03-21_djvu.txt"),
    ])

    # 4. Control 4: FBI FOIA Zodiac Killer official reports (4 volumes)
    fbi_text = "\n".join([
        load_file("ZodiacKiller__Zodiac1_djvu.txt"),
        load_file("ZodiacKiller__Zodiac2_djvu.txt"),
        load_file("ZodiacKiller__Zodiac3_djvu.txt"),
        load_file("ZodiacKiller__Zodiac4_djvu.txt"),
    ])

    # 5. Control 5: 1965 Bay Area / Mare Island Radio Engineers oral history
    radio_text = load_file("casjhsj_00002t__casjhsj_000688_access_djvu.txt")

    return {
        "Zodiac (Target)": ZODIAC_LETTERS,
        "Paul Doerr (Archive)": paul_doerr_text,
        "Ctrl1: LivingFree Other": lf_other,
        "Ctrl2: APA-Filk Zines": apa_text,
        "Ctrl3: 1965-68 Fanzines": scifi_text,
        "Ctrl4: FBI FOIA Reports": fbi_text,
        "Ctrl5: 1965 Radio Eng.": radio_text,
    }


def structural_profile(text):
    words = [w.lower() for w in WORD_RE.findall(text)]
    wc = max(len(words), 1)
    sents = [s.strip() for s in SENT_RE.split(text) if len(WORD_RE.findall(s)) >= 2]
    sc = max(len(sents), 1)
    avg_wlen = sum(len(w) for w in words) / wc
    avg_slen = wc / sc
    # Standardized TTR (per 500-word window average) to remove length bias
    chunk_size = 400
    ttrs = []
    for i in range(0, max(1, len(words) - chunk_size + 1), chunk_size):
        ch = words[i : i + chunk_size]
        if len(ch) >= 200:
            ttrs.append(len(set(ch)) / len(ch))
    sttr = sum(ttrs) / len(ttrs) if ttrs else (len(set(words)) / wc)

    amp_rate = text.count("&") / wc * 1000.0
    plus_rate = text.count("+") / wc * 1000.0
    slash_dash_rate = (text.count("/") + text.count("-")) / wc * 1000.0
    contr_rate = len(CONTRACTION_RE.findall(text)) / wc * 1000.0
    q_ex_rate = (text.count("?") + text.count("!")) / wc * 1000.0

    return {
        "words": wc,
        "avg_wlen": avg_wlen,
        "avg_slen": avg_slen,
        "sttr_400": sttr,
        "amp_per_1k": amp_rate,
        "plus_per_1k": plus_rate,
        "slash_dash_1k": slash_dash_rate,
        "contr_per_1k": contr_rate,
        "q_ex_per_1k": q_ex_rate,
    }


def func_word_vector(text):
    words = [w.lower() for w in WORD_RE.findall(text)]
    wc = max(len(words), 1)
    cnt = Counter(words)
    return [cnt[fw] / wc for fw in TOP50_FUNC_WORDS]


def char_ngram_cosine(t1, t2, n=3):
    def get_ngrams(t):
        clean = re.sub(r"\s+", " ", t.lower())
        return Counter(clean[i : i + n] for i in range(len(clean) - n + 1))

    c1, c2 = get_ngrams(t1), get_ngrams(t2)
    keys = set(c1.keys()) | set(c2.keys())
    dot = sum(c1[k] * c2[k] for k in keys)
    n1 = math.sqrt(sum(v * v for v in c1.values()))
    n2 = math.sqrt(sum(v * v for v in c2.values()))
    return dot / (n1 * n2) if (n1 and n2) else 0.0


def compute_deltas(vectors, feature_indices=None):
    names = list(vectors.keys())
    dim = len(TOP50_FUNC_WORDS)
    idxs = feature_indices if feature_indices is not None else list(range(dim))

    # Compute mean and std across all corpora per feature
    means = []
    stds = []
    for j in idxs:
        vals = [vectors[nm][j] for nm in names]
        m = sum(vals) / len(vals)
        var = sum((v - m) ** 2 for v in vals) / len(vals)
        sd = math.sqrt(var) if var > 1e-12 else 1.0
        means.append(m)
        stds.append(sd)

    zvecs = {}
    for nm in names:
        zvecs[nm] = [(vectors[nm][j] - means[k]) / stds[k] for k, j in enumerate(idxs)]

    target_z = zvecs["Zodiac (Target)"]
    out = {}
    for nm in names:
        if nm == "Zodiac (Target)":
            continue
        vz = zvecs[nm]
        # Burrows' Delta (Manhattan mean absolute z-diff; LOWER = closer)
        b_delta = sum(abs(a - b) for a, b in zip(target_z, vz)) / len(idxs)
        # Wurzburg Cosine Delta (Cosine similarity of z-vectors; HIGHER = closer)
        dot = sum(a * b for a, b in zip(target_z, vz))
        na = math.sqrt(sum(a * a for a in target_z))
        nb = math.sqrt(sum(b * b for b in vz))
        cos_delta = dot / (na * nb) if (na and nb) else 0.0
        out[nm] = (b_delta, cos_delta)
    return out


def main():
    print("=" * 84)
    print("ZODIAC MASTER ROADMAP — STAGE 3 (%75): FORENSIC STYLOMETRY & AUTHORSHIP ATTRIBUTION")
    print("=" * 84)

    corpora = extract_corpora()
    profiles = {nm: structural_profile(txt) for nm, txt in corpora.items()}

    print("\n[1] STRUCTURAL RHYTHM & PUNCTUATION FINGERPRINT (REAL ARCHIVE.ORG CORPORA)")
    print("-" * 84)
    print(f"{'Corpus':24s} | {'Words':6s} | {'WLen':4s} | {'SLen':4s} | {'STTR':5s} | {'&/1k':5s} | {'Contr':5s} | {'?! /1k':6s}")
    print("-" * 84)
    for nm, pr in profiles.items():
        print(f"{nm:24s} | {pr['words']:6,d} | {pr['avg_wlen']:4.2f} | {pr['avg_slen']:4.1f} | "
              f"{pr['sttr_400']:5.3f} | {pr['amp_per_1k']:5.1f} | {pr['contr_per_1k']:5.1f} | {pr['q_ex_per_1k']:6.1f}")

    # 2. Burrows' Delta, Wurzburg Cosine Delta & Character 3/4-Gram Cosine
    fvecs = {nm: func_word_vector(txt) for nm, txt in corpora.items()}
    deltas = compute_deltas(fvecs)
    c3 = {nm: char_ngram_cosine(corpora["Zodiac (Target)"], txt, 3) for nm, txt in corpora.items() if nm != "Zodiac (Target)"}
    c4 = {nm: char_ngram_cosine(corpora["Zodiac (Target)"], txt, 4) for nm, txt in corpora.items() if nm != "Zodiac (Target)"}

    # 3. 500-Trial Bootstrap Feature-Subsampling Stability (30 of 50 function words)
    random.seed(42)
    burrows_wins = Counter()
    cosine_wins = Counter()
    trials = 500
    for _ in range(trials):
        sub = random.sample(range(len(TOP50_FUNC_WORDS)), 30)
        d_sub = compute_deltas(fvecs, sub)
        best_b = min(d_sub.items(), key=lambda x: x[1][0])[0]
        best_c = max(d_sub.items(), key=lambda x: x[1][1])[0]
        burrows_wins[best_b] += 1
        cosine_wins[best_c] += 1

    print("\n[2] AUTHORSHIP ATTRIBUTION SCORES VS ZODIAC LETTERS (RANKED BY WURZBURG COSINE DELTA)")
    print("-" * 84)
    print(f"{'Candidate Corpus':24s} | {'Burrows↓':8s} | {'CosDelta↑':9s} | {'Char3g↑':7s} | {'Char4g↑':7s} | {'Boot#1(Cos)':11s}")
    print("-" * 84)

    rows = []
    for nm, (bd, cd) in deltas.items():
        rows.append({
            "corpus": nm,
            "burrows_delta": round(bd, 4),
            "cosine_delta": round(cd, 4),
            "char3_cos": round(c3[nm], 4),
            "char4_cos": round(c4[nm], 4),
            "boot_burrows_pct": round(burrows_wins[nm] / trials * 100.0, 1),
            "boot_cosine_pct": round(cosine_wins[nm] / trials * 100.0, 1),
            "profile": profiles[nm],
        })
    rows.sort(key=lambda x: -x["cosine_delta"])

    for r in rows:
        print(f"{r['corpus']:24s} | {r['burrows_delta']:8.4f} | {r['cosine_delta']:+9.4f} | "
              f"{r['char3_cos']:7.4f} | {r['char4_cos']:7.4f} | {r['boot_cosine_pct']:5.1f}% ({r['boot_burrows_pct']:4.1f}% B)")

    # 4. Forensic Lexical / Thematic & Orthographic Marker Audit
    print("\n[3] FORENSIC LEXICAL, VIOLENCE/TECH & AMPERSAND MARKER AUDIT")
    print("-" * 84)
    markers = [
        ("Ampersand '&'", r"&"),
        ("Shall (formal modal)", r"\bshall\b"),
        ("Execute/Kill/Eliminate", r"\b(execute|kill|killing|killed|eliminate|eliminated|murder)\b"),
        ("Bomb/Explosive/Nitrate", r"\b(bomb|explosive|nitrate|fertilizer|gun|ammo|weapon)\b"),
        ("Police/Cops/Politicians", r"\b(police|cop|cops|politicians|bureaucrats|sheriff)\b"),
        ("Cipher/Code/Secret", r"\b(cipher|code|secret|clue|clew)\b"),
    ]
    for label, pat in markers:
        rx = re.compile(pat, re.I)
        counts_str = []
        for nm in ("Zodiac (Target)", "Paul Doerr (Archive)", "Ctrl1: LivingFree Other", "Ctrl3: 1965-68 Fanzines"):
            wc = profiles[nm]["words"]
            cnt = len(rx.findall(corpora[nm]))
            rate = cnt / wc * 1000.0
            short = nm.split(":")[0].replace(" (Target)", "").replace(" (Archive)", "")
            counts_str.append(f"{short}={cnt}({rate:.1f}/1k)")
        print(f"  {label:24s}: " + " | ".join(counts_str))

    out_path = os.path.join(DATASETS_DIR, "stylometry_results.json")
    with open(out_path, "w", encoding="utf-8") as of:
        json.dump({"zodiac_profile": profiles["Zodiac (Target)"], "rankings": rows}, of, indent=2)
    print(f"\n[SAVED] Full stylometry metrics exported -> {out_path}")
    print("=" * 84)
    print("STAGE 3 (FORENSIC STYLOMETRY) COMPLETE — CHECKPOINT 75%.")
    print("=" * 84)


if __name__ == "__main__":
    main()
