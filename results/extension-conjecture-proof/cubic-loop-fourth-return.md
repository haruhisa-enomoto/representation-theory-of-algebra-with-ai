# A cubic-zero loop with its first later return in degree four

The fixed 12-dimensional algebra

```text
A=kQ/(x^2-ab, xa-at, bx+tb, ba-t^2, t^3),
x:p->p, t:f->f, a:p->f, b:f->p,
```

has `x^2!=0`, `x^3=0`, and a four-periodic marked simple `S_p`.
Its self-Ext dimensions are `1,1,1,0` repeated. Thus degree four is
necessary in the cubic-loop third-or-fourth-return theorem.

The [proof note](../../threads/extension-conjecture-proof/notes/2026-09-05-095910-cubic-loop-forces-third-or-fourth-self-extension.md)
gives a basis and explicit exact four-periodic resolution over every field
of characteristic different from two. The broader finite-return theorem
is stated in characteristic zero.

## Reproduction

```bash
uv run python experiments/extension-conjecture-proof/verify_cubic_loop_fourth_return.py --output data/extension-conjecture-proof/cubic-loop-fourth-return.json
```

- Engine: QPA Rust port, qpa-rust 0.1.0, through Python bindings.
- Exact computed fields: `Q` and `GF(5)`.
- Modules: right modules; products traverse paths left to right.
- Output: `data/extension-conjecture-proof/cubic-loop-fourth-return.json`.
- Algebra dimension: 12; loop nilpotency index: 3.
- Projective top vectors in degrees zero through four:
  `(1,0), (1,1), (1,1), (0,1), (1,0)`.
- Syzygy dimension vectors in orders one through four:
  `(2,3), (4,3), (2,3), (1,0)`.
- The fourth syzygy is the one-dimensional simple at `p`.

This is a fixed-presentation verification, with no search. The finite
calculation certifies the stated prefix and the fourth-syzygy identification;
periodicity then follows mathematically. No QPA engine changes were needed.
