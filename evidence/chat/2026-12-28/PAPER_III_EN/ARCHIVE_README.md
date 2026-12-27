# Reproduction archive — Paper III

K. Furuta, *One, Three, Five, and Nothing Outside: Stationary Points of an Angle Energy on Triaxial Ellipsoids*, v1.0, 2026. doi:10.5281/zenodo.25695235

Every directory whose name begins with seven hexadecimal digits holds files exactly as they are at that commit of <https://github.com/cotaxxxx/bg-triaxial-family>. Most working documents are in Japanese.

| Directory | Content |
|---|---|
| `paper/` | the paper (English, PDF, Markdown and TeX) ; `paper/ja/` holds the Japanese text with its figures and build script |
| `figures/` | script and data for the four figures (floating point, illustrations only): run `python3 figures.py` inside this directory; needs NumPy, SciPy, Matplotlib and Shapely |
| `197bd7d_bundle_A/` | bundle of Proposition A: plan, code, checker, inputs (including the sign ledger `map.jsonl.gz`) |
| `2f02460_assembly_A/` | assembly of Proposition A |
| `27d8429_audit_or_ruling/` | audit of the result of Proposition A, with the audit scripts |
| `bf5465b_bundle_P/` | bundle of Proposition P (corrected) |
| `1ff8188_withdrawn_bundle_P/` | bundle of the withdrawn first computation; kept as a record, not used in the proof |
| `840cc0d_audit_or_ruling/` | audit of the result of Proposition P, with the audit scripts |
| `1e6a6fa_assembly_theorem_1/` | assembly of Theorem 1 |
| `8b27339_design_I/`, `958f64d_design_review_I/` | design of the proof of Proposition I and its independent review (estimates near the equator of the sphere, Section 6 of the paper) |
| `8c4bad6_bounds_review_I/`, `7270575_audit_or_ruling/` | review of the bounds for Proposition I, and the ruling on the gap found there |
| `ce85263_bundle_I/` | bundle of Proposition I |
| `fff73ba_audit_or_ruling/` | audit of the result of Proposition I, with the audit scripts |
| `5713835_audit_or_ruling/` | adoption of Proposition I |
| `e875bb7_assembly_theorem_2/` | assembly of Theorem 2 |

Relative links inside the working documents refer to the layout of the repository and do not work across these directories. In particular, the request cited at the head of the assembly of Theorem 2 is in `5713835_audit_or_ruling/evidence/chat/2026-12-28/`.

The original result files are separate files of the same Zenodo record:

| File | SHA-256 |
|---|---|
| `PROP_A_MAIN_RUN_result.zip` | `6b4d95f518103559176589f455c4515b5fd26a1309f8f9178bfa2d2a6794510e` |
| `PROP_P_MAIN_RUN_R2_result.zip` | `72b2c72330f0d5c54787e9dc2637e65af3382c328008702e31f6f746d60e59e1` |
| `PROP_I_MAIN_result_001.zip` | `adf47ce6f8c1ccc9b1276f2996e2960c56f124d88e95b48447ef97f040b90986` |
| `PROP_I_MAIN_result_002.zip` | `3445bcfd639bc0d1b5f453b69d66f8dce18ea55b782464765eb947c8a83bd4fe` |
| `PROP_I_MAIN_result_003.zip` | `d6b05c77c8cd6b73af06550bad4bbef2584aa9c86f0e7d24adbbadf4b4a5d94e` |
| `PROP_I_MAIN_result_004.zip` | `1499b3ff06ec7776442b16493635e4c4ed0b07c2cf23d0cab9d07485588560a8` |

`python3 verify.py [directory with the result files]` checks `SHA256SUMS.txt` and, if a directory is given, the hashes of the result files. This checks identity only; it does not repeat any computation.

License: texts and figures CC BY 4.0; code MIT.
