# Review protocol for 1707.00715v2

Public edition of the original decision rules, including any pre-run amendment. The original fingerprints, revisions and dates are in [SOURCES.json](SOURCES.json). The numbered checks describe the initial analysis. They do not define the later sensitivity tests or the scope of the offline replay. S0 means a reporting detail, S1 a local discrepancy. V5 denotes the critique.

See [the numerical conventions](conventions.json).

## Original decision rules

~~~text
- Printed numbers: `reproduced` if they round equal (decimal half-up) under a stated reading; otherwise `not reproduced`, S0 (rounding or reading).
- Readings (U0/U1/W0/W1, E1/E2, P1/P2, exp/L) are all reported; a common reading across rows is reported, its absence is S0 at most.
- Posterior rows: tolerances in conventions.json (`match` / `band`); verdicts reproduced, reproduced_within_band, counts_differ, not_reproduced; P1/P2 disagreement marks a row prior-boundary dependent (expected only for rows with sigma_int near 0).
- Severity: a fiducial H0 median outside band while C1 and C2 reproduce is an S1 review flag for V5 (model description vs result). A count or summary difference in rows 2-16 is S0 unless it reverses a stated conclusion of Sect. 4.1 (no significant change; at most 1.6 % higher; 2.0 % decrease), which is an S1 review flag.
~~~

## Current scope

Baseline estimate and the three individual Hubble-flow selections in Table 4. See [evidence and limitations](EVIDENCE.md) for subsequent checks. The packaged script verifies selected arithmetic on saved inputs only.
