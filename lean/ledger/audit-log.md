# Audit Log


## Q2-Direct-Containment, Q2-Direct-Speed, Q2-Direct-Contradiction -- Round 1 -- AUDIT-FINDINGS

- **Date:** 2026-12-21
- **Checks:**
  - Build & axioms: `lake build` (in `lean/`) exit 0 (15 jobs); `lake env lean scratch/audit_q2_direct.lean` exit 0; `#print axioms` reports `[propext, Classical.choice, Quot.sound]` for all three declarations (`direct_ball_local_containment`, `direct_ball_speed_lt_one`, `direct_ball_optional_sampling_contradiction`), with no `sorryAx` or custom axioms.
  - Source alignment: checked all three declarations and `lean/ledger/assumptions.md` against `q2-simplex-dimensions/q2-result.md` Section 4, Theorem 2, Step 2 (lines 137-189). All hypotheses and conclusions match the printed algebraic inequalities over exact `Rat`, with no unsupported hypotheses or missing conclusion directions; `assumptions.md` explicitly records the `Rat` scalar abstraction and the omission of the asymptotic `o(|u - n|^2)` remainder in `Q2-Direct-Containment`.
  - Non-vacuity: `lake env lean scratch/nonvac_q2_direct.lean` exit 0. Concrete witnesses compile for `direct_ball_local_containment` (`r = 2, P = 1, q = 1/2`) and `direct_ball_speed_lt_one` (`P = 1, c = 2, r = 3/2`). For `direct_ball_optional_sampling_contradiction` (conclusion `False`), all three proper subsets removing `heps` (`a = 1/2, h = 1, delta = 2, D = 1, eps = 1`), `hlower` (`a = 1/2, h = 1, delta = 2, D = 0, eps = 1/8`), or `hupper` (`a = 1/2, h = 1, delta = 2, D = 1, eps = 1/8`) compile as satisfiable.
  - Hypothesis necessity: `lake env lean scratch/hyp_q2_direct.lean` exit 0. No `shown needed` hypotheses exist; two `as printed` hypotheses are unused or redundant in the isolated algebraic steps (see Findings 1-2).
  - Record & hygiene: `python "$env:USERPROFILE\.gemini\config\skills\formal-econ-lean\scripts\check_ledger.py" lean/ledger` exit 0 (3 files checked, 0 violations); `python "$env:USERPROFILE\.gemini\config\skills\formal-econ-lean\scripts\check_ledger.py" --scan-lean lean/RelativeArbitrage` exit 0 (5 `.lean` files scanned, 0 hygiene violations).
- **Findings:**
  1. `Q2-Direct-Speed` (`direct_ball_speed_lt_one`): the `as printed` hypothesis `hPr : P < r` is unused in the proof, and `hc : 1 < c` is algebraically stronger than `0 < c` (verified in `lean/scratch/hyp_q2_direct.lean`). Both are explicitly printed in `q2-result.md` Section 4, Step 2 (`c > 1` and `P < r < c P`).
  2. `Q2-Direct-Contradiction` (`direct_ball_optional_sampling_contradiction`): the `as printed` hypothesis `hD : 0 ≤ D` is redundant in the isolated algebraic step (bound via `have _ : 0 ≤ D := hD` on line 204 of `Q2.lean`), because `hlower` together with `1 / h + 4 / (delta * delta) > 0` already implies `0 < D` (verified in `lean/scratch/hyp_q2_direct.lean`).
  3. `Q2-Direct-Containment` (`direct_ball_local_containment`): the Lean theorem isolates the leading rational inequality `r - (r - P) * q ≤ r` without the asymptotic `o(|u - n|^2)` remainder printed in `q2-result.md` line 160; this scope boundary is disclosed in `lean/ledger/assumptions.md` line 11.
  4. `lean/ledger/STATUS.md` currently has an empty status table with no rows yet for `Q2-Direct-Containment`, `Q2-Direct-Speed`, or `Q2-Direct-Contradiction`.


## Q2-Direct-Containment, Q2-Direct-Speed, Q2-Direct-Contradiction -- Round 1 -- AUDIT-VERDICT

- **Date:** 2026-12-21
- **Re-verified:** `lake env lean scratch/audit_q2_direct.lean` (exit 0; all three declarations depend only on `[propext, Classical.choice, Quot.sound]`), `lake env lean scratch/nonvac_q2_direct.lean` (exit 0), `lake env lean scratch/hyp_q2_direct.lean` (exit 0), `check_ledger.py lean/ledger` (exit 0; 3 files, 0 violations), `check_ledger.py --scan-lean lean/RelativeArbitrage` (exit 0; 5 files, 0 violations), `q2-simplex-dimensions/q2-result.md` Section 4 Theorem 2 Step 2 (lines 137-189), and `lean/ledger/assumptions.md`.
- **Adjudication:**
  1. Finding 1 (`Q2-Direct-Speed` unused `hPr` and stronger `hc`): `NO-DEFECT` (both hypotheses are verbatim `as printed` in `q2-result.md` line 137 "Fix $c > 1$" and line 154 "$P < r < c P$"; retaining printed hypotheses is faithful to the source and verified redundant-only via compiling `lean/scratch/hyp_q2_direct.lean`).
  2. Finding 2 (`Q2-Direct-Contradiction` redundant `hD`): `NO-DEFECT` (`hD : 0 ≤ D` is verbatim `as printed` from `q2-result.md` lines 174 and 177, "$\tau_j = \inf\{s \ge s_j : |X_s - x_{\ast}| \ge \delta\} \wedge (s_j + h)$" and "$D_j = \mathbb{E}_j[\tau_j - s_j]$", and retaining it introduces no drift).
  3. Finding 3 (`Q2-Direct-Containment` omission of `o(|u - n|^2)`): `NO-DEFECT` (`q2-result.md` line 160 prints "$r - (r - P)(1 - n \cdot u) + o(|u - n|^2) \le r$", and `lean/ledger/assumptions.md` line 11 explicitly discloses that the pure-`Rat` theorem isolates the leading algebraic inequality without the asymptotic remainder).
  4. Finding 4 (`lean/ledger/STATUS.md` empty table): `NO-DEFECT` (`check_ledger.py lean/ledger` exits 0 with 0 violations, and `STATUS.md` rows are written in Step 4 after the judge verdict per `formal-econ-lean/SKILL.md`).
- **Verdict:** `PASS`
