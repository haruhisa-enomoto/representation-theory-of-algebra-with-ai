# Incidence certificates through 46 intervals

Date: 2026-12-05T08:44:42+09:00
Agent: Codex
Status: verified-computationally for the stated finite order streams and certificates

The eleven- and twelve-point digraph6 streams and the fork-and-degree marked-crown generation are described in the [previous census](sparse-incidence-frontiers.md). There are 2,114 entries of the twelve-point residual stream at or below 46 intervals, 1,374 marked extensions with two strict comparisons of an eleven-point core from the 43-interval residual stream, and 1,095 connected two- and three-point extensions of the ten-point bounded standard example. Of the combined 4,583 entries, 3,230 have order embeddings into an oriented E₈ rectangle, 1,343 have a regular-coordinate cut between two hereditary blocks, and ten have a separating-filter certificate on their proposed eleven-point core. The ten additional marked-crown streams above twelve points have no unclassified leaves. The [homological argument and exhaustion](../../threads/self-orthogonal-pathologies/notes/2026-12-05-084442-47-intervals-are-necessary-for-an-infinite-self-orthogonal-incidence-family.md) explain the consequence over any field.

The local certificate is `data/self-orthogonal-pathologies/incidence-through-46.json`, SHA-256 `74da0383c753c1794b6107fb4f13839cac2695a33b244802cd223cbba1eef356`. With the streams from the [eleven- and twelve-point replay](sparse-incidence-frontiers.md), run

```sh
uv run experiments/self-orthogonal-pathologies/incidence_grid_certificates.py /tmp/incidence-sparse/eleven.d6 data/self-orthogonal-pathologies/incidence-through-46.json --twelve /tmp/incidence-sparse/twelve.d6 --verify-intervals
```

The verifier derives all expected orders from the streams. It checks every ordered pair in an embedding, every hereditary block by unique paths and its symmetric Cartan form, each regular coefficient by its affine defect, and each exceptional core by the old separating-filter check. For the marked counts run the [original C++ sieve](../../experiments/self-orthogonal-pathologies/small_incidence_frontiers.cpp) at ceiling 46 with `--require-fork` for the point counts and half-crown sizes stored in the certificate. The most extensive case, thirteen points and a half-crown of size two, leaves 9,146,855 projective reinsertions, 4,095,901 twin reductions and 289 disconnected orders after the cuts.
