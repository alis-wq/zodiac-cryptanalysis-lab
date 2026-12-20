"""
Zodiac Z13 Cipher - Deepening Analysis (Checkpoint 2B: 50% -> 60%)
  Section 1: The '8 K 8 M 8' (X _ X _ X) Core Bottleneck Analysis
  Section 2: Exact (0-Error) & 1-Error Zodiac-Typo Search (Expanded Corpus + MR/DR/JR/SR)
  Section 3: Deep '8'-as-Delimiter (4|1|1|4) Name & English Word Phrase Search
  Section 4: Sliding-Window Scan of Zodiac Letters, The Mikado & Most Dangerous Game

Cipher: A E N + 8 K 8 M 8 V N A M (Length: 13, Pattern: 1 2 3 4 5 6 5 7 5 8 3 1 7)
"""

from collections import Counter

CIPHER = ["A", "E", "N", "+", "8", "K", "8", "M", "8", "V", "N", "A", "M"]
N = len(CIPHER)

# Repeat groups (0-indexed)
GROUPS_ID = [
    ("A", (0, 11)),
    ("N", (2, 10)),
    ("8", (4, 6, 8)),
    ("M", (7, 12)),
]

GROUPS_REV = [
    ("M", (0, 5)),
    ("A", (1, 12)),
    ("N", (2, 10)),
    ("8", (4, 6, 8)),
]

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
    "SP": 1.1, "SN": 1.0, "SW": 1.0, "EY": 1.0, "AW": 1.0, "AU": 1.0, "AI": 1.2, "EI": 1.0,
    "EO": 1.0, "EU": 0.9, "OA": 0.9, "OI": 0.9, "UE": 1.0, "UI": 0.9, "YA": 0.8,
}
VOWELS = set("AEIOUY")


def bigram_score(text):
    sc = 0.0
    for i in range(len(text) - 1):
        sc += COMMON_BIGRAMS.get(text[i : i + 2], -0.7)
    vr = sum(1 for c in text if c in VOWELS) / len(text)
    sc -= abs(vr - 0.38) * 6.0
    return sc


def homophonic_errors(text, groups):
    mismatches = 0
    satisfied = 0
    fails = []
    for sym, idxs in groups:
        ch0 = text[idxs[0]]
        if len(idxs) == 2:
            ch1 = text[idxs[1]]
            if ch0 == ch1:
                satisfied += 1
            else:
                mismatches += 1
                fails.append(f"{sym}:{ch0}{ch1}")
        else:
            chars = [text[i] for i in idxs]
            if chars[0] == chars[1] == chars[2]:
                satisfied += 1
            else:
                mc = Counter(chars).most_common(1)[0][1]
                mismatches += len(chars) - mc
                fails.append(f"{sym}:{''.join(chars)}")
    return mismatches, satisfied, fails


def is_strict(cipher_syms, text):
    c2p = {}
    p2c = {}
    for c, p in zip(cipher_syms, text):
        if c in c2p and c2p[c] != p:
            return False
        if p in p2c and p2c[p] != c:
            return False
        c2p[c] = p
        p2c[p] = c
    return True


