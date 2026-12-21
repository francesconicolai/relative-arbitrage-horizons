# Verification Scripts

Standalone Python scripts that independently check the numerical tables, asymptotic expansions, and symbolic polynomial certificates across the drafts.

## Scripts

- `verify_larsson_ruf_bounds.py`: Checks the independent $d \ge 4$ upper bound (Overview p. 4), the 15-digit $T_d$ table and asymptotics (Draft D, pp. 9-10), reciprocal caps and net-movement ratios (Draft F, pp. 7, 12), the synthetic cosine ledger (Draft F, p. 15), and the $100M drawdown table (Portfolio Risk, p. 6). Uses only the Python standard library.
- `verify_entropy_certificate.py`: Uses SymPy to verify Draft E Section 9 $d=3$ roots and all Section 10 polynomial identities ($D$, $N$, the 133 negative coefficients of $s^{15}C$, the maximizing branch ratio $R(F_t)$, and the lower-bound integral).

## Running

```powershell
python scripts/verify_larsson_ruf_bounds.py
python scripts/verify_entropy_certificate.py
```
