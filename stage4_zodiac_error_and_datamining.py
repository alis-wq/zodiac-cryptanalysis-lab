"""
Zodiac Master Roadmap - Stage 4 (%100 FINAL):
  Engine 1: Z408 & Z340 'Zodiac Error Algorithm' (Homophone-Cycle, Misspelling &
            Poisson/Binomial Error Probability Model applied to Z13 & Z32)
  Engine 2 (Extra Filter #1): Full-Corpus TF-IDF & Rare Concept Data Mining across
            ALL 18 Downloaded Archive.org Datasets (40.09 MB / 2.3M Lines)
  Engine 3 (Extra Filter #2): 4-Layer Bay Area Directory Elimination Funnel
            (183,535 Real Residents -> Male -> 1-Error Poisson-Justified Z13 ->
            Occupation/Location Signal Ranking) -> z13_final_elimination_funnel.csv
"""

import csv
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DATASETS_DIR = r"d:\zodiacsifreleri\datasets"

# Primary-source Z408 (Oranchak Ciphers.java)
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

Z340_CIPHER = (
    r"HER>pl^VPk|1LTG2dNp+B(#O%DWY.<*Kf)By:cM+UZGW()L#zHJSpp7^l8*V3pO++RK2_9M+ztjd|5FP+&4k/p8R^FlO-*dCkF>2D(#5+Kq%;2UcXGV.zL|(G2Jfj#O+_NYz+@L9d<M+b+ZR2FBcyA64K-zlUV+^J+Op7<FBy-U+R/5tE|DYBpbTMKO2<clRJ|*5T4M.+&BFz69Sy#+N|5FBc(;8RlGFN^f524b.cV4t++yBX1*:49CE>VUZ5-+|c.3zBK(Op^.fMqG2RcT+L16C<+FlWB|)L++)WCzWcPOSHT/()p|FkdW<7tB_YOB*-Cc>MDHNpkSzZO8A|K;+"
)

Z13 = ["A", "E", "N", "+", "8", "K", "8", "M", "8", "V", "N", "A", "M"]
ZODIAC_PROSE = (
    "Dear Editor This is the murderer of the 2 teenagers last Christmass at Lake Herman "
    "and the girl on the 4th of July near the golf course in Vallejo. In this cipher is my idenity. "
    "This is the Zodiac speaking. School children make nice targets I shall wipe out a school bus. "
    "I have grown rather angry with the police for their telling lies about me. So I shall change "
    "the way the collecting of slaves. My name is I am mildly cerous as to how much money you have "
    "on my head now. blue meannie bomb at the cop station teritory cid circut fiygure photoelectric "
    "switches bus bomb dud. The Map coupled with this code will tell you where the bomb is set. "
    "The Mt. Diablo code concerns Radians & # inches along the radians. Little list Mikado paradice."
)

# Verified Z408 plaintext errors/misspellings in first 390 chars (excluding 18-char filler tail)
Z408_ERRORS = [
    (73, "forrest", "forest", "spelling"),
    (97, "moat", "most", "encipherment/key-slip (A->S)"),
    (108, "dangeroue", "dangerous", "encipherment/key-slip (E->S)"),
    (112, "anamal", "animal", "spelling"),
    (145, "moat", "most", "encipherment/key-slip (A->S)"),
    (160, "experence", "experience", "spelling"),
    (227, "iathaewhen", "isthatwhen", "encipherment/key-slip (A->S, E->T)"),
    (261, "paradice", "paradise", "spelling"),
    (265, "snd", "and", "encipherment/key-slip (S->A)"),
    (273, "theihave", "theyihave", "omission"),
    (341, "sloidown", "slowdown", "encipherment/key-slip (I->W)"),
]


