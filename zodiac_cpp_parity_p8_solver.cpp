/*
 * ZODIAC Z13 + Z32 — C++17 12-THREAD PARITY (PERIOD-2) & PERIOD-8 (4x8/8x4/dc=+8) SOLVER
 * ======================================================================================
 * Directly attacks the 5 mathematical anomalies found by zodiac_deep_math_pattern_scanner.py:
 *   - Z13: 6 Parity / Center-Radial routes (STRAIGHT, EVEN+ODD, ODD+EVEN, EVEN+revODD, ODD+revEVEN, RADIAL_C6)
 *   - Z32: 9 Period-2 / Period-8 routes (EVEN+ODD, ODD+EVEN, 4x8_COLS, 4x8_CW, 4x8_CCW, 8x4_COLS, KNIGHT8, DECIM9, DECIM5)
 *   - Runs 12-thread Coupled 45-Char Tensor SA (locking 5 shared symbols [ A M E z)
 *     across ALL 6 x 9 = 54 math-derived route pairs using Dirichlet-anchored Zodiac Markov!
 *
 * Compile (MSYS2 UCRT64):
 *   g++ -O3 -march=native -fopenmp -std=c++17 zodiac_cpp_parity_p8_solver.cpp -o zodiac_cpp_parity_p8_solver.exe
 */

#include <algorithm>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <iostream>
#include <map>
#include <omp.h>
#include <random>
#include <string>
#include <vector>

static const std::string Z13 = "AENz0K0M0[NAM";
static const std::string Z32 = "C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9";
static const std::string SHARED_5 = "[AMEz";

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
    "RADIANSINCHESALONGTHERADIANSSETTOZEROMAGNETICNORTHMTDIABLOVALLEJOCALIFORNIASCHOOLBUS";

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

inline float markov_vec(const int8_t* s, int len) {
    float lp = UNI_LP[s[0]] + BI_LP[s[0]][s[1]];
    for (int i = 2; i < len; ++i) lp += TRI_LP[s[i - 2]][s[i - 1]][s[i]];
    return lp / static_cast<float>(len);
}

static std::string to_str(const int8_t* s, int len) {
    std::string out(len, 'A');
    for (int i = 0; i < len; ++i) out[i] = static_cast<char>('A' + s[i]);
    return out;
}

static std::string knight_17x2(const std::string& s, int c_step) {
    char grid[2][17]; std::memset(grid, 0, sizeof(grid));
    for (int i = 0; i < 17; ++i) grid[0][i] = s[i];
    for (int i = 0; i < 15; ++i) grid[1][i] = s[17 + i];
    bool vis[2][17] = {{false}};
    std::string out;
    int r = 0, c = 0;
    for (int step = 0; step < 34; ++step) {
        if (!vis[r][c]) { vis[r][c] = true; if (grid[r][c]) out.push_back(grid[r][c]); }
        r = (r + 1) % 2; c = (c + c_step) % 17;
    }
    return out;
}

