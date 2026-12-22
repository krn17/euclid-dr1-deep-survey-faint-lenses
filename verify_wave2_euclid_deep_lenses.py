#!/usr/bin/env python3
"""
Standalone offline verification script for the Wave-2 Euclid DR1 Deep Survey
faint strong-lens search (non-Gaia, non-ECLIPSE, non-Q1).

Author: Karan Singh (@krn17, X: @kagniea)
Usage:
  python3 verify_wave2_euclid_deep_lenses.py
"""
import csv
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")


def d_ang_mpc(z1, z2, H0=67.4, Om=0.315, n=2000):
    c = 299792.458
    dz = (z2 - z1) / float(n)
    s = 0.0
    for i in range(n + 1):
        z = z1 + i * dz
        w = 0.5 if (i == 0 or i == n) else 1.0
        s += w / math.sqrt(Om * (1.0 + z) ** 3 + (1.0 - Om))
    return (c / H0) * (s * dz) / (1.0 + z2)


def sie_sigma_v_kms(theta_e_arcsec, zd, zs):
    dls = d_ang_mpc(zd, zs)
    ds = d_ang_mpc(0.0, zs)
    th = theta_e_arcsec / 206264.806
    return 299792.458 * math.sqrt(th / (4.0 * math.pi * (dls / ds)))