# ---------------------------------------------------------------------------
# ENGINE 1: Z408 & Z340 ZODIAC ERROR ALGORITHM (MARKOV / CYCLE / POISSON)
# ---------------------------------------------------------------------------
def run_engine1_error_algorithm():
    print("=" * 84)
    print("ENGINE 1: Z408 & Z340 'ZODIAC ERROR ALGORITHM' (CYCLE, POLYPHONE & POISSON MODEL)")
    print("=" * 84)

    body_c = Z408_CIPHER[:390]
    body_p = Z408_PLAIN[:390]

    # 1. Measure Homophone Cycle Regularity for every plaintext letter in Z408
    p_to_syms = defaultdict(list)
    for c, p in zip(body_c, body_p):
        p_to_syms[p].append(c)

    print("Z408 Homophone Cycle Analysis (Top 10 Most Frequent Plaintext Letters):")
    print(f"  {'Letter':6s} | {'Count':5s} | {'UniqueSyms':10s} | {'Back2BackRep':12s} | {'CycleEntropy':12s}")
    print("  " + "-" * 58)
    total_b2b = 0
    total_transitions = 0
    for p, seq in sorted(p_to_syms.items(), key=lambda x: -len(x[1]))[:10]:
        uniq = len(set(seq))
        b2b = sum(1 for i in range(len(seq) - 1) if seq[i] == seq[i + 1])
        total_b2b += b2b
        total_transitions += max(len(seq) - 1, 0)
        cnt = Counter(seq)
        ent = -sum((v / len(seq)) * math.log2(v / len(seq)) for v in cnt.values())
        print(f"  {p:6s} | {len(seq):5d} | {uniq:10d} | {b2b:12d} | {ent:10.3f} b")

    # 2. Empirical Error Rate & Poisson Probability for Z13 and Z32
    n_body = 390
    total_errs = len(Z408_ERRORS)
    enc_slips = sum(1 for e in Z408_ERRORS if "encipherment" in e[3])
    spell_errs = total_errs - enc_slips
    lam_total = total_errs / n_body
    lam_enc = enc_slips / n_body

    def poisson(lam_n, k):
        return (lam_n ** k) * math.exp(-lam_n) / math.factorial(k)

    print(f"\nEmpirical Z408 Error Rates (N = {n_body} body chars, excluding 18-char filler tail):")
    print(f"  Total verified anomalies   : {total_errs} ({lam_total*100:.2f}% per char)")
    print(f"  - Key/Encipherment slips   : {enc_slips} ({lam_enc*100:.2f}% per char; e.g., A/S/I triangle confusion)")
    print(f"  - Spelling/Omission errors : {spell_errs} ({spell_errs/n_body*100:.2f}% per char)")
    print(f"  - Back-to-back symbol reuse: {total_b2b}/{total_transitions} ({total_b2b/total_transitions*100:.1f}% — Zodiac actively avoided repeating same symbol!)")

    print("\nPoisson Error Forecast Applied to Unsolved Ciphers (Z13 & Z32):")
    for name, n_len in [("Z13 (N=13)", 13), ("Z32 (N=32)", 32)]:
        ln_tot = lam_total * n_len
        p0 = poisson(ln_tot, 0)
        p1 = poisson(ln_tot, 1)
        p2plus = 1.0 - p0 - p1
        print(f"  {name:10s} (expected={ln_tot:.2f} errs): P(0 err)={p0*100:5.1f}% | P(1 err)={p1*100:5.1f}% | P(>=2 err)={p2plus*100:5.1f}%")
    print("  -> FORENSIC IMPLICATION:")
    print("     * Z13 has a ~30.8% probability of >=1 Zodiac error -> justifies 1-error tier (ALFRED E NEUMAN & Filter #2)!")
    print("     * Z32 has a ~59.5% probability of >=1 Zodiac error -> strict 0-error solvers likely miss the true Z32 plaintext!")

    # 3. Z340 Structural Grid Comparison (Period-19 / 17-col symmetry check)
    z340_uniq = len(set(Z340_CIPHER))
    z408_uniq = len(set(Z408_CIPHER))
    print(f"\nCross-Cipher Complexity Progression (Zodiac Evolution 1969 -> 1970):")
    print(f"  Z408 (Jul 1969): {len(Z408_CIPHER):3d} chars | {z408_uniq:2d} unique syms | ratio={z408_uniq/408:.3f} | 0 transposition")
    print(f"  Z340 (Nov 1969): {len(Z340_CIPHER):3d} chars | {z340_uniq:2d} unique syms | ratio={z340_uniq/340:.3f} | 9-9-2 knight-move transposition")
    print(f"  Z13  (Apr 1970):  13 chars |  8 unique syms | ratio={8/13:.3f} | 3 unique '8' null/letter anchors")
    print(f"  Z32  (Jun 1970):  32 chars | 29 unique syms | ratio={29/32:.3f} | ultra-flat homophonic / alphanumeric")

    return {"lam_total": lam_total, "lam_enc": lam_enc}


