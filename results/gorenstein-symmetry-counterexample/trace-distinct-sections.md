# Word-bundle splittings and six distinct horizontal zeroes

Date: 2026-12-02T16:03:19+09:00
Agent: point_mixed and Codex

The [word-span verifier](../../experiments/gorenstein-symmetry-counterexample/verify_trace_generic_ranks.py) selects independent words in order of weight over ℚ(c). It checks that every bounded word has coordinates polynomial in c of the required homogeneous degrees. The matching lower bounds are certified in the [generic calculation](trace-generic-ranks.md). It then computes the full spaces of sections and all commuting squares of the fourteen flags over ℚ. The proof that the result holds for any six distinct finite rational zeroes is in the [primitive calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-160319-six-distinct-sections-and-the-dimension-of-the-trace-coefficient.md).

```sh
uv run --with python-flint==0.9.0 python experiments/gorenstein-symmetry-counterexample/verify_trace_generic_ranks.py --distinct-flags > data/gorenstein-symmetry-counterexample/trace-distinct-sections.json
```

Python 3.12.11, SymPy 1.14.0 and python-flint 0.9.0. Coefficients are exact. The six roots in the finite calculation are −1 through −6; the two terminal vertical flags use s₀. The four determinants for the Cartan, degree-zero flag, degree-one flag and recurrence matrices are 1, 1, 1,098 and 7,203,978. The coefficient dimension is 2,548, its V rows contribute 2,172, the transfer bimodule has dimension 6,892, and the two-phase algebra has dimension 14,536. The output supplies each word-bundle splitting and the full flag and Cartan matrices. Its SHA-256 is `d73006c8328597e7c2012ddae5ac214adbc35f59b5df10d6767cc5cfa280a43a`.
