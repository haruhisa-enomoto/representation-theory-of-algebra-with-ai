# Infinite self-orthogonal families require at least 49 intervals

The machine certificates for the two additional ceilings are `data/self-orthogonal-pathologies/incidence-through-47.json` and `data/self-orthogonal-pathologies/incidence-through-48.json`. The eleven- and twelve-point digraph6 inputs are the streams in the [earlier census](sparse-incidence-frontiers.md). The supplementary canonical thirteen-point stream consists of 546 orders, obtained from 655,618 labelled orders as follows. The four thirteen-point runs are needed for the canonical stream. The other size/crown pairs are listed in the certificates and have no residuals. Run each listed pair with its indicated budget to reproduce its counts.

```bash
c++ -O3 -std=c++20 experiments/self-orthogonal-pathologies/small_incidence_frontiers.cpp -o /tmp/incidence-sparse/marked
for h in 2 3 4 5; do
  /tmp/incidence-sparse/marked 13 48 "$h" --require-fork "/tmp/incidence-sparse/order-$h.d6" > "/tmp/incidence-sparse/count-13-48-$h.json"
done
cat /tmp/incidence-sparse/order-{2,3,4,5}.d6 | nauty-labelg -q | LC_ALL=C sort -u > /tmp/incidence-sparse/large.d6
uv run experiments/self-orthogonal-pathologies/incidence_grid_certificates.py /tmp/incidence-sparse/eleven.d6 data/self-orthogonal-pathologies/incidence-through-47.json --twelve /tmp/incidence-sparse/twelve.d6 --verify-intervals
uv run experiments/self-orthogonal-pathologies/incidence_grid_certificates.py /tmp/incidence-sparse/eleven.d6 data/self-orthogonal-pathologies/incidence-through-48.json --twelve /tmp/incidence-sparse/twelve.d6 --large-residuals /tmp/incidence-sparse/large.d6 --verify-intervals
```

The verifier enumerates the required core extensions, including old cores that need a separating-filter certificate, checks exact equality with the supplied set of orders, and validates every displayed point map, cut, exchange, and Dynkin or Euclidean form on integer matrices. It also checks the list of crown sizes and budgets against the incidence and vertex-degree bounds. Replay returned **11,109** and **34,919** certificates respectively. No statistical sampling enters the finite computation.