# ---------------------------------------------------------------------------
# ENGINE 2 (EXTRA FILTER #1): FULL-CORPUS TF-IDF & RARE CONCEPT DATA MINING
# ---------------------------------------------------------------------------
WORD_RE = re.compile(r"[a-zA-Z]{3,}")
BASIC_STOPS = {
    "the", "and", "for", "that", "with", "this", "from", "have", "are", "was", "were",
    "not", "but", "you", "your", "they", "their", "them", "his", "her", "she", "him",
    "had", "has", "will", "would", "could", "should", "been", "being", "about", "into",
    "over", "after", "before", "under", "between", "through", "during", "without", "within",
    "there", "where", "when", "what", "which", "while", "who", "whom", "whose", "why", "how",
    "all", "any", "both", "each", "few", "more", "most", "other", "some", "such", "than",
    "too", "very", "can", "just", "only", "own", "same", "then", "also", "out", "one", "two",
    "our", "its", "may", "now", "way", "see", "get", "use", "like", "make", "time", "said",
    "page", "file", "date", "from", "here", "well", "much", "many", "even", "back", "still",
}


def run_engine2_full_corpus_datamining():
    print("\n" + "=" * 84)
    print("ENGINE 2 (EXTRA FILTER #1): FULL-CORPUS TF-IDF & CONCEPT DATA MINING (ALL 18 FILES)")
    print("=" * 84)

    manifest_path = os.path.join(DATASETS_DIR, "manifest.json")
    manifest = json.load(open(manifest_path, encoding="utf-8"))

    # Load all non-directory narrative documents for TF-IDF similarity vs Zodiac Prose
    docs = {"Zodiac_Letters_Target": ZODIAC_PROSE}
    for m in manifest:
        if m.get("status") != "OK":
            continue
        if m["category"] == "directory" and m["bytes"] > 1_500_000:
            continue  # 25MB/12MB Polk directories mined in Engine 3
        path = m["local_path"]
        txt = open(path, encoding="utf-8", errors="ignore").read()
        key = f"[{m['category']}] {m['local_file'][:34]}"
        docs[key] = txt

    # Build TF-IDF vectors (top informative terms >= 3 chars, not stopwords)
    doc_tfs = {}
    df = Counter()
    for name, txt in docs.items():
        toks = [w.lower() for w in WORD_RE.findall(txt) if w.lower() not in BASIC_STOPS]
        cnt = Counter(toks)
        total = max(len(toks), 1)
        doc_tfs[name] = {w: c / total for w, c in cnt.items()}
        for w in cnt:
            df[w] += 1

    n_docs = len(docs)
    idf = {w: math.log((n_docs + 1) / (df_w + 1)) + 1.0 for w, df_w in df.items()}

    def tfidf_vec(tf_dict):
        return {w: tf * idf[w] for w, tf in tf_dict.items()}

    vecs = {name: tfidf_vec(tf) for name, tf in doc_tfs.items()}
    z_vec = vecs["Zodiac_Letters_Target"]
    z_norm = math.sqrt(sum(v * v for v in z_vec.values()))

    sims = []
    for name, v in vecs.items():
        if name == "Zodiac_Letters_Target":
            continue
        shared = set(z_vec.keys()) & set(v.keys())
        dot = sum(z_vec[w] * v[w] for w in shared)
        vn = math.sqrt(sum(val * val for val in v.values()))
        cos = dot / (z_norm * vn) if (z_norm and vn) else 0.0
        # Top 5 highest-IDF shared terms driving the similarity
        top_shared = sorted(shared, key=lambda w: -(z_vec[w] * v[w]))[:5]
        sims.append((cos, name, top_shared))

    sims.sort(reverse=True)
    print(f"TF-IDF Cross-Document Mining ({len(docs)-1} Archive.org Narrative/Tech/FOIA Docs vs Zodiac):")
    print("-" * 84)
    for rank, (cos, name, shared) in enumerate(sims[:10], 1):
        print(f"  #{rank:02d} | TF-IDF Cos={cos:.4f} | {name:46s} | Key overlap: {', '.join(shared)}")

    # Concept-Cluster Co-Occurrence Scan across ALL 18 files (including directories!)
    concepts = {
        "ANFO/Explosives": re.compile(r"\b(ammonium|nitrate|fertilizer|dynamite|photoelectric|detonator|explosive|bomb)\b", re.I),
        "Cipher/Crypto": re.compile(r"\b(cryptogram|cipher|decipher|substitution|transposition|homophonic|radian|radians)\b", re.I),
        "Zodiac_Geo": re.compile(r"\b(mare\s+island|vallejo|benicia|berryessa|diablo|presidio|solano|fairfield|travis)\b", re.I),
        "Mikado/Literary": re.compile(r"\b(mikado|gilbert|sullivan|ko-ko|most\s+dangerous\s+game|paradice)\b", re.I),
    }
    print("\nConcept-Cluster Hit Matrix Across Archive Categories:")
    cat_hits = defaultdict(Counter)
    for m in manifest:
        if m.get("status") != "OK":
            continue
        cat = m["category"]
        # Read up to 2 MB of huge directories for concept summary, full file for all others
        with open(m["local_path"], "r", encoding="utf-8", errors="ignore") as f:
            txt = f.read(2_000_000)
        for cname, rx in concepts.items():
            cat_hits[cat][cname] += len(rx.findall(txt))

    print(f"  {'Category':16s} | {'ANFO/Expl':10s} | {'Cipher':8s} | {'ZodiacGeo':10s} | {'Mikado/Lit':10s}")
    print("  " + "-" * 64)
    for cat, cnts in sorted(cat_hits.items()):
        print(f"  {cat:16s} | {cnts['ANFO/Explosives']:10d} | {cnts['Cipher/Crypto']:8d} | "
              f"{cnts['Zodiac_Geo']:10d} | {cnts['Mikado/Literary']:10d}")


