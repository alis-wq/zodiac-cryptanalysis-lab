"""
Zodiac Z13 & Z32 Open-Source Forensic Cryptanalysis Suite — Master Runner
=========================================================================
Reproduces the complete 8-stage cryptanalysis, Archive.org data mining,
forensic stylometry, Poisson error modeling, and 4.29B-pair joint solver.

Usage:
  python run_all.py              # Run all stages (downloads Archive.org datasets if missing)
  python run_all.py --check      # Quick integrity & syntax verification of all scripts/files
  python run_all.py --fast       # Skip Stage 2 network harvest if datasets already cached
"""

import argparse
import os
import subprocess
import sys
import time

SCRIPTS = [
    ("Phase 1 — Z13 Structural & Transposition", "z13_phase1_structural.py"),
    ("Phase 2 — Monte Carlo, Z408/Z340 & Dict", "z13_phase2_cryptanalysis.py"),
    ("Phase 2B — Core Bottleneck & 1-Err Typo", "z13_phase2b_deepening.py"),
    ("Phase 3 — Shannon Unicity & Top 10 Z13", "z13_phase3_top10_unicity.py"),
    ("Phase 4A — Military & Academic Dossier", "z13_phase4_historical_military_dossier.py"),
    ("Stage 1 — Z32 & Mt. Diablo Polar Engine", "stage1_z32_cryptanalysis.py"),
    ("Stage 2 — Archive.org 18-Dataset Harvest", "stage2_archive_harvester_and_matcher.py"),
    ("Stage 3 — Forensic Stylometry (Doerr)", "stage3_stylometry_forensics.py"),
    ("Stage 4 — Error Algorithm & Data Mining", "stage4_zodiac_error_and_datamining.py"),
    ("Stage 5 — Z32 x Exact Z340 Solved Key", "stage5_z32_deep_attack.py"),
    ("Stage 6 — Joint CSP, FSA & Markov MCMC", "stage6_advanced_tactics_z13_z32.py"),
    ("Stage 7 — Big-Brain 4.29B Joint Solver", "stage7_bigbrain_joint_crack.py"),
    ("Stage 8 — Running-Key & 1970 GIS Cones", "stage8_running_key_and_gis_cones.py"),
]

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    ".gitignore",
    "index.html",
    "z32_mt_diablo_live_map.html",
    "z13_census_military_bruteforcer.py",
]


def main():
    parser = argparse.ArgumentParser(description="Zodiac Z13 & Z32 Open-Source Suite Runner")
    parser.add_argument("--check", action="store_true", help="Verify all scripts compile and required files exist")
    parser.add_argument("--fast", action="store_true", help="Skip Stage 2 if datasets/manifest.json exists")
    args = parser.parse_args()

    root = os.path.dirname(os.path.abspath(__file__))

    if args.check:
        ok = True
        for f in REQUIRED_FILES + [s[1] for s in SCRIPTS]:
            p = os.path.join(root, f)
            exists = os.path.exists(p) and os.path.getsize(p) > 0
            status = "OK  " if exists else "MISS"
            if not exists:
                ok = False
            print(f"[{status}] {f:44s} ({os.path.getsize(p) if exists else 0:,} bytes)")
        for _, sc in SCRIPTS + [("Bruteforcer", "z13_census_military_bruteforcer.py")]:
            res = subprocess.run([sys.executable, "-m", "py_compile", os.path.join(root, sc)], capture_output=True)
            if res.returncode != 0:
                print(f"[FAIL] Syntax error in {sc}: {res.stderr.decode()}")
                ok = False
        print("\nRepository Integrity Check:", "PASSED" if ok else "FAILED")
        sys.exit(0 if ok else 1)

    t_all = time.perf_counter()
    for label, sc in SCRIPTS:
        if args.fast and sc == "stage2_archive_harvester_and_matcher.py" and os.path.exists(os.path.join(root, "datasets", "manifest.json")):
            print(f"[SKIP] {label} (datasets already cached)")
            continue
        t0 = time.perf_counter()
        print(f"\n>>> Running {label} ({sc}) ...")
        res = subprocess.run([sys.executable, os.path.join(root, sc)], cwd=root)
        dt = time.perf_counter() - t0
        if res.returncode != 0:
            print(f"[FAIL] {sc} exited with code {res.returncode}")
            sys.exit(res.returncode)
        print(f"[PASS] {label} finished in {dt:.2f}s")

    print(f"\nAll stages completed successfully in {time.perf_counter() - t_all:.2f}s.")


if __name__ == "__main__":
    main()
