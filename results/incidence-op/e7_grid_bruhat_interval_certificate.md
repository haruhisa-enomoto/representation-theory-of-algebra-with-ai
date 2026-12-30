# E7 Bruhat interval for the asymmetric grid deletion

Date: 2026-07-12T14:13:58+09:00

Command: `bash tools/uv-run python experiments/incidence-op/e7_grid_bruhat_interval_certificate.py`

The seven-point incidence Tits Gram has determinant two. Exact root
enumeration, with coordinate bounds certified from its inverse Gram
matrix, gives `126` E7 roots. The `47`
nonnegative roots are biclosed and are exactly the inversion set of
the reduced word

```text
34565723465723465172346517234651723465723465726
```

Exact subword-property enumeration gives
`1,059,840` elements in the principal Bruhat interval. Its
Coxeter-length histogram is

`[1, 7, 27, 77, 182, 378, 713, 1247, 2051, 3205, 4794, 6902, 9604, 12956, 16984, 21673, 26958, 32717, 38769, 44879, 50770, 56140, 60685, 64126, 66234, 66851, 65907, 63430, 59546, 54471, 48495, 41957, 35214, 28610, 22446, 16955, 12287, 8506, 5596, 3476, 2022, 1090, 537, 237, 91, 29, 7, 1]`.

This is coefficientwise the reverse of the independently computed
selected-object quotient profile. Thus

```text
R_Q(A;q) = sum_{u <= w} q^(47-length(u))
```

for this fixed specimen. This is an aggregate Bruhat certificate, not
a statewise trace/sorting identification and not a proof for the full
incidence class.