# ---------------------------------------------------------------------------
# ENGINE 3 (EXTRA FILTER #2): 4-LAYER BAY AREA RESIDENT ELIMINATION FUNNEL
# ---------------------------------------------------------------------------
STOP_WORDS = {
    "STREET", "AVENUE", "BLVD", "MARKET", "CALIFORNIA", "FRANCISCO", "OAKLAND", "ALAMEDA",
    "COMPANY", "CORP", "INC", "BUILDING", "OFFICE", "HOTEL", "BANK", "STORE", "SCHOOL",
    "CHURCH", "HOSPITAL", "COUNTY", "STATE", "CITY", "DEPT", "SERVICE", "NATIONAL",
    "PACIFIC", "WESTERN", "AMERICAN", "UNITED", "GENERAL", "PUBLIC", "CENTER", "AGENCY",
    "ASSOCIATION", "BROTHER", "BROTHERS", "SYSTEM", "SUPPLY", "MOTOR", "REALTY", "INSURANCE",
    "NORTH", "SOUTH", "EAST", "WEST", "PARK", "PLACE", "COURT", "DRIVE", "ROAD", "LANE",
    "MISSION", "VALLEY", "GOLDEN", "GATE", "BAY", "COAST", "UNION", "STANDARD", "FIRST",
    "SECOND", "THIRD", "FOURTH", "FIFTH", "HOME", "HOUSE", "CLUB", "HALL", "SHOP", "SALES",
    "WORKS", "MILLS", "IRON", "STEEL", "ELECTRIC", "POWER", "LIGHT", "WATER", "GAS", "OIL",
    "PRINTING", "PRESS", "NEWS", "TIMES", "POST", "STAR", "SUN", "TELEPHONE", "RAILWAY",
    "AUTO", "GARAGE", "TIRE", "PARTS", "TOOL", "MACHINE", "ENGINEERING", "CONSTRUCTION",
    "CLEANERS", "LAUNDRY", "TAILOR", "BARBER", "BEAUTY", "RESTAURANT", "CAFE", "TAVERN",
    "APARTMENTS", "APTS", "TRUST", "SAVINGS", "LOAN", "FINANCE", "BOARD", "BUREAU",
    "DISTRICT", "DIVISION", "DEPARTMENT", "FEDERAL", "MUNICIPAL", "CENTRAL", "MARINE",
    "NAVAL", "ARMY", "NAVY", "POLICE", "FIRE", "SHERIFF", "JUSTICE", "ATTORNEY", "REV",
    "MRS", "MISS", "WID", "THE", "AND", "FOR", "WITH", "FROM", "THIS", "THAT", "ALSO",
    "VALLEJO", "BERKELEY", "RICHMOND", "CONCORD", "MARTINEZ", "SAN", "SANTA", "LOS",
    "SUPERIOR", "SUPREME", "ASSEMBLY", "SENATE", "GOVERNOR", "SECRETARY", "TREASURER",
    "MEMBERS", "OFFICERS", "DIRECTORS", "MANAGERS", "LOCAL", "WHOLESALE", "RETAIL",
    "PRODUCTS", "EQUIPMENT", "MATERIALS", "CHEMICAL", "HARDWARE", "FURNITURE", "STORAGE",
    "EXPRESS", "FREIGHT", "SHIPPING", "WAREHOUSE", "BRIDGE", "FERRY", "ESTATE", "HOTEL",
}

