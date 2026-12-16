# Claim delta - 2026-12-16: what a Janus expansion would need

Source note: `research/derivations/2026-12-16_what_janus_expansion_would_need.md`.
Analysis: `research/scripts/janus_expansion_requirements.py` (same public likelihood data as NG-121; all checks
PASS). Lean: `BornJanus/ExpansionRequirements.lean`. Figure: `research/figures/2026-12-16_janus_expansion_requirements.png`.
Numbers: `research/data/2026-12-16_janus_expansion_requirements.json`.

| ID | Status | Statement |
|---|---|---|
| BJ-C395 | PROVED_HERE | In the published dust system (`a^2 a'' = -(4 pi G/c^2) E`, `E` constant) our expansion sees only `E`; the sign of `a''` is locked at all epochs, whatever `a-bar/a`, `c-bar`, `G` or `c` do in time. |
| BJ-C396 | NUMERICAL_EVIDENCE | The data need a sign change: deceleration between `z = 2.33` and `0.93` (DESI, 9.6 sigma, BJ-C393) and acceleration since `z = 0.93`: with a free expansion rate and free curvature (Pantheon+ and DESI), forbidding it costs a chi-square of 62.7 (12 nodes) or 61.6 (22 nodes). |
| BJ-C397 | PROVED_HERE (bound), NUMERICAL_EVIDENCE (data) | A felt negative component with `w >= -1/3` (the other sheet's matter, felt as dust whatever `a-bar(t)`, and its radiation while that sheet expands) bounds `adot(2.33)/adot(0.934)` by `sqrt(1 + [Omega_M (z2 - z1) + Omega_r (x2^2 - x1^2)]/X)`, any curvature: 1.043 with baryons only, against DESI's `1.187 +- 0.019` (7.4 sigma). Escape needs `adot(0.934) < 0.47 adot0` or `Omega_M >= 0.18`. |
| BJ-C398 | PROVED_HERE (logic), NUMERICAL_EVIDENCE (inputs) | Any mixture of separately conserved negative fluids with constant equations of state gives a log-convex `g = Omega_neg/(1+z)^2` (Lagrange identity); the data require `g` to rise from today to `z = 0.93` and fall to `z = 2.33` when `Omega_M < 0.18`: impossible, any curvature. The required history peaks near `z = 0.76`. |
| BJ-C399 | NUMERICAL_EVIDENCE | Baryons only, chi-square above flat LCDM: one negative fluid with constant `w` +439.5; `w0-wa` fluid +364.8 (DES-SN5YR +349.4); free shape +320, +274, +192, +148, +74 for nodes at most 0.4, 0.16, 0.12, 0.08, 0.06 apart in `z`; the sharpest fit (41 nodes) has zero felt density at 23 of 31 nodes above `z = 0.6`, spikes within 0.07 of the DESI redshifts, an expansion up to 1.76 times faster than LCDM and `Omega_k = 2.26`. |
| BJ-C400 | NUMERICAL_EVIDENCE | Attractive matter needed: at least 0.18 (ceiling, no fit), 0.4 (free shape, 21 nodes) or 0.8 (11 nodes) within a chi-square of 9 of the best; a `w0-wa` negative fluid never gets within 9 of flat LCDM (+10.3 at `Omega_M = 8`, 88 % cancelled). |
| NG-122 | PROVED_HERE (logic), NUMERICAL_EVIDENCE (data) | No two-sheet expansion with the baryons as the only attractive matter: the published system is locked; the other sheet's matter and radiation cannot brake enough; no mixture of conserved negative fluids can rise then fall; time-varying fluids fit 349 to 365 worse than LCDM. What remains needs a negative sector shaped at will or an attractive dark matter. |

Status changes:

| ID | Change |
|---|---|
| NG-121, "reading" | The exit it left open (a time-dependent ratio of the two scale factors in the published equations) is closed by BJ-C395 and BJ-C396. |
| Open question 7 of the synthesis ("a late-time expansion law for Janus") | Answered in the negative within the published equations and for conserved fluids; what remains is stated in NG-122. |

Open: a derivation, from any two-sheet action, of a negative sector that exchanges energy with ours so as to
appear and fade around `z = 0.8`; the CMB, which the programme leaves as work in progress.
