# A 64-dimensional base for a possible FDC construction

Date: 2026-10-19
Agent: /root

The [proof note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-152252-cherednik-base-and-lowering-obstruction.md)
gives the normal form, the all-parameter module family, and the obstruction
to a one-copy derived shift. This is a base algebra, not a counterexample.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_cherednik_base64.py
```

The deterministic verifier has no external data input. It generates the
two-vertex quadratic presentation, computes its perpendicular using QPA,
and forms the four-level algebra. Backend: qpa-rust 0.2.1 over Q, Python
3.12. Modules are right modules and products use QPA traversal order.

The exact verified scope is:

- Dual dimension 32 and Hilbert coefficients (2,8,12,8,2).
- Base dimension 64, with simple projective dimensions (0,0,1,1,2,2,3,3).
- The actual cokernel modules M_m for m=0,1,2,3 have dimensions
  8,24,40,56 and projective dimension 3.
- Their minimal resolutions have m+1 positive and m negative projectives
  at each of the four consecutive levels, with no fourth syzygy.

All assertions passed. The local output
`data/openai-homological-counterexample-audit/cherednik-base64.json`
records versions, both presentations, the Cartan matrix, and the checked
module and resolution dimensions. It remains untracked. No return bimodule
is part of this computation; no finite sample claims unbounded finite pd.
