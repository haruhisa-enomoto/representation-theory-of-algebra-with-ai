# Two-root contact antimatroid spectrum

Date: `2026-07-14T15:43:26+09:00`

Command:

```text
uv run python experiments/op-invariance/c5_two_root_contact_antimatroid_spectrum.py
```

This exact finite check fixes the mandatory bases

```text
empty, P, R, PR, Pq, Rq, PRq
```

requires every `q`-containing feasible base to contain `P` or `R`, and exhausts all accessible union-closed families on `{P,R,q,a,d}`.  It is a safe abstract-antimatroid over-approximation; actual AR morphology imposes additional filters.

There are `1093` models and `102` distinct q-free families.  For `delta_contact=K_<q+1/6`, the complete model spectrum is:

| delta_contact | models |
|---:|---:|
| 0 | 91 |
| 1/6 | 230 |
| 1/2 | 26 |
| 2/3 | 262 |
| 5/6 | 292 |
| 1 | 167 |
| 7/6 | 25 |

The contact defect depends only on the q-free feasible family: no q-free family occurs with two different deltas.  If that family remains exactly `empty,P,R,PR`, all 63 upper-chart completions have `delta_contact=0`.

The only inclusion-minimal nonzero q-free changes are the collective bases `PRa` and `PRd`, with both singleton root faces absent.  Each has `delta_contact=1/6`.  These are precisely the abstract collective activation rows where a root-by-activation product differential lacks both faces.

After imposing the actual rootedness necessity that every nonempty q-free good base contain `P` or `R`, 63 q-free families remain.  Their delta spectrum is nonnegative and omits `1/2`; this is a finite control, not an actual-AR realization theorem.
