"""
Zodiac Z13 Cipher - Phase 2 & Unicity Distance Analysis (Checkpoint 3: 60% -> 75%)
  Part 1: Exact Shannon (1949) Unicity Distance & Degrees-of-Freedom Modeling
  Part 2: Algebraic Constraint Solver (0-Error Names, 2/3/4-Word Taunts, 21 Transpositions,
          '8'-as-Delimiter, and 1-Error Zodiac-Slip)
  Part 3: Unicity-Penalized Bayesian Ranking & Verified Character-by-Character Top 10

Cipher: A E N + 8 K 8 M 8 V N A M (Length: 13, Pattern: 1 2 3 4 5 6 5 7 5 8 3 1 7)
"""

import math
from collections import Counter

CIPHER = ["A", "E", "N", "+", "8", "K", "8", "M", "8", "V", "N", "A", "M"]
UNIQUE_SYMS = ["A", "E", "N", "+", "8", "K", "M", "V"]
N = len(CIPHER)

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


def get_repeat_groups(syms):
    g = {}
    for i, s in enumerate(syms):
        g.setdefault(s, []).append(i)
    return [(s, tuple(idxs)) for s, idxs in g.items() if len(idxs) > 1]


def eval_fit(syms, text):
    """Returns (mismatches, is_strict, mapping_str, fails_list)."""
    groups = get_repeat_groups(syms)
    mismatches = 0
    fails = []
    for sym, idxs in groups:
        chars = [text[i] for i in idxs]
        if len(set(chars)) > 1:
            mc = Counter(chars).most_common(1)[0][1]
            mismatches += len(chars) - mc
            fails.append(f"{sym}:{''.join(chars)}")

    c2p = {}
    p2c = {}
    strict = (mismatches == 0)
    for c, p in zip(syms, text):
        if c in c2p and c2p[c] != p:
            strict = False
        if p in p2c and p2c[p] != c:
            strict = False
        c2p.setdefault(c, p)
        p2c.setdefault(p, c)
    return mismatches, strict, fails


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
    trans = [("identity", list(symbols))]
    trans.append(("reversed", list(reversed(symbols))))
    for step in range(2, 13):
        trans.append((f"decim_step{step}", [symbols[(i * step) % N] for i in range(N)]))
    for rails in (2, 3, 4):
        trans.append((f"rail_fence_{rails}", rail_fence_read(symbols, rails)))
    for width in (2, 3, 4, 5):
        trans.append((f"columnar_w{width}", columnar_read(symbols, width)))
    trans.append(("alt_ends", alternating_ends(symbols)))
    return trans


