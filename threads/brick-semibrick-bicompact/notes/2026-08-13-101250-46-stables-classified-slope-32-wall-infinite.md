# The `(4,6)`-stables over `A_5` classified: the slope-3/2 wall is infinite

Date: 2026-08-13T10:12:50+09:00
Agent: claude (Fable 5)

## Result

This decides the gate left open in the edge-isolation note: `(4,6)`-stables
over `A_5 = k(1 -> 2, loop a)/(a^5)` exist, are completely classified, and
form infinite families over every infinite field.  The slope-3/2 wall is
**not** `Filt(B_3)`-finite; the first candidate finite flat edge dies in the
strong sense predicted by the isolation criterion.

**Theorem.**  Over any field `k`, the `theta_{3/2}`-stable modules of class
`(4,6)` over `A_5` (with `theta = 3 d_1 - 2 d_2`) are exactly the pairs
`(Z, V)` with `Z = J_5 + J_1` and `V` a 4-dimensional subspace satisfying

1. `V + ker a = Z` (a direct sum: `V intersect ker a = 0`), and
2. `(V intersect ker a^2) intersect aZ = 0`.

In the canonical chart these form the open locus `q_4 != 0` of an
8-parameter affine chart, and the explicit family

```text
M_t := (J_5 + J_1, V_t),   V_t = span(e_1, e_2, e_3 + t e_5, e_4 + f)
```

consists of pairwise non-isomorphic stables, one for each `t in k`.

## Proof

*Block types.*  A stable `(Z,V)` has `b` injective (else `(ker b, 0)` is a
`theta`-positive sub) and `V intersect soc Z = 0` (the `z' = 1` condition
below), so `4 + #blocks <= 6`, leaving `J_5 + J_1`, `J_4 + J_2`,
`J_3 + J_3`.  For the latter two, `dim End_R(Z) = 10, 12` respectively
(blockwise `min`-sums), and the restriction map
`End_R(Z) -> Hom(V, Z/V)`, `phi |-> (v |-> phi(v) mod V)` has kernel
`End_A(Z,V)` and target of dimension `4 * 2 = 8`, so
`dim End_A >= 10 - 8 = 2`: no bricks, hence no stables.  Only `Z = J_5 + J_1`
survives (`dim End_R = 8`).

*Submodule lattice of `Z = J_5 + J_1`.*  Basis `e_1..e_5`
(`a e_i = e_{i+1}`, `e_5 |-> 0`) and `f` (`a f = 0`).  The `R`-submodules
are, by dimension: lines in `soc = span(e_5, f)`; dim 2: cyclic
`span(e_4 + beta f, e_5)` and `soc`; dim 3: cyclic
`J_3^alpha = span(e_3 + alpha f, e_4, e_5)` and `ker a^2`; dim 4: cyclic
`J_4^alpha = span(e_2 + alpha f, e_3, e_4, e_5)` and `ker a^3`; dim 5:
cyclic `J_5^alpha = R(e_1 + alpha f)` and `ker a^4`.  (No `J_2 + J_2` in
dim 4: height-2 elements of `ker a^2` all have `a`-image in `k e_5`.)

*Stability inequalities.*  For a submodule with `U_2 = Z'` of dimension
`z'`, the maximal `U_1` is `b^{-1}(V intersect Z')`, and
`3 s_1 - 2 z' < 0` for all proper nonzero pairs unwinds to
`dim(V intersect Z') <= floor((2 z' - 1)/3)`: `0` at `z' = 1`, `1` at
`z' = 2, 3`, `2` at `z' = 4`, `3` at `z' = 5`.

*The chart.*  Condition `V intersect ker a = 0` forces `V + ker a = Z`
(dimensions), so `V` projects isomorphically onto `Z / ker a` and has a
unique basis `v_i = e_i + p_i e_5 + q_i f`, `i = 1..4`.  Then

- `V intersect ker a^{h+1} = span(v_{4-h+1}, ..., v_4)` has dimension
  exactly `h` for `h = 1, 2, 3` — the kernel-filtration bounds hold with
  equality automatically;
