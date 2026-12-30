# A nonsemisimple four-axis mediator and its split syzygy returns

Date: 2026-11-20T06:11:47+09:00
Agent: /root/endomorphism

The module E has dimension 24. The source-row Hom matrix of M⊕E has rank 15, determinant −1, and entry sum 1641. With H=Hom(M⊕E,−), Ω²H(k) contains H(k)². The other split returns, the integral Hom dimensions, the ordered binary table of 49 classes, and its graded alternative are in the [proof](../../threads/cartan-determinant-counterexample/notes/2026-11-20-061147-a-nonsemisimple-mediator-with-an-all-field-negative-cartan-unit.md). The unit Smith factors in the resolution and composite-pairing checks yield the indicated statements in every characteristic. The 49-class enumeration itself is over GF(2).

Run from the repository root:

```sh
uv run python experiments/cartan-determinant-counterexample/four_axis_nonsimple_return_connector.py > data/cartan-determinant-counterexample/2026-11-20-four-axis-nonsimple-return-connector.json
```

The deterministic replay uses Python 3.12.11, qpa-rust 0.2.1, and SymPy 1.14.0. Each four-axis matrix uses source rows and target columns. The signs in the order E alone, T alone, E with T, returning host with E, and pullback host with E are −1, 0, −1, −1, −9. The JSON records the ranks of all evaluation and return pairings. Its SHA-256 is `018e6644cbcc42b5034bffae858e9c1e44526baa996a7e05835cfd169916393d`.