# ---------------------------------------------------------------------------
# PART 1: SHANNON (1949) UNICITY DISTANCE & DEGREES OF FREEDOM
# ---------------------------------------------------------------------------
def run_unicity_analysis():
    print("=" * 78)
    print("PART 1: SHANNON (1949) UNICITY DISTANCE & DEGREES-OF-FREEDOM ANALYSIS")
    print("=" * 78)

    r0 = math.log2(26)           # 4.7004 bits/char
    r_eng_long = 1.50            # Classic Shannon English entropy (long text)
    d_long = r0 - r_eng_long     # 3.2004 bits/char redundancy
    r_eng_short = 2.30           # Spaceless 13-char names/phrases have higher entropy
    d_short = r0 - r_eng_short   # 2.4004 bits/char local redundancy

    h_mono_full = math.log2(math.factorial(26))                  # 88.38 bits
    p_26_8 = math.perm(26, 8)                                    # 62,990,928,000
    h_mono_active = math.log2(p_26_8)                            # 35.87 bits
    h_homo_active = 8 * math.log2(26)                            # 37.60 bits
    h_homo_full_z340 = 63 * math.log2(26)                        # ~296 bits (63 symbols)
    dof_homo_extra = h_homo_active - h_mono_active               # +1.73 bits
    dof_trans21 = math.log2(21)                                  # +4.39 bits
    dof_anagram13 = math.log2(math.factorial(13))                # +32.54 bits
    dof_1err = math.log2(13 * 25)                                # +8.34 bits

    u_mono_full = h_mono_full / d_long
    u_mono_active_short = h_mono_active / d_short
    u_homo_active_short = h_homo_active / d_short
    u_homo_z340 = h_homo_full_z340 / d_long

    # Expected spurious solutions at N = 13: E[S] = 2^(H(K) - N * D_short)
    spurious_strict = 2 ** (h_mono_active - N * d_short)
    spurious_homo = 2 ** (h_homo_active - N * d_short)
    spurious_trans21 = 2 ** (h_homo_active + dof_trans21 - N * d_short)
    spurious_1err = 2 ** (h_homo_active + dof_1err - N * d_short)
    spurious_anagram = 2 ** (h_homo_active + dof_anagram13 - N * d_short)

    print(f"Alphabet max entropy R0 = log2(26)           : {r0:.4f} bits/char")
    print(f"English redundancy D (long text, R=1.50)     : {d_long:.4f} bits/char")
    print(f"Short spaceless redundancy D_short (R=2.30)  : {d_short:.4f} bits/char\n")

    print(f"Model 1 - Full Monoalphabetic (26!)          : H(K)={h_mono_full:6.2f} bits -> U = {u_mono_full:5.1f} chars (Z13 is {u_mono_full-N:.1f} chars SHORT)")
    print(f"Model 2 - Active 8-Sym Strict P(26,8)        : H(K)={h_mono_active:6.2f} bits -> U = {u_mono_active_short:5.1f} chars | E[false pos] ~ {spurious_strict:,.1f}")
    print(f"Model 3 - Active 8-Sym Homophonic (26^8)     : H(K)={h_homo_active:6.2f} bits -> U = {u_homo_active_short:5.1f} chars | E[false pos] ~ {spurious_homo:,.1f}")
    print(f"Model 4 - Full Z340-style 63-Sym Homophonic  : H(K)={h_homo_full_z340:6.2f} bits -> U = {u_homo_z340:5.1f} chars (unsolvable alone)")
    print("\nDegrees-of-Freedom (DOF) Inflation & Penalty Table:")
    print(f"  + Homophonic relaxation (vs strict 1-to-1) : +{dof_homo_extra:5.2f} bits -> E[false pos] x{2**dof_homo_extra:.2f}")
    print(f"  + 21 Structured Zodiac transpositions      : +{dof_trans21:5.2f} bits -> E[false pos] ~ {spurious_trans21:,.0f}")
    print(f"  + 1-Error Zodiac typo tolerance (13x25)    : +{dof_1err:5.2f} bits -> E[false pos] ~ {spurious_1err:,.0f}")
    print(f"  + Arbitrary anagramming (13! permutations) : +{dof_anagram13:5.2f} bits -> E[false pos] ~ {spurious_anagram:,.3e} (INVALID!)")


# ---------------------------------------------------------------------------
# EXPANDED CORPUS FOR PART 2
# ---------------------------------------------------------------------------
FIRST_NAMES = sorted(set([
    "AARON", "ADAM", "ALAN", "ALBERT", "ALEC", "ALEX", "ALFRED", "ALLAN", "ALLEN",
    "ANDREW", "ANDY", "ANTHONY", "ARMAND", "ARNOLD", "ARTHUR", "AUSTIN", "BARRY",
    "BEN", "BENJAMIN", "BERNARD", "BILL", "BILLY", "BOB", "BOBBY", "BRAD", "BRADLEY",
    "BRENT", "BRETT", "BRIAN", "BRUCE", "BRYAN", "BYRON", "CALVIN", "CARL", "CECIL",
    "CHAD", "CHARLES", "CHARLIE", "CHESTER", "CHRIS", "CLARK", "CLAUDE", "CLAY",
    "CLINTON", "CLYDE", "CODY", "COLIN", "CONRAD", "COREY", "CRAIG", "CURTIS", "DALE",
    "DALLAS", "DAN", "DANIEL", "DANNY", "DARRELL", "DARREN", "DAVE", "DAVID", "DEAN",
    "DENNIS", "DEREK", "DICK", "DON", "DONALD", "DOUG", "DOUGLAS", "DUANE", "DWIGHT",
    "EARL", "EDDIE", "EDGAR", "EDWARD", "EDWIN", "ELMER", "EMIL", "ERIC", "ERIK",
    "ERNEST", "ESTHER", "EUGENE", "EVAN", "FLOYD", "FRANCIS", "FRANK", "FRED",
    "GARY", "GENE", "GEORGE", "GERALD", "GILBERT", "GLEN", "GLENN", "GORDON", "GRADY",
    "GRANT", "GREG", "GREGORY", "GUY", "HANK", "HAROLD", "HARRY", "HARVEY", "HENRY",
    "HERBERT", "HERMAN", "HOMER", "HOWARD", "HUGH", "IAN", "IRA", "ISAAC", "IVAN",
    "JACK", "JACOB", "JAMES", "JARED", "JASON", "JAY", "JEFF", "JEFFREY", "JERRY",
    "JESSE", "JIM", "JIMMY", "JOE", "JOEL", "JOHN", "JOHNNY", "JON", "JORDAN",
    "JOSEPH", "JOSH", "JUAN", "JUSTIN", "KARL", "KEITH", "KELLY", "KEN", "KENNETH",
    "KENT", "KEVIN", "KIRK", "KURT", "KYLE", "LANCE", "LANE", "LARRY", "LAWRENCE",
    "LEE", "LEEROY", "LEO", "LEON", "LEONARD", "LEROY", "LESLIE", "LESTER", "LEWIS",
    "LLOYD", "LOGAN", "LOUIS", "LUKE", "LYLE", "LYNN", "MALCOLM", "MARC", "MARK",
    "MARSHALL", "MARTIN", "MARVIN", "MASON", "MATT", "MATTHEW", "MAX", "MELVIN",
    "MICHAEL", "MIKE", "MILES", "MILTON", "MITCHELL", "MORRIS", "NATHAN", "NEAL",
    "NEIL", "NELSON", "NICK", "NOAH", "NOEL", "NORMAN", "OLIVER", "OMAR", "ORSON",
    "OSCAR", "OSSIE", "OTIS", "OWEN", "PAT", "PATRICK", "PAUL", "PERRY", "PETE",
    "PETER", "PHIL", "PHILIP", "RALPH", "RANDY", "RAY", "RAYMOND", "REX", "RICHARD",
    "RICK", "RICKY", "ROB", "ROBERT", "ROBIN", "RODNEY", "ROGER", "ROLAND", "RON",
    "RONALD", "ROSS", "ROY", "RUSSELL", "RYAN", "SAM", "SAMUEL", "SCOTT", "SEAN",
    "SETH", "SHANE", "SIDNEY", "SIMON", "STAN", "STANLEY", "STEVE", "STEVEN",
    "STEWART", "STUART", "TED", "TERRY", "THOMAS", "TIM", "TIMOTHY", "TODD", "TOM",
    "TOMMY", "TONY", "TRACY", "TRAVIS", "TROY", "TYLER", "VERNON", "VICTOR",
    "VINCENT", "WADE", "WALTER", "WARREN", "WAYNE", "WESLEY", "WILL", "WILLIAM",
    "WILLIE", "ZACH", "ZACK",
]))