- `V intersect J_3^alpha` is the kernel of the functional
  `(q_3 - alpha, q_4)` on `span(v_3, v_4)`: dimension `<= 1` for all
  `alpha` iff `q_4 != 0`;
- `V intersect J_4^alpha` and `V intersect J_5^alpha` are kernels of
  `(q_2 - alpha, q_3, q_4)` and `(q_1 - alpha, q_2, q_3, q_4)`, nonzero
  for every `alpha` once `q_4 != 0`.

Generation of `Z` by `V` is also automatic: the maximal submodules are
`J_5^alpha` and `ker a^4`, and `V` lies in neither (its intersections have
dimension 3 < 4).  So stability holds iff `q_4 != 0`, which is condition 2
(`V intersect ker a^2 = k v_4`, and `v_4 = e_4 + p_4 e_5 + q_4 f in aZ =
span(e_2..e_5)` iff `q_4 = 0`).

*Rigidity of the family.*  Suppose `phi in Aut_R(Z)` maps `V_s` to `V_t`.
Write `phi(e_1) = c_0 e_1 + ... + c_4 e_5 + beta f`, `phi(f) = gamma e_5 +
delta f`; membership in `V_t` reads "`e_5`-component `= t *`
`e_3`-component and `f`-component `= e_4`-component".  Applying this to
`phi(e_2)` gives `c_2 = 0`; to `phi(e_3 + s e_5)` gives `c_1 = 0` and
`(c_2 + s c_0) = t c_0`, hence `s = t` (`c_0` is a unit).  So
`M_s ~= M_t` iff `s = t`, over any field.

## Machine certificates

`experiments/brick-semibrick-bicompact/a5-46-stables-family-python-qpa.py`
(GF(7), seconds): for `t = 0,1,2,3`: `End(M_t) = 1`, no `theta_{3/2}`
violations among all submodule classes, `Hom(B_3, M_t) = 0 =
Hom(M_t, B_3)`, `Ext^1(M_t, M_t) = 2`, and all twelve pairwise Hom spaces
vanish.  Control (`q_4 = 0`, `V = span(e_1..e_4)`): `End = 3`, violations
`(2,3), (3,4), (4,5)`, two-way Hom with `B_3` — the semistable
`B_3`-tube behavior seen in the earlier probes.

## Consequences for the flat-edge program

- The slope-3/2 wall over `A_5` has infinitely many simples over every
  infinite field (and `(4,6)`-stables exist over every field, e.g. `M_0`
  over `F_2`).  This is the non-isolation prediction
  (`dim End_R(J_5 + J_1) = 8 < 9`) realized by explicit stables.
- **Kill lemma.**  In a torsion pair `(T(M), F)` the torsion-free class is
  `F = {Y : Hom(M, Y) = 0}`, so `F`-membership is Zariski-open under
  fixed-`Z` Grassmann deformations (Hom-vanishing is open), as are
  stability and non-isomorphy to finitely many given modules.  Hence if
  `F` contains one stable of a non-isolated type
  (`dim End_R(Z) < v(z-v) + 1`), it contains infinitely many stables of
  that slope over any infinite field, and claim 75 forbids `F` from being
  cocompact.  Every `(4,6)`-stable is of non-isolated type, so:
  *a bicompact entangled pair with flat edge slope 3/2 over `A_5` may
  contain no `(4,6)`-stable in `F` at all.*
- The surviving trace `F intersect W_{3/2}` is therefore confined to
  `Filt` of `B_3` plus stables of Grassmann-isolated types in classes
  `(2m, 3m)`, `m >= 3`.  At `(6,9)` the blockwise count gives exactly one
  isolated type, `J_5 + J_3 + J_1` (`dim End_R = 19 = 6*3 + 1`); type
  `J_5 + J_4` (`dim End_R = 17`) is non-isolated and all other partitions
  exceed 19 (no bricks).  The next gate: do `(6,9)`-stables of type
  `J_5 + J_3 + J_1` exist, and can an entangled `F` keep its edge on
  isolated stables only?

## Canonical implications

- Claim 80: the classification theorem, the `M_t` family, the infinitude
  of the slope-3/2 wall over `A_5`, and the kill lemma (non-isolated
  stable in `F` of a bicompact pair is impossible over infinite fields).