FEMALE_RE = re.compile(
    r"\b(MRS|MISS|WID|WIDOW|MARY|PATRICIA|LINDA|BARBARA|ELIZABETH|MARIA|SUSAN|MARGARET|DOROTHY|"
    r"NANCY|KAREN|BETTY|HELEN|SANDRA|DONNA|CAROL|RUTH|SHARON|LAURA|SARAH|SHIRLEY|ANGELA|ANNA|"
    r"VIRGINIA|KATHLEEN|MARTHA|MARIE|JANET|CATHERINE|FRANCES|ANN|JOYCE|DIANE|ALICE|TERESA|DORIS|"
    r"GLORIA|EVELYN|JEAN|MILDRED|KATHERINE|JOAN|JUDITH|ROSE|JANICE|JUDY|BEVERLY|IRENE|JANE|MARILYN|"
    r"LOUISE|ANNE|WANDA|BONNIE|JULIA|RUBY|LOIS|PHYLLIS|NORMA|PAULA|DIANA|ANNIE|LILLIAN|EMILY|"
    r"ESTHER|EDITH|GLADYS|ETHEL|HAZEL|FLORENCE|CLARA|BERTHA|BESSIE|GRACE|EDNA|MABEL|GERTRUDE|"
    r"PEARL|LUCILLE|BEATRICE|AGNES|MARION|BERNICE|ELSIE|VIOLA|THELMA|MYRTLE|EVA|INEZ|ALMA|VERA|"
    r"STELLA|LEONA|LULA|MINNIE|MAE|ELLEN|ELEANOR|MARJORIE|PAULINE|LUCY|JUANITA|ANITA|SYLVIA|"
    r"JOSEPHINE|ROBERTA|AUDREY|VIVIAN|LORRAINE|DOLORES|CONSUELO|CARMEN|OPAL|VELMA|WILMA|IDA|ADA|"
    r"LOLA|NORA|CORA|DORA|FLORA|LENA|NINA|OLGA|RITA|ROSA|VERNA|WANDA|ZELLA|HATTIE|MATTIE|NETTIE)\b",
    re.I,
)

