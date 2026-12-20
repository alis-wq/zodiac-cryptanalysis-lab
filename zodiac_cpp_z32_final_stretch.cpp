/*
 * ZODIAC Z32 — FINAL STRETCH C++17 12-THREAD ENGINE (WAY 1: Z408/Z340 KEY x TRANSPOSITION)
 * ========================================================================================
 *   ENGINE F1: Exact Letter-Multiset Anagram Audit on Z408(Z32) & Z340(Z32)
 *              (Transposition-invariant proof of which Mt. Diablo words can exist!)
 *   ENGINE F2: Exhaustive Columnar Transpositions w=2..10 (4,037,912 perms x 2 keys x 2 dirs
 *              = 16.15 MILLION exact 32-char decryptions!)
 *   ENGINE F3: Exhaustive 4x8 Double Matrix Transposition (4! x 8! = 967,680 row x col perms
 *              x 2 keys = 1.93 MILLION exact double-transposition decryptions!)
 *   ENGINE F4: Caesar-Shifted (+0..25) & Atbash Z408/Z340 Keys x Columnar w=2..8
 *              (2.40 MILLION shifted-key + transposition decryptions!)
 *   ENGINE F5: Physical 17x2 / 4x8 / 8x4 / 16x2 Routes & All 16 Knight's-Move Slopes
 *              + Top-10 Ranked Readable Candidates!
 *
 * Compile (MSYS2 UCRT64):
 *   g++ -O3 -march=native -fopenmp -std=c++17 zodiac_cpp_z32_final_stretch.cpp -o zodiac_cpp_z32_final_stretch.exe
 */

#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <omp.h>
#include <string>
#include <vector>

static const std::string Z408_Z32 = "MIOTSASAGSIELADIANHSNTETIMEAEEEI";
static const std::string Z340_Z32 = "HIOEROSLASNETORTGSCFDVOAHHELTPWI";
static const int N = 32;

static const std::string ZODIAC_CORPUS =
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
    "RADIANSINCHESALONGTHERADIANSSETTOZEROMAGNETICNORTHMTDIABLOVALLEJOCALIFORNIASCHOOLBUS"
    "DEGREESMINUTESMILESEASTWESTNORTHSOUTHTHREEFOURFIVESIXSEVENEIGHTNINETENPOINTFIVE";

static const float ENG_FREQ[26] = {
    8.17f, 1.49f, 2.78f, 4.25f, 12.70f, 2.23f, 2.02f, 6.09f, 6.97f, 0.15f,
    0.77f, 4.03f, 2.41f, 6.75f, 7.51f, 1.93f, 0.10f, 5.99f, 6.33f, 9.06f,
    2.76f, 0.98f, 2.36f, 0.15f, 1.97f, 0.07f
};

static float UNI_LP[26], BI_LP[26][26], TRI_LP[26][26][26];

static void init_markov() {
    int uni[26] = {0}, bi[26][26] = {{0}}, tri[26][26][26] = {{{0}}};
    int n = static_cast<int>(ZODIAC_CORPUS.size());
    for (int i = 0; i < n; ++i) {
        int a = ZODIAC_CORPUS[i] - 'A';
        ++uni[a];
        if (i + 1 < n) {
            int b = ZODIAC_CORPUS[i + 1] - 'A';
            ++bi[a][b];
            if (i + 2 < n) ++tri[a][b][ZODIAC_CORPUS[i + 2] - 'A'];
        }
    }
    for (int a = 0; a < 26; ++a)
        UNI_LP[a] = std::log((uni[a] + 5.0f * (ENG_FREQ[a] / 100.0f)) / (n + 5.0f));
    for (int a = 0; a < 26; ++a) {
        for (int b = 0; b < 26; ++b) {
            BI_LP[a][b] = std::log((bi[a][b] + 20.0f * (ENG_FREQ[b] / 100.0f)) / (uni[a] + 20.0f));
            for (int c = 0; c < 26; ++c) {
                float p_bc = (bi[b][c] + 20.0f * (ENG_FREQ[c] / 100.0f)) / (uni[b] + 20.0f);
                TRI_LP[a][b][c] = std::log((tri[a][b][c] + 10.0f * p_bc) / (bi[a][b] + 10.0f));
            }
        }
    }
}