# Expanded 1960s-70s US male first names (~220)
FIRST_NAMES = sorted(set([
    "AARON", "ADAM", "ALAN", "ALBERT", "ALEC", "ALEX", "ALFRED", "ALLAN", "ALLEN",
    "ANDREW", "ANDY", "ANTHONY", "ARNOLD", "ARTHUR", "AUSTIN", "BARRY", "BEN", "BENJAMIN",
    "BERNARD", "BILL", "BILLY", "BOB", "BOBBY", "BRAD", "BRADLEY", "BRENT", "BRETT",
    "BRIAN", "BRUCE", "BRYAN", "BYRON", "CALVIN", "CARL", "CECIL", "CHAD", "CHARLES",
    "CHARLIE", "CHESTER", "CHRIS", "CLARK", "CLAUDE", "CLAY", "CLINTON", "CLYDE", "CODY",
    "COLIN", "CONRAD", "COREY", "CRAIG", "CURTIS", "DALE", "DALLAS", "DAN", "DANIEL",
    "DANNY", "DARRELL", "DARREN", "DAVE", "DAVID", "DEAN", "DENNIS", "DEREK", "DICK",
    "DON", "DONALD", "DOUG", "DOUGLAS", "DUANE", "DUSTIN", "DWIGHT", "DYLAN", "EARL",
    "EDDIE", "EDGAR", "EDWARD", "EDWIN", "ELMER", "EMIL", "ERIC", "ERIK", "ERNEST",
    "EUGENE", "EVAN", "FLOYD", "FRANCIS", "FRANK", "FRED", "FREDERICK", "GARY", "GENE",
    "GEORGE", "GERALD", "GILBERT", "GLEN", "GLENN", "GORDON", "GRADY", "GRANT", "GREG",
    "GREGORY", "GUY", "HANK", "HAROLD", "HARRY", "HARVEY", "HENRY", "HERBERT", "HERMAN",
    "HOMER", "HOWARD", "HUGH", "IAN", "IRA", "ISAAC", "IVAN", "JACK", "JACOB", "JAMES",
    "JARED", "JASON", "JAY", "JEFF", "JEFFREY", "JERRY", "JESSE", "JIM", "JIMMY", "JOE",
    "JOEL", "JOHN", "JOHNNY", "JON", "JONATHAN", "JORDAN", "JOSEPH", "JOSH", "JUAN",
    "JUSTIN", "KARL", "KEITH", "KELLY", "KEN", "KENNETH", "KENT", "KEVIN", "KIRK",
    "KURT", "KYLE", "LANCE", "LANE", "LARRY", "LAWRENCE", "LEE", "LEO", "LEON",
    "LEONARD", "LEROY", "LESLIE", "LESTER", "LEWIS", "LLOYD", "LOGAN", "LOUIS", "LUKE",
    "LYLE", "LYNN", "MALCOLM", "MARC", "MARK", "MARSHALL", "MARTIN", "MARVIN", "MASON",
    "MATT", "MATTHEW", "MAX", "MELVIN", "MICHAEL", "MIKE", "MILES", "MILTON", "MITCHELL",
    "MORRIS", "NATHAN", "NEAL", "NEIL", "NELSON", "NICK", "NOAH", "NOEL", "NORMAN",
    "OLIVER", "OMAR", "OSCAR", "OTIS", "OWEN", "PAT", "PATRICK", "PAUL", "PERRY", "PETE",
    "PETER", "PHIL", "PHILIP", "RALPH", "RANDY", "RAY", "RAYMOND", "REX", "RICHARD",
    "RICK", "RICKY", "ROB", "ROBERT", "ROBIN", "RODNEY", "ROGER", "ROLAND", "RON",
    "RONALD", "ROSS", "ROY", "RUSSELL", "RYAN", "SAM", "SAMUEL", "SCOTT", "SEAN",
    "SETH", "SHANE", "SIDNEY", "SIMON", "STAN", "STANLEY", "STEVE", "STEVEN", "STEWART",
    "STUART", "TED", "TERRY", "THOMAS", "TIM", "TIMOTHY", "TODD", "TOM", "TOMMY", "TONY",
    "TRACY", "TRAVIS", "TROY", "TYLER", "VERNON", "VICTOR", "VINCENT", "WADE", "WALTER",
    "WARREN", "WAYNE", "WESLEY", "WILL", "WILLIAM", "WILLIE", "ZACH", "ZACK",
]))