# High-signal Zodiac-profile occupations & locations in Polk City Directories
HIGH_SIGNAL_RE = re.compile(
    r"\b(USN|USAF|USMC|USA|NAVY|ARMY|MARE|SHIPYD|SHIPYARD|MACH|MACHINIST|ELEC|ELECTR|ENG|ENGR|"
    r"CHEM|TECH|MECH|PRNTR|PRINTER|DRFTSMN|DRAFTSMAN|TOOLMKR|WELD|RADIO|RADAR|POLICE|GUARD|"
    r"WATCHMN|CLK|CLERK|PNTR|PAINTER|DRIVER|CHAUFFEUR|CAB|TAXI|PRESIDIO|WASHINGTON|CHERRY|MAPLE|"
    r"PACIFIC|GEARY|MASON|POST|SUTTER|BUSH|PINE|VALLEJO|SOLANO)\b",
    re.I,
)

POLK_RE = re.compile(r"^([A-Z][A-Za-z']{2,11})\s+([A-Z][A-Za-z]{2,10})(?:\s+([A-Z])\.?)?(?:\s|$|\()")
ROSTER_RE = re.compile(r"\b([A-Z][a-z]{2,10})\s+(?:([A-Z])\.?\s+)?([A-Z][a-z]{2,11})\b")


def z13_1err_check(txt):
    """Exact 1-error homophonic check on identity Z13: A(0,11), N(2,10), 8(4,6,8), M(7,12)."""
    fails = []
    errs = 0
    if txt[0] != txt[11]:
        errs += 1
        fails.append(f"A:{txt[0]}{txt[11]}")
    if txt[2] != txt[10]:
        errs += 1
        fails.append(f"N:{txt[2]}{txt[10]}")
    if txt[7] != txt[12]:
        errs += 1
        fails.append(f"M:{txt[7]}{txt[12]}")
    if errs > 1:
        return errs, fails
    c4, c6, c8 = txt[4], txt[6], txt[8]
    if c4 == c6 == c8:
        pass
    elif c4 == c6 or c4 == c8 or c6 == c8:
        errs += 1
        fails.append(f"8:{c4}{c6}{c8}")
    else:
        errs += 2
        fails.append(f"8:{c4}{c6}{c8}")
    return errs, fails