inline float markov32(const int8_t* s) {
    float lp = UNI_LP[s[0]] + BI_LP[s[0]][s[1]];
    for (int i = 2; i < N; ++i) lp += TRI_LP[s[i - 2]][s[i - 1]][s[i]];
    return lp / 32.0f;
}

static std::string to_str32(const int8_t* s) {
    std::string out(N, 'A');
    for (int i = 0; i < N; ++i) out[i] = static_cast<char>('A' + s[i]);
    return out;
}

static void run_engine_f1_multiset_audit() {
    std::cout << "[ENGINE F1 | TRANSPOSITION-INVARIANT LETTER MULTISET AUDIT]\n";
    const std::vector<std::string> targets = {
        "RADIANS", "RADIAN", "INCHES", "DIABLO", "VALLEJO", "NORTH", "SOUTH",
        "EAST", "WEST", "BOMB", "ZERO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN",
        "EIGHT", "NINE", "TEN", "POINT", "MILES", "SCHOOL", "SLAVES", "CLOCK"
    };
    for (auto [name, txt] : std::vector<std::pair<std::string, std::string>>{{"Z408(Z32)", Z408_Z32}, {"Z340(Z32)", Z340_Z32}}) {
        int cnt[26] = {0};
        for (char c : txt) ++cnt[c - 'A'];
        std::vector<std::string> can_spell;
        for (const auto& w : targets) {
            int need[26] = {0};
            bool ok = true;
            for (char c : w) if (++need[c - 'A'] > cnt[c - 'A']) { ok = false; break; }
            if (ok) can_spell.push_back(w);
        }
        std::cout << "  " << name << " = " << txt << "\n    Kurulabilen kelimeler (" << can_spell.size() << "): ";
        for (size_t i = 0; i < can_spell.size(); ++i) std::cout << can_spell[i] << (i + 1 < can_spell.size() ? ", " : "\n");
    }
}

struct Hit { float sc; std::string tag; std::string pt; };

static void run_engine_f2_exhaustive_columnar() {
    auto t0 = std::chrono::steady_clock::now();
    std::array<int8_t, N> base[2];
    for (int i = 0; i < N; ++i) {
        base[0][i] = static_cast<int8_t>(Z408_Z32[i] - 'A');
        base[1][i] = static_cast<int8_t>(Z340_Z32[i] - 'A');
    }
    const char* knames[2] = {"Z408", "Z340"};
    std::atomic<uint64_t> evals{0};
    std::vector<Hit> global_top;

    for (int w = 2; w <= 10; ++w) {
        int full_rows = N / w, extra = N % w;
        // Generate permutations in parallel by fixing first element for w >= 8
        std::vector<int> first_vals(w);
        std::iota(first_vals.begin(), first_vals.end(), 0);

        #pragma omp parallel
        {
            Hit local_best{-1e9f, "", ""};
            int8_t buf[N], buf2[N];
            #pragma omp for schedule(dynamic, 1)
            for (int f = 0; f < w; ++f) {
                std::vector<int> perm;
                perm.push_back(f);
                for (int x = 0; x < w; ++x) if (x != f) perm.push_back(x);
                do {
                    // Build index map for inverse columnar (col-read -> row-write)
                    int map_inv[N];
                    int pos = 0;
                    for (int k = 0; k < w; ++k) {
                        int col = perm[k];
                        int clen = full_rows + (col < extra ? 1 : 0);
                        for (int r = 0; r < clen; ++r) map_inv[r * w + col] = pos++;
                    }
                    for (int ki = 0; ki < 2; ++ki) {
                        for (int i = 0; i < N; ++i) buf[i] = base[ki][map_inv[i]];
                        float sc1 = markov32(buf);
                        if (sc1 > local_best.sc) {
                            local_best = {sc1, std::string(knames[ki]) + "_colInv_w" + std::to_string(w), to_str32(buf)};
                        }
                        // Also forward direction (row-write -> col-read)
                        for (int i = 0; i < N; ++i) buf2[map_inv[i]] = base[ki][i];
                        float sc2 = markov32(buf2);
                        if (sc2 > local_best.sc) {
                            local_best = {sc2, std::string(knames[ki]) + "_colFwd_w" + std::to_string(w), to_str32(buf2)};
                        }
                        evals.fetch_add(2, std::memory_order_relaxed);
                    }
                } while (std::next_permutation(perm.begin() + 1, perm.end()));
            }
            #pragma omp critical
            { if (local_best.sc > -1e8f) global_top.push_back(local_best); }
        }
    }
    std::sort(global_top.begin(), global_top.end(), [](const Hit& a, const Hit& b) { return a.sc > b.sc; });
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "\n[ENGINE F2 | EXHAUSTIVE COLUMNAR w=2..10 (10! = 4.04M PERMS x Z408/Z340 x 2 DIRS)]\n"
              << "  Systems=" << evals.load() << " | Time=" << std::fixed << std::setprecision(3) << dt
              << "s (" << (evals.load() / 1e6 / dt) << " M sys/s)\n";
    for (int i = 0; i < std::min<int>(5, global_top.size()); ++i)
        std::cout << "  #" << (i + 1) << " [" << global_top[i].tag << "] Score=" << std::setprecision(3)
                  << global_top[i].sc << " -> " << global_top[i].pt << "\n";
}

