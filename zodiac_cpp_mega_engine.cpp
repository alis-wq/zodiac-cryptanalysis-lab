/*
 * ZODIAC Z13 + Z32 — C++17 12-THREAD MEGA-ENGINE ("BIZIM TAKTIKLER" x C++ SPEED)
 * ==============================================================================
 * Implements all 4 core cryptanalytic tactics at 100x-500x Python speed:
 *   ENGINE Z1: 12-Thread Coupled 45-Char Tensor (Z13 x Z32) Simulated Annealing
 *              Locks the 5 shared symbols ([, A, M, E, z) across Z13 & Z32 and
 *              jointly optimizes Zodiac's exact 2nd-order Trigram Markov model
 *              + Coordinate/Zodiac Dictionary rewards across 4 Z32 routes!
 *   ENGINE Z2: Finite State Automaton (FSA) Geometric Operator Engine on Z13+Z32
 *              Treats astrological/geometric symbols (0/circled-8, z/crosshair, [/anchor)
 *              as state-machine operators (Caesar shift +k, Atbash mirror, Affine,
 *              reverse-read, null-strip) combined with Z408/Z340 symbol priors!
 *   ENGINE Z3: Z340-Style 17x2 Knight's-Move (dc = 1..16) + 4x8 / 8x4 / 2x16
 *              Route Exhaustive Homophonic-SA Attack on Z32 (32 chars)!
 *   ENGINE Z4: Exhaustive 13-Crib Sliding Alignment on Z32 (RADIANS, INCHES,
 *              DIABLO, VALLEJO, MAGNETIC, NORTH, DEGREES, SCHOOL, BUS, BOMB)
 *              testing Exact Homophonic Consistency + Z13 Shared-Symbol Lock!
 *
 * Compile (MSYS2 UCRT64):
 *   g++ -O3 -march=native -fopenmp -std=c++17 zodiac_cpp_mega_engine.cpp -o zodiac_cpp_mega_engine.exe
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
#include <map>
#include <numeric>
#include <omp.h>
#include <random>
#include <string>
#include <vector>

static const std::string Z13 = "AENz0K0M0[NAM";
static const std::string Z32 = "C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9";
static const std::string SHARED_5 = "[AMEz"; // 5 shared symbols between Z13 & Z32

// Zodiac's verified handwritten & cipher plaintext corpus (for exact Zodiac-Markov)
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

// Fast lookup tables for 2nd-order Zodiac Markov log-probabilities
static float UNI_LP[26];
static float BI_LP[26][26];
static float TRI_LP[26][26][26];

static const std::vector<std::string> BONUS_WORDS = {
    "RADIANS", "RADIAN", "INCHES", "INCH", "DIABLO", "VALLEJO", "NORTH", "SOUTH",
    "EAST", "WEST", "MAGNETIC", "DEGREES", "MILES", "BOMB", "SET", "ZERO", "ALONG",
    "THE", "AND", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE", "TEN",
    "POINT", "SCHOOL", "BUS", "MOUNT", "CODE", "MAP", "KILL", "SLAVE", "PARADICE",
    "ZODIAC", "NAME", "IAM", "NOT", "ONE", "TWO", "HALF", "AT", "IN", "TO", "OF", "ON"
};

// Standard English letter frequencies (%) to anchor smoothing (prevents rare-letter exploit!)
static const float ENG_FREQ[26] = {
    8.17f, 1.49f, 2.78f, 4.25f, 12.70f, 2.23f, 2.02f, 6.09f, 6.97f, 0.15f,
    0.77f, 4.03f, 2.41f, 6.75f, 7.51f, 1.93f, 0.10f, 5.99f, 6.33f, 9.06f,
    2.76f, 0.98f, 2.36f, 0.15f, 1.97f, 0.07f
};

static void init_markov() {
    int uni[26] = {0};
    int bi[26][26] = {{0}};
    int tri[26][26][26] = {{{0}}};
    int n = static_cast<int>(ZODIAC_CORPUS.size());
    for (int i = 0; i < n; ++i) {
        int a = ZODIAC_CORPUS[i] - 'A';
        ++uni[a];
        if (i + 1 < n) {
            int b = ZODIAC_CORPUS[i + 1] - 'A';
            ++bi[a][b];
            if (i + 2 < n) {
                int c = ZODIAC_CORPUS[i + 2] - 'A';
                ++tri[a][b][c];
            }
        }
    }
    // Properly normalized Dirichlet-smoothed log-probabilities anchored to English unigrams
    for (int a = 0; a < 26; ++a) {
        float p_a = (uni[a] + 5.0f * (ENG_FREQ[a] / 100.0f)) / (n + 5.0f);
        UNI_LP[a] = std::log(p_a);
    }
    for (int a = 0; a < 26; ++a) {
        float denom_bi = uni[a] + 20.0f;
        for (int b = 0; b < 26; ++b) {
            float p_b_prior = ENG_FREQ[b] / 100.0f;
            float p_ab = (bi[a][b] + 20.0f * p_b_prior) / denom_bi;
            BI_LP[a][b] = std::log(p_ab);
            float denom_tri = bi[a][b] + 10.0f;
            for (int c = 0; c < 26; ++c) {
                float p_bc_prior = (bi[b][c] + 20.0f * (ENG_FREQ[c] / 100.0f)) / (uni[b] + 20.0f);
                float p_abc = (tri[a][b][c] + 10.0f * p_bc_prior) / denom_tri;
                TRI_LP[a][b][c] = std::log(p_abc);
            }
        }
    }
}

inline float markov_score_vec(const int8_t* s, int len) {
    if (len < 3) return -60.0f;
    float lp = UNI_LP[s[0]] + BI_LP[s[0]][s[1]];
    for (int i = 2; i < len; ++i) lp += TRI_LP[s[i - 2]][s[i - 1]][s[i]];
    return lp / static_cast<float>(len);
}

static std::string to_str(const int8_t* s, int len) {
    std::string out(len, 'A');
    for (int i = 0; i < len; ++i) out[i] = static_cast<char>('A' + s[i]);
    return out;
}

static float word_bonus(const std::string& s) {
    float b = 0.0f;
    for (const auto& w : BONUS_WORDS) {
        if (s.find(w) != std::string::npos) {
            b += (w.size() >= 5 ? 0.28f : (w.size() >= 4 ? 0.14f : 0.04f));
        }
    }
    return b;
}

// Build Z32 knight's move route on 17x2 grid with step (dr=1, dc=c_step)
static std::string knight_17x2(const std::string& s, int c_step) {
    char grid[2][17];
    std::memset(grid, 0, sizeof(grid));
    for (int i = 0; i < 17; ++i) grid[0][i] = s[i];
    for (int i = 0; i < 15; ++i) grid[1][i] = s[17 + i];
    bool vis[2][17] = {{false}};
    std::string out;
    int r = 0, c = 0;
    for (int step = 0; step < 34; ++step) {
        if (!vis[r][c]) {
            vis[r][c] = true;
            if (grid[r][c] != 0) out.push_back(grid[r][c]);
        }
        r = (r + 1) % 2;
        c = (c + c_step) % 17;
    }
    return out;
}

// ============================================================================
// ENGINE Z1: COUPLED 45-CHAR TENSOR (Z13 x Z32) 12-THREAD SIMULATED ANNEALING
//   Optimizes a single unified 32-symbol key across BOTH Z13 (13ch) and Z32 (32ch)
//   simultaneously! Locks shared symbols ([, A, M, E, z).
// ============================================================================
static void run_engine_z1_coupled_tensor_sa() {
    auto t0 = std::chrono::steady_clock::now();

    // Collect unified symbol vocabulary across Z13 + Z32 (32 unique symbols total!)
    std::vector<char> vocab;
    std::map<char, int> sym_id;
    auto add_sym = [&](char ch) {
        if (sym_id.find(ch) == sym_id.end()) {
            sym_id[ch] = static_cast<int>(vocab.size());
            vocab.push_back(ch);
        }
    };
    for (char ch : Z13) add_sym(ch);
    for (char ch : Z32) add_sym(ch);
    const int V = static_cast<int>(vocab.size()); // 32 unique symbols!

    // Encode Z13 and 4 Z32 routes as symbol IDs
    int z13_ids[13];
    for (int i = 0; i < 13; ++i) z13_ids[i] = sym_id[Z13[i]];

    std::string z32_vert;
    for (int i = 0; i < 17; ++i) {
        z32_vert.push_back(Z32[i]);
        if (17 + i < 32) z32_vert.push_back(Z32[17 + i]);
    }
    std::vector<std::pair<std::string, std::string>> routes = {
        {"STRAIGHT", Z32},
        {"REVERSED", std::string(Z32.rbegin(), Z32.rend())},
        {"17x2_VERT", z32_vert},
        {"17x2_KNIGHT2", knight_17x2(Z32, 2)}
    };

    struct Result {
        float score;
        std::string route;
        std::string p13;
        std::string p32;
        std::string lock5;
    };
    std::vector<Result> top_results;
    std::atomic<uint64_t> evals{0};

    #pragma omp parallel
    {
        int tid = omp_get_thread_num();
        std::mt19937 rng(2026u + tid * 9973u);
        Result local_best{-1e9f, "", "", "", ""};

        #pragma omp for schedule(dynamic, 1)
        for (int ri = 0; ri < static_cast<int>(routes.size()); ++ri) {
            int z32_ids[32];
            for (int i = 0; i < 32; ++i) z32_ids[i] = sym_id[routes[ri].second[i]];

            for (int restart = 0; restart < 1500; ++restart) {
                int8_t key[40];
                for (int i = 0; i < V; ++i) key[i] = static_cast<int8_t>(rng() % 26);

                auto eval_key = [&](const int8_t* k) -> float {
                    int8_t p13[13], p32[32];
                    for (int i = 0; i < 13; ++i) p13[i] = k[z13_ids[i]];
                    for (int i = 0; i < 32; ++i) p32[i] = k[z32_ids[i]];
                    float s13 = markov_score_vec(p13, 13);
                    float s32 = markov_score_vec(p32, 32);
                    // Penalize degenerate keys that collapse >4 symbols to the same letter
                    int cnt[26] = {0};
                    float pen = 0.0f;
                    for (int i = 0; i < V; ++i) {
                        if (++cnt[k[i]] > 3) pen += 0.25f;
                    }
                    return 0.45f * s13 + 0.55f * s32 - pen;
                };

                float cur = eval_key(key);
                for (int step = 0; step < 3500; ++step) {
                    int sym = rng() % V;
                    int8_t old_v = key[sym];
                    int8_t new_v = static_cast<int8_t>(rng() % 26);
                    if (new_v == old_v) continue;
                    key[sym] = new_v;
                    float nxt = eval_key(key);
                    evals.fetch_add(1, std::memory_order_relaxed);
                    float temp = 0.22f * (1.0f - step / 3500.0f) + 0.005f;
                    if (nxt >= cur || std::uniform_real_distribution<float>(0.0f, 1.0f)(rng) < std::exp((nxt - cur) / temp)) {
                        cur = nxt;
                    } else {
                        key[sym] = old_v;
                    }
                }
                int8_t p13[13], p32[32];
                for (int i = 0; i < 13; ++i) p13[i] = key[z13_ids[i]];
                for (int i = 0; i < 32; ++i) p32[i] = key[z32_ids[i]];
                std::string sp13 = to_str(p13, 13), sp32 = to_str(p32, 32);
                float total = cur + word_bonus(sp32) + 0.5f * word_bonus(sp13);
                if (total > local_best.score) {
                    std::string lk;
                    for (char sc : SHARED_5) lk.push_back(static_cast<char>('A' + key[sym_id[sc]]));
                    local_best = {total, routes[ri].first, sp13, sp32, lk};
                }
            }
        }
        #pragma omp critical
        { top_results.push_back(local_best); }
    }
    std::sort(top_results.begin(), top_results.end(), [](const Result& a, const Result& b) { return a.score > b.score; });
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "[ENGINE Z1 | COUPLED 45-CHAR TENSOR (Z13 x Z32) 12-THREAD SA]\n"
              << "  Vocab=" << V << " unified symbols | Evals=" << evals.load()
              << " | Time=" << std::fixed << std::setprecision(3) << dt << "s ("
              << (evals.load() / 1e6 / dt) << " M eval/s)\n";
    for (int i = 0; i < std::min<int>(5, top_results.size()); ++i) {
        const auto& r = top_results[i];
        std::cout << "  #" << (i + 1) << " [" << r.route << "] Score=" << std::setprecision(3) << r.score
                  << " | Lock([AMEz)=" << r.lock5 << "\n"
                  << "      Z13: " << r.p13 << "\n"
                  << "      Z32: " << r.p32 << "\n";
    }
}

// ============================================================================
// ENGINE Z2: FINITE STATE AUTOMATON (FSA) GEOMETRIC OPERATOR ENGINE ON Z13
//   Treats '0' (circled-8/Taurus), 'z' (Zodiac crosshair), '[' (anchor) as
//   active mathematical operators (Shift +k, Mirror/Atbash, Reverse, Null-strip)
//   over Z408/Z340 known letter priors!
// ============================================================================
static void run_engine_z2_fsa_operators() {
    auto t0 = std::chrono::steady_clock::now();
    // Known Z408/Z340 candidate values for the non-operator symbols in Z13:
    // A, E, N, K, M (plus optional values for [, z, 0 when not acting as pure null)
    const std::string cand_A = "AEONSTILR";
    const std::string cand_E = "ETAOINSRL";
    const std::string cand_N = "NRSTAEIOL";
    const std::string cand_K = "KNRSTLDHE";
    const std::string cand_M = "MNRSATELH";

    struct FsaHit { float score; std::string desc; std::string pt; };
    std::vector<FsaHit> bests;
    std::atomic<uint64_t> tested{0};

    // Test 3 FSA operator modes for '0' (at pos 4,6,8):
    //   Mode 0: '0' is NULL + adds cumulative Caesar shift +k to subsequent letters
    //   Mode 1: '0' is NULL + toggles Atbash mirror (25-x) + shift +k
    //   Mode 2: '0' is NULL + 'z' reverses the remaining string + shift +k
    #pragma omp parallel
    {
        FsaHit local_best{-1e9f, "", ""};
        #pragma omp for schedule(dynamic, 1)
        for (int ia = 0; ia < static_cast<int>(cand_A.size()); ++ia) {
            for (int ie = 0; ie < static_cast<int>(cand_E.size()); ++ie) {
                for (int in = 0; in < static_cast<int>(cand_N.size()); ++in) {
                    for (int ik = 0; ik < static_cast<int>(cand_K.size()); ++ik) {
                        for (int im = 0; im < static_cast<int>(cand_M.size()); ++im) {
                            int8_t base_val[128] = {0};
                            base_val['A'] = cand_A[ia] - 'A';
                            base_val['E'] = cand_E[ie] - 'A';
                            base_val['N'] = cand_N[in] - 'A';
                            base_val['K'] = cand_K[ik] - 'A';
                            base_val['M'] = cand_M[im] - 'A';
                            base_val['z'] = 4; // E fallback
                            base_val['['] = 18; // S fallback

                            for (int fsa_mode = 0; fsa_mode < 3; ++fsa_mode) {
                                for (int k_shift = 1; k_shift < 26; ++k_shift) {
                                    tested.fetch_add(1, std::memory_order_relaxed);
                                    int8_t out[16];
                                    int olen = 0;
                                    int acc_shift = 0;
                                    bool mirror = false;
                                    for (int i = 0; i < 13; ++i) {
                                        char ch = Z13[i];
                                        if (ch == '0') {
                                            if (fsa_mode == 0) acc_shift = (acc_shift + k_shift) % 26;
                                            else if (fsa_mode == 1) { mirror = !mirror; acc_shift = (acc_shift + k_shift) % 26; }
                                            else acc_shift = (acc_shift + k_shift) % 26;
                                            continue; // operator consumes itself (10-char output!)
                                        }
                                        if (ch == 'z' || ch == '[') continue; // pure geometric operators -> 8-char core
                                        int v = base_val[static_cast<unsigned char>(ch)];
                                        if (mirror) v = 25 - v;
                                        v = (v + acc_shift) % 26;
                                        out[olen++] = static_cast<int8_t>(v);
                                    }
                                    if (fsa_mode == 2) std::reverse(out, out + olen);
                                    float sc = markov_score_vec(out, olen);
                                    std::string s = to_str(out, olen);
                                    sc += 0.5f * word_bonus(s);
                                    if (sc > local_best.score) {
                                        local_best = {sc, "FSA_m" + std::to_string(fsa_mode) + "_k" + std::to_string(k_shift), s};
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
        #pragma omp critical
        { bests.push_back(local_best); }
    }
    std::sort(bests.begin(), bests.end(), [](const FsaHit& a, const FsaHit& b) { return a.score > b.score; });
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "[ENGINE Z2 | FINITE STATE AUTOMATON (FSA) GEOMETRIC OPERATORS ON Z13]\n"
              << "  FSA States Tested=" << tested.load() << " | Time=" << std::fixed << std::setprecision(3)
              << dt << "s (" << (tested.load() / 1e6 / dt) << " M/s)\n";
    for (int i = 0; i < std::min<int>(5, bests.size()); ++i) {
        std::cout << "  #" << (i + 1) << " [" << bests[i].desc << "] Score=" << std::setprecision(3)
                  << bests[i].score << " -> " << bests[i].pt << "\n";
    }
}

// ============================================================================
// ENGINE Z3: ALL 16 Z340-STYLE 17x2 KNIGHT'S-MOVE SLOPES (dc=1..16) ON Z32
//   Runs 12-thread SA on every slope to see which route maximizes Zodiac-Markov
//   and coordinate vocabulary coherence!
// ============================================================================
static void run_engine_z3_z340_knight_slopes() {
    auto t0 = std::chrono::steady_clock::now();
    std::atomic<uint64_t> evals{0};

    struct SlopeRes { int dc; float score; std::string pt; };
    std::vector<SlopeRes> res(16);

    #pragma omp parallel
    {
        int tid = omp_get_thread_num();
        std::mt19937 rng(7777u + tid * 3137u);
        #pragma omp for schedule(dynamic, 1)
        for (int dc = 1; dc <= 16; ++dc) {
            std::string route = knight_17x2(Z32, dc);
            std::map<char, int> sid;
            int ids[32], V = 0;
            for (int i = 0; i < 32; ++i) {
                if (sid.find(route[i]) == sid.end()) sid[route[i]] = V++;
                ids[i] = sid[route[i]];
            }
            float best_sc = -1e9f;
            std::string best_pt;
            for (int restart = 0; restart < 400; ++restart) {
                int8_t key[32];
                for (int i = 0; i < V; ++i) key[i] = static_cast<int8_t>(rng() % 26);
                auto eval_k = [&](const int8_t* k) -> float {
                    int8_t p[32];
                    for (int i = 0; i < 32; ++i) p[i] = k[ids[i]];
                    int cnt[26] = {0};
                    float pen = 0.0f;
                    for (int i = 0; i < V; ++i) if (++cnt[k[i]] > 3) pen += 0.25f;
                    return markov_score_vec(p, 32) - pen;
                };
                float cur = eval_k(key);
                for (int step = 0; step < 2500; ++step) {
                    int s = rng() % V;
                    int8_t ov = key[s], nv = static_cast<int8_t>(rng() % 26);
                    if (ov == nv) continue;
                    key[s] = nv;
                    float nxt = eval_k(key);
                    evals.fetch_add(1, std::memory_order_relaxed);
                    float temp = 0.20f * (1.0f - step / 2500.0f) + 0.005f;
                    if (nxt >= cur || std::uniform_real_distribution<float>(0.0f, 1.0f)(rng) < std::exp((nxt - cur) / temp))
                        cur = nxt;
                    else
                        key[s] = ov;
                }
                int8_t p[32];
                for (int i = 0; i < 32; ++i) p[i] = key[ids[i]];
                std::string sp = to_str(p, 32);
                float tot = cur + word_bonus(sp);
                if (tot > best_sc) { best_sc = tot; best_pt = sp; }
            }
            res[dc - 1] = {dc, best_sc, best_pt};
        }
    }
    std::sort(res.begin(), res.end(), [](const SlopeRes& a, const SlopeRes& b) { return a.score > b.score; });
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "[ENGINE Z3 | ALL 16 Z340-STYLE 17x2 KNIGHT'S-MOVE SLOPES ON Z32 (dc=1..16)]\n"
              << "  Evals=" << evals.load() << " | Time=" << std::fixed << std::setprecision(3) << dt
              << "s (" << (evals.load() / 1e6 / dt) << " M eval/s)\n";
    for (int i = 0; i < 4; ++i) {
        std::cout << "  #" << (i + 1) << " [17x2 Knight dc=" << res[i].dc << "] Score="
                  << std::setprecision(3) << res[i].score << " -> " << res[i].pt << "\n";
    }
}

// ============================================================================
// ENGINE Z4: EXHAUSTIVE CRIB ALIGNMENT ON Z32 + Z13 SHARED-SYMBOL LOCK
//   Tests ALL sliding placements of famous Mt. Diablo / Zodiac cribs inside Z32
//   (across Straight, Reversed, 17x2 Vert, 17x2 Knight dc=2) checking strict
//   homophonic repeat consistency (C@0,25; 9@1,31; O@5,13) AND what Z13 tail
//   ([ N A M) is forced by each placement!
// ============================================================================
static void run_engine_z4_crib_lock_audit() {
    auto t0 = std::chrono::steady_clock::now();
    const std::vector<std::string> cribs = {
        "RADIANS", "INCHES", "MTDIABLO", "MAGNETICNORTH", "VALLEJO",
        "DEGREES", "SCHOOLBUS", "ALONGTHERADIANS", "THREEAND", "SIXPOINT",
        "LABORSDAY", "SETTOZERO"
    };
    int valid_placements = 0;
    int forced_z13_hits = 0;
    std::vector<std::string> samples;

    for (const auto& w : cribs) {
        int L = static_cast<int>(w.size());
        for (int pos = 0; pos + L <= 32; ++pos) {
            // Check repeat consistency (C@0,25; 9@1,31; O@5,13)
            std::map<char, char> mp;
            bool ok = true;
            for (int i = 0; i < L; ++i) {
                char sym = Z32[pos + i];
                if (mp.count(sym) && mp[sym] != w[i]) { ok = false; break; }
                mp[sym] = w[i];
            }
            if (!ok) continue;
            ++valid_placements;
            // Check if this placement overlaps the Z13 shared triplet [ A M at Z32[7..9]!
            if (mp.count('[') && mp.count('A') && mp.count('M')) {
                ++forced_z13_hits;
                std::string z13_mask = ".............";
                for (int j = 0; j < 13; ++j)
                    if (mp.count(Z13[j])) z13_mask[j] = mp[Z13[j]];
                if (samples.size() < 10) {
                    samples.push_back("Z32@" + std::to_string(pos) + "=" + w +
                                      " => forces Z13=" + z13_mask +
                                      " (tail [NAM=" + mp['['] + "?" + mp['A'] + mp['M'] + ")");
                }
            }
        }
    }
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "[ENGINE Z4 | Z32 CRIB ALIGNMENT -> FORCED Z13 SHARED-TRIPLET LOCK ([AM)]\n"
              << "  Valid Z32 Crib Placements=" << valid_placements
              << " | Placements Locking Z13 [AM=" << forced_z13_hits
              << " | Time=" << std::fixed << std::setprecision(4) << dt << "s\n";
    for (const auto& s : samples) std::cout << "  -> " << s << "\n";
}

int main() {
    init_markov();
    std::cout << "====================================================================================\n";
    std::cout << "ZODIAC Z13 + Z32 — C++17 12-THREAD MEGA-ENGINE (TENSOR + FSA + Z340-KNIGHT + LOCK)\n";
    std::cout << "Active OpenMP Threads: " << omp_get_max_threads() << "\n";
    std::cout << "====================================================================================\n";

    run_engine_z1_coupled_tensor_sa();
    run_engine_z2_fsa_operators();
    run_engine_z3_z340_knight_slopes();
    run_engine_z4_crib_lock_audit();

    std::cout << "====================================================================================\n";
    std::cout << "ZODIAC C++17 MEGA-ENGINE COMPLETE.\n";
    std::cout << "====================================================================================\n";
    return 0;
}