# Expanded US surnames + Zodiac-linked names (~210)
LAST_NAMES = sorted(set([
    "ABBOTT", "ADAMS", "ALEXANDER", "ALLEN", "ANDERSON", "ANDREWS", "ARMSTRONG", "ARNOLD",
    "AUSTIN", "BAILEY", "BAKER", "BALDWIN", "BARNES", "BARRETT", "BATES", "BECK", "BELL",
    "BENNETT", "BENSON", "BERRY", "BEST", "BISHOP", "BLACK", "BLAIR", "BLAKE", "BOND",
    "BOWEN", "BOYD", "BRADLEY", "BRADY", "BROOKS", "BROWN", "BRYAN", "BRYANT", "BUJOK",
    "BURKE", "BURNS", "BURTON", "BUSH", "BUTLER", "BYRD", "CAMPBELL", "CARLSON", "CARR",
    "CARROLL", "CARTER", "CASEY", "CHANDLER", "CHAPMAN", "CLARK", "CLARKE", "CLAY",
    "COLE", "COLEMAN", "COLLINS", "COOK", "COOPER", "COX", "CRAIG", "CRAWFORD", "CROSS",
    "CRUZ", "CUNNINGHAM", "CURTIS", "DANIELS", "DAVIS", "DAWSON", "DEAN", "DIAZ", "DIXON",
    "DOERR", "DOUGLAS", "DOYLE", "DUNCAN", "DUNN", "EDWARDS", "ELLIOTT", "ELLIS", "EVANS",
    "FISHER", "FLEMING", "FLETCHER", "FLORES", "FORD", "FOSTER", "FOWLER", "FOX", "FRANK",
    "FREEMAN", "FULLER", "GAIKOWSKI", "GARCIA", "GARDNER", "GARRETT", "GIBSON", "GILBERT",
    "GORDON", "GRAHAM", "GRANT", "GRAVES", "GRAY", "GREEN", "GREENE", "GREGORY", "GRIFFIN",
    "HALL", "HAMILTON", "HANSEN", "HANSON", "HARDY", "HARPER", "HARRIS", "HART", "HARVEY",
    "HAWKINS", "HAYES", "HENDERSON", "HENRY", "HICKS", "HILL", "HODEL", "HOFFMAN", "HOLLIS",
    "HOLMES", "HOLT", "HOOVER", "HOPKINS", "HORTON", "HOWARD", "HOWELL", "HUDSON", "HUGHES",
    "HUNT", "HUNTER", "JACKSON", "JACOBS", "JAMES", "JENKINS", "JENSEN", "JOHNSON", "JONES",
    "JORDAN", "KANE", "KEANE", "KELLER", "KELLEY", "KELLY", "KENNEDY", "KERR", "KIM",
    "KING", "KNIGHT", "LANE", "LARSEN", "LARSON", "LAWRENCE", "LAWSON", "LEARY", "LEE",
    "LEWIS", "LITTLE", "LONG", "LOPEZ", "LOVE", "LOWE", "LUCAS", "LYNCH", "LYONS", "MANALLI",
    "MANN", "MANSON", "MARSH", "MARSHALL", "MARTIN", "MARTINEZ", "MASON", "MATTHEWS", "MAY",
    "MEYER", "MILES", "MILLER", "MILLS", "MITCHELL", "MOORE", "MORGAN", "MORRIS", "MORTON",
    "MOSS", "MURPHY", "MURRAY", "MYERS", "NASH", "NEAL", "NELSON", "NEUMAN", "NEWMAN",
    "NEWTON", "NICHOLS", "NOLAN", "NORMAN", "NORRIS", "OBRIEN", "OHARE", "OLIVER", "OLSON",
    "OWENS", "PAGE", "PALMER", "PARK", "PARKER", "PARKS", "PATEL", "PATTERSON", "PAUL",
    "PAYNE", "PEARSON", "PEREZ", "PERRY", "PETERS", "PETERSON", "PHILLIPS", "PIERCE",
    "PORTER", "POSTE", "POWELL", "PRICE", "QUINN", "RAMIREZ", "RAY", "REED", "REID",
    "REYES", "REYNOLDS", "RHODES", "RICE", "RICHARDS", "RICHARDSON", "RILEY", "ROBERTS",
    "ROBINSON", "RODRIGUEZ", "ROGERS", "ROSE", "ROSS", "ROWE", "RUSSELL", "RYAN", "SANDERS",
    "SCHMIDT", "SCOTT", "SHARP", "SHAW", "SIMMONS", "SIMPSON", "SIMS", "SMITH", "SNYDER",
    "SPENCER", "STEELE", "STEPHENS", "STEVENS", "STEWART", "STONE", "STUART", "SULLIVAN",
    "SUTTON", "TAYLOR", "TERRY", "THOMAS", "THOMPSON", "TODD", "TORRES", "TUCKER", "TURNER",
    "VANCE", "WADE", "WAGNER", "WALKER", "WALLACE", "WALSH", "WARD", "WARNER", "WARREN",
    "WATKINS", "WATSON", "WEBB", "WEBER", "WELCH", "WELLS", "WEST", "WHEELER", "WHITE",
    "WILLIAMS", "WILLIAMSON", "WILLIS", "WILSON", "WOLF", "WOOD", "WOODS", "WRIGHT",
    "YATES", "YOUNG", "ZODIAC",
]))

