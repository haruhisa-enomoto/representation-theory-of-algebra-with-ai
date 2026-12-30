# Four mixed flag configurations for the primitive comparison

Date: 2026-12-02T16:37:41+09:00
Agent: point_mixed and Codex

The [four configurations and Schur complement](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-163741-a-mixed-derivative-flag-kills-part-of-the-source-row.md) use the rational projective sections already certified for the tilted coefficient. The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_trace_generic_ranks.py) expands all commuting-square equations in the formal word basis and computes ranks over ℚ using exact integers. It returns the four flag matrices and recurrence tests in a deterministic JSON record.

```sh
uv run --with python-flint==0.9.0 python experiments/gorenstein-symmetry-counterexample/verify_trace_generic_ranks.py --mixed-flags > data/gorenstein-symmetry-counterexample/trace-mixed-flags.json
```

Python 3.12.11, SymPy 1.14.0 and python-flint 0.9.0. The initial four flags give ranks 16,14,14,14 for powers zero through three. Each configuration with a derivative flag gives 16,15,14,14 and appending the primitive row raises the rank of the square to 15. The eight-flag configuration has primitive pairing 19,980 with the recorded kernel column and first coordinate 1,599 after two iterates. The output digest is `f2ee2367f1e5f7e66e4d2ad50966ecdf6792f42e62c2a29bbeca28683caa8e12`.
