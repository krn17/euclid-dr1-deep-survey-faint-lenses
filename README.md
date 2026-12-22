# Euclid DR1 Deep Survey Faint Strong-Lens Search (Non-Gaia, Non-ECLIPSE, Non-Q1)

**Author:** Karan Singh ([@krn17](https://github.com/krn17), X: [@kagniea](https://x.com/kagniea)), assisted by Gemini (Helium and Neon)  
**Date:** December 21, 2026  
**Data Releases:** ESA Euclid DR1 Deep Survey (`dr1.mer_catalogue_deep_survey`, 1,343 multi-visit stacked tiles across EDF-N, EDF-S, and EDF-F, `0.1"/px` VIS + NISP Y, J, H), ESA Gaia DR4, Legacy Survey DR10, DES DR2, CatWISE2020, NED, and VizieR.

![Euclid DR1 Deep Survey Faint Strong-Lens Candidates](figures/WAVE2_EUCLID_DEEP_LENSES_PLATE.jpg)

## Overview

Both the Euclid DR1 ECLIPSE lens catalog (`arXiv:2611.15883`, `26,662` lenses) and the December 2026 faint DR1 Wide search (`arXiv:2612.10219`, `4,432` candidates) explicitly exclude the `1,343`-tile multi-visit stacked Euclid Deep Survey (`51,820,952` sources across EDF-N, EDF-S, and EDF-F), which was previously searched only at shallow single-visit Q1 depth.

To probe systems fainter than Gaia DR4's `G ~ 20.5` cutoff (`VIS = 20.5 to 24.5`), we filtered `dr1.mer_catalogue_deep_survey` against a `38,474`-entry exclusion wall across 14 public lens catalogs (`> 15"`, including ECLIPSE, all Euclid Q1 Grade A/B/C catalogs, AstroVink Q1, DESI/DES/SuGOHI/He+23/Lemon+23, December 2026 arXiv tables, and Skydex) plus a `> 3"` Gaia veto, scoring `1,109` valid 4-band cutouts alongside `48` calibrated controls (`10` known Euclid Q1 Grade-A lenses, `20` original non-lens controls, and `18` faint `VIS = 22.5 to 24.5` non-lens controls drawn from 18 distinct tiles across EDF-N, EDF-S, and EDF-F).

No Grade-A or confirmed strong lenses are claimed from imaging alone. Strict vetting demoted `29` of `33` audited finalists (`18/20` top finalists including foreground projection `W2_B1_0019`, `6/8` photo-z surge finalists, and `5` NISP zero-pixel detector-gap artifacts), leaving **four uncataloged, spectroscopy-pending candidates** (`1` Grade B/C, `3` Grade C).

## Summary of Retained Candidates (All Spectroscopy-Pending)

All four targets have `0` live ESA Gaia DR4 sources within `10"`, lie `233"` to `471"` from the nearest Euclid Q1 or ECLIPSE lens, and have zero lens, quasar, or spectroscopic-redshift prior art in NED, VizieR, Milliquas, or Skydex.

| Target | R.A., Decl. (J2000) | Field / VIS | Grade | Euclid 4-Band Modeling, Photometry, and Caveats |
|---|---|---|---|---|
| **W2_B2_0765** (`J034915-492312`) | `57.31530, -49.38680` | EDF-S / `23.31` | **Grade B/C** | Passive binary red elliptical pair (`z_m1 = 0.87, 0.85`, `H = 20.85, 21.50`, `W1-W2 = -0.04`) + elongated blue arc (`VIS = 24.07`, `z_m1 = 2.10`, `z90 = [0.76, 2.54]`). Joint elliptical `D1 + D2` subtraction removes `99.82%` of `D2` core flux (`0.512 -> 0.0009 uJy`), isolating a clean arc at `r = 1.83"` from `D1` (`1.72"` from `D1+D2` midpoint, elongation `2.02`, `24.6 deg` off tangential to midpoint, calibrated VIS SNR `72.9`, PSF-matched `V-H = +0.07` unsubtracted / `-0.56` subtracted). Group-scale kinematics (`sigma_v = 333 to 380 km/s`, `406 km/s` at `z_med`) are realistic, while `1-Disk` (`R2 = 0.77`, `chi2r = 1.47`) matches `2-SIE` (`R2 = 0.76`, `chi2r = 1.53`, `dBIC1 = -168`, `f2 = 1.40` pinned) with no counter-image. Unrelated `eRASS1` source lies `57.5"` away. |
| **W2_B1_0031** (`J041027-484459`) | `62.61539, -48.74981` | EDF-S / `23.87` | **Grade C** | Isolated faint red host (`H = 21.98`, `q = 0.80, n = 0.6`, CatWISE `W1-W2 = +1.26` AGN color, `z_m1 = 1.95`, `z_med = 2.04`, low-reliability NISP `z = 1.126, rel = 0.035`) with two detached northern blue knots at `r = 2.00"` and `1.97"` (`PA = 36.9, 329.5 deg`; `0.495 mag` chromatic tilt across 8 bands; `K2 z90 = [0.22, 3.22]`). PSF-matched photometry (`V-H = -0.01, +0.31` unsubtracted vs MER `+0.61, +0.72`) reconciles red-host `0.50"` H-PSF blending; inner `0.8" to 0.95"` residuals go negative in subtracted NIR. `2-Disks` (`R2 = 0.78, chi2r = 1.63`) strongly beats `SIE` (`R2 = 0.39, dBIC2 = -3,131`), and `tE = 1.72"` implies extreme `564 to 707 km/s` (`374 km/s` at `z = 1.13`) single-galaxy mass tension. |
| **W2_B2_0800** (`J181737+654544`) | `274.40790, +65.76240` | EDF-N / `23.88` | **Grade C** | Isolated `z_d = 1.05 [1.05, 1.18]` elliptical (`H = 21.23, q = 0.63, n = 3.4`) + single curved blue arc at `1.88"` (`VIS = 24.30`, `z_m1 = 3.15 [75%]`, `m2 = 0.25 [14%]`, `z90 = [0.21, 3.27]`, `sigma_v = 372 km/s`). After masking an unrelated galaxy `~3"` west (`185 px`), `SIE` (`tE = 1.34", q_mass = 0.34`, zero pinned parameters, `R2 = 0.86, chi2r = 0.87`) and `1-Disk` (`R2 = 0.86, chi2r = 0.84, dBIC1 = -83`) fit equally well with no counter-image. |
| **W2_B1_0040** (`J042112-460525`) | `65.30172, -46.09042` | EDF-S / `22.75` | **Grade C (cluster)** | Uncataloged `z_NISP = 1.0527 (rel = 0.46)` cluster core (`0` Wen+Han 2024 or eRASS1 cluster hits `< 90"`, absent from `arXiv:2503.15330`). `2-Disks` (`R2 = 0.78, chi2r = 2.95`) beats `SIE` (`R2 = 0.66, dBIC2 = -2,048, q_mass = 0.25` pinned), and the bright `r ~ 2.1"` neighbors have `z_med = 0.29` and `0.41` (faint outer `VIS = 24.45` knot has `43%` secondary mode at `z = 0.58`). Retained strictly as a cluster field for wide-field follow-up. |

![Euclid DR1 Deep Survey 48-Control Calibration and Rejections](figures/WAVE2_CONTROLS_AND_DEMOTIONS_PLATE.jpg)

## Calibration, Look-Elsewhere Statistics, and Blind Spots

- **Noise-calibrated 48-control benchmark:** Calibrating pixel variance on isolated ellipticals (`k_corr = 1.115, f_sys = 0.08`, median `chi2_red = 0.993`) and requiring `SIE` to beat `2-Disks` by `dBIC > +200` with `R2_SIE > 0.50` and zero pinned parameters (`q_mass > 0.25`, `rs > 0.04"`) recovers `5/10` known Euclid Q1 Grade-A lenses (`dBIC2 = +881 to +6,236`) while rejecting `38/38` non-lens controls (`0/20` original + `0/18` faint multi-field; one-sided 95% Clopper-Pearson upper bound `7.58%`, two-sided `9.25%`). Two non-lens false positives (binary-star control #2 at `+1,655` and faint EDF-N control #4 at `+264`) are caught specifically by the unpinned-parameter guard (`q_mass = 0.25`). None of our four retained Wave-2 candidates clears this strict multi-image Grade-A bar.
- **Look-elsewhere trial factor:** `dr1.mer_catalogue_deep_survey` contains `2,523,928` non-Gaia red galaxies (`V-H > 1.5, VIS = 20.5 to 25.0`). Even at per-target chance probabilities of `1.5e-2` (one blue neighbor), `1e-4` (two blue neighbors), and `2e-5` (tangential alignment), the parent footprint expects `~37,102`, `~252`, and `~50.5` chance configurations. Chance projections cannot be ruled out without spectroscopy.
- **Explicit blind spots:** SIMBAD mirrors returned HTTP 404/timeout during this run and are marked `UNAVAILABLE`. Four of eight parsed 2025 to 2026 Euclid arXiv papers yielded zero coordinates from HTML (`2503.15327v1`, `2604.06648v1`, `2611.06667v1`, `2612.10219v1`), and private Euclid SWG queues are unseen. Legacy DR10 checks (`g, r, i, z`, no `i` band on EDF-N `W2_B2_0800`) confirm central host detections rather than resolved `VIS = 24 to 26` arcs.
- **Honest rejections (`29` of `33` audited finalists):** `W2_B1_0019` was rejected because its brightest blue knot has `z_med = 0.20` (`88.4%` PDF at `0.14 to 0.23`, `z90 = [0.12, 0.68]`, zero overlap with host `z_d = 1.32`), zero counter-image (`obs_opp_wedge_snr = -4.44`), and pinned canonical parameters (`q_mass = 0.25, rs = 0.040`; prior `2-Disks` beat `SIE` by `-70,767`, while canonical `SIE` gave `dBIC1 = +3,541` and `dBIC2 = +333` only by pinning both bounds). Five candidates (`W2_B3_0883`, `W2_B3_0879`, `W2_B2_0680`, `W2_B2_0790`, `W2_B2_0655`) were rejected due to `873 to 2,627` exact-zero NISP detector pixels; `W2_B2_0671` (arc `z_med = 0.36`, prior `dBIC1 = +611.9`, collapsed `tE = 0.42"`) and 17 other foreground/same-z/quasar false positives (`W2_A1_0530` re-verified at `0` live Gaia DR4 sources `< 10"`, `EDF-S g-r = 0.88`, `NISP spe_cls = galaxy`; `W2_A2_0112` `NISP z_gal = 0.9536, rel = 0.689`) are cataloged in [wave2_demotion_ledger.csv](data/wave2_demotion_ledger.csv).

## Quick Reproduction

```bash
python3 verify_wave2_euclid_deep_lenses.py
```
