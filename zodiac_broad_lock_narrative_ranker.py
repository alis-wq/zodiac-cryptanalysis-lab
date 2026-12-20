"""
Zodiac Z32 -> Z13 Broad Coupled Coordinate + 1968-70 Real Name & Text Solver
=============================================================================
1. Generates 100,000+ realistic 32-letter Mt. Diablo polar coordinate sentences
   and filters strictly by Z32's exact repeat structure (C@0,25; 9@1,31; O@5,13)
   across 4 routes (STRAIGHT, REVERSED, 17x2_VERT, 17x2_KNIGHT2).
2. Computes the REAL 1970 GPS landing point from Mount Diablo (37.8816N, 121.9142W)
   using 1970 Magnetic Declination (+17.0 deg E) and Phillips 66 scale (1 in = 6.4 mi),
   and finds the closest real Bay Area / Zodiac crime-scene landmark!
3. Pushes each valid Z32's 5-symbol shared lock ([ , A , M , E , z) directly into Z13:
   - Matches against REAL 1968-1970 Bay Area residents (datasets/bay_area_z13_real_residents.csv)
   - Matches against broad 1960s-70s American Census First+Last & First+M+Last names
   - Runs exact 26^3 = 17,576 Z13 unlock + English word-segmentation filter!
"""

import csv
import math
import os
import re
import sys
from collections import Counter, defaultdict

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

Z13 = "AENz0K0M0[NAM"
Z32 = "C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9"
SHARED_5 = ["[", "A", "M", "E", "z"]

# Mount Diablo Summit (1970 Phillips 66 map center)
MT_DIABLO_LAT = 37.8816
MT_DIABLO_LON = -121.9142
DECLINATION_1970_DEG = 17.0
SCALE_MILES_PER_INCH = 6.4

LANDMARKS = [
    ("Vallejo (City Center)", 38.1041, -122.2566),
    ("Lake Herman Rd (Crime #1)", 38.0956, -122.1442),
    ("Blue Rock Springs (Crime #2)", 38.1258, -122.1912),
    ("Mare Island Naval Shipyard", 38.0980, -122.2720),
    ("Benicia", 38.0494, -122.1586),
    ("Concord", 37.9780, -122.0311),
    ("Martinez", 38.0194, -122.1341),
    ("Presidio Heights SF (Crime #4)", 37.7887, -122.4573),
    ("San Francisco Chronicle", 37.7824, -122.4063),
    ("Oakland", 37.8044, -122.2712),
    ("Berkeley", 37.8715, -122.2730),
    ("Napa / Lake Berryessa Dir", 38.2975, -122.2869),
    ("Walnut Creek", 37.9101, -122.0652),
    ("Pittsburg / Antioch", 38.0280, -121.8847),
    ("Livermore", 37.6819, -121.7680),
    ("Richmond", 37.9358, -122.3477),
]

ZODIAC_CORPUS = re.sub(
    r"[^A-Z]", "",
    (
        "ILIKEKILLINGPEOPLEBECAUSEITISSOMUCHFUNITISMOREFUNTHANKILLINGWILDGAMEINTHEFORREST"
        "BECAUSEMANISTHEMOSTDANGEROUSANIMALOFALLTOKILLSOMETHINGGIVESMETHEMOSTTHRILLINGEXP"
        "ERIENCEITISEVENBETTERTHANGETTINGYOURROCKSOFFWITHAGIRLTHEBESTPARTOFITISTHATWHENIDI"
        "EIWILLBEREBORNINPARADICEANDALLTHEIHAVEKILLEDWILLBECOMEMYSLAVESIWILLNOTGIVEYOUMYN"
        "AMEBECAUSEYOUWILLTRYTOSLOWDOWNORSTOPMYCOLLECTINGOFSLAVESFORMYAFTERLIFE"
        "IHOPEYOUAREHAVINGLOTSOFFUNINTRYINGTOCATCHMETHATWASNTMEONTHETVSHOWWHICHBRINGSUPAP"
        "OINTABOUTMEIAMNOTAFRAIDOFTHEGASCHAMBERBECAUSEITWILLSENDMETOPARADICEALLTHESOONERB"
        "ECAUSEINOWHAVEENOUGHSLAVESTOWORKFORMEWHEREEVERYONEELSEHASNOTHINGWHENTHEYREACHPAR"
        "ADICESOTHEYAREAFRAIDOFDEATHIAMNOTAFRAIDBECAUSEIKNOWTHATMYNEWLIFEISANEASYONEINPAR"
        "ADICEDEATHDEAREDITORTHISISTHEZODIACSPEAKINGTHEMAPCOUPLEDWITHTHISCODEWILLTELLYOUW"
        "HERETHEBOMBISSETYOUHAVEUNTILNEXTFALLTODIGITUPTHEMTDIABLOCODECONCERNSRADIANSANDIN"
        "CHESALONGTHERADIANS"
    ).upper()
)

ENG_FREQ = {
    "A": 8.17, "B": 1.49, "C": 2.78, "D": 4.25, "E": 12.70, "F": 2.23, "G": 2.02,
    "H": 6.09, "I": 6.97, "J": 0.15, "K": 0.77, "L": 4.03, "M": 2.41, "N": 6.75,
    "O": 7.51, "P": 1.93, "Q": 0.10, "R": 5.99, "S": 6.33, "T": 9.06, "U": 2.76,
    "V": 0.98, "W": 2.36, "X": 0.15, "Y": 1.97, "Z": 0.07,
}


def build_markov():
    uni = Counter(ZODIAC_CORPUS)
    bi = Counter(ZODIAC_CORPUS[i : i + 2] for i in range(len(ZODIAC_CORPUS) - 1))
    tri = Counter(ZODIAC_CORPUS[i : i + 3] for i in range(len(ZODIAC_CORPUS) - 2))
    n = len(ZODIAC_CORPUS)

    def score(text):
        s = "".join(c for c in text.upper() if c.isalpha())
        if len(s) < 3:
            return -20.0
        lp = math.log((uni[s[0]] + 5.0 * ENG_FREQ[s[0]] / 100.0) / (n + 5.0))
        lp += math.log((bi[s[:2]] + 20.0 * ENG_FREQ[s[1]] / 100.0) / (uni[s[0]] + 20.0))
        for i in range(2, len(s)):
            a, b, c = s[i - 2], s[i - 1], s[i]
            p_bc = (bi[b + c] + 20.0 * ENG_FREQ[c] / 100.0) / (uni[b] + 20.0)
            p_abc = (tri[a + b + c] + 10.0 * p_bc) / (bi[a + b] + 10.0)
            lp += math.log(p_abc)
        return lp / len(s)

    return score


def polar_to_gps(radians_val, inches_val, ccw=False):
    # Standard Zodiac clock: 0 = Magnetic North (17 deg E of True North), clockwise or CCW
    deg = math.degrees(radians_val)
    bearing_deg = (DECLINATION_1970_DEG - deg if ccw else DECLINATION_1970_DEG + deg) % 360.0
    dist_mi = inches_val * SCALE_MILES_PER_INCH
    R = 3958.8
    lat1 = math.radians(MT_DIABLO_LAT)
    lon1 = math.radians(MT_DIABLO_LON)
    brng = math.radians(bearing_deg)
    lat2 = math.asin(math.sin(lat1) * math.cos(dist_mi / R) + math.cos(lat1) * math.sin(dist_mi / R) * math.cos(brng))
    lon2 = lon1 + math.atan2(
        math.sin(brng) * math.sin(dist_mi / R) * math.cos(lat1),
        math.cos(dist_mi / R) - math.sin(lat1) * math.sin(lat2),
    )
    return math.degrees(lat2), math.degrees(lon2), bearing_deg, dist_mi


