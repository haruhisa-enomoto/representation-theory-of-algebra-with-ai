# The sharp summand bound on incidence orders through 43 intervals

Date: 2026-12-05T11:10:51+09:00

Status: verified-computationally for the finite order and filter tests specified here.

Use the 1,688-order eleven-point digraph6 stream of the [sparse incidence census](sparse-incidence-frontiers.md). Exactly 134 of those orders have 43 intervals. Of these, 112 carry separating-filter certificates, 16 satisfy the four-coatom test, two contain the ten-point standard order, and four are the two explicit four-star gluings and their opposites. The program validates each point map and tests every proper old pair of upsets and downsets giving a one-new-point extension of the standard order with exactly three strict new comparisons. The twelve labelled source or sink cases and the eight labelled chain cases exhaust that last test. The [summand-bound proof](../../threads/self-orthogonal-pathologies/notes/2026-12-05-111051-44-intervals-are-necessary-for-an-oversized-self-orthogonal-incidence-family.md) treats both four-star shapes, the standard-order extensions and the reductions to this finite list.

```sh
uv run experiments/self-orthogonal-pathologies/incidence_grid_certificates.py /tmp/incidence-sparse/eleven.d6 data/self-orthogonal-pathologies/oversized-incidence-through-43.json --verify-oversized-43
```

Use `--build-oversized-43` in place of the verification flag to produce a new certificate, using the repository's Z3 installation for filter selection. The resulting filters can differ while certifying the same finite result. [Verifier and generator](../../experiments/self-orthogonal-pathologies/incidence_grid_certificates.py)