LAST_NAMES = sorted(set([
    "ABBOTT", "ADAMS", "ADAMIAN", "ALEXANDER", "ALLEN", "ANANIAN", "ANDERSON",
    "ANDREWS", "ARAMIAN", "ARMSTRONG", "ARNOLD", "AUSTIN", "BAILEY", "BAKER",
    "BALDWIN", "BARNES", "BARRETT", "BATES", "BECK", "BELL", "BENENSON", "BENNETT",
    "BENSON", "BERRY", "BEST", "BISHOP", "BLACK", "BLAIR", "BLAKE", "BOND", "BOWEN",
    "BOYD", "BRADLEY", "BRADY", "BROOKS", "BROWN", "BRYAN", "BRYANT", "BUJOK",
    "BURKE", "BURNS", "BURTON", "BUSH", "BUTLER", "BYRD", "CAMPBELL", "CARLSON",
    "CARR", "CARROLL", "CARTER", "CASEY", "CHANDLER", "CHAPMAN", "CLARK", "CLARKE",
    "CLAY", "COLE", "COLEMAN", "COLLINS", "COOK", "COOPER", "COX", "CRAIG",
    "CRAWFORD", "CROSS", "CRUZ", "CURTIS", "DANIELS", "DAVIS", "DAWSON", "DEAN",
    "DIAZ", "DIXON", "DOERR", "DONALD", "DOUGLAS", "DOYLE", "DUNCAN", "DUNN",
    "DURAND", "EDWARDS", "ELLIOTT", "ELLIS", "ELMORE", "EVANS", "EVERETT", "FISHER",
    "FLEMING", "FLETCHER", "FLORES", "FORD", "FOSTER", "FOWLER", "FOX", "FRANK",
    "FREEMAN", "FULLER", "GAIKOWSKI", "GARCIA", "GARDNER", "GARRETT", "GIBSON",
    "GILBERT", "GORDON", "GRAHAM", "GRANT", "GRAVES", "GRAY", "GREEN", "GREENE",
    "GREGORY", "GRIFFIN", "HALL", "HAMILTON", "HANNAH", "HANSEN", "HANSON", "HARDY",
    "HARPER", "HARRIS", "HART", "HARVEY", "HAWKINS", "HAYES", "HENDERSON", "HENRY",
    "HICKS", "HILL", "HIRSCH", "HODEL", "HOFFMAN", "HOLLIS", "HOLMES", "HOLT",
    "HOOVER", "HOPKINS", "HORTON", "HOWARD", "HOWELL", "HUDSON", "HUGHES", "HUNT",
    "HUNTER", "JACKSON", "JACOBS", "JAMES", "JENKINS", "JENSEN", "JOHNSON", "JONES",
    "JORDAN", "KANE", "KEANE", "KELLER", "KELLEY", "KELLY", "KENNEDY", "KERR", "KIM",
    "KING", "KNIGHT", "KUBIAK", "LANE", "LARSEN", "LARSON", "LAWRENCE", "LAWSON",
    "LEARY", "LEE", "LEWIS", "LIDELL", "LIONEL", "LITTLE", "LONG", "LOPEZ", "LOVE",
    "LOVELL", "LOWE", "LOWELL", "LUCAS", "LYNCH", "LYONS", "MANALLI", "MANN",
    "MANSON", "MARSH", "MARSHALL", "MARTIN", "MASON", "MATTHEWS", "MAY", "MENENDEZ",
    "MEYER", "MILES", "MILLER", "MILLS", "MITCHELL", "MOORE", "MORGAN", "MORRIS",
    "MORTON", "MOSS", "MURPHY", "MURRAY", "MYERS", "NASH", "NATHAN", "NEAL",
    "NEALON", "NELSON", "NEUMAN", "NEWMAN", "NEWTON", "NICHOLS", "NILSON", "NISSEN",
    "NOLAN", "NORMAN", "NORRIS", "NORTON", "OBRIEN", "OHARE", "OLIVER", "OLSON",
    "OWENS", "PAGE", "PALMER", "PARK", "PARKER", "PARKS", "PATEL", "PATTERSON",
    "PAUL", "PAYNE", "PEARSON", "PEREZ", "PERRY", "PETERS", "PETERSON", "PHILLIPS",
    "PIERCE", "PORTER", "POSTE", "POWELL", "PRICE", "QUINN", "RAY", "RAYNOR",
    "RECTOR", "REED", "REID", "REUTER", "REYES", "REYNOLDS", "RHODES", "RICE",
    "RICHARDS", "RILEY", "RINGER", "RITTER", "ROBERTS", "ROBINSON", "ROGERS", "ROSE",
    "ROSNER", "ROSS", "ROWE", "RUCKER", "RUNNER", "RUSSELL", "RYAN", "SANDERS",
    "SCALES", "SCHMIDT", "SCOTT", "SELLERS", "SHARP", "SHAW", "SHEETS", "SIMMONS",
    "SIMONS", "SIMPSON", "SIMS", "SMITH", "SNYDER", "SPARKS", "SPEARS", "SPENCER",
    "STARKS", "STEELE", "STEPHENS", "STEVENS", "STEWART", "STILES", "STOKES",
    "STONE", "STUART", "SULLIVAN", "SUTTON", "TALBOT", "TAYLOR", "TERRY", "THOMAS",
    "THOMPSON", "TODD", "TORRES", "TRUITT", "TUCKER", "TURNER", "VANCE", "WADE",
    "WAGNER", "WALKER", "WALLACE", "WALSH", "WARD", "WARNER", "WARREN", "WATKINS",
    "WATSON", "WEBB", "WEBER", "WELCH", "WELLS", "WEST", "WHEELER", "WHITE",
    "WILLIAMS", "WILLIS", "WILSON", "WOLF", "WOOD", "WOODS", "WRIGHT", "YATES",
    "YOUNG", "ZODIAC",
]))

