# Extension marked-corner smoothness boundary

Date: 2026-08-05T03:20:17+09:00
Agent: codex

## Status and conclusion

The statements below are `proved/agent`.  They sharpen the remaining
ordinary-simple realization problem for Mattoo's projected exceptional line
bundle

```text
F_i=i^*O(E_i),             R_i=RHom_P(F_i,F_i).
```

The proper positive augmented `A_infinity` algebra `R_i` is not
homologically smooth, and its Koszul dual `R_i^!` has infinite-dimensional
total cohomology.  This does **not** kill the Extension route: its degree-zero
completed Maurer--Cartan algebra could still be finite-dimensional, with the
necessary infinitude confined to negative degrees.  Computing that degree-
zero algebra, followed by an ordinary idempotent lift, is now the precise
remaining gate.

## 1. The marked corner is augmented but not smooth

Mattoo proves

```text
Hom_P(F_i,F_i[n])=0 for n<0,       End_P(F_i)=C,
dim Ext_P^1(F_i,F_i)>=21,
```

with finite total self-Ext.  Hence the minimal strictly unital
`A_infinity` model of `R_i` has `R_i^0=C`, no negative degrees, and its
positive-degree part is an `A_infinity` ideal.  It has a genuine augmentation
`R_i -> C`.

Suppose that `R_i` were smooth.  It is proper because `P` is proper.
Derived Morita theory gives a fully faithful functor

```text
Phi: per(R_i) -> P,          image(Phi)=thick(F_i).         (1)
```

Smoothness makes every finite-total-dimensional `R_i`-module perfect.  For
every `Y in P`, `RHom_P(F_i,Y)` is finite-total-dimensional, so the usual
right adjoint to (1) restricts to `per(R_i)`.  Serre functors then give a left
adjoint as well.  Thus `thick(F_i)` would be admissible in `P`, and (1) would
induce a split injection

```text
K_0(per R_i) -> K_0(P)=0.                                  (2)
```

On the other hand, extension of scalars along the augmentation is an exact
functor `per(R_i)->per(C)` sending `[R_i]` to `[C]=1`.  Therefore
`K_0(per R_i)` is nonzero, contradicting (2).  Consequently

```text
R_i is not homologically smooth.                           (3)
```

The implication smooth `=>` finite-dimensional modules are perfect is
recorded in Plogmann, arXiv:2603.03122v2, `main.tex` lines 1204--1217.
Raedschelders--Stevenson give an independent corroboration: a smooth proper
one-sided dg algebra with `H^0=C` is quasi-isomorphic to `C`, which is already
impossible here because `Ext^1` is nonzero
(arXiv:1903.02849v4, source lines 1561--1577).

## 2. The Koszul dual is necessarily nonproper

Let

```text
R_i^! = RHom_(R_i)(C,C).                                   (4)
```

If (4) had finite-dimensional total cohomology, the minimal semifree
resolution of the augmentation module `C` would have finitely many cells:
after applying `Hom_(R_i)(-,C)`, minimality makes the differential zero, so
the cells are counted by the cohomology of (4).  Hence `C` would be perfect
over `R_i`.

Every finite-dimensional minimal `A_infinity` module over the positive local
algebra `R_i` has a finite filtration whose factors are shifts of `C`.
It would follow that every finite-total-dimensional `R_i`-module is perfect.
Plogmann's Hfd-closed characterization would then make `R_i` smooth,
contradicting (3).  Thus

```text
dim_C H^*(R_i^!)=infinity.                                 (5)
```

The relevant Koszul-duality statements and the equivalence between
smoothness and Hfd-closedness in this setting are in Plogmann,
arXiv:2603.03122v2, `main.tex` lines 1160--1197 and 1237--1271.

## 3. Full generator versus marked corner

Let

```text
Q=direct-sum_(j=1)^13 i^*L_j,       B=RHom_P(Q,Q).
```

Mattoo proves that `Q` is a strong generator with no negative self-Homs
(arXiv:2510.26107v1, source lines 311--348).  Thus `B` is smooth and proper.
Nevertheless, `B` has no unital dg or `A_infinity` augmentation to a nonzero
finite-dimensional semisimple algebra `S`.  Such an augmentation would give

```text
per(B) -> per(S),          [B] |-> [S].                    (6)
```

But `per(B)~=P`, so `K_0(per B)=0`, whereas `[S]!=0` in `K_0(per S)`.
Equation (6) is impossible.  In particular, the abstract quotient
`H^0(B)->H^0(B)/rad` need not lift through the higher operations.

There is therefore an exact dichotomy:

```text
full B:     smooth and proper, but no semisimple augmentation;
corner R_i: proper and augmented, but not smooth.          (7)
```

Ambient smoothness cannot be transferred to the marked corner.  This is the
precise flaw in the tempting finite-Koszul-dual argument.

## 4. What remains open

Booth identifies `H^0(R_i^!)` with the completed noncommutative
Maurer--Cartan/deformation algebra and gives the forward derived-quotient
Koszul-duality construction in arXiv:2009.01590v2, `part1.tex` lines
675--684, 771--784, and 1570--1603; see also arXiv:1810.10060v3,
`dqdefm.tex` lines 789--821 and 923--930.

Equation (5) does not imply that this `H^0` is infinite-dimensional.  An
ordinary derived quotient may have finite local `H^0` and an infinite
negative tail.  Kalck--Yang's five-dimensional example has derived quotient
`C[t]`, `|t|=-1`, with finite-dimensional Koszul dual `C direct-sum C[2]`
(arXiv:1803.08192v1, source lines 430--444 and 1131--1144), demonstrating
exactly this phenomenon.

Nor does the known 21-dimensional subspace of `Ext^1(F_i,F_i)` provide an
unobstructed formal direction.  It is only an additive spectral-sequence
term; neither its Yoneda squares nor the higher `A_infinity` products have
been computed.  Even the quadratic obstruction may have zero locus only at
the origin.  The next useful calculation is therefore the actual Kuranishi
map/minimal-model products determining `H^0(R_i^!)`, not another dimension
count.

## Canonical implications

- Record `R_i` as a proper augmented nonsmooth marked corner and `R_i^!` as
  nonproper.
- Do not infer that the completed Maurer--Cartan algebra is infinite from
  total nonproperness.
- Do not infer an unobstructed deformation from `dim Ext^1>=21` without
  product data.
- Retain the finite-`H^0` and ordinary idempotent-lift problem as the exact
  Extension-conjecture frontier.
