# Verification Status

| ID | Source | Kind | Lean Declaration | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Q2-Direct-Containment | `q2-result.md` §4, Thm. 2, Step 2 | Result | `RelativeArbitrage.Q2.direct_ball_local_containment` | `PROVED` | Judge `PASS`; leading rational bound without `o(\|u - n\|^2)` |
| Q2-Direct-Speed | `q2-result.md` §4, Thm. 2, Step 2 | Result | `RelativeArbitrage.Q2.direct_ball_speed_lt_one` | `PROVED` | Judge `PASS`; all hypotheses `as printed` |
| Q2-Direct-Contradiction | `q2-result.md` §4, Thm. 2, Step 2 | Result | `RelativeArbitrage.Q2.direct_ball_optional_sampling_contradiction` | `PROVED` | Judge `PASS`; finite-index contradiction from bounded optional sampling |
| Q4-Thm6-Centering | `q4-result.md` §5, Thm. 6 | Result | `RelativeArbitrage.Q4.herfindahl_centering` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); exact `Rat` list identity |
| Q4-Thm6-SqDistZero | `q4-result.md` §5, Thm. 6 | Result | `RelativeArbitrage.Q4.sqDist_zero_iff` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); exact `Rat` list characterization |
| Q4-Thm6-HerfMin | `q4-result.md` §5, Thm. 6 | Result | `RelativeArbitrage.Q4.herfindahl_minimum` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); minimum and equality iff uniform |
| Q4-Thm6-FloorExp | `q4-result.md` §5, Thm. 6 | Result | `RelativeArbitrage.Q4.finite_expectation_at_floor` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); finite-support discrete counterpart |
| Q4-Thm6-StopGain | `q4-result.md` §5, Thm. 6 | Result | `RelativeArbitrage.Q4.herfindahl_stop_gain` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); endpoint stopped gain bound |
| Q4-Thm6-SpliceCoord | `q4-result.md` §5, Thm. 6 | Result | `RelativeArbitrage.Q4.splice_coordinate_floor` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); positive coordinate margin |
| Q4-Thm6-SpliceClock | `q4-result.md` §5, Thm. 6 | Result | `RelativeArbitrage.Q4.splice_clock` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); continuation lifetime and trace sum |
| Q4-Thm6-SlackParams | `q4-result.md` §5, Thm. 6 | Result | `RelativeArbitrage.Q4.strict_slack_parameters` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); discloses omission of unused `r < eps` |
| Q4-Thm6-MixtureCap | `q4-result.md` §5, Thm. 6 | Result | `RelativeArbitrage.Q4.mixture_strict_cap` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); mixture bound below `h` |
| Q4-Thm6-Dichotomy | `q4-result.md` §5, Thm. 6 | Result | `RelativeArbitrage.Q4.cap_horizon_dichotomy` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); order-theoretic cutoff dichotomy |
| Q4-BK-Necessary | *Bounded pricing kernels* §1, p. 2 | Result | `RelativeArbitrage.Q4.bounded_kernel_necessary_bound` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); `\alpha S \le K(h - m)` |
| Q4-BK-Mixture | *Bounded pricing kernels* §1, p. 2 | Result | `RelativeArbitrage.Q4.bounded_kernel_mixture_bound` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); `K^{-1}Q + (1 - K^{-1})N` mean bound |
| Q4-BK-ESGain | *Bounded pricing kernels* §5, p. 6 | Result | `RelativeArbitrage.Q4.bounded_kernel_es_gain_lower` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); Expected Shortfall lower bound |
| Q4-BK-YoungStep | *Bounded pricing kernels* §4, p. 5 | Result | `RelativeArbitrage.Q4.bounded_kernel_young_step` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); exact squared rational Young step |
| Q4-Peak-Schur | *Peak Concentration* §2, eqs. (1)-(2) | Result | `RelativeArbitrage.Q4.peak_schur_complement_iff` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); Schur complement equivalence |
