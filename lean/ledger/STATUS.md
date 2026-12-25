# Verification Status

| ID | Source | Kind | Lean Declaration | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Q1-SF-Value | `q1-result.md` §4, Proof 1 | Result | `RelativeArbitrage.Q1.self_financing_value` | `PROVED` | Judge `PASS`; exact `Rat` self-financing wealth identity |
| Q1-SF-Increment | `q1-result.md` §4, Proof 1 | Result | `RelativeArbitrage.Q1.self_financing_increment` | `PROVED` | Judge `PASS`; discrete self-financing increment identity |
| Q1-P1-LongOnly | `q1-result.md` §4, Proof 1 | Result | `RelativeArbitrage.Q1.long_only_from_concavity` | `PROVED` | Judge `PASS`; long-only holdings from concavity |
| Q1-P1-GainBound | `q1-result.md` §4, Proof 1 | Result | `RelativeArbitrage.Q1.guaranteed_gain_lower_bound` | `PROVED` | Judge `PASS`; terminal gain lower bound |
| Q1-Vovk-Diff | `q1-result.md` §7 / Draft C §9 | Result | `RelativeArbitrage.Q1.vovk_diff_increment` | `PROVED` | Judge `PASS`; Vovk adjacent-grid difference identity |
| Q1-Vovk-Telescope | `q1-result.md` §7 / Draft C §9 | Result | `RelativeArbitrage.Q1.vovk_square_telescope` | `PROVED` | Judge `PASS`; discrete quadratic-variation telescoping identity |
| Q1-Vovk-Payoff | `q1-result.md` §7 / Draft C §9 | Result | `RelativeArbitrage.Q1.vovk_hedge_payoff` | `PROVED` | Judge `PASS`; Vovk pathwise hedge payoff bound |
| Q1-P2-MidpointConvex | `q1-result.md` §4, Proof 2 | Result | `RelativeArbitrage.Q1.exit_midpoint_convexity` | `PROVED` | Judge `PASS`; binary-tree midpoint convexity |
| Q1-P2-SecondDiff | `q1-result.md` §4, Proof 2 | Result | `RelativeArbitrage.Q1.exit_second_diff_lower_bound` | `PROVED` | Judge `PASS`; second-difference Hessian lower bound |
| Q1-P2-Compensator | `q1-result.md` §4, Proof 2 | Result | `RelativeArbitrage.Q1.exit_tree_compensator_nonneg` | `PROVED` | Judge `PASS`; compensator nonnegativity (`0 < eA` printed) |
| Q1-P2-LongOnly | `q1-result.md` §4, Proof 2 | Result | `RelativeArbitrage.Q1.exit_tree_long_only` | `PROVED` | Judge `PASS`; Proof 2 long-only holdings bound |
| Q1-P2-GainBound | `q1-result.md` §4, Proof 2 | Result | `RelativeArbitrage.Q1.exit_tree_gain_lower_bound` | `PROVED` | Judge `PASS`; Proof 2 terminal gain lower bound |
| Q1-Thm2-QuadGain | `q1-result.md` §5, Thm. 2 | Result | `RelativeArbitrage.Q1.quadratic_gain_at_vertex` | `PROVED` | Judge `PASS`; quadratic gain at simplex vertex |
| Q1-Thm2-QuadTie | `q1-result.md` §5, Thm. 2 | Result | `RelativeArbitrage.Q1.quadratic_tie_at_two_thirds` | `PROVED` | Judge `PASS`; exact tie at `T = 2/3` |
| Q1-Thm2-QuadLoss | `q1-result.md` §5, Thm. 2 | Result | `RelativeArbitrage.Q1.quadratic_loss_below_two_thirds` | `PROVED` | Judge `PASS`; strict loss for `T < 2/3` |
| Q2-Elem-Hessian | `q2-result.md` §3, Thm. 1 | Result | `RelativeArbitrage.Q2.elem_bound_hessian_strict` | `PROVED` | Judge `PASS`; exact rational bound at `sumBound` |
| Q2-Elem-BetterQuad | `q2-result.md` §3, Thm. 1 | Result | `RelativeArbitrage.Q2.elem_bound_strictly_better_than_quad` | `PROVED` | Judge `PASS`; strict improvement over `1 - 1/d` for `d >= 4` |
| Q2-Elem-D4Enclosure | `q2-result.md` §3, Thm. 1 | Result | `RelativeArbitrage.Q2.elem_bound_d4_enclosure` | `PROVED` | Judge `PASS`; `d = 4` upper enclosure bound |
| Q2-Simplex-Numerator | `q2-result.md` §4, Thm. 2 | Result | `RelativeArbitrage.Q2.simplex_numerator_identity` | `PROVED` | Judge `PASS`; squared rational identity `(R^2 sin alpha)^2 = 1 - 2/d` |
| Q2-SharedRay-Balance | `q2-result.md` §4, Thm. 2 | Result | `RelativeArbitrage.Q2.shared_ray_tangent_balance` | `PROVED` | Judge `PASS`; shared-ray tangent balance numerator |
| Q2-NonnegSum-Zero | `q2-result.md` §4, Thm. 2 | Result | `RelativeArbitrage.Q2.nonneg_sum_zero_all_zero` | `PROVED` | Judge `PASS`; nonnegative list sum-zero characterization |
| Q2-Tso-Curvature | `q2-result.md` §4, Thm. 2, Step 1 | Result | `RelativeArbitrage.Q2.curvature_tso_bound` | `PROVED` | Judge `PASS`; Tso curvature maximum inequality |
| Q2-Super-Tangent | `q2-result.md` §4, Thm. 2, Step 3 | Result | `RelativeArbitrage.Q2.supersolution_tangent_hessian` | `PROVED` | Judge `PASS`; supersolution tangent Hessian cancellation |
| Q2-Super-Center | `q2-result.md` §4, Thm. 2, Step 3 | Result | `RelativeArbitrage.Q2.supersolution_center_hessian` | `PROVED` | Judge `PASS`; leading second-order bound without `o(r^2)` |
| Q2-Direct-Containment | `q2-result.md` §4, Thm. 2, Step 2 | Result | `RelativeArbitrage.Q2.direct_ball_local_containment` | `PROVED` | Judge `PASS`; leading rational bound without `o(\|u - n\|^2)` |
| Q2-Direct-Speed | `q2-result.md` §4, Thm. 2, Step 2 | Result | `RelativeArbitrage.Q2.direct_ball_speed_lt_one` | `PROVED` | Judge `PASS`; all hypotheses `as printed` |
| Q2-Direct-Contradiction | `q2-result.md` §4, Thm. 2, Step 2 | Result | `RelativeArbitrage.Q2.direct_ball_optional_sampling_contradiction` | `PROVED` | Judge `PASS`; finite-index contradiction from bounded optional sampling |
| Q3-Sec6-SplitCancel | `q3-result.md` §3, item 3 | Result | `RelativeArbitrage.Q3.splitting_game_cancellation` | `PROVED` | Judge `PASS`; splitting-game `G_n` cancellation |
| Q3-Sec8-FRCorrection | `q3-result.md` §3, item 5 / §5 | Result | `RelativeArbitrage.Q3.fisher_rao_correction_sum_zero` | `PROVED` | Judge `PASS`; `d = 3` Fisher-Rao correction sum-zero |
| Q3-Sec10-TangentSum | `q3-result.md` §4 / §5 | Result | `RelativeArbitrage.Q3.section10_tangent_sum_zero` | `PROVED` | Judge `PASS`; Section 10 tangent coordinate sum-zero |
| Q3-Sec10-TangentOrth | `q3-result.md` §4 / §5 | Result | `RelativeArbitrage.Q3.section10_tangent_orthogonal_grad` | `PROVED` | Judge `PASS`; Section 10 tangent orthogonality to gradient |
| Q3-Sec10-DIdentity | `q3-result.md` §4 / §5 | Result | `RelativeArbitrage.Q3.section10_D_identity` | `PROVED` | Judge `PASS`; Section 10 `D_poly` algebraic identity |
| Q3-Sec10-BranchRatio | `q3-result.md` §4 / §5 | Result | `RelativeArbitrage.Q3.section10_branch_ratio_identity` | `PROVED` | Judge `PASS`; Section 10 cleared-denominator branch ratio |
| Q3-Sec10-Integrand | `q3-result.md` §4 / §5 | Result | `RelativeArbitrage.Q3.section10_integrand_identity` | `PROVED` | Judge `PASS`; Section 10 rational integrand identity |
| Q3-Sec16-NormBounds | `q3-result.md` §4 / §5 | Result | `RelativeArbitrage.Q3.section16_normalization_bounds` | `PROVED` | Judge `PASS`; Section 16 quadrature normalization bounds |
| Q3-Sec12-NearRaySchur | `q3-result.md` §4 / §5 | Result | `RelativeArbitrage.Q3.large_d_near_ray_schur` | `PROVED` | Judge `PASS`; large-`d` near-ray Schur complement bound |
| Q3-Sec12-AwayRayBound | `q3-result.md` §4 / §5 | Result | `RelativeArbitrage.Q3.large_d_away_from_ray_bound` | `PROVED` | Judge `PASS`; large-`d` away-from-ray barrier bound |
| Q4-Thm1-Scaling | `q4-result.md` §3, Thm. 1 | Result | `RelativeArbitrage.Q4.theorem1_long_only_scaling` | `PROVED` | Judge `PASS`; single-coordinate long-only scaling bound |
| Q4-Thm2-ValueId | `q4-result.md` §4, Thm. 2 | Result | `RelativeArbitrage.Q4.herfindahl_value_identity` | `PROVED` | Judge `PASS`; `d = 3` Herfindahl holdings value identity |
| Q4-Thm2-HoldingsNonneg | `q4-result.md` §4, Thm. 2 | Result | `RelativeArbitrage.Q4.herfindahl_holdings_nonneg` | `PROVED` | Judge `PASS`; `d = 3` Herfindahl holdings nonnegativity |
| Q4-Thm3-SupportExp | `q4-result.md` §4, Thm. 3 | Result | `RelativeArbitrage.Q4.theorem3_support_expansion` | `PROVED` | Judge `PASS`; weight-ceiling support expansion identity |
| Q4-Sec7-RecipCap | `q4-result.md` §4 / §6 | Result | `RelativeArbitrage.Q4.reciprocal_cap_radius_and_angle` | `PROVED` | Judge `PASS`; reciprocal-cap radius and cosine identities |
| Q4-Thm10-EigOpt | `q4-result.md` §5, Thm. 10 | Result | `RelativeArbitrage.Q4.eigenvalue_bound_optimization` | `PROVED` | Judge `PASS`; eigenvalue-ceiling optimization evaluation |
| Q4-Thm10-EigStrict | `q4-result.md` §5, Thm. 10 | Result | `RelativeArbitrage.Q4.eigenvalue_bound_strict` | `PROVED` | Judge `PASS`; strict horizon reduction under eigenvalue cap |
| Q4-Sec13-Telescope | `q4-result.md` §6 / Draft F §13 | Result | `RelativeArbitrage.Q4.finite_rebalancing_telescope` | `PROVED` | Judge `PASS`; discrete squared-distance telescoping identity |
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
| Q5-Clipping | `itkin-result.md` §3 / §6 | Result | `RelativeArbitrage.RankImpact.two_asset_clipping_optimality` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); `n = 2` clipping optimality |
| Q5-PairSum | `itkin-result.md` §3 / §6 | Result | `RelativeArbitrage.RankImpact.pair_sum_trace_identity` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); `n = 2` orthogonal-projector trace identity |
| Q5-DiscreteBook | `itkin-result.md` §5 / §6 | Result | `RelativeArbitrage.RankImpact.discrete_linear_book_identity` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); `n = 2` discrete linear-book identity |
| Q5-RoundTripM2 | `itkin-result.md` §5 / §6 | Result | `RelativeArbitrage.RankImpact.round_trip_M_squared_identity` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); round-trip `M^2` identity |
| Q5-MartingaleDrag | `itkin-result.md` §5 / §6 | Result | `RelativeArbitrage.RankImpact.martingale_financing_drag` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); martingale financing drag bound |
| Q5-CashSettlement | `itkin-result.md` §6, Thm. 7.1 | Result | `RelativeArbitrage.RankImpact.cash_settlement_identity` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); `n = 3` cash-settlement identity |
| Q5-OUFinancing | `itkin-result.md` §6, Thm. 7.1 | Result | `RelativeArbitrage.RankImpact.ou_financing_identity` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); `n = 3` OU financing identity |
| Q5-FreeSetSlope | `itkin-result.md` §6, Prop. 7.2 | Result | `RelativeArbitrage.RankImpact.free_set_slope_in_bounds` | `PROVED` | Judge `PASS-WITH-RECORD-FIX` (record fixed); free-set slope bounds |
| Q7-Alpha0-Envelope | `diversity-result.md` §3, Thm. 1 | Result | `RelativeArbitrage.DiversityClocks.alpha0_sigma_linear_envelope` | `PROVED` | Judge `PASS`; denominator-cleared `alpha = 0` envelope |
| Q7-SkewGrad-Ortho | `diversity-result.md` §4, Thm. 2 | Result | `RelativeArbitrage.DiversityClocks.level_set_tangent_sum_and_orthogonality` | `PROVED` | Judge `PASS`; three-coordinate skew-gradient tangency/orthogonality |
| Q7-GeomMean-Concavity | `diversity-result.md` §4, Thm. 2 | Result | `RelativeArbitrage.DiversityClocks.geom_mean_three_tangent_concavity` | `PROVED` | Judge `PASS`; geometric-mean sum-of-squares decomposition |
| Q7-GeomMean-Strict | `diversity-result.md` §4, Thm. 2 | Result | `RelativeArbitrage.DiversityClocks.geom_mean_three_tangent_strict` | `PROVED` | Judge `PASS`; strict concavity for `p <= 1/3` (`d >= 3`) |
| Q7-Popoviciu-Var | `diversity-result.md` §5, Thm. 3 | Result | `RelativeArbitrage.DiversityClocks.popoviciu_finite_variance_bound` | `PROVED` | Judge `PASS`; finite-support Popoviciu variance bound |
| Q7-OptSamp-Cancel | `diversity-result.md` §6, Thm. 4 | Result | `RelativeArbitrage.DiversityClocks.optional_sampling_linear_cancellation` | `PROVED` | Judge `PASS`; stopped-martingale linear diversity cancellation |
| Q7-Markov-Contra | `diversity-result.md` §6, Thm. 4 | Result | `RelativeArbitrage.DiversityClocks.markov_stopping_contradiction` | `PROVED` | Judge `PASS`; Markov stopping-duration contradiction |
| Q7-Herfindahl-Gap | `diversity-result.md` §6, Thm. 4 | Result | `RelativeArbitrage.DiversityClocks.herfindahl_universal_gap_certificate` | `PROVED` | Judge `PASS`; exact rational Herfindahl gap `c(2) >= 1/96` |