def main():
    errors = []

    def check(cond, msg):
        if cond:
            print(f"  [PASS] {msg}")
        else:
            print(f"  [FAIL] {msg}")
            errors.append(msg)

    print("=== Offline Verification: Euclid DR1 Deep Survey Faint Strong-Lens Search ===")
    summ = json.load(open(os.path.join(DATA, "wave2_results_summary.json")))
    with open(os.path.join(DATA, "wave2_candidates_and_controls.csv")) as f:
        rows = list(csv.DictReader(f))
    with open(os.path.join(DATA, "wave2_demotion_ledger.csv")) as f:
        dems = list(csv.DictReader(f))

    # 1. Exclusion wall & provenance integrity
    prov = summ["provenance"]
    wall_sum = sum(prov["exclusion_wall_by_source"].values())
    check(wall_sum == 38474 and prov["exclusion_wall_total_entries"] == 38474,
          f"Exclusion wall sums exactly to {wall_sum:,} entries across 14 catalogs")
    check(prov["deep_survey_parent_non_gaia_red_deflectors_count"] == 2523928,
          f"Parent Deep Survey red-deflector count = {prov['deep_survey_parent_non_gaia_red_deflectors_count']:,}")
    le = prov["look_elsewhere_trial_factor"]
    check(abs(le["expected_geom_tangential_chance_in_parent"] - 2523928 * 2e-5) < 0.2,
          f"Look-elsewhere expected geometric chance alignments = {le['expected_geom_tangential_chance_in_parent']} across parent survey")

    # 2. 48-Control noise-calibrated benchmark
    kps = [r for r in rows if r["group"] == "CONTROL_ORIG30" and r["cid"].startswith("KP_")]
    okfc = [r for r in rows if r["group"] == "CONTROL_ORIG30" and r["cid"].startswith("KFC_")]
    fkfc = [r for r in rows if r["group"] == "CONTROL_FAINT18"]
    check(len(kps) == 10 and len(okfc) == 20 and len(fkfc) == 18,
          f"Control suite intact: {len(kps)} known Q1 lenses, {len(okfc)} original non-lenses, {len(fkfc)} faint multi-field non-lenses")

    def pass_strict(r):
        return (
            float(r["dBIC_SIE_vs_2disks"]) > 200.0
            and float(r["r2_sie_pos"]) > 0.50
            and r["sie_params_pinned"].strip() == ""
        )

    kp_pass = sum(1 for r in kps if pass_strict(r))
    okfc_pass = sum(1 for r in okfc if pass_strict(r))
    fkfc_pass = sum(1 for r in fkfc if pass_strict(r))
    check(kp_pass == 5 and okfc_pass == 0 and fkfc_pass == 0,
          f"Strict 2-disk unpinned bar: {kp_pass}/10 known lenses pass vs {okfc_pass}/20 original and {fkfc_pass}/18 faint non-lenses (0/38)")

    cp1_20 = 1.0 - 0.05 ** (1.0 / 20.0)
    cp1_38 = 1.0 - 0.05 ** (1.0 / 38.0)
    check(abs(cp1_20 - 0.1391) < 5e-4 and abs(cp1_38 - 0.0758) < 5e-4,
          f"One-sided 95% Clopper-Pearson upper bounds verified: {cp1_20*100:.2f}% (N=20), {cp1_38*100:.2f}% (N=38)")

    # 3. Retained 4 candidates + rejected W2_B1_0019 + zero Gaia DR4 + wall separation
    heroes = summ["heroes_canonical"]
    retained = [c for c, h in heroes.items() if not h["adjudicated_grade"].startswith("REJECT")]
    check(set(retained) == {"W2_B2_0765", "W2_B1_0031", "W2_B2_0800", "W2_B1_0040"},
          f"Retained spectroscopy-pending set exact: {sorted(retained)}")
    check(heroes["W2_B1_0019"]["adjudicated_grade"].startswith("REJECT"),
          "W2_B1_0019 cleanly marked REJECT (foreground z=0.20 projection)")

    for cid in retained:
        h = heroes[cid]
        check(h["gaia_dr4_3arcsec_live"] == 0 and h["nearest_exclusion_wall_arcsec"] > 200.0,
              f"{cid}: 0 live Gaia DR4 <3\", {h['nearest_exclusion_wall_arcsec']:.1f}\" from nearest cataloged lens")

    # 4. Exact W2_B2_0765 D2 subtraction & GR velocity dispersion checks
    d2c = heroes["W2_B2_0765"]["d2_subtraction_and_pure_arc"]
    check(abs(d2c["d2_subtraction_frac"] - 0.9982) < 1e-4 and abs(d2c["d2_core_flux_before_sub_uJy"] - 0.512) < 1e-3,
          f"W2_B2_0765 D2 simultaneous subtraction = {d2c['d2_subtraction_frac']*100:.2f}% ({d2c['d2_core_flux_before_sub_uJy']} -> {d2c['d2_core_flux_after_sub_uJy']} uJy)")

    sv_0765_179 = sie_sigma_v_kms(1.79, 0.87, 2.10)
    sv_0765_183 = sie_sigma_v_kms(1.83, 0.87, 2.10)
    sv_0031_phz = sie_sigma_v_kms(1.72, 1.95, 2.94)
    sv_0800_188 = sie_sigma_v_kms(1.88, 1.05, 3.15)
    sv_0040_227 = sie_sigma_v_kms(2.27, 1.053, 2.50)
    check(370.0 < sv_0765_179 < 382.0 and 375.0 < sv_0765_183 < 386.0,
          f"W2_B2_0765 GR sigma_v verified: {sv_0765_179:.1f} km/s (r=1.79\") to {sv_0765_183:.1f} km/s (r=1.83\")")
    check(558.0 < sv_0031_phz < 570.0,
          f"W2_B1_0031 GR mass-tension verified: {sv_0031_phz:.1f} km/s at z_d=1.95, z_s=2.94")
    check(368.0 < sv_0800_188 < 378.0 and 434.0 < sv_0040_227 < 444.0,
          f"W2_B2_0800 ({sv_0800_188:.1f} km/s) and W2_B1_0040 ({sv_0040_227:.1f} km/s) GR kinematics verified")

    # 5. Complete demotion ledger accounting (18 top20 + 6 surge8 + 5 NISP gaps = 29)
    n_t20 = sum(1 for d in dems if d["set"] == "top20")
    n_s8 = sum(1 for d in dems if d["set"] == "surge8")
    n_nisp = sum(1 for d in dems if d["set"] == "nisp_gap")
    check(n_t20 == 18 and n_s8 == 6 and n_nisp == 5,
          f"Complete demotion ledger exact: {n_t20}/20 top finalists + {n_s8}/8 surge finalists + {n_nisp} NISP zero-pixel gaps = {len(dems)} rejected")

    # 6. Check all figures exist & WebPs are <= 150 KB
    for rel in [
        "figures/WAVE2_EUCLID_DEEP_LENSES_PLATE.png",
        "figures/WAVE2_EUCLID_DEEP_LENSES_PLATE.webp",
        "figures/WAVE2_CONTROLS_AND_DEMOTIONS_PLATE.png",
        "figures/WAVE2_CONTROLS_AND_DEMOTIONS_PLATE.webp",
    ]:
        fp = os.path.join(HERE, rel)
        exists = os.path.exists(fp)
        sz_ok = (not rel.endswith(".webp")) or (exists and os.path.getsize(fp) <= 150 * 1024)
        check(exists and sz_ok, f"Figure asset verified: {rel} ({os.path.getsize(fp)/1024:.1f} KB)")

    print("-" * 70)
    if errors:
        print(f"FAILED: {len(errors)} error(s) found.")
        sys.exit(1)
    print("ALL CHECKS PASSED (0 ERRORS).")


if __name__ == "__main__":
    main()