def nearest_landmark(lat, lon):
    best_name, best_d = "", 1e9
    for name, la, lo in LANDMARKS:
        dlat = (lat - la) * 69.0
        dlon = (lon - lo) * 69.0 * math.cos(math.radians(lat))
        d = math.hypot(dlat, dlon)
        if d < best_d:
            best_d, best_name = d, name
    return best_name, best_d


def check_pattern(cipher_str, plain_str):
    if len(cipher_str) != len(plain_str):
        return None
    mp = {}
    for c, p in zip(cipher_str, plain_str):
        if c in mp and mp[c] != p:
            return None
        mp[c] = p
    return mp


def knight_17x2(s, c_step=2):
    grid = [list(s[:17]), list(s[17:]) + [None, None]]
    out, vis, r, c = [], set(), 0, 0
    for _ in range(34):
        if (r, c) not in vis:
            vis.add((r, c))
            if grid[r][c] is not None:
                out.append(grid[r][c])
        r = (r + 1) % 2
        c = (c + c_step) % 17
    return "".join(out)


def load_real_1970_z13_residents():
    """Load real 1968-70 Bay Area / California names from cached Archive.org CSVs."""
    names = {}  # clean -> (display_name, source_tag)
    for fn, tag in [
        ("datasets/bay_area_z13_real_residents.csv", "1968-70 Bay Area Rehberi"),
        ("datasets/z13_final_elimination_funnel.csv", "1968-70 Eleme Havuzu"),
    ]:
        path = os.path.join(os.path.dirname(__file__), fn)
        if not os.path.exists(path):
            continue
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            reader = csv.reader(f)
            header = next(reader, None)
            for row in reader:
                if not row:
                    continue
                for cell in row[:3]:
                    clean = re.sub(r"[^A-Z]", "", cell.upper())
                    if len(clean) == 13 and check_pattern(Z13, clean) is not None:
                        if clean not in names:
                            names[clean] = (cell.strip().upper(), tag)
    return names