# Expanded English / Zodiac words (heavy on 4-letter words for delimiter tests)
WORDS = sorted(set([
    "A", "I", "E", "O", "AM", "AN", "AS", "AT", "BE", "BY", "DO", "DR", "GO", "HE", "IF",
    "IN", "IS", "IT", "JR", "ME", "MR", "MY", "NO", "OF", "ON", "OR", "SO", "SR", "TO",
    "UP", "US", "WE",
    "ALL", "AND", "ARE", "BAD", "CAN", "DIE", "END", "EYE", "FAR", "FOR", "FUN", "GOD",
    "GUN", "HAS", "HER", "HIM", "HIS", "HOW", "KEY", "LET", "LIE", "MAD", "MAN", "MEN",
    "NEW", "NOT", "NOW", "OLD", "ONE", "OUR", "OUT", "OWN", "PAY", "RED", "RUN", "SAW",
    "SAY", "SEE", "SIN", "SKY", "SON", "SUN", "THE", "TOO", "TRY", "TWO", "USE", "WAR",
    "WAY", "WHO", "WHY", "WIN", "YES", "YOU",
    "ABLE", "ALSO", "AREA", "BACK", "BEST", "BLUE", "BODY", "BORN", "CALL", "CAME",
    "CANT", "CITY", "CODE", "COLD", "COME", "DARK", "DEAD", "DEAR", "DOES", "DONE",
    "DOOR", "DOWN", "EACH", "EAST", "ELSE", "EVEN", "EVER", "EVIL", "EYES", "FACE",
    "FACT", "FAIL", "FAKE", "FALL", "FEAR", "FIND", "FIRE", "FIVE", "FOOL", "FOUR",
    "FREE", "FROM", "GAME", "GAVE", "GIRL", "GIVE", "GONE", "GOOD", "GRAY", "GUNS",
    "HAND", "HARD", "HATE", "HAVE", "HEAD", "HEAR", "HELP", "HERE", "HIDE", "HIGH",
    "HINT", "HOLD", "HOME", "HOPE", "HUNT", "HURT", "IDEA", "INTO", "JOKE", "JUST",
    "KEEP", "KILL", "KIND", "KING", "KNEW", "KNOW", "LAKE", "LAST", "LATE", "LEAD",
    "LEFT", "LESS", "LIFE", "LIKE", "LINE", "LIST", "LIVE", "LOCK", "LONG", "LOOK",
    "LORD", "LOSE", "LOST", "LOVE", "MADE", "MAKE", "MANY", "MARK", "MASK", "MEAN",
    "MEET", "MIND", "MINE", "MISS", "MOON", "MORE", "MOST", "MOVE", "MUCH", "MUST",
    "NAME", "NEAR", "NEED", "NEXT", "NICE", "NONE", "NOTE", "ONCE", "ONLY", "OPEN",
    "OVER", "PAGE", "PAIN", "PART", "PASS", "PAST", "PATH", "PLAY", "PLOT", "RAIN",
    "READ", "REAL", "REST", "RIDE", "RING", "ROAD", "ROCK", "ROOM", "RULE", "SAFE",
    "SAID", "SAME", "SAVE", "SEEK", "SEEN", "SELF", "SELL", "SEND", "SENT", "SHOW",
    "SIDE", "SIGN", "SING", "SINS", "SLOW", "SOME", "SONG", "SOON", "SOUL", "STAR",
    "STAY", "STEP", "STOP", "SURE", "TAKE", "TALK", "TELL", "THAN", "THAT", "THEM",
    "THEN", "THEY", "THIS", "TIME", "TOLD", "TOOK", "TOWN", "TRAP", "TRUE", "TURN",
    "TYPE", "UNIT", "USED", "VERY", "WAIT", "WAKE", "WALK", "WALL", "WANT", "WARN",
    "WEEK", "WELL", "WENT", "WERE", "WEST", "WHAT", "WHEN", "WILL", "WITH", "WONT",
    "WORD", "WORK", "YEAR", "ZERO",
    "ALONE", "ANGEL", "BEING", "BLACK", "BLADE", "BLOOD", "CATCH", "CAUSE", "CLEAR",
    "CLOSE", "COULD", "COUNT", "CRIME", "CROSS", "DEATH", "DEMON", "DEVIL", "DOING",
    "DREAM", "ENJOY", "EVERY", "FALSE", "FOUND", "GHOST", "GUESS", "HEART", "HELLO",
    "HUMAN", "KILLER", "KILLS", "KNIFE", "KNOWN", "LAUGH", "LEAVE", "LIVED", "LIVES",
    "MAGIC", "MAKES", "MONEY", "NAMED", "NAMES", "NEVER", "NIGHT", "NORTH", "OTHER",
    "PLACE", "POINT", "POWER", "PRICE", "PROOF", "RIGHT", "SATAN", "SCORE", "SHALL",
    "SIGNS", "SLAVE", "SMILE", "SOLVE", "SORRY", "SOUTH", "SPEAK", "SPELL", "STILL",
    "STORY", "TAKEN", "THERE", "THING", "THINK", "THREE", "TODAY", "TRUTH", "UNDER",
    "UNTIL", "VOICE", "WATCH", "WATER", "WHERE", "WHICH", "WHILE", "WHITE", "WORDS",
    "WORLD", "WOULD", "WRITE", "WRONG", "YOURS",
    "ANIMAL", "BEHIND", "BETTER", "CAUGHT", "CIPHER", "CLEVER", "COMING", "ESCAPE",
    "FATHER", "FORGET", "FOREST", "FRIEND", "HIDDEN", "HUNTER", "INSANE", "KILLED",
    "KILLER", "LETTER", "LITTLE", "LIVING", "MASTER", "MEMORY", "MIKADO", "MURDER",
    "MYSELF", "NUMBER", "PEOPLE", "PERSON", "POLICE", "PUZZLE", "REALLY", "REASON",
    "REBORN", "SECRET", "SHADOW", "SIMPLE", "SLAVES", "SYMBOL", "TARGET", "TERROR",
    "THINGS", "VICTIM", "WONDER", "ZODIAC",
    "ALFRED", "NEUMAN", "DRACULA", "KILLERS", "LOOKING", "MESSAGE", "MYSTERY",
    "NOTHING", "PARADISE", "TELLING", "TONIGHT", "TRYING", "WITHOUT", "WAITING",
]))

