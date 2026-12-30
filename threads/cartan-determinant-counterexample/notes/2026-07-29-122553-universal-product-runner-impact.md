# Runner impact of the universal cubic-child product bound

Date: 2026-07-29T12:25:53+09:00

Agent: codex, with exact cover replays by `e12_rank73` and
`e23_residual`

Status: verified-computationally for the exact `GF(2)`, rank-two,
global-dimension-at-most-five profile covers at algebra dimensions
`32` through `36`

## Screen and integration

Claim 52 now gives the unconditional profile constraint

```text
h4(0)+h4(1)<=h3(0)h3(1).                             (1)
```

The maintained implementation records (1) in
`RankTwoCubicQuarticContractionCertificate`, alongside the sharper
component bounds already returned by that certificate. Route 1 applies it
after the cubic-overlap dimension screen and before the specialized quartic,
all-degree, terminal, and solver stages. The test is constant-time integer
arithmetic.

## Exact cover replay

The deterministic analyzer is
[`universal_cubic_quartic_profile_impact.py`](../../../experiments/cartan-determinant-counterexample/universal_cubic_quartic_profile_impact.py).
For a completed census, run:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/universal_cubic_quartic_profile_impact.py \
  CENSUS.json \
  --results-dir PROFILE_RESULTS \
  --global-dimension-bound 5
```

The dimensions `32` through `35` use the certified local snapshot

```text
data/cartan-determinant-counterexample/
  cartan-hunt-gf2-r2-g5-d32-d35-20260729/
```

The dimension-`36` replay uses the complete census in the active stable
run:

```text
<local-path>
  cartan-determinant-counterexample/
  hunt-v2-gf2-r2-d2-100-g5-frontier-exact/dimension-36/
```

Python `3.12.11` performs exact integer comparisons and calls the maintained
claim-backed profile certificates. No algebra or module backend is involved.

| Algebra dimension | Profiles | Raw violations of (1) | Reach insertion | Old component closure in same call | Survive every old cheap structural screen |
|---:|---:|---:|---:|---:|---:|
| 32 | 27,507 | 8,384 | 7,583 | 4,034 | 110 |
| 33 | 1,798 | 496 | 241 | 114 | 14 |
| 34 | 42,123 | 13,623 | 8,245 | 3,744 | 19 |
| 35 | 18,167 | 5,018 | 4,147 | 2,322 | 49 |
| 36 | 202,271 | 56,315 | 44,735 | 20,446 | 761 |
| **Total** | **291,866** | **83,836** | **64,951** | **30,660** | **953** |

Thus 64,951 profiles, or `22.25%` of these complete covers, first close at
the existing cubic-to-quartic certificate call after adding (1). Of those,
30,660 already violate an older component cap computed in the same call.
The remaining pre-theorem downstream partition is:

| Old first downstream screen | Profiles |
|---|---:|
| opposite cubic line component | 5,331 |
| opposite cubic line saturation | 15,975 |
| three-by-two quartic capacity | 356 |
| all-degree line child | 6,546 |
| all-degree tensor saturation | 5,007 |
| backward tensor saturation | 123 |
| survives every cheap structural screen | 953 |

The 192 deep rows in the completed dimensions `32` through `35` used 415
solver calls, 304 exact cross-checks, and `4.838` recorded Route-1 seconds.
They produced no presentation/QPA entry. All 55 actual presentation/QPA
profiles in those four completed boxes satisfy (1). Scaling the observed
deep-row cost to the 761 dimension-`36` rows predicts only about 19 seconds
of saved Route-1 work, not a dominant end-to-end gain.

## Operational conclusion

The screen is mathematically universal, cheap, and worth maintaining. Its
measured wall-time effect on the current runner is modest because nearby
cheap structural screens already close almost every violation. It therefore
does not meet the documented threshold for interrupting the live stable
dimension-`36` production hunt. Main receives the tested screen now; the
stable checkout should receive it at the next natural stop.

## Canonical implications

- Record Claim 52's universal total in the maintained cubic-to-quartic
  certificate and Route-1 validator.
- Replace downstream tests whose old target is now logically preempted by
  the stronger screen.
- Do not stop or alter the active stable Screen hunt for this change alone.