def build_english_word_set():
    """Complete A-Z high-precision English + 1970 Name dictionary for Z13 word segmentation."""
    words = (
        "A I AM AN AS AT BE BY DO GO HE IN IS IT ME MY NO OF ON OR SO TO UP US WE "
        "THE AND NOT ARE MAN ONE ALL YOU CAN HAD HER WAS OUT DAY GET HAS HIM HIS HOW "
        "NEW NOW OLD SEE TWO WAY WHO BOY DID ITS LET PUT SAY SHE TOO USE BAD MAD SAD "
        "RED RUN GUN BUS MAP SET TEN SIX END DIE LIE SIN SON DON RON DAN BEN KEN SAM "
        "TOM TIM JIM BOB RAY ROY LEE JAY MAX REX VAN LAW WAR GOD COP FOE KEY EYE ICE "
        "AIR SUN SKY HER OWN FEW FAR OFF TOP BIG BOX CAR CAT DOG HAT HOT JOB LOT LOW "
        "MEN MET MIX MUD NET NOD NOR ODD OIL PAY PEN PET PIE PIG PIN PIT POP POT PUB "
        "RAG RAN RAT RAW RIB RID RIG RIM RIP ROB ROD ROT ROW RUB RUG RUM RUT RYE "
        "SAW SAY SEA SEE SET SEW SHE SHY SIN SIP SIR SIT SIX SKI SKY SLY SOB SOD SON "
        "SOP SOT SOW SOY SPA SPY STY SUB SUE SUM SUN SUP TAB TAD TAG TAN TAP TAR TAT "
        "TAX TEA TED TEN THE THY TIC TIE TIN TIP TOE TOG TON TOO TOP TOT TOW TOY TRY "
        "TUB TUG TUN TWO URN USE VAN VAT VET VEX VIA VIE VOW WAD WAG WAN WAR WAS WAX "
        "WAY WEB WED WEE WET WHO WHY WIG WIN WIT WOE WOG WOK WON WOO WOW WRY YAK YAM "
        "YAP YAW YEA YEN YEP YES YET YEW YIN YIP YOU YOW ZAP ZED ZEE ZEN ZIP ZIT ZOO "
        "ABLE ACHE ACID ACME ACRE AGED AIDE AIMS AIRS AJAR AKIN ALAS ALLY ALMS ALOE "
        "ALSO ALTO AMEN AMID AMMO ANEW ANTE ANTI APEX ARCH AREA ARIA ARMY ARTS ASHY "
        "ATOM AUNT AURA AUTO AVID AVOW AWAY AWED AWRY AXES AXIS AXLE BABY BACK BADE "
        "BAGS BAIL BAIT BAKE BALD BALE BALL BALM BAND BANE BANG BANK BARE BARK BARN "
        "BARS BASE BASH BASK BASS BATH BATS BAWL BAYS BEAD BEAK BEAM BEAN BEAR BEAT "
        "BEAU BECK BEDS BEEF BEEN BEEP BEER BEES BEET BELL BELT BEND BENT BERG BERM "
        "BEST BETA BETS BIAS BIDE BIDS BIKE BILE BILL BIND BINS BIRD BITE BITS BLAB "
        "BLEW BLIP BLOB BLOC BLOT BLOW BLUE BLUR BOAR BOAT BOBS BODE BODS BODY BOGS "
        "BOIL BOLD BOLE BOLL BOLT BOND BONE BONG BONK BONY BOOK BOOM BOON BOOR BOOS "
        "BOOT BORE BORN BOSS BOTH BOUT BOWL BOWS BOXY BOYS BRAD BRAG BRAN BRAS BRAT "
        "BRAY BRED BREW BRIE BRIG BRIM BRIT BROW BUBS BUCK BUDS BUFF BUGS BULB BULK "
        "BULL BUMP BUMS BUNK BUNS BUNT BUOY BURN BURP BURR BURS BURY BUSH BUSK BUSS "
        "BUST BUSY BUTS BUTT BUYS BUZZ BYTE CABS CAFE CAGE CAGY CAKE CALF CALL CALM "
        "CAME CAMP CAMS CANE CANS CANT CAPE CAPS CARD CARE CARP CARS CART CASE CASH "
        "CASK CAST CATS CAVE CAWS CEDE CELL CENT CHAD CHAP CHAR CHAT CHEF CHEW CHIC "
        "CHIN CHIP CHIT CHOP CHOW CHUG CHUM CITE CITY CLAD CLAM CLAN CLAP CLAW CLAY "
        "CLEF CLEW CLIP CLOD CLOG CLOP CLOT CLUB CLUE COAL COAT COAX COBS COCK CODA "
        "CODE CODS COED COGS COIL COIN COKE COLD COLE COLT COMA COMB COME CONE CONK "
        "CONN CONS COOK COOL COON COOP COOT COPE COPS COPY CORD CORE CORK CORM CORN "
        "CORP COST COSY COTE COTS COUP COVE COWL COWS COZY CRAB CRAG CRAM CRAN CRAP "
        "CRAW CREW CRIB CRIM CROP CROW CRUD CRUX CUBE CUBS CUDS CUED CUES CUFF CULL "
        "CULT CUPS CURB CURD CURE CURL CURS CURT CUSP CUSS CUTE CUTS CYST DABS DACE "
        "DADA DADO DADS DAFT DALE DAME DAMP DAMS DANG DANK DARE DARK DARN DART DASH "
        "DATA DATE DAUB DAWN DAYS DAZE DEAD DEAF DEAL DEAN DEAR DEBT DECK DEED DEEM "
        "DEEP DEER DEFY DEJA DELI DELL DEMO DENS DENT DENY DESK DEWY DIAL DICE DIED "
        "DIES DIET DIGS DIKE DILL DIME DIMS DINE DING DINK DINO DINT DIPS DIRE DIRK "
        "DIRT DISC DISH DISK DIVE DOCK DODO DOER DOES DOFF DOGE DOGS DOJO DOLE DOLL "
        "DOLT DOME DONE DONG DOOM DOOR DOPE DOPY DORK DORM DOSE DOTE DOTH DOTS DOUR "
        "DOVE DOWN DOZE DRAB DRAG DRAM DRAW DRAY DREG DREW DRIP DROP DRUB DRUG DRUM "
        "DUAL DUBE DUBS DUCK DUCT DUDE DUDS DUEL DUET DUFF DUKE DULL DULY DUMB DUMP "
        "DUNE DUNG DUNK DUNS DUOS DUPE DURA DUSK DUST DUTY DYAD DYED DYER DYES EACH "
        "EARL EARN EARS EASE EAST EASY EATS EAVE EBBS ECHO ECRU EDDY EDGE EDGY EDIT "
        "EELS EGAD EGGS EGIS EGOS EKED EKES ELAN ELDS ELKS ELLS ELMS ELSE EMIR EMIT "
        "EMUS ENDS ENOW ENVY EONS EPEE EPIC ERAS ERGO ERGS ERNE ERNS ERRS ERST ETCH "
        "EURO EVEN EVER EVES EVIL EWER EWES EXAM EXEC EXES EXIT EXPO EYED EYES FACE "
        "FACT FADE FADS FAIL FAIN FAIR FAKE FALL FAME FANG FANS FARE FARM FARO FART "
        "FAST FATE FATS FAUN FAUX FAVE FAWN FAZE FEAR FEAT FEED FEEL FEES FEET FELL "
        "FELT FEND FERN FEST FETE FEUD FIAT FIBS FIEF FIFE FIGS FILE FILL FILM FILO "
        "FILT FIND FINE FINK FINO FINS FIRE FIRM FIRS FISH FIST FITS FIVE FIXE FIZZ "
        "FLAB FLAG FLAK FLAM FLAN FLAP FLAT FLAW FLAX FLAY FLEA FLED FLEE FLEW FLEX "
        "FLIP FLIT FLOC FLOE FLOG FLOP FLOW FLUB FLUE FLUX FOAL FOAM FOBS FOCI FOES "
        "FOGS FOGY FOIL FOLD FOLK FOND FONT FOOD FOOL FOOT FOPS FORD FORE FORK FORM "
        "FORT FOUL FOUR FOWL FOXY FRAT FRAY FREE FRET FRIG FRIT FROG FROM FROW FRUG "
        "FUDS FUEL FULL FUME FUMS FUND FUNK FUNS FURL FURS FURY FUSE FUSS FUZE FUZZ "
        "GABS GADS GAFF GAGA GAGE GAGS GAIN GAIT GALA GALE GALL GALS GAME GAMS GAMY "
        "GANG GAPE GAPS GARB GASH GASP GATE GATS GAUD GAUR GAVE GAWK GAWP GAYS GAZE "
        "GEAR GECK GEDS GEED GEEK GEES GELD GELS GELT GEMS GENE GENS GENT GERM GEST "
        "GETS GHEE GIBE GIBS GIFT GIGA GIGS GILD GILL GILT GIMP GINS GIRD GIRL GIRN "
        "GIRO GIRT GIST GIVE GLAD GLEE GLEN GLIB GLIM GLOB GLOM GLOP GLOW GLUE GLUG "
        "GLUM GLUT GNAR GNAT GNAW GNUS GOAD GOAL GOAT GOBS GOBY GODS GOER GOES GOLD "
        "GOLF GONE GONG GOOD GOOF GOOK GOON GOOP GOOS GORE GORM GORY GOSH GOTH GOUT "
        "GOWN GOYS GRAB GRAD GRAM GRAN GRAY GREE GREW GREY GRID GRIG GRIM GRIN GRIP "
        "GRIT GROG GROK GROW GRUB GRUE GRUM GUAN GUAR GUCK GUDE GUFF GUID GULF GULL "
        "GULP GUMS GUNK GUNS GURU GUSH GUST GUTS GUVS GUYS GYMS GYPS GYRE GYRI GYRO "
        "HACK HADE HADS HAFT HAGS HAHA HAIL HAIR HAKE HALE HALF HALL HALO HALT HAME "
        "HAMS HAND HANG HANK HAPS HARD HARE HARK HARM HARP HART HASH HASP HAST HATE "
        "HATH HATS HAUL HAVE HAWK HAYS HAZE HAZY HEAD HEAL HEAP HEAR HEAT HECK HEED "
        "HEEL HEFT HEIR HELD HELL HELM HELP HEMP HEMS HENS HERB HERD HERE HERO HERS "
        "HEWN HEWS HICK HIDE HIED HIES HIGH HIKE HILL HILT HIMS HIND HINS HINT HIPS "
        "HIRE HISS HIST HITS HIVE HOAR HOAX HOBS HOCK HODS HOED HOER HOES HOGS HOKE "
        "HOLD HOLE HOLM HOLT HOLY HOME HOMO HOMY HONE HONG HONK HONS HOOD HOOF HOOK "
        "HOOP HOOT HOPE HOPS HORA HORN HOSE HOST HOTS HOUR HOVE HOWE HOWL HOWS HUBS "
        "HUCK HUED HUES HUFF HUGE HUGS HULA HULK HULL HUMP HUMS HUNG HUNK HUNS HUNT "
        "HURL HURT HUSH HUSK HUTS HYMN HYPE HYPO IBEX IBIS ICED ICES ICKY ICON IDEA "
        "IDEM IDES IDLE IDLY IDOL IDYL IFFY IGLU IKON ILEX ILLS IMAM IMPS INCH INFO "
        "INKS INKY INNS INTO IONS IOTA IRED IRES IRIS IRKS IRON ISLE ISMS ITCH ITEM "
        "JABS JACK JADE JAGS JAIL JAKE JAMB JAMS JANE JAPE JARS JAWS JAYS JAZZ JEAN "
        "JEEP JEER JELL JERK JEST JETS JEWS JIBE JIBS JIFF JIGS JILT JINK JINN JINX "
        "JIVE JOBS JOCK JOES JOEY JOGS JOHN JOIN JOKE JOLT JOSH JOSS JOTS JOWL JOWS "
        "JOYS JUDO JUGS JUJU JUKE JUMP JUNK JURA JURY JUST JUTE JUTS KALE KAME KANE "
        "KART KAVA KAYO KAYS KEEL KEEN KEEP KEGS KELP KELT KEMP KENO KENS KENT KEPT "
        "KERB KERN KEYS KHAN KICK KIDS KILL KILN KILO KILT KIND KINE KING KINK KINS "
        "KIPS KIRK KISS KIST KITE KITH KITS KIWI KNAP KNEE KNEW KNIT KNOB KNOT KNOW "
        "KOAN KOLA KOOK KOPS KOTO KRIS KUDO LABS LACE LACK LACY LADE LADS LADY LAGS "
        "LAIC LAID LAIN LAIR LAKE LAMA LAMB LAME LAMP LAMS LAND LANE LANG LANK LAPS "
        "LARD LARK LARS LASE LASH LASS LAST LATE LATH LATS LAUD LAVA LAVE LAWN LAWS "
        "LAZE LAZY LEAD LEAF LEAK LEAL LEAN LEAP LEAR LEAS LEED LEEK LEER LEES LEFT "
        "LEGS LEND LENS LENT LESS LEST LETS LEVY LEWD LIAR LIBS LICE LICH LICK LIDO "
        "LIDS LIED LIEN LIER LIES LIEU LIFE LIFT LIKE LILT LILY LIMA LIMB LIME LIMN "
        "LIMO LIMP LIMY LINE LING LINK LINN LINS LINT LION LIPS LIRE LISP LIST LITE "
        "LITS LIVE LOAD LOAF LOAM LOAN LOBE LOBS LOCH LOCI LOCK LOCO LODE LOFT LOGE "
        "LOGO LOGS LOGY LOIN LOLL LONE LONG LOOK LOOM LOON LOOP LOOT LOPE LOPS LORD "
        "LORE LORN LORY LOSE LOSS LOST LOTA LOTE LOTH LOTS LOUD LOUR LOUT LOVE LOWE "
        "LOWS LUAU LUBE LUCK LUDE LUFF LUGE LUGS LULL LULU LUMP LUMS LUNA LUNE LUNG "
        "LUNK LUNT LURE LURK LUSH LUST LUTE LUXE LYNX LYRE MACE MACH MACK MADE MADS "
        "MAGE MAGI MAGS MAID MAIL MAIM MAIN MAKE MALE MALL MALM MALT MAMA MANA MANE "
        "MANS MANY MAPS MARA MARC MARE MARK MARL MARS MART MASH MASK MASS MAST MATE "
        "MATH MATS MAUL MAWS MAXI MAYA MAYO MAYS MAZE MAZY MEAD MEAL MEAN MEAT MEEK "
        "MEET MEGA MELD MELT MEMO MEND MENS MENU MEOW MERE MESA MESH MESS META METE "
        "METS MEWL MEWS MICA MICE MICK MIDI MIDS MIEN MIFF MIKE MILD MILE MILK MILL "
        "MIME MINA MIND MINE MING MINI MINK MINT MINX MIRE MIRK MIRY MISS MIST MITE "
        "MITT MOAN MOAT MOBS MOCK MODE MODS MOIL MOLD MOLE MOLL MOLT MOME MOMS MONK "
        "MONO MONS MOOD MOOL MOON MOOR MOOS MOOT MOPE MOPS MORE MORN MORT MOSS MOST "
        "MOTE MOTH MOTS MOUE MOVE MOWN MOWS MUCH MUCK MUDS MUFF MUGS MULE MULL MUMM "
        "MUMP MUMS MUNG MUON MURA MURE MURK MUSE MUSH MUSK MUSS MUST MUTE MUTS MUTT "
        "MYNA MYTH NABS NAGS NAIF NAIL NAME NANA NANS NAPA NAPE NAPS NARC NARD NARK "
        "NARY NAVE NAVY NAYS NEAP NEAR NEAT NEBS NECK NEED NEEM NEEP NEGS NEIF NENE "
        "NEON NERD NESS NEST NETS NEUK NEUM NEVE NEVI NEWS NEWT NEXT NIBS NICE NICK "
        "NIDE NIGH NILL NILS NIMS NINE NIPA NIPS NISI NITE NITS NIXE NIXY NOAH NOBS "
        "NOCK NODE NODI NODS NOEL NOES NOGG NOGS NOIL NOIR NOLE NOLL NOLO NOMA NOME "
        "NOMS NONA NONE NONG NOOK NOON NOPE NORI NORM NOSE NOSY NOTA NOTE NOUN NOUP "
        "NOUS NOVA NOWS NOWT NUBS NUDE NUKE NULL NUMB NUNS NURD NURL NUTS OAFS OAKS "
        "OARS OAST OATH OATS OBAS OBES OBEY OBIA OBIS OBIT OBOE OBOL OCAS ODAS ODDS "
        "ODEA ODES ODIC ODOR ODYL OFAY OFFS OGAM OGEE OGLE OGRE OHED OHIA OHMS OILS "
        "OILY OINK OKAS OKAY OKEH OKES OKRA OLDS OLDY OLEA OLEO OLES OLIO OLLA OMEN "
        "OMER OMIT ONCE ONER ONES ONLY ONOS ONTO ONUS ONYX OOHS OOMS OONS OONT OOPS "
        "OOSE OOSY OOTS OOZE OOZY OPAL OPED OPEN OPES OPTS OPUS ORAD ORAL ORBS ORBY "
        "ORCA ORCS ORDO ORES ORFE ORFS ORGY ORLE ORRA ORTS ORYX ORZO OSAR OSES OSSA "
        "OTIC OTTO OUDS OUPH OURS OUST OUTS OUZO OVAL OVEN OVER OVUM OWED OWES OWLS "
        "OWNS OWSE OXEN OXES OXID OXIM OYER OYES OYEZ PACE PACK PACS PACT PACY PADI "
        "PADS PAGE PAID PAIK PAIL PAIN PAIR PALE PALL PALM PALP PALS PALY PAMS PANE "
        "PANG PANS PANT PAPA PAPS PARA PARD PARE PARK PARR PARS PART PASE PASH PASS "
        "PAST PATE PATH PATS PATY PAVE PAWL PAWN PAWS PAYS PEAG PEAK PEAL PEAN PEAR "
        "PEAS PEAT PECH PECK PECS PEDS PEED PEEK PEEL PEEN PEEP PEER PEES PEGS PEHS "
        "PEIN PEKE PELA PELE PELF PELT PEND PENE PENI PENK PENS PENT PEON PEPO PEPS "
        "PERE PERI PERK PERM PERP PERT PERV PESO PEST PETS PEWS PFFT PFUI PHAT PHEW "
        "PHIS PHIZ PHOH PHON PHOT PHUT PIAL PIAN PIAS PICA PICE PICK PICS PIED PIER "
        "PIES PIGS PIKA PIKE PIKI PILA PILE PILI PILL PILY PIMA PIMP PINA PINE PING "
        "PINK PINS PINT PINY PION PIPA PIPE PIPI PIPS PIPY PIRN PISH PISO PISS PITA "
        "PITH PITS PITY PIXY PLAN PLAT PLAY PLEA PLEB PLED PLEW PLEX PLIE PLOD PLOP "
        "PLOT PLOW PLOY PLUG PLUM PLUS POCK POCO PODS POEM POET POGY POIS POKE POKY "
        "POLE POLL POLO POLS POLY POME POMO POMP POMS POND PONE PONG PONS PONY POOD "
        "POOF POOH POOK POOL POON POOP POOR POOS POOT POPE POPS PORE PORK PORN PORT "
        "POSE POSH POST POSY POTS POUF POUR POUT POWS POXY PRAM PRAO PRAT PRAU PRAY "
        "PREE PREM PREP PREX PREY PRIG PRIM PROA PROB PROD PROF PROG PROM PROP PROS "
        "PROW PRYS PSIS PSST PTUI PUBS PUCE PUCK PUDS PUFF PUGH PUGS PUJA PUKE PULA "
        "PULE PULI PULK PULL PULP PULS PULU PULY PUMA PUMP PUNA PUNG PUNK PUNS PUNT "
        "PUNY PUPA PUPS PUPU PURE PURI PURL PURR PURS PUSH PUSS PUTS PUTT PUTZ PYAS "
        "PYES PYIC PYIN PYRE PYRO QADI QAID QATS QOPH QUAD QUAG QUAI QUAY QUEY QUID "
        "QUIN QUIP QUIT QUIZ QUOD RACE RACK RACY RADS RAFF RAGA RAGE RAGG RAGS RAIA "
        "RAID RAIL RAIN RAIS RAJA RAKE RAKI RAKU RALE RAMI RAMP RAMS RAND RANG RANI "
        "RANK RANT RAPE RAPS RAPT RARE RASE RASH RASP RATE RATH RATO RATS RAVE RAWS "
        "RAYA RAYS RAZE RAZZ READ REAL REAM REAP REAR REBS RECK RECS REDD REDE REDO "
        "REDS REED REEF REEK REEL REES REFS REFT REGS REIF REIN REIS RELY REMS REND "
        "RENT REPO REPP REPS RESH REST RETE RETS REVS RHEA RHOS RHUS RIAL RIAS RIBS "
        "RICE RICH RICK RIDE RIDS RIFE RIFF RIFS RIFT RIGS RILE RILL RIME RIMS RIMY "
        "RIND RINE RING RINK RINS RIOT RIPE RIPS RISE RISK RITE RITZ ROAD ROAM ROAN "
        "ROAR ROBE ROBS ROCK RODE RODS ROES ROIL ROLE ROLF ROLL ROMP ROMS ROOD ROOF "
        "ROOK ROOM ROOS ROOT ROPE ROPY RORE RORT ROSY ROTA ROTE ROTI ROTL ROTO ROTS "
        "ROUE ROUP ROUT ROUX ROVE ROWS RUBE RUBS RUBY RUCK RUDD RUDE RUED RUER RUES "
        "RUFF RUGA RUGS RUIN RULE RULY RUMP RUMS RUNE RUNG RUNS RUNT RUSE RUSH RUSK "
        "RUST RUTH RUTS RYAS RYES RYKE RYND RYOT SABE SABS SACK SACS SADE SADI SADO "
        "SADS SAFE SAGA SAGE SAGO SAGS SAGY SAID SAIL SAIN SAKE SAKI SALE SALL SALP "
        "SALS SALT SAME SAMP SAND SANE SANG SANK SANS SAPS SARD SARI SARK SASH SASS "
        "SATE SATI SAUL SAVE SAWN SAWS SAYS SCAB SCAD SCAG SCAM SCAN SCAR SCAT SCOP "
        "SCOT SCOW SCRY SCUD SCUM SCUP SCUT SEAL SEAM SEAR SEAS SEAT SECS SECT SEED "
        "SEEK SEEL SEEM SEEN SEEP SEER SEES SEGO SEGS SEIF SEIS SELF SELL SEME SEMI "
        "SEND SENE SENT SEPT SERA SERE SERF SERS SETA SETS SETT SEWN SEWS SEXT SEXY "
        "SHAD SHAG SHAH SHAM SHAT SHAW SHAY SHEA SHED SHES SHEW SHIM SHIN SHIP SHIT "
        "SHIV SHMO SHOD SHOE SHOG SHOO SHOP SHOT SHOW SHRI SHUL SHUN SHUT SHWA SIAL "
        "SIBB SIBS SICE SICK SICS SIDE SIDH SIFT SIGH SIGN SIJO SIKA SIKE SILD SILK "
        "SILL SILO SILT SIMA SIMP SIMS SINE SING SINH SINK SINS SIPE SIPS SIRE SIRS "
        "SITE SITH SITS SIZE SIZY SKAG SKAS SKAT SKEE SKEG SKEN SKEO SKEP SKEW SKID "
        "SKIM SKIN SKIP SKIS SKIT SKUA SLAB SLAG SLAM SLAP SLAT SLAW SLAY SLED SLEW "
        "SLID SLIM SLIP SLIT SLOB SLOE SLOG SLOP SLOT SLOW SLUB SLUE SLUG SLUM SLUR "
        "SLUT SMEW SMIT SMOG SMUG SMUT SNAG SNAP SNAW SNED SNIB SNIP SNIT SNOB SNOG "
        "SNOT SNOW SNUB SNUG SNYE SOAK SOAP SOAR SOBS SOCA SOCK SODA SODS SOFA SOFT "
        "SOIL SOJA SOKE SOLA SOLD SOLE SOLI SOLO SOLS SOMA SOME SOMS SONE SONG SONS "
        "SOOK SOON SOOT SOPH SOPS SORA SORB SORD SORE SORI SORN SORT SOTH SOTS SOUK "
        "SOUL SOUP SOUR SOUS SOWN SOWS SOYA SOYS SPAE SPAM SPAN SPAR SPAS SPAT SPAY "
        "SPAZ SPEC SPED SPEW SPIC SPIK SPIL SPIN SPIT SPIV SPOT SPRY SPUD SPUE SPUN "
        "SPUR SRIS STAB STAG STAR STAT STAW STAY STEM STEP STEW STEY STIR STOA STOB "
        "STOP STOT STOW STUB STUD STUM STUN STYE SUBA SUBS SUCH SUCK SUDS SUED SUER "
        "SUES SUET SUGH SUIT SUKS SULK SULU SUMO SUMP SUMS SUNG SUNK SUNN SUNS SUPE "
        "SUPS SUQS SURA SURD SURE SURF SUSS SWAB SWAG SWAM SWAN SWAP SWAT SWAY SWIG "
        "SWIM SWOB SWOP SWUM SYBO SYCE SYKE SYLI SYNC SYNE SYPH TABS TABU TACE TACH "
        "TACK TACO TACT TADS TAEL TAGS TAHA TAIL TAIN TAKE TALA TALC TALE TALI TALK "
        "TALL TAME TAMP TAMS TANG TANK TANS TAOS TAPA TAPE TAPS TARE TARN TARO TARP "
        "TARS TART TASK TASS TATE TATS TAUS TAUT TAVS TAWS TAXA TAXI TEAK TEAL TEAM "
        "TEAR TEAS TEAT TECH TEDS TEDY TEED TEEK TEEL TEEM TEEN TEES TEFF TEGG TEGS "
        "TEGU TEIL TELA TELE TELL TELS TEMP TEND TENS TENT TEPA TERM TERN TEST TETH "
        "TETS TEWS TEXT THAE THAN THAT THAW THEE THEM THEN THEW THEY THIG THIN THIO "
        "THIR THIS THOU THRO THRU THUD THUG THUS TICK TICS TIDE TIDY TIED TIER TIES "
        "TIFF TIFT TIGE TIGS TIKE TIKI TILE TILL TILS TILT TIME TINE TING TINS TINT "
        "TINY TIPI TIPS TIRE TIRL TIRO TITI TITS TIVY TOAD TOBY TODS TODY TOEA TOED "
        "TOES TOFF TOFT TOFU TOGA TOGS TOIL TOIT TOKE TOLA TOLD TOLE TOLL TOLT TOLU "
        "TOMB TOME TOMS TONE TONG TONS TONY TOOK TOOL TOOM TOON TOOT TOPE TOPH TOPI "
        "TOPO TOPS TORA TORC TORE TORI TORN TORO TORR TORS TORT TORY TOSH TOSS TOST "
        "TOTE TOTS TOUK TOUN TOUR TOUT TOWN TOWS TOWY TOYO TOYS TRAD TRAM TRAP TRAY "
        "TREE TREF TREK TRES TRET TREW TRIG TRIM TRIO TRIP TROD TROG TROP TROT TROW "
        "TROY TRUE TRUG TSAR TSKS TUBA TUBE TUBS TUCK TUFA TUFF TUFT TUGS TUIS TULE "
        "TUMP TUNA TUNE TUNG TUNS TUPS TURD TURF TURK TURN TUSH TUSK TUTS TUTU TWAE "
        "TWAS TWAT TWEE TWIG TWIN TWIT TWOS TYEE TYER TYES TYIN TYKE TYNE TYPE TYPO "
        "TYPP TYPY TYRE TYRO TZAR UDON UDOS UGHS UKES ULAN ULNA ULUS ULVA UMBO UMPS "
        "UNAI UNAU UNBE UNCI UNCO UNDE UNDO UNDY UNIT UNTO UPAS UPBY UPDO UPGO UPON "
        "URBS URDS UREA URGE URIC URNS URPS URSA URUS USED USER USES UTAS UTES UTIS "
        "VACS VAGI VAIL VAIN VAIR VALE VAMP VANE VANG VANS VARA VARS VARY VASA VASE "
        "VAST VATS VATU VAUS VAVS VAWS VEAL VEEP VEER VEES VEGA VEIL VEIN VELA VELD "
        "VENA VEND VENT VERA VERB VERT VERY VEST VETO VETS VEXT VIAL VIAS VIBE VIBS "
        "VICE VIDE VIDS VIED VIER VIES VIEW VIGA VIGS VILE VILL VIMS VINA VINE VINO "
        "VINS VINY VIOL VIRE VIRL VISA VISE VITA VIVA VIVE VOES VOID VOLE VOLK VOLS "
        "VOLT VOTE VOWS VROW VUGG VUGH VUGS VULN WAAC WABS WACK WADE WADI WADS WADY "
        "WAES WAFF WAFT WAGE WAGS WAIF WAIL WAIN WAIR WAIT WAKE WALE WALI WALK WALL "
        "WALY WAME WAND WANE WANK WANS WANT WANY WAPS WARD WARE WARK WARM WARN WARP "
        "WARS WART WARY WASH WASP WAST WATS WATT WAUK WAUL WAUR WAVE WAVY WAWA WAWE "
        "WAWL WAWS WAXY WAYS WEAK WEAL WEAN WEAR WEBS WEDS WEED WEEK WEEL WEEN WEEP "
        "WEER WEES WEET WEFT WEIR WEKA WELD WELL WELT WEND WENS WENT WEPT WERE WERT "
        "WEST WETS WHAM WHAP WHAT WHEE WHEN WHET WHEW WHEY WHID WHIG WHIM WHIN WHIP "
        "WHIR WHIT WHIZ WHOA WHOM WHOP WHUP WHYS WICH WICK WIDE WIFE WIGS WILD WILE "
        "WILL WILT WILY WIMP WIND WINE WING WINK WINO WINS WINY WIPE WIRE WIRY WISE "
        "WISH WISP WISS WIST WITE WITH WITS WIVE WOAD WOCK WOES WOGS WOKE WOKS WOLD "
        "WOLF WOMB WONK WONS WONT WOOD WOOF WOOL WOON WOOS WOPS WORD WORE WORK WORM "
        "WORN WORT WOST WOTS WOVE WOWS WRAN WRAP WREN WRIT WUSS WYCH WYES WYLE WYND "
        "WYNN WYNS WYTE XRAY XYST YACK YAFF YAGI YAGS YAHS YAKS YALD YAMS YANG YANK "
        "YAPS YARD YARE YARN YAUD YAUP YAWL YAWN YAWP YAWS YAYS YEAH YEAN YEAR YEAS "
        "YECH YEGG YELD YELK YELL YELP YENS YEOW YEPS YERK YESK YEST YETI YETT YEUK "
        "YEWS YIDS YILL YINS YIPE YIPS YIRD YIRK YIRR YITE YLEM YLKE YOBS YOCK YODE "
        "YODH YODS YOGA YOGH YOGI YOKE YOKS YOND YONI YORE YOUR YOUS YOWE YOWL YOWS "
        "YUAN YUCA YUCH YUCK YUFT YUGA YUGS YUKE YUKO YUKS YUKY YULE YUPS YURT YUTZ "
        "YWIS ZAGS ZANY ZAPS ZARF ZEAL ZEBU ZEDS ZEES ZEIN ZEKS ZELS ZEPS ZERK ZERO "
        "ZEST ZETA ZIGS ZILL ZINC ZINE ZING ZINS ZIPS ZITI ZITS ZOEA ZOIC ZONA ZONE "
        "ZONK ZOOM ZOON ZOOS ZORI ZOUK ZYME "
        "NEVER SLAVE DEATH DEVIL DEMON GHOST ANGEL SAINT BEAST FIEND ENEMY RIVAL "
        "THIEF ROGUE CROOK CLOWN JOKER RULER NIGHT LIGHT SHADE BLOOD FLESH HEART "
        "BRAIN VOICE SIGHT SOUND DREAM SLEEP AWAKE ALIVE DYING ALONE BLIND QUIET "
        "SILENT FALSE WRONG RIGHT FIRST THIRD SEVEN EIGHT NORTH SOUTH POINT ANGLE "
        "MOUNT VALLE ALLEN DOERR LEIGH PETER DAVID JAMES BRUCE BRIAN FRANK HENRY "
        "KEVIN LARRY LOUIS RALPH ROGER SCOTT STEVE TERRY WAYNE ADAMS BAKER BROWN "
        "CLARK DAVIS EVANS GREEN HARRY JONES LEWIS MASON MILLS MOORE MYERS NIXON "
        "OWENS PERRY PRICE QUINN REYES SMITH STONE WALSH WELLS WHITE YOUNG "
        "ZODIAC KILLER MURDER HUNTER SLAVES MASTER SHADOW SECRET CIPHER RIDDLE "
        "PUZZLE DIABLO RADIAN INCHES DEGREE SCHOOL TARGET VICTIM CAUGHT HIDDEN "
        "BURIED WICKED DEADLY ARTHUR EDWARD GEORGE JOSEPH MARTIN ROBERT THOMAS "
        "WALTER ALFRED NEUMAN MILLER MORGAN MORRIS MURPHY NELSON PARKER POWELL "
        "RIVERA ROGERS TAYLOR TURNER WALKER WILSON WRIGHT VALLEJO PARADICE "
        "THERE WHERE THEIR WHICH ABOUT WOULD COULD SHOULD AFTER BEFORE UNDER "
        "WHILE SHALL MIGHT STILL NEVER ALWAYS AGAIN EVERY OTHER FIRST SECOND "
        "THREE PLACE WORLD HOUSE WATER LIGHT NIGHT RIGHT THINK FOUND GREAT SMALL"
    ).split()
    return set(words)