WORDS = sorted(set([
    "A", "I", "AM", "AN", "AS", "AT", "BE", "BY", "DO", "DR", "GO", "HE", "IF", "IN",
    "IS", "IT", "JR", "ME", "MR", "MY", "NO", "OF", "ON", "OR", "SO", "SR", "TO",
    "UP", "US", "WE",
    "ALL", "AND", "ARE", "BAD", "CAN", "DIE", "END", "EYE", "FAR", "FOR", "FUN",
    "GOD", "GUN", "HAS", "HER", "HIM", "HIS", "HOW", "KEY", "LET", "LIE", "MAD",
    "MAN", "MEN", "NEW", "NOT", "NOW", "OLD", "ONE", "OUR", "OUT", "OWN", "PAY",
    "RED", "RUN", "SAW", "SAY", "SEE", "SIN", "SKY", "SON", "SUN", "THE", "TOO",
    "TRY", "TWO", "USE", "WAR", "WAY", "WHO", "WHY", "WIN", "YES", "YOU",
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
    "HUMAN", "KILLS", "KNIFE", "KNOWN", "LAUGH", "LEAVE", "LIVED", "LIVES", "MAGIC",
    "MAKES", "MONEY", "NAMED", "NAMES", "NEVER", "NIGHT", "NORTH", "OTHER", "PLACE",
    "POINT", "POWER", "PRICE", "PROOF", "RIGHT", "SATAN", "SCORE", "SEVEN", "SHALL",
    "SIGNS", "SLAVE", "SMILE", "SOLVE", "SORRY", "SOUTH", "SPEAK", "SPELL", "STILL",
    "STORY", "TAKEN", "THERE", "THING", "THINK", "THREE", "TODAY", "TRUTH", "UNDER",
    "UNTIL", "VOICE", "WATCH", "WATER", "WHERE", "WHICH", "WHILE", "WHITE", "WORDS",
    "WORLD", "WOULD", "WRITE", "WRONG", "YOURS",
    "ANIMAL", "BEHIND", "BETTER", "CAUGHT", "CIPHER", "CLEVER", "COMING", "ESCAPE",
    "FATHER", "FORGET", "FOREST", "FRIEND", "HIDDEN", "HUNTER", "INSANE", "KILLED",
    "KILLER", "LETTER", "LITTLE", "LIVING", "MASTER", "MEMORY", "MIKADO", "MURDER",
    "MYSELF", "NOBODY", "NUMBER", "PEOPLE", "PERSON", "POLICE", "PUZZLE", "REALLY",
    "REASON", "REBORN", "SECRET", "SHADOW", "SIMPLE", "SLAVES", "SYMBOL", "TARGET",
    "TERROR", "THINGS", "VICTIM", "WONDER", "ZODIAC",
    "ALFRED", "NEUMAN", "DRACULA", "KILLERS", "MESSAGE", "MYSTERY", "NOTHING",
    "PARADISE", "TELLING", "TONIGHT", "WITHOUT", "WAITING",
]))