def run_engine3_elimination_funnel():
    print("\n" + "=" * 84)
    print("ENGINE 3 (EXTRA FILTER #2): 4-LAYER BAY AREA RESIDENT ELIMINATION FUNNEL (1-ERR POISSON)")
    print("=" * 84)

    manifest = json.load(open(os.path.join(DATASETS_DIR, "manifest.json"), encoding="utf-8"))
    dir_files = [m for m in manifest if m.get("status") == "OK" and m["category"] in ("directory", "military_tech")]

    seen_residents = set()
    stage_counts = Counter()
    shortlist = {}  # txt -> dict

    for m in dir_files:
        is_polk = "Polk" in m["label"]
        src = m["label"][:30]
        with open(m["local_path"], "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                s = line.strip()
                if len(s) < 8 or len(s) > 160:
                    continue
                matches = []
                if is_polk:
                    mt = POLK_RE.match(s)
                    if mt:
                        ln, fn, mi = mt.group(1), mt.group(2), mt.group(3)
                        if ln[0].isupper() and fn[0].isupper() and (fn.isupper() or fn[1:].islower()):
                            matches.append((fn, mi, ln))
                else:
                    for mt in ROSTER_RE.finditer(s):
                        matches.append((mt.group(1), mt.group(2), mt.group(3)))

                for fn, mi, ln in matches:
                    fn_u = re.sub(r"[^A-Z]", "", fn.upper())
                    ln_u = re.sub(r"[^A-Z]", "", ln.upper())
                    mi_u = re.sub(r"[^A-Z]", "", mi.upper()) if mi else ""
                    if len(fn_u) < 3 or len(ln_u) < 3 or fn_u in STOP_WORDS or ln_u in STOP_WORDS or fn_u == ln_u:
                        continue
                    if not (any(v in fn_u for v in "AEIOUY") and any(v in ln_u for v in "AEIOUY")):
                        continue

                    rkey = f"{fn_u} {mi_u} {ln_u}".strip()
                    if rkey not in seen_residents:
                        seen_residents.add(rkey)
                        stage_counts["L0_all_unique_residents"] += 1

                    # Test 13-char forms
                    forms = [(f"{fn_u} {ln_u}", fn_u + ln_u)]
                    if mi_u:
                        forms.append((f"{fn_u} {mi_u} {ln_u}", fn_u + mi_u + ln_u))

                    for disp, txt in forms:
                        if len(txt) != 13:
                            continue
                        stage_counts["L1_len13_candidates"] += 1
                        if FEMALE_RE.search(fn_u) or re.search(r"\b(Mrs|Miss|wid)\b", s, re.I):
                            continue
                        stage_counts["L2_male_len13"] += 1

                        errs, fails = z13_1err_check(txt)
                        if errs > 1:
                            continue
                        stage_counts["L3_z13_0or1err_male"] += 1

                        sig_hits = HIGH_SIGNAL_RE.findall(s)
                        has_sig = len(sig_hits) > 0
                        if has_sig:
                            stage_counts["L4_high_signal_occ_loc"] += 1

                        rec = {
                            "errs": errs,
                            "display": disp,
                            "txt": txt,
                            "fail": ",".join(fails) if fails else "EXACT",
                            "signals": ",".join(sorted(set(h.upper() for h in sig_hits))),
                            "sig_count": len(set(h.upper() for h in sig_hits)),
                            "source": src,
                            "context": s[:105],
                        }
                        if txt not in shortlist or rec["sig_count"] > shortlist[txt]["sig_count"]:
                            shortlist[txt] = rec

    ranked = sorted(shortlist.values(), key=lambda x: (x["errs"], -x["sig_count"], x["display"]))
    out_csv = os.path.join(DATASETS_DIR, "z13_final_elimination_funnel.csv")
    with open(out_csv, "w", newline="", encoding="utf-8") as cf:
        w = csv.DictWriter(cf, fieldnames=["errs", "display", "txt", "fail", "signals", "sig_count", "source", "context"])
        w.writeheader()
        w.writerows(ranked)

    print("4-Layer Elimination Funnel Attrition (Real Bay Area Directories):")
    print(f"  Layer 0 — Unique Bay Area Residents Parsed     : {stage_counts['L0_all_unique_residents']:7,d}")
    print(f"  Layer 1 — Exact 13-Letter Name Forms           : {stage_counts['L1_len13_candidates']:7,d}")
    print(f"  Layer 2 — Male-Only Filter                     : {stage_counts['L2_male_len13']:7,d}")
    print(f"  Layer 3 — Z13 Poisson 0-or-1-Error Survivors   : {len(ranked):7,d} unique real men!")
    print(f"  Layer 4 — High-Signal Occupation/SF-Corridor   : {sum(1 for r in ranked if r['sig_count'] > 0):7,d} prioritized men")
    print(f"  Saved complete shortlist -> {out_csv}\n")

    print("--- TOP 15 REAL BAY AREA MALE RESIDENTS SURVIVING ALL 4 ELIMINATION LAYERS ---")
    for i, r in enumerate(ranked[:15], 1):
        sig_str = r["signals"] if r["signals"] else "NONE"
        print(f"  #{i:02d} [{r['errs']}-ERR | fail={r['fail']:6s} | sig={sig_str:16s}] {r['display']:20s} ({r['source'][:20]})")
        print(f"       OCR: {r['context']}")

    print("\n" + "=" * 84)
    print("STAGE 4 (%100 FINAL — ERROR ALGORITHM & DATA-MINING ELIMINATION) COMPLETE!")
    print("=" * 84)


if __name__ == "__main__":
    run_engine1_error_algorithm()
    run_engine2_full_corpus_datamining()
    run_engine3_elimination_funnel()