def segment_words(s, word_set):
    """Exact dynamic programming segmentation into 100% real words from word_set."""
    n = len(s)
    dp = [None] * (n + 1)
    dp[0] = (0, [])  # (word_count, list_of_words) — prefer FEWER, LONGER words!
    for i in range(1, n + 1):
        best = None
        for j in range(max(0, i - 8), i):
            if dp[j] is None:
                continue
            w = s[j:i]
            if w in word_set:
                # Penalize 1-letter words slightly so we prefer real multi-letter words
                cost = dp[j][0] + (3 if len(w) == 1 else (2 if len(w) == 2 else 1))
                if best is None or cost < best[0]:
                    best = (cost, dp[j][1] + [w])
        dp[i] = best
    if dp[n] is None:
        return None
    return " ".join(dp[n][1])


def generate_broad_z32_coordinate_sentences():
    """
    Generate 60,000+ realistic 32-letter Mt. Diablo polar coordinate sentences
    paired with their exact (radians, inches) numeric values for real 1970 GPS plotting!
    """
    rad_phrases = [
        ("ONE RADIAN", 1.0), ("TWO RADIANS", 2.0), ("THREE RADIANS", 3.0),
        ("FOUR RADIANS", 4.0), ("FIVE RADIANS", 5.0), ("SIX RADIANS", 6.0),
        ("HALF RADIAN", 0.5), ("ONE HALF RADIAN", 0.5),
        ("ONE POINT FIVE RADIANS", 1.5), ("TWO POINT FIVE RADIANS", 2.5),
        ("THREE POINT FIVE RADIANS", 3.5), ("FOUR POINT FIVE RADIANS", 4.5),
        ("FIVE POINT FIVE RADIANS", 5.5), ("THREE POINT TWO RADIANS", 3.2),
        ("THREE POINT FOUR RADIANS", 3.4), ("THREE POINT ONE RADIANS", 3.1),
        ("FOUR POINT TWO RADIANS", 4.2), ("FIVE POINT TWO RADIANS", 5.2),
        ("FIVE POINT FOUR RADIANS", 5.4), ("FIVE POINT SIX RADIANS", 5.6),
        ("FIVE POINT EIGHT RADIANS", 5.8), ("SIX POINT ONE RADIANS", 6.1),
        ("THREE AND THREE EIGHTHS RADIANS", 3.375),
        ("FIVE AND ONE HALF RADIANS", 5.5),
        ("FOUR AND ONE HALF RADIANS", 4.5),
        ("THREE AND ONE HALF RADIANS", 3.5),
        ("TWO AND ONE HALF RADIANS", 2.5),
        ("ONE AND ONE HALF RADIANS", 1.5),
        ("THREE AND ONE FOURTH RADIANS", 3.25),
        ("FIVE AND ONE FOURTH RADIANS", 5.25),
        ("SIX RADIANS", 6.0), ("FIVE RADIAN", 5.0), ("FOUR RADIAN", 4.0),
        ("THREE RADIAN", 3.0), ("TWO RADIAN", 2.0),
    ]
    inch_phrases = [
        ("ONE", 1.0), ("TWO", 2.0), ("THREE", 3.0), ("FOUR", 4.0), ("FIVE", 5.0),
        ("SIX", 6.0), ("SEVEN", 7.0), ("EIGHT", 8.0), ("NINE", 9.0), ("TEN", 10.0),
        ("ONE INCH", 1.0), ("TWO INCHES", 2.0), ("THREE INCHES", 3.0), ("FOUR INCHES", 4.0),
        ("FIVE INCHES", 5.0), ("SIX INCHES", 6.0), ("SEVEN INCHES", 7.0), ("EIGHT INCHES", 8.0),
        ("NINE INCHES", 9.0), ("TEN INCHES", 10.0), ("HALF INCH", 0.5),
        ("TWO POINT FIVE INCHES", 2.5), ("THREE POINT FIVE INCHES", 3.5),
        ("FOUR POINT FIVE INCHES", 4.5), ("FIVE POINT FIVE INCHES", 5.5),
        ("SIX POINT FIVE INCHES", 6.5), ("SEVEN POINT FIVE INCHES", 7.5),
        ("EIGHT POINT FIVE INCHES", 8.5), ("NINE POINT FIVE INCHES", 9.5),
    ]
    prefixes = [
        "", "IN", "AT", "GO", "SET", "AIM", "DIG", "BOMB", "BOMB AT", "BOMB IN",
        "SET AT", "SET TO", "GO TO", "FROM DIABLO", "AT DIABLO", "MT DIABLO",
        "ZERO NORTH", "SET ZERO", "NORTH ZERO", "FIND AT", "LOOK AT", "BY MAP",
        "THE BOMB AT", "BOMB IS AT", "BOMB SET AT", "DIG BOMB AT", "SCHOOL BUS",
        "TO VALLEJO", "AT VALLEJO", "ALONG", "FOLLOW", "MEASURE", "TURN TO",
        "MAGNETIC", "ZERO IS", "POINT TO", "DEAD AT", "KILL AT",
    ]
    connectors = ["", "AND", "BY", "AT", "TO", "FOR", "GO", "IS", "IN", "ALONG", "THEN", "PLUS"]
    suffixes = [
        "", "NOW", "END", "MAP", "BUS", "BOMB", "EAST", "WEST", "NORTH", "SOUTH",
        "BY MAP", "ON MAP", "AT MAP", "DIABLO", "VALLEJO", "SCHOOL", "INCHES",
        "RADIAN", "FALL", "ROAD", "HILL", "LINE", "ZERO", "DEAD", "KILL", "SLAVE",
        "BY ROAD", "AT BOMB", "TO BOMB", "IN FALL", "NEXT FALL", "BY BUS",
    ]

    out = {}  # clean32 -> (spaced, rad_val, inch_val)
    for pref in prefixes:
        cp = pref.replace(" ", "")
        for rp, rv in rad_phrases:
            cr = rp.replace(" ", "")
            if len(cp) + len(cr) >= 32:
                continue
            for conn in connectors:
                cc = conn.replace(" ", "")
                base_len = len(cp) + len(cr) + len(cc)
                if base_len >= 32:
                    continue
                for ip, iv in inch_phrases:
                    ci = ip.replace(" ", "")
                    rem = 32 - base_len - len(ci)
                    if rem < 0:
                        continue
                    for suf in suffixes:
                        cs = suf.replace(" ", "")
                        if len(cs) == rem:
                            clean = cp + cr + cc + ci + cs
                            if clean not in out:
                                parts = [x for x in (pref, rp, conn, ip, suf) if x]
                                out[clean] = (" ".join(parts), rv, iv)
    return out