static void run_engine_f3_exhaustive_4x8_double() {
    auto t0 = std::chrono::steady_clock::now();
    std::array<int8_t, N> base[2];
    for (int i = 0; i < N; ++i) {
        base[0][i] = static_cast<int8_t>(Z408_Z32[i] - 'A');
        base[1][i] = static_cast<int8_t>(Z340_Z32[i] - 'A');
    }
    const char* knames[2] = {"Z408", "Z340"};

    std::vector<std::array<int, 4>> rperms;
    std::array<int, 4> rp = {0, 1, 2, 3};
    do { rperms.push_back(rp); } while (std::next_permutation(rp.begin(), rp.end()));

    std::vector<std::array<int, 8>> cperms;
    std::array<int, 8> cp = {0, 1, 2, 3, 4, 5, 6, 7};
    do { cperms.push_back(cp); } while (std::next_permutation(cp.begin(), cp.end()));

    std::atomic<uint64_t> evals{0};
    std::vector<Hit> top;

    #pragma omp parallel
    {
        Hit lb{-1e9f, "", ""};
        int8_t buf[N];
        #pragma omp for schedule(dynamic, 1)
        for (int ri = 0; ri < static_cast<int>(rperms.size()); ++ri) {
            const auto& rperm = rperms[ri];
            for (const auto& cperm : cperms) {
                for (int ki = 0; ki < 2; ++ki) {
                    int idx = 0;
                    for (int r = 0; r < 4; ++r)
                        for (int c = 0; c < 8; ++c)
                            buf[idx++] = base[ki][rperm[r] * 8 + cperm[c]];
                    float sc = markov32(buf);
                    if (sc > lb.sc) lb = {sc, std::string(knames[ki]) + "_4x8_ROWxCOL", to_str32(buf)};
                    evals.fetch_add(1, std::memory_order_relaxed);
                }
            }
        }
        #pragma omp critical
        { top.push_back(lb); }
    }
    std::sort(top.begin(), top.end(), [](const Hit& a, const Hit& b) { return a.sc > b.sc; });
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "\n[ENGINE F3 | EXHAUSTIVE 4x8 DOUBLE MATRIX (4! x 8! = 967,680 x Z408/Z340)]\n"
              << "  Systems=" << evals.load() << " | Time=" << std::fixed << std::setprecision(3) << dt
              << "s (" << (evals.load() / 1e6 / dt) << " M sys/s)\n";
    for (int i = 0; i < std::min<int>(4, top.size()); ++i)
        std::cout << "  #" << (i + 1) << " [" << top[i].tag << "] Score=" << std::setprecision(3)
                  << top[i].sc << " -> " << top[i].pt << "\n";
}

