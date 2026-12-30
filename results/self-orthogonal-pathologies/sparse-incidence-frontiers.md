# Sparse incidence orders through 44 intervals

Date: 2026-12-05T07:30:05+09:00
Agent: Codex
Status: verified-computationally for the finite streams, filter systems and order embeddings stated here

The [mathematical proof](../../threads/self-orthogonal-pathologies/notes/2026-12-05-073005-43-intervals-for-oversized-incidence-families-and-45-for-infinite-ones.md) applies these finite checks over every field. The complete twelve-point stream from nauty 2.9.3 contains **1,104,891,746** unlabelled orders. It leaves **302,205** candidates for an inclusion-minimal noncorner. The smallest interval count among these is **44**, attained by **106** orders. All 106 embed in a product of two 2-by-4 rectangles with reoriented paths. Separately **53** connected extensions of a fixed labelled ten-point bounded standard example by two further labelled, linearly ordered outside indices fit the same interval budget, and they all have verified product embeddings. Each embedding is checked on every ordered pair, including incomparabilities.

Among the eleven-point residuals of cost at most 42, **130** have certified separating-filter systems with no Kleiner critical full subposet and **10** satisfy the four-coatom criterion. The costs are four orders at 40, 46 at 41, and 90 at 42. Marked-crown generation at ceiling 45 checks all crown half-sizes 2 through 5 and all sizes 13 through 16 after the fork-and-degree cuts. There are no undecided leaves. The JSON includes each count, the complete twelve-point residual interval histogram and all embeddings and filters used here.

Use the [C++ order sieve](../../experiments/self-orthogonal-pathologies/small_incidence_frontiers.cpp) and [certificate program](../../experiments/self-orthogonal-pathologies/incidence_grid_certificates.py). With `genposetg` on the path, the following commands regenerate geometric certificates and counts. The optional `--replay` argument verifies and reuses filters from an existing output, omitting their SAT search.

```sh
mkdir -p /tmp/incidence-sparse
g++ -std=c++20 -O3 experiments/self-orthogonal-pathologies/small_incidence_frontiers.cpp -o /tmp/incidence-sparse/sieve
genposetg 11 o q | /tmp/incidence-sparse/sieve --scan /tmp/incidence-sparse/eleven.d6
genposetg 12 o q | /tmp/incidence-sparse/sieve --scan /tmp/incidence-sparse/twelve.d6
for n in 13 14 15 16; do
  for h in 2 3 4 5; do
    /tmp/incidence-sparse/sieve "$n" 45 "$h" --require-fork >"/tmp/incidence-sparse/cert-$n-45-$h.json"
  done
done
uv run python experiments/self-orthogonal-pathologies/incidence_grid_certificates.py /tmp/incidence-sparse/eleven.d6 data/self-orthogonal-pathologies/incidence-through-44.json --twelve /tmp/incidence-sparse/twelve.d6 --marked-directory /tmp/incidence-sparse
```

SHA-256 of the twelve-point residual stream is f1fcadf7fe3756bff1e794f3e87ad5b8b17e07a8cf72d6b91b81b10979e9c334. The arithmetic in the marked and embedding checks uses only integer bit masks. The local certificate `data/self-orthogonal-pathologies/incidence-through-44.json` has SHA-256 bf548df2324d629d0b83a47170176faa237f3b5cf784980e343f19cd0ec94fe5. Alternative verified filter selections can change the bytes. [Earlier eleven-point census](eleven-point-incidence-frontiers.md) · [Nauty and Traces](https://pallini.di.uniroma1.it/)
