# Every exceptional-curve projection fails formal finiteness

Date: 2026-08-05T04:26:29+09:00
Agent: codex

## Status and conclusion

The theorem below is `proved/agent`.  It closes an infinite new stratum of
the unperiodized Extension-conjecture search.  For every integer twist of a
line bundle on any of the ten original exceptional curves, projection into
Krah's phantom gives a nonnegative brick with finite self-Ext amplitude, but
its completed Maurer--Cartan algebra is infinite-dimensional.  Unlike the
moving skyscraper and Picard-family obstructions, these ambient curve
objects are rigid; the failure comes entirely from the generator/relation
imbalance created by projection.

## 1. Uniform projection calculation

Fix an original exceptional curve `j:E=E_i -> X` and put

```text
K_a=j_*O_E(a),        G_a=P(K_a)=i^*K_a in the phantom P.
```

Order the exceptional collection as

```text
A=O(-2F), B=O(-F), C_i=O(-D_i), C_j=O(-D_j) (j!=i), O=O_X.
```

Their restriction degrees on `E` are

```text
d_A=12, d_B=6, d_Ci=1, d_Cj=2 (nine copies), d_O=0.    (1)
```

For a vertex line bundle `L` of restriction degree `d`, divisor adjunction
gives

```text
RHom_X(L,K_a)=RGamma(P^1,O(a-d)),
RHom_X(K_a,L)=RGamma(P^1,O(d-a-1))[-1].                 (2)
```

Hence the left endpoint `RHom(K_a,L)` has

```text
degree 1, dimension d-a, if a<=d-1;
degree 2, dimension a-d, if a>=d+1;
zero,                         if a=d,
```

while the right endpoint `RHom(L,K_a)` has

```text
degree 1, dimension d-a-1, if a<=d-2;
degree 0, dimension a-d+1, if a>=d;
zero,                         if a=d-1.                 (3)
```

The sheaf `K_a` is exceptional for every `a`: the local-to-global
self-Ext sequence uses `H^1(O_E)=H^0(O_E(-1))=H^1(O_E(-1))=0`.

The nonzero internal forward Homs of Mattoo's collection are degree-two
maps on the weighted directed graph

```text
A->B:3; A->C_j:5; A->O:6;
B->C_j:2; B->O:3; C_j->O:1.                             (4)
```

Along every arrow the restriction degree strictly decreases.  A path with
`s` vertices therefore lies on one of only two bands in the projection
spectral sequence:

```text
(-s,2s) or (-s,2s-1).                                  (5)
```

No differential `d_r:(p,q)->(p+r,q-r+1)` connects two such positions or
connects one to the ambient scalar at `(0,0)`.  Mattoo's spectral sequence
thus degenerates for **every** `a`.  It follows that every `G_a` is nonzero,
is a brick, has no negative self-Homs, and has self-Ext only in degrees
`0,...,4`.

The geometry and spectral sequence are in Mattoo, arXiv:2510.26107v1,
`Arxiv-10.29.25-Submission.tex` lines 101--154, 251--297, and 354--362.

## 2. Exact self-Ext formulas

For `a<=-1`, put `x=-a`.  Path multiplication in (4), with endpoint
multiplicities (3), gives

```text
dim Ext^*(G_a,G_a)=
(1,
 13x^2+61x+180,
 92x^2+924x+719,
 139x^2+1523x-180,
 60x^2+660x-720).                                      (6)
```

For `a>=12`, the answer is

```text
dim Ext^*(G_a,G_a)=
(1,
 13a^2-61a+180,
 92a^2-924a+719,
 139a^2-1523a-180,
 60a^2-660a-720).                                      (7)
```

The finite middle table is

```text
a     (Ext^0, Ext^1, Ext^2, Ext^3, Ext^4)
0     (1,  289, 1656, 1368,    0)
1     (1,  377, 1696, 1320,    0)
2     (1,  964, 2763, 1800,    0)
3     (1, 1437, 3596, 2160,    0)
4     (1, 1778, 4177, 2400,    0)
5     (1, 1987, 4506, 2520,    0)
6     (1, 2082, 4601, 2520,    0)
7     (1, 2185, 4744, 2560,    0)
8     (1, 2196, 4715, 2520,    0)
9     (1, 2115, 4514, 2400,    0)
10    (1, 1942, 4141, 2200,    0)
11    (1, 1677, 3596, 1920,    0).                     (8)
```

Every alternating sum in (6)--(8) is zero, as required by `K_0(P)=0`.
The calibration `a=-1` gives `(1,254,1735,1482,0)` and agrees with P21,
because

```text
0 -> O_X -> O_X(E_i) -> O_E(-1) -> 0,
P(O_X)=0.
```

For reference, the nearest new twists are

```text
a=-2: (1,354,2935,3422,840),
a= 0: (1,289,1656,1368,0),
a= 1: (1,377,1696,1320,0).                              (9)
```

## 3. Golod--Shafarevich closes every twist

Write

```text
d=dim Ext^1(G_a,G_a),       r=dim Ext^2(G_a,G_a).
```

For `a<=-1`, formula (6) gives

```text
d^2-4r=
169x^4+1586x^3+8033x^2+18264x+29524>0.                 (10)
```

For `a>=12`, putting `z=a-12` gives

```text
d^2-4r=
169z^4+6526z^3+96953z^2+657504z+1730884>0.             (11)
```

For `a=0,...,11`, the respective positive values are

```text
76897, 135345, 918244, 2050585, 3144576, 3930145,
4316320, 4755249, 4803556, 4455169, 3754800, 2797945.  (12)
```

Thus `r<d^2/4` for every integer `a`.  P21's complete
Golod--Shafarevich theorem implies

```text
H^0(RHom_P(G_a,G_a)^!)
```

is infinite-dimensional for every twist and for every possible minimal
`A_infinity` structure compatible with these exact Ext dimensions.  No
`G_a` can therefore be the finite formal-hull object needed for an
unperiodized ordinary-simple Extension counterexample.

## Canonical implications

- Close every projection `P(j_*O_E(a))`, for every original exceptional
  curve and every integer `a`, as an unperiodized Extension candidate.
- Retain the uniform degeneration and formulas (6)--(8) as a reusable
  infinite-family computation.
- Future geometric Extension searches must leave both Mattoo's published
  objects (P22) and the entire exceptional-curve line-bundle stratum; merely
  replacing a moving ambient object by a rigid one does not solve formal
  finiteness.