TITLES = ["MR", "DR", "JR", "SR"]


def generate_and_analyze():
    print("=" * 76)
    print("ZODIAC Z13 — DEEPENING ANALYSIS (CHECKPOINT 2B: 50% -> 60%)")
    print(f"Cipher: {' '.join(CIPHER)}  |  Core: pos 5..9 = '8 K 8 M 8' (X _ X _ X)")
    print("=" * 76)

    ln_by_len = {}
    for ln in LAST_NAMES:
        ln_by_len.setdefault(len(ln), []).append(ln)
    w_by_len = {}
    for w in WORDS:
        w_by_len.setdefault(len(w), []).append(w)

    # Trackers
    core_letter_counts = Counter()
    core_samples = {}  # letter -> list of (score, display)
    exact_hits = []
    one_err_hits = []
    seen_txt = set()

    def process(kind, display, txt):
        if txt in seen_txt:
            return
        seen_txt.add(txt)

        # Core check: pos 4 == 6 == 8
        c_let = txt[4]
        if c_let == txt[6] == txt[8]:
            core_letter_counts[c_let] += 1
            if c_let not in core_samples or len(core_samples[c_let]) < 4:
                core_samples.setdefault(c_let, []).append((bigram_score(txt), display, txt[4:9]))

        # Identity homophonic error check
        err_id, sat_id, fails_id = homophonic_errors(txt, GROUPS_ID)
        if err_id == 0:
            strict = is_strict(CIPHER, txt)
            exact_hits.append((0, strict, "identity", kind, display, txt, bigram_score(txt), "NONE"))
        elif err_id == 1:
            one_err_hits.append((1, False, "identity", kind, display, txt, bigram_score(txt), ",".join(fails_id)))

        # Reversed check (only exact 0-error to avoid flooding 1-error)
        err_rv, _, _ = homophonic_errors(txt, GROUPS_REV)
        if err_rv == 0:
            strict = is_strict(list(reversed(CIPHER)), txt)
            exact_hits.append((0, strict, "reversed", kind, display, txt, bigram_score(txt), "NONE"))

    # 1. First + Last
    for fn in FIRST_NAMES:
        rem = N - len(fn)
        for ln in ln_by_len.get(rem, []):
            process("Name", f"{fn} {ln}", fn + ln)

    # 2. First + MiddleInitial + Last (sample high-impact initials + full loop for common lengths)
    # Using all 26 letters is fast because we only scan exact length-12 pairs.
    for fn in FIRST_NAMES:
        rem = N - len(fn) - 1
        l_list = ln_by_len.get(rem, [])
        if not l_list:
            continue
        for ln in l_list:
            # Fast core pre-check? No, we want 1-err too, so check compactly.
            base_pre = fn
            base_post = ln
            # Check if A(0,11), N(2,10), M(7,12) are mostly satisfied before checking all 26 MIs
            for mi in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                txt = base_pre + mi + base_post
                # Quick rejection: need at most 1 mismatch across 4 groups
                err_cnt = 0
                if txt[0] != txt[11]:
                    err_cnt += 1
                if txt[2] != txt[10]:
                    err_cnt += 1
                if txt[7] != txt[12]:
                    err_cnt += 1
                if err_cnt <= 1:
                    c4, c6, c8 = txt[4], txt[6], txt[8]
                    if c4 == c6 == c8:
                        pass
                    elif c4 == c6 or c4 == c8 or c6 == c8:
                        err_cnt += 1
                    else:
                        err_cnt += 2
                    if err_cnt <= 1:
                        process("First+MI+Last", f"{fn} {mi} {ln}", txt)
                # Still count cores cleanly
                if txt[4] == txt[6] == txt[8]:
                    core_letter_counts[txt[4]] += 1
                    if txt[4] not in core_samples or len(core_samples[txt[4]]) < 3:
                        core_samples.setdefault(txt[4], []).append((bigram_score(txt), f"{fn} {mi} {ln}", txt[4:9]))

    # 3. Title + First + Last (MR/DR/JR/SR) & First + Last + JR/SR
    for title in TITLES:
        for fn in FIRST_NAMES:
            rem = N - len(title) - len(fn)
            if rem <= 0:
                continue
            for ln in ln_by_len.get(rem, []):
                process("Title+Name", f"{title} {fn} {ln}", title + fn + ln)
        for fn in FIRST_NAMES:
            rem = N - len(fn) - len(title)
            if rem <= 0:
                continue
            for ln in ln_by_len.get(rem, []):
                process("Name+Suffix", f"{fn} {ln} {title}", fn + ln + title)

    # 4. Two-word English / Zodiac taunt phrases
    for w1 in WORDS:
        rem = N - len(w1)
        for w2 in w_by_len.get(rem, []):
            process("Phrase-2", f"{w1} {w2}", w1 + w2)

    # 5. Famous Zodiac / Mikado / Most Dangerous Game quotes sliding window
    quotes = [
        ("Z408 Opening", "ILIKEKILLINGPEOPLEBECAUSEITISSOUCHFUNITISMOREFUNTHANKILLINGWILDGAMEINTHEFORRESTBECAUSEMANISTHEMOSTDANGEROUSANIMALOFALL"),
        ("Z408 Name", "IWILLNOTGIVEYOUMYNAMEBECAUSEYOUWILLTRYTOSLOWDOWNORSTOPMYCOLLECTINGOFSLAVESFORMYAFTERLIFE"),
        ("Z340 Opening", "IHOPEYOUAREHAVINGLOTSOFFUNINTRYINGTOCATCHMETHATWASNTMETHATWASONTHTVSHOWWHICHBRINGSUPAPOINTABOUTME"),
        ("Z340 Mid", "IAMNOTAFRAIDOFTHEGASCHAMBERBECAUSEITWILLSENDMETOPARADICEALLTHESOONERBECAUSEINOWHAVEENOUGHSLAVESTOWORKFORME"),
        ("Mikado Quote", "AS SOMEDAY IT MAY HAPPEN THAT A VICTIM MUST BE FOUND IVE GOT A LITTLE LIST".replace(" ", "")),
        ("Most Dangerous Game", "THEMOSTDEANGEROUSGAMEISTHEHUNTINGOFMANBYZAROFFANDSANGERRAINSFORD"),
        ("Zodiac Taunt", "MYNAMEISZODIACANDYOUWILLNEVERCATCHMEBECAUSEIAMSMARTTHANPOLICE"),
    ]
    quote_hits = []
    for qname, qtext in quotes:
        for i in range(len(qtext) - N + 1):
            win = qtext[i : i + N]
            err_id, _, fails_id = homophonic_errors(win, GROUPS_ID)
            if err_id <= 1:
                quote_hits.append((err_id, "identity", qname, win, ",".join(fails_id)))
            err_rv, _, fails_rv = homophonic_errors(win, GROUPS_REV)
            if err_rv <= 1:
                quote_hits.append((err_rv, "reversed", qname, win, ",".join(fails_rv)))

    # -------------------------------------------------------------------
    # PRINT SECTION 1: CORE BOTTLENECK
    # -------------------------------------------------------------------
    print("\n--- SECTION 1: '8 K 8 M 8' (X _ X _ X) CORE BOTTLENECK ---")
    total_cores = sum(core_letter_counts.values())
    print(f"Total candidates matching pos 5==7==9 (X_X_X): {total_cores:,}")
    print("Top letters acting as '8' (sorted by frequency in real names/words):")
    for letter, cnt in core_letter_counts.most_common(10):
        pct = cnt / total_cores * 100 if total_cores else 0
        sample = core_samples[letter][0]
        print(f"  8 = '{letter}' : {cnt:5d} hits ({pct:5.1f}%) | e.g. '{sample[2]}' inside {sample[1]}")

    # Check astrological/alphanumeric guesses explicitly
    print(f"\nAstrological / Alphanumeric '8' checks:")
    print(f"  8 = 'H' (8th letter of alphabet) : {core_letter_counts.get('H', 0):4d} core hits")
    print(f"  8 = 'T' (Taurus-like glyph)      : {core_letter_counts.get('T', 0):4d} core hits")
    print(f"  8 = 'E' (most frequent English)  : {core_letter_counts.get('E', 0):4d} core hits")
    print(f"  8 = 'A' (2nd vowel)              : {core_letter_counts.get('A', 0):4d} core hits")
    print(f"  8 = 'I' (3rd vowel)              : {core_letter_counts.get('I', 0):4d} core hits")
    print(f"  8 = 'O' (4th vowel)              : {core_letter_counts.get('O', 0):4d} core hits")

    # -------------------------------------------------------------------
    # PRINT SECTION 2: EXACT (0-ERROR) & 1-ERROR SEARCH
    # -------------------------------------------------------------------
    print("\n--- SECTION 2: EXACT (0-ERROR) & 1-ERROR ZODIAC-TYPO SEARCH ---")
    print(f"Unique 13-char First+Last / Title+Name / Phrase-2 scanned : {len(seen_txt):,}")
    print(f"EXACT (0-error) homophonic/strict matches                 : {len(exact_hits)}")
    print(f"1-ERROR (single Zodiac slip) matches                      : {len(one_err_hits)}")

    exact_hits.sort(key=lambda x: (not x[1], -x[6]))
    if exact_hits:
        print("\n  [EXACT 0-ERROR MATCHES]:")
        for _, strict, mode, kind, disp, txt, sc, _ in exact_hits[:15]:
            tag = "STRICT" if strict else "HOMO  "
            print(f"    [{tag} | {mode:8s} | {kind:13s}] score={sc:5.2f} | {disp:22s} ({txt})")
    else:
        print("  (No 0-error exact matches in expanded corpus.)")

    one_err_hits.sort(key=lambda x: -x[6])
    print("\n  [TOP 15 1-ERROR NEAR-MISSES (sorted by English bigram fluency)]:")
    for _, _, mode, kind, disp, txt, sc, fails in one_err_hits[:15]:
        print(f"    [1-ERR  | {mode:8s} | {kind:13s}] score={sc:5.2f} | {disp:22s} ({txt}) | fail: {fails}")

    # -------------------------------------------------------------------
    # PRINT SECTION 3: DEEP '8'-AS-DELIMITER (4|1|1|4)
    # -------------------------------------------------------------------
    print("\n--- SECTION 3: DEEP '8'-AS-DELIMITER (4|1|1|4) PHRASES & NAMES ---")
    print("Remaining 10 chars after removing '8': [A E N +] [K] [M] [V N A M]")
    print("Rules: w1[0] == w2[2] ('A'), w1[2] == w2[1] ('N'), M == w2[3]")
    w4 = [w for w in WORDS if len(w) == 4]
    w4_hits = []
    # Index w4 by (w[1], w[2]) for instant lookup
    w4_by_mid = {}
    for w in w4:
        w4_by_mid.setdefault((w[1], w[2]), []).append(w)

    for w1 in w4:
        key = (w1[2], w1[0])  # w2[1]==w1[2], w2[2]==w1[0]
        for w2 in w4_by_mid.get(key, []):
            if w1 == w2:
                continue
            sc = bigram_score(w1 + w2)
            m_let = w2[3]
            w4_hits.append((sc, f"{w1} | ? | {m_let} | {w2}", w1, w2, m_let))

    # Prioritize readable English phrases with Zodiac/identity vibe
    w4_hits.sort(reverse=True)
    print(f"Total valid 4|1|1|4 English word-pair fits ({len(w4)}x{len(w4)} tested): {len(w4_hits):,}")
    print("  [TOP 12 HIGHEST-SCORING 4|1|1|4 WORD-PAIR FITS]:")
    for sc, disp, _, _, _ in w4_hits[:12]:
        print(f"    [DELIM 4|1|1|4] score={sc:5.2f} | {disp}")

    # -------------------------------------------------------------------
    # PRINT SECTION 4: ZODIAC LETTERS & POP-CULTURE SLIDING WINDOW
    # -------------------------------------------------------------------
    print("\n--- SECTION 4: ZODIAC LETTERS / MIKADO / MDG SLIDING WINDOW ---")
    print(f"Hits (0 or 1 error) across all famous quotes: {len(quote_hits)}")
    quote_hits.sort(key=lambda x: (x[0], x[2]))
    for err, mode, qname, win, fails in quote_hits[:10]:
        f_str = f"fail: {fails}" if fails else "EXACT!"
        print(f"  [{err}-ERR | {mode:8s}] {qname:20s} -> {win} | {f_str}")

    print("\n" + "=" * 76)
    print("CHECKPOINT 60% (DEEPENING) COMPLETE.")
    print("=" * 76)


if __name__ == "__main__":
    generate_and_analyze()