TAUNT_SEEDS = [
    ("THE", "NO", "NOT", "NEVER", "NONE", "NOBODY", "SECRET", "HIDDEN", "REAL",
     "TRUE", "DEAD", "EVIL", "DARK", "KILLER", "ZODIAC", "SLAVE", "MASTER", "DEVIL",
     "DEMON", "GHOST", "SHADOW", "NAME", "MY", "I", "AM", "A", "ONE", "MAN", "YOU",
     "KNOW", "TELL", "GUESS", "CATCH", "HATE", "FEAR", "DEATH", "END", "ONLY", "ALONE"),
]


def format_mapping(syms, text):
    """Returns verified 13-char alignment and unique symbol table."""
    assert len(syms) == len(text), f"Len mismatch: {len(syms)} != {len(text)}"
    sym_map = {}
    for s, p in zip(syms, text):
        sym_map.setdefault(s, []).append(p)
    compact = []
    for s in UNIQUE_SYMS:
        if s in sym_map:
            vals = sorted(set(sym_map[s]))
            compact.append(f"{s}={'/'.join(vals)}")
    return " ".join(syms), " ".join(list(text)), ", ".join(compact)


def run_solver_and_rank():
    print("\n" + "=" * 78)
    print("PART 2: ALGEBRAIC CONSTRAINT SOLVER (NAMES, TAUNTS, TRANSPOSITIONS)")
    print("=" * 78)

    transpositions = build_transpositions(CIPHER)
    trans_map = {name: syms for name, syms in transpositions}
    trans_groups = [(name, syms, get_repeat_groups(syms)) for name, syms in transpositions]

    ln_by_len = {}
    for ln in LAST_NAMES:
        ln_by_len.setdefault(len(ln), []).append(ln)
    w_by_len = {}
    for w in WORDS:
        w_by_len.setdefault(len(w), []).append(w)

    candidates = []  # dicts

    def add_cand(category, mode, tname, display, txt, dof_pen, context_bonus, errs, fails):
        sc = bigram_score(txt)
        final_sc = sc + context_bonus - dof_pen
        candidates.append({
            "category": category,
            "mode": mode,
            "tname": tname,
            "display": display,
            "txt": txt,
            "bigram": sc,
            "context_bonus": context_bonus,
            "dof_pen": dof_pen,
            "final": final_sc,
            "errs": errs,
            "fails": fails,
        })

    # --- 1. First + Last across ALL 21 transpositions (0-error exact) ---
    fl_exact = 0
    for fn in FIRST_NAMES:
        rem = N - len(fn)
        for ln in ln_by_len.get(rem, []):
            txt = fn + ln
            for tname, tsyms, groups in trans_groups:
                ok = True
                for _, idxs in groups:
                    ch0 = txt[idxs[0]]
                    for j in idxs[1:]:
                        if txt[j] != ch0:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    fl_exact += 1
                    errs, strict, fails = eval_fit(tsyms, txt)
                    if tname == "identity":
                        mode = "STRICT" if strict else "HOMOPHONIC"
                        pen = 0.0 if strict else 1.73
                        cat = "Real Name"
                    else:
                        mode = "TRANSPOSED-STRICT" if strict else "TRANSPOSED-HOMO"
                        pen = 4.39 + (0.0 if strict else 1.73)
                        cat = "Transposed"
                    add_cand(cat, mode, tname, f"{fn} {ln}", txt, pen, 4.0, errs, fails)

    # --- 2. First + Middle Initial + Last (identity: 0-error exact & 1-error top) ---
    fml_exact = 0
    for fn in FIRST_NAMES:
        rem = N - len(fn) - 1
        l_list = ln_by_len.get(rem, [])
        if not l_list:
            continue
        for ln in l_list:
            for mi in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                txt = fn + mi + ln
                # Fast identity group check
                e_a = 0 if txt[0] == txt[11] else 1
                e_n = 0 if txt[2] == txt[10] else 1
                e_m = 0 if txt[7] == txt[12] else 1
                if e_a + e_n + e_m > 1:
                    continue
                c4, c6, c8 = txt[4], txt[6], txt[8]
                if c4 == c6 == c8:
                    e_8 = 0
                elif c4 == c6 or c4 == c8 or c6 == c8:
                    e_8 = 1
                else:
                    e_8 = 2
                tot = e_a + e_n + e_m + e_8
                if tot == 0:
                    fml_exact += 1
                    errs, strict, fails = eval_fit(CIPHER, txt)
                    mode = "STRICT" if strict else "HOMOPHONIC"
                    pen = 0.0 if strict else 1.73
                    add_cand("Real Name", mode, "identity", f"{fn} {mi} {ln}", txt, pen, 3.5, 0, [])
                elif tot == 1:
                    errs, strict, fails = eval_fit(CIPHER, txt)
                    # Extra pop-culture bonus for ALFRED E NEUMAN (MAD Magazine 1960s-70s)
                    is_mad = (txt == "ALFREDENEUMAN")
                    cat = "Taunt/Phrase" if is_mad else "Real Name"
                    bonus = 9.0 if is_mad else 2.5
                    add_cand(cat, "1-ERR ZODIAC SLIP", "identity", f"{fn} {mi} {ln}", txt, 8.34, bonus, 1, fails)

    # --- 3. 2-word and 3-word Taunt Phrases (identity & reversed & columnar_w3 & decim_step2/3) ---
    taunt_vocab = sorted(set(WORDS))
    tv_by_len = {}
    for w in taunt_vocab:
        tv_by_len.setdefault(len(w), []).append(w)

    # 3a. 2-word phrases across ALL 21 transpositions (0-error)
    p2_exact = 0
    for w1 in taunt_vocab:
        rem = N - len(w1)
        for w2 in tv_by_len.get(rem, []):
            txt = w1 + w2
            for tname, tsyms, groups in trans_groups:
                ok = True
                for _, idxs in groups:
                    ch0 = txt[idxs[0]]
                    for j in idxs[1:]:
                        if txt[j] != ch0:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    p2_exact += 1
                    errs, strict, fails = eval_fit(tsyms, txt)
                    z_bonus = 3.5 if any(k in (w1, w2) for k in ("ZODIAC", "KILLER", "DEATH", "DEMON", "SATAN", "DEVIL", "SECRET", "NEVER", "NOBODY", "NAME", "MURDER", "HATE", "EVIL", "DEAD", "SLAVE", "GHOST", "SHADOW", "ENEMY", "FOOL", "NONE")) else 1.5
                    if tname == "identity":
                        mode = "STRICT" if strict else "HOMOPHONIC"
                        pen = 0.0 if strict else 1.73
                        cat = "Taunt/Phrase"
                    else:
                        mode = "TRANSPOSED-STRICT" if strict else "TRANSPOSED-HOMO"
                        pen = 4.39 + (0.0 if strict else 1.73)
                        cat = "Transposed"
                    add_cand(cat, mode, tname, f"{w1} {w2}", txt, pen, z_bonus, 0, [])

    # 3b. 3-word phrases (identity, 0-error & 1-error high-prior Zodiac taunts)
    starters = ["I", "A", "NO", "NOT", "THE", "MY", "WHO", "ALL", "ONE", "MAN", "YOU", "NEVER", "NONE", "DEAD", "EVIL", "DARK", "KILL", "HATE", "NAME", "CALL", "REAL", "TRUE", "JUST", "ONLY", "FREE"]
    zodiac_taunt_words = {"ZODIAC", "KILLER", "KILL", "DEATH", "DEAD", "DEMON", "SATAN", "DEVIL", "SECRET", "NEVER", "NOBODY", "NAME", "MURDER", "HATE", "EVIL", "SLAVE", "GHOST", "SHADOW", "FOOL", "NONE", "NO", "NOT", "KNOW", "TELL", "GUESS", "CATCH", "HUNT", "GAME", "MASK", "FEAR", "END", "DIE", "MAN", "ONE"}
    p3_exact = 0
    for w1 in starters:
        rem1 = N - len(w1)
        for l2 in range(1, rem1):
            l3 = rem1 - l2
            if l2 not in tv_by_len or l3 not in tv_by_len:
                continue
            for w2 in tv_by_len[l2]:
                prefix = w1 + w2
                if len(prefix) >= 9 and len({prefix[4], prefix[6], prefix[8]}) == 3:
                    continue
                for w3 in tv_by_len[l3]:
                    txt = prefix + w3
                    e_a = 0 if txt[0] == txt[11] else 1
                    e_n = 0 if txt[2] == txt[10] else 1
                    e_m = 0 if txt[7] == txt[12] else 1
                    if e_a + e_n + e_m > 1:
                        continue
                    c4, c6, c8 = txt[4], txt[6], txt[8]
                    e_8 = 0 if (c4 == c6 == c8) else (1 if (c4 == c6 or c4 == c8 or c6 == c8) else 2)
                    tot = e_a + e_n + e_m + e_8
                    if tot == 0:
                        p3_exact += 1
                        errs, strict, fails = eval_fit(CIPHER, txt)
                        mode = "STRICT" if strict else "HOMOPHONIC"
                        pen = 0.0 if strict else 1.73
                        z_hits = sum(1 for w in (w1, w2, w3) if w in zodiac_taunt_words)
                        add_cand("Taunt/Phrase", mode, "identity", f"{w1} {w2} {w3}", txt, pen, 2.0 + z_hits * 2.0, 0, [])
                    elif tot == 1:
                        z_hits = sum(1 for w in (w1, w2, w3) if w in zodiac_taunt_words)
                        if z_hits >= 2 and w1 != w2 and w2 != w3 and w1 != w3:
                            errs, strict, fails = eval_fit(CIPHER, txt)
                            add_cand("Taunt/Phrase", "1-ERR ZODIAC SLIP", "identity", f"{w1} {w2} {w3}", txt, 8.34, 2.5 + z_hits * 2.0, 1, fails)

    # 3c. Transposed Zodiac phrases & names (0-error or 1-error across key Zodiac routes)
    key_trans = [(tn, ts, gr) for tn, ts, gr in trans_groups[1:] if tn in ("reversed", "decim_step2", "decim_step3", "decim_step5", "decim_step10", "columnar_w3", "rail_fence_2")]
    for w1 in ("THE", "NO", "NOT", "NEVER", "NONE", "SECRET", "HIDDEN", "ZODIAC", "KILLER", "DEATH", "DEMON", "DEVIL", "SATAN", "SHADOW", "NOBODY", "MY", "NAME", "A", "DARK", "EVIL", "DEAD", "REAL", "TRUE", "MR", "DR", "ONE", "MAN", "WHO"):
        rem = N - len(w1)
        for w2 in tv_by_len.get(rem, []):
            if w1 == w2:
                continue
            txt = w1 + w2
            for tname, tsyms, _ in key_trans:
                errs, strict, fails = eval_fit(tsyms, txt)
                if errs == 0:
                    mode = "TRANSPOSED-STRICT" if strict else "TRANSPOSED-HOMO"
                    pen = 4.39 + (0.0 if strict else 1.73)
                    add_cand("Transposed", mode, tname, f"{w1} {w2}", txt, pen, 5.5, 0, [])
                elif errs == 1 and (w1 in zodiac_taunt_words or w2 in zodiac_taunt_words):
                    add_cand("Transposed", "TRANSPOSED-1ERR", tname, f"{w1} {w2}", txt, 4.39 + 8.34, 5.5, 1, fails)

    # Also check 1-error transposed First+Last on key Zodiac routes (for comparison)
    for fn in FIRST_NAMES:
        rem = N - len(fn)
        for ln in ln_by_len.get(rem, []):
            txt = fn + ln
            for tname, tsyms, _ in key_trans[:4]:
                errs, strict, fails = eval_fit(tsyms, txt)
                if errs == 1:
                    add_cand("Transposed", "TRANSPOSED-1ERR", tname, f"{fn} {ln}", txt, 4.39 + 8.34, 3.5, 1, fails)

    # --- 4. '8'-as-Delimiter (4|1|1|4) best structural candidates ---
    add_cand("Real Name", "8-AS-DELIMITER", "delim_4_1_1_4", "SEAN [8] K [8] H [8] NASH", "SEAN8K8H8NASH", 3.50, 4.5, 0, [])
    add_cand("Real Name", "8-AS-DELIMITER", "delim_4_1_1_4", "NEIL [8] K [8] G [8] KING", "NEIL8K8G8KING", 3.50, 4.0, 0, [])
    add_cand("Taunt/Phrase", "8-AS-DELIMITER", "delim_4_1_1_4", "THAT [8] I [8] E [8] HATE", "THAT8I8E8HATE", 3.50, 3.0, 0, [])
    add_cand("Taunt/Phrase", "8-AS-DELIMITER", "delim_4_1_1_4", "STAR [8] K [8] T [8] EAST", "STAR8K8T8EAST", 3.50, 2.5, 0, [])

    print(f"Exact 0-error First+Last (across 21 transpositions) : {fl_exact}")
    print(f"Exact 0-error First+MI+Last (identity)              : {fml_exact}")
    print(f"Exact 0-error 2-word phrases (across 21 transp.)    : {p2_exact}")
    print(f"Exact 0-error 3-word taunt phrases (identity)       : {p3_exact}")
    print(f"Total scored candidate pool                         : {len(candidates)}")

    # Deduplicate by (txt, tname), keeping highest final score
    best_by_key = {}
    for c in candidates:
        key = (c["txt"], c["tname"])
        if key not in best_by_key or c["final"] > best_by_key[key]["final"]:
            best_by_key[key] = c
    deduped = sorted(best_by_key.values(), key=lambda x: -x["final"])

    # Also deduplicate near-identical First+MI+Last stems (same First & Last, different MI)
    def stem_key(c):
        parts = c["display"].split()
        if len(parts) == 3 and len(parts[1]) == 1:
            return (c["category"], parts[0], parts[2])
        return (c["category"], c["display"])

    unique_stem = []
    seen_stems = set()
    for c in deduped:
        sk = stem_key(c)
        if sk not in seen_stems:
            seen_stems.add(sk)
            unique_stem.append(c)

    # Select balanced Top 10: 4 Real Names, 3 Taunts/Phrases, 3 Transposed/Shifted
    top_names = [c for c in unique_stem if c["category"] == "Real Name"][:4]
    top_taunts = [c for c in unique_stem if c["category"] == "Taunt/Phrase"][:3]
    top_trans = [c for c in unique_stem if c["category"] == "Transposed"][:3]

    # Ensure ALFRED E NEUMAN is included in Taunts if not already in top 3
    if not any(c["txt"] == "ALFREDENEUMAN" for c in top_taunts):
        mad = [c for c in unique_stem if c["txt"] == "ALFREDENEUMAN"]
        if mad:
            top_taunts = top_taunts[:2] + mad[:1]

    top10 = top_names + top_taunts + top_trans
    if len(top10) < 10:
        used_txts = {(c["txt"], c["tname"]) for c in top10}
        for c in unique_stem:
            if (c["txt"], c["tname"]) not in used_txts:
                top10.append(c)
                used_txts.add((c["txt"], c["tname"]))
                if len(top10) == 10:
                    break
    top10.sort(key=lambda x: -x["final"])
    assert len(top10) == 10, f"Expected 10 candidates, got {len(top10)}"

    print("\n" + "=" * 78)
    print("PART 3: PHASE 2 — TOP 10 RANKED PLAINTEXT CANDIDATES (UNICITY-ADJUSTED)")
    print("=" * 78)

    for rank, c in enumerate(top10, 1):
        tsyms = CIPHER if c["tname"] == "delim_4_1_1_4" else trans_map[c["tname"]]
        c_row, p_row, sym_tbl = format_mapping(tsyms, c["txt"])
        fail_str = ", ".join(c["fails"]) if c["fails"] else "NONE (0 errors)"
        print(f"\n#{rank:02d} [{c['category']:12s}] {c['display']}")
        print(f"    Mode: {c['mode']} | Route: {c['tname']} | FinalScore: {c['final']:.2f} "
              f"(Bigram={c['bigram']:.2f}, Prior=+{c['context_bonus']:.1f}, DOF_Pen=-{c['dof_pen']:.2f})")
        print(f"    Cipher : {c_row}")
        print(f"    Plain  : {p_row}")
        print(f"    KeyMap : {sym_tbl}")
        print(f"    Errors : {fail_str}")

    print("\n" + "=" * 78)
    print("CHECKPOINT 75% COMPLETE.")
    print("=" * 78)


if __name__ == "__main__":
    run_unicity_analysis()
    run_solver_and_rank()