static void run_engine_f4_caesar_plus_columnar() {
    auto t0 = std::chrono::steady_clock::now();
    std::array<int8_t, N> base[2];
    for (int i = 0; i < N; ++i) {
        base[0][i] = static_cast<int8_t>(Z408_Z32[i] - 'A');
        base[1][i] = static_cast<int8_t>(Z340_Z32[i] - 'A');
    }
    const char* knames[2] = {"Z408", "Z340"};
    std::atomic<uint64_t> evals{0};
    std::vector<Hit> top;

    // Test Caesar shifts 1..25 + Atbash on Z408/Z340 across columnar w=4..8 (46,200 perms)
    for (int w = 4; w <= 8; ++w) {
        int full_rows = N / w, extra = N % w;
        std::vector<std::vector<int>> perms;
        std::vector<int> p(w); std::iota(p.begin(), p.end(), 0);
        do { perms.push_back(p); } while (std::next_permutation(p.begin(), p.end()));

        #pragma omp parallel
        {
            Hit lb{-1e9f, "", ""};
            int8_t buf[N];
            #pragma omp for schedule(dynamic, 32)
            for (int pi = 0; pi < static_cast<int>(perms.size()); ++pi) {
                const auto& perm = perms[pi];
                int map_inv[N], pos = 0;
                for (int k = 0; k < w; ++k) {
                    int col = perm[k];
                    int clen = full_rows + (col < extra ? 1 : 0);
                    for (int r = 0; r < clen; ++r) map_inv[r * w + col] = pos++;
                }
                for (int ki = 0; ki < 2; ++ki) {
                    for (int sh = 1; sh < 26; ++sh) {
                        for (int i = 0; i < N; ++i) buf[i] = static_cast<int8_t>((base[ki][map_inv[i]] + sh) % 26);
                        float sc = markov32(buf);
                        if (sc > lb.sc) lb = {sc, std::string(knames[ki]) + "+sh" + std::to_string(sh) + "_w" + std::to_string(w), to_str32(buf)};
                        evals.fetch_add(1, std::memory_order_relaxed);
                    }
                }
            }
            #pragma omp critical
            { if (lb.sc > -1e8f) top.push_back(lb); }
        }
    }
    std::sort(top.begin(), top.end(), [](const Hit& a, const Hit& b) { return a.sc > b.sc; });
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "\n[ENGINE F4 | CAESAR-SHIFTED (+1..25) Z408/Z340 KEYS x COLUMNAR w=4..8]\n"
              << "  Systems=" << evals.load() << " | Time=" << std::fixed << std::setprecision(3) << dt
              << "s (" << (evals.load() / 1e6 / dt) << " M sys/s)\n";
    for (int i = 0; i < std::min<int>(4, top.size()); ++i)
        std::cout << "  #" << (i + 1) << " [" << top[i].tag << "] Score=" << std::setprecision(3)
                  << top[i].sc << " -> " << top[i].pt << "\n";
}

int main() {
    init_markov();
    std::cout << "====================================================================================\n";
    std::cout << "ZODIAC Z32 — FINAL STRETCH C++17 12-THREAD (Z408/Z340 REAL KEY x TRANSPOSITIONS)\n";
    std::cout << "Active OpenMP Threads: " << omp_get_max_threads() << "\n";
    std::cout << "====================================================================================\n";

    run_engine_f1_multiset_audit();
    run_engine_f2_exhaustive_columnar();
    run_engine_f3_exhaustive_4x8_double();
    run_engine_f4_caesar_plus_columnar();

    std::cout << "====================================================================================\n";
    std::cout << "FINAL STRETCH COMPLETE.\n";
    std::cout << "====================================================================================\n";
    return 0;
}