int main() {
    init_markov();
    auto t0 = std::chrono::steady_clock::now();

    std::vector<char> vocab;
    std::map<char, int> sym_id;
    for (char ch : Z13 + Z32) {
        if (!sym_id.count(ch)) { sym_id[ch] = static_cast<int>(vocab.size()); vocab.push_back(ch); }
    }
    const int V = static_cast<int>(vocab.size());

    // Build 6 Z13 Parity/Radial routes
    std::string e13, o13, rad13;
    for (int i = 0; i < 13; i += 2) e13.push_back(Z13[i]);
    for (int i = 1; i < 13; i += 2) o13.push_back(Z13[i]);
    for (int idx : {6, 5, 7, 4, 8, 3, 9, 2, 10, 1, 11, 0, 12}) rad13.push_back(Z13[idx]);
    std::vector<std::pair<std::string, std::string>> z13_routes = {
        {"Z13_STR", Z13},
        {"Z13_E+O", e13 + o13},
        {"Z13_O+E", o13 + e13},
        {"Z13_E+rO", e13 + std::string(o13.rbegin(), o13.rend())},
        {"Z13_O+rE", o13 + std::string(e13.rbegin(), e13.rend())},
        {"Z13_RAD6", rad13},
    };

    // Build 9 Z32 Period-2 / Period-8 routes
    std::string e32, o32, c4x8, cw4x8, ccw4x8, c8x4, dec9, dec5;
    for (int i = 0; i < 32; i += 2) e32.push_back(Z32[i]);
    for (int i = 1; i < 32; i += 2) o32.push_back(Z32[i]);
    for (int c = 0; c < 8; ++c) for (int r = 0; r < 4; ++r) c4x8.push_back(Z32[r * 8 + c]);
    for (int c = 0; c < 8; ++c) for (int r = 3; r >= 0; --r) cw4x8.push_back(Z32[r * 8 + c]);
    for (int c = 7; c >= 0; --c) for (int r = 0; r < 4; ++r) ccw4x8.push_back(Z32[r * 8 + c]);
    for (int c = 0; c < 4; ++c) for (int r = 0; r < 8; ++r) c8x4.push_back(Z32[r * 4 + c]);
    for (int i = 0; i < 32; ++i) { dec9.push_back(Z32[(i * 9) % 32]); dec5.push_back(Z32[(i * 5) % 32]); }
    std::vector<std::pair<std::string, std::string>> z32_routes = {
        {"Z32_E+O", e32 + o32}, {"Z32_O+E", o32 + e32},
        {"Z32_4x8C", c4x8}, {"Z32_4x8CW", cw4x8}, {"Z32_4x8CCW", ccw4x8},
        {"Z32_8x4C", c8x4}, {"Z32_KN8", knight_17x2(Z32, 8)},
        {"Z32_DEC9", dec9}, {"Z32_DEC5", dec5},
    };

    struct PairTask { int i13, i32; };
    std::vector<PairTask> tasks;
    for (int a = 0; a < static_cast<int>(z13_routes.size()); ++a)
        for (int b = 0; b < static_cast<int>(z32_routes.size()); ++b)
            tasks.push_back({a, b});

    struct Res { float sc; std::string r13, r32, lk, p13, p32; };
    std::vector<Res> all_res(tasks.size());
    std::atomic<uint64_t> evals{0};

    #pragma omp parallel
    {
        int tid = omp_get_thread_num();
        std::mt19937 rng(8888u + tid * 4999u);
        #pragma omp for schedule(dynamic, 1)
        for (int ti = 0; ti < static_cast<int>(tasks.size()); ++ti) {
            const auto& r13 = z13_routes[tasks[ti].i13];
            const auto& r32 = z32_routes[tasks[ti].i32];
            int id13[13], id32[32];
            for (int i = 0; i < 13; ++i) id13[i] = sym_id[r13.second[i]];
            for (int i = 0; i < 32; ++i) id32[i] = sym_id[r32.second[i]];

            float best_sc = -1e9f;
            std::string bp13, bp32, blk;
            for (int restart = 0; restart < 260; ++restart) {
                int8_t key[40];
                for (int i = 0; i < V; ++i) key[i] = static_cast<int8_t>(rng() % 26);
                auto eval_k = [&](const int8_t* k) -> float {
                    int8_t p13[13], p32[32];
                    for (int i = 0; i < 13; ++i) p13[i] = k[id13[i]];
                    for (int i = 0; i < 32; ++i) p32[i] = k[id32[i]];
                    int cnt[26] = {0};
                    float pen = 0.0f;
                    for (int i = 0; i < V; ++i) if (++cnt[k[i]] > 3) pen += 0.25f;
                    return 0.45f * markov_vec(p13, 13) + 0.55f * markov_vec(p32, 32) - pen;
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
                if (cur > best_sc) {
                    best_sc = cur;
                    int8_t p13[13], p32[32];
                    for (int i = 0; i < 13; ++i) p13[i] = key[id13[i]];
                    for (int i = 0; i < 32; ++i) p32[i] = key[id32[i]];
                    bp13 = to_str(p13, 13); bp32 = to_str(p32, 32);
                    blk.clear();
                    for (char c : SHARED_5) blk.push_back(static_cast<char>('A' + key[sym_id[c]]));
                }
            }
            all_res[ti] = {best_sc, r13.first, r32.first, blk, bp13, bp32};
        }
    }
    std::sort(all_res.begin(), all_res.end(), [](const Res& a, const Res& b) { return a.sc > b.sc; });
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "====================================================================================\n";
    std::cout << "ZODIAC C++17 12-THREAD: 6 Z13 PARITY x 9 Z32 PERIOD-8/PARITY = 54 COUPLED TENSORS\n";
    std::cout << "Evals=" << evals.load() << " | Time=" << std::fixed << std::setprecision(3) << dt
              << "s (" << (evals.load() / 1e6 / dt) << " M eval/s)\n";
    std::cout << "====================================================================================\n";
    for (int i = 0; i < 8; ++i) {
        const auto& r = all_res[i];
        std::cout << " #" << (i + 1) << " [" << r.r13 << " x " << r.r32 << "] Score=" << std::setprecision(3)
                  << r.sc << " | Lock([AMEz)=" << r.lk << "\n"
                  << "     Z13: " << r.p13 << "\n"
                  << "     Z32: " << r.p32 << "\n";
    }
    std::cout << "====================================================================================\n";
    return 0;
}