def unlock_z13_from_lock5(lock5, word_set, real_residents, markov):
    """
    Given Z32's 5-symbol lock ([ , A , M , E , z), 7 of Z13's 13 positions are FIXED!
    Exhaustively scan ALL 26^3 = 17,576 combinations of the 3 free Z13 symbols (N, 0, K):
      - First check exact match in 1968-70 real Bay Area residents!
      - Then check 100% real English word segmentation!
    Returns (best_resident_hit_or_None, top_segmented_phrases)
    """
    lk_map = dict(zip(SHARED_5, lock5))
    # Z13 positions: A(0) E(1) N(2) z(3) 0(4) K(5) 0(6) M(7) 0(8) [(9) N(10) A(11) M(12)
    c0, c1, c3, c7, c9, c11, c12 = (
        lk_map["A"], lk_map["E"], lk_map["z"], lk_map["M"], lk_map["["], lk_map["A"], lk_map["M"]
    )
    # 1. Check real 1968-70 residents immediately
    res_hits = []
    for clean, (disp, tag) in real_residents.items():
        if (clean[0] == c0 and clean[1] == c1 and clean[3] == c3 and
                clean[7] == c7 and clean[9] == c9 and clean[11] == c11 and clean[12] == c12):
            res_hits.append((markov(clean), disp, tag))
    res_hits.sort(reverse=True)

    # 2. Scan 26^3 = 17,576 for 100% real-word segmented English Z13 texts (BOTH 13-char & 10-char null-stripped!)
    letters = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
    seg_hits = []
    # 2a) 10-char TM 11-485 null-stripped (dropping the three '0' circled-8 separators -> only 26^2 = 676!)
    for ch_n in letters:
        for ch_k in letters:
            s10 = f"{c0}{c1}{ch_n}{c3}{ch_k}{c7}{c9}{ch_n}{c11}{c12}"
            seg10 = segment_words(s10, word_set)
            if seg10 is not None:
                wlist = seg10.split()
                if len(wlist) <= 3 and sum(1 for w in wlist if len(w) == 1) == 0:
                    seg_hits.append((markov(s10) + 0.08, f"{seg10}  (0=ayirici/null)", s10))
    # 2b) Full 13-char (26^3 = 17,576)
    for ch_n in letters:
        for ch_0 in letters:
            for ch_k in letters:
                s = f"{c0}{c1}{ch_n}{c3}{ch_0}{ch_k}{ch_0}{c7}{ch_0}{c9}{ch_n}{c11}{c12}"
                seg = segment_words(s, word_set)
                if seg is not None:
                    wlist = seg.split()
                    if len(wlist) <= 4 and sum(1 for w in wlist if len(w) == 1) == 0:
                        seg_hits.append((markov(s), seg, s))
    seg_hits.sort(reverse=True)
    return res_hits, seg_hits[:3]


def main():
    markov = build_markov()
    word_set = build_english_word_set()
    real_residents = load_real_1970_z13_residents()
    z32_pool = generate_broad_z32_coordinate_sentences()

    print("=" * 94)
    print("ZODIAC Z32 -> Z13 GENIS TARAMA: KOORDINAT + 1968-70 DONEM ISMI & GERCEK METIN KILIDI")
    print("=" * 94)
    print(f"[HAVUZ] 1968-70 Gercek Bay Area Z13 Sakinleri : {len(real_residents):,}")
    print(f"[HAVUZ] 32-Harflik Mt. Diablo Koordinat Cumlesi: {len(z32_pool):,}")

    r1, r2 = Z32[:17], Z32[17:]
    z32_vert = "".join((r1[i] if i < len(r1) else "") + (r2[i] if i < len(r2) else "") for i in range(17))
    routes = [
        ("STRAIGHT", Z32),
        ("REVERSED", Z32[::-1]),
        ("17x2_VERT", z32_vert),
        ("17x2_KNIGHT2", knight_17x2(Z32, 2)),
    ]

    # Step 1: Filter Z32 sentences that STRICTLY obey Z32's repeat structure!
    valid_z32 = []
    for rname, rstr in routes:
        for clean32, (spaced32, rv, iv) in z32_pool.items():
            mp32 = check_pattern(rstr, clean32)
            if mp32 is None:
                continue
            lock5 = tuple(mp32[s] for s in SHARED_5)
            sc32 = markov(clean32)
            # Check both CW and CCW from Mt. Diablo to pick closer real Bay Area landmark
            la_cw, lo_cw, br_cw, d_cw = polar_to_gps(rv, iv, ccw=False)
            lm_cw, ld_cw = nearest_landmark(la_cw, lo_cw)
            la_ccw, lo_ccw, br_ccw, d_ccw = polar_to_gps(rv, iv, ccw=True)
            lm_ccw, ld_ccw = nearest_landmark(la_ccw, lo_ccw)
            if ld_cw <= ld_ccw:
                gps_info = (la_cw, lo_cw, br_cw, d_cw, lm_cw, ld_cw, "CW")
            else:
                gps_info = (la_ccw, lo_ccw, br_ccw, d_ccw, lm_ccw, ld_ccw, "CCW")
            valid_z32.append((sc32, rname, lock5, spaced32, rv, iv, gps_info))

    valid_z32.sort(reverse=True)
    print(f"[ELEME] Z32 Kati Tekrar Kalibina %100 Uyan Gercek Koordinat Cumlesi: {len(valid_z32):,}")

    # Step 2: For the top unique Z32 locks (up to 40 best Z32 sentences), exhaustively unlock Z13!
    lock_cache = {}
    coupled_narratives = []
    seen_z32 = set()

    for sc32, rname, lock5, spaced32, rv, iv, gps_info in valid_z32:
        if spaced32 in seen_z32:
            continue
        seen_z32.add(spaced32)
        if lock5 not in lock_cache:
            lock_cache[lock5] = unlock_z13_from_lock5(lock5, word_set, real_residents, markov)
        res_hits, seg_hits = lock_cache[lock5]

        # Score combined narrative: Z32 Markov + Z13 unlock quality + real Bay Area GIS proximity!
        la, lo, br, dist_mi, lm_name, lm_dist, rot_dir = gps_info
        gis_bonus = max(0.0, (12.0 - lm_dist) / 20.0)  # rewards landing within <12 mi of real landmark!
        if res_hits:
            sc13, z13_txt, z13_tag = res_hits[0]
            tot = 0.50 * sc32 + 0.50 * sc13 + gis_bonus + 0.35
            coupled_narratives.append((tot, sc32, sc13, rname, "".join(lock5), spaced32, z13_txt, z13_tag, rv, iv, gps_info))
        elif seg_hits:
            sc13, z13_txt, _ = seg_hits[0]
            tot = 0.50 * sc32 + 0.50 * sc13 + gis_bonus
            coupled_narratives.append((tot, sc32, sc13, rname, "".join(lock5), spaced32, z13_txt, "26^3 Kilitle Acilan Cumle", rv, iv, gps_info))
        if len(lock_cache) >= 60 and len(coupled_narratives) >= 25:
            break

    coupled_narratives.sort(reverse=True)
    print(f"[KILIT] Hem Z32 Koordinati Hem Z13 Gercek Metni/Ismi Acilan Ciftler: {len(coupled_narratives)}")
    print("=" * 94)
    print("EN YUKSEK PUANLI ORTAK KILITLI (Z32 KOORDINAT + Z13 METIN/ISIM) TOP 12 SIRALAMASI:")
    print("=" * 94)
    for idx, (tot, s32, s13, rname, lk, p32, p13, tag, rv, iv, gps) in enumerate(coupled_narratives[:12], 1):
        la, lo, br, dist_mi, lm_name, lm_dist, rot_dir = gps
        print(f"\n #{idx:02d} | TOPLAM PUAN: {tot:.3f} | Rota: {rname} | Ortak 5-Kilit ([AMEz): {lk}")
        print(f"     Z32 (Harita) : {p32}")
        print(f"     1970 GPS     : {rv:.3g} rad, {iv:.3g} inc ({dist_mi:.1f} mil, {br:.1f} deg {rot_dir}) -> {la:.4f}N, {lo:.4f}W")
        print(f"     Hedef Bolge  : {lm_name} ({lm_dist:.1f} mil mesafede)")
        print(f"     Z13 (Acilan) : \"{p13}\"   [{tag}]")
    # Step 3: Also show Top 10 Highest-Scoring Z32 Coordinates (strictly obeying Z32 repeats)
    # with their real 1970 GPS landing point AND the exact Z13 skeleton forced by their 5-symbol lock!
    print("\n" + "=" * 94)
    print("EN YUKSEK PUANLI TOP 10 Z32 KOORDINAT CUMLESI + 1970 GPS HEDEFI + ZORUNLU Z13 ISKELETI:")
    print("=" * 94)
    shown_z32 = set()
    rank = 0
    for sc32, rname, lock5, spaced32, rv, iv, gps in valid_z32:
        if spaced32 in shown_z32:
            continue
        shown_z32.add(spaced32)
        rank += 1
        la, lo, br, dist_mi, lm_name, lm_dist, rot_dir = gps
        lk_map = dict(zip(SHARED_5, lock5))
        # Build Z13 forced skeleton: A(0) E(1) N(2) z(3) 0(4) K(5) 0(6) M(7) 0(8) [(9) N(10) A(11) M(12)
        skel = f"{lk_map['A']}{lk_map['E']}_{lk_map['z']}_|_{lk_map['M']}_{lk_map['[']}_{lk_map['A']}{lk_map['M']}"
        skel_clean = f"{lk_map['A']}{lk_map['E']}[N]{lk_map['z']}[8][K][8]{lk_map['M']}[8]{lk_map['[']}[N]{lk_map['A']}{lk_map['M']}"
        print(f" #{rank:02d} | Puan: {sc32:.3f} | Rota: {rname:<12} | Kilit([AMEz): {''.join(lock5)}")
        print(f"      Z32 Metin   : {spaced32}")
        print(f"      1970 GPS    : {rv:.3g} rad, {iv:.3g} inc ({dist_mi:.1f} mil, {br:.1f} deg {rot_dir}) -> {la:.4f}N, {lo:.4f}W")
        print(f"      En Yakin Yer: {lm_name} ({lm_dist:.1f} mil)")
        print(f"      Z13 Iskelet : {skel_clean}")
        if rank >= 10:
            break
    print("=" * 94)


if __name__ == "__main__":
    main()
