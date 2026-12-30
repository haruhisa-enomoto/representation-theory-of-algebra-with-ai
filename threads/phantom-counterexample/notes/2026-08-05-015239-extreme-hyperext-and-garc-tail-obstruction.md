# Extreme hyper-Ext and the GARC tail obstruction

Date: 2026-08-05T01:52:39+09:00
Agent: codex

## Status and scope

The symmetric trivial extension `R=T(Gamma)` turns a derived object `E` on
the Krah surface into an ordinary module `X_E` with

```text
Ext_R^n(X_E,X_E)
 ~= direct-sum_m Hom_X(E,E tensor omega_X^m[n+3m]).          (1)
```

Because `R` is selfinjective, a nonprojective `X_E` has infinite projective
dimension and `Ext_R^{>0}(X_E,R)=0`.  Eventual vanishing of its self-Ext
would therefore refute numerical GARC and hence Auslander's Condition.

None of Mattoo's three explicit phantom strata has the required tail.
Extreme terms in the cohomology-sheaf hyper-Ext spectral sequence give
explicit nonzero self-extensions in infinitely many degrees.  The method
also closes every derived object whose two extremal cohomology sheaves have
positive rank.  This is a durable obstruction, not campaign completion.

## 1. The extreme hyper-Ext test

Let `E in D^b(coh X)` have nonzero cohomology precisely between degrees
`a` and `b`, and put `w=b-a`.  For a line bundle `L`, use

```text
E_2^{p,q}
 = direct-sum_r Ext_X^p(H^r(E),H^{r+q}(E) tensor L)
 => Hom_X^{p+q}(E,E tensor L).                              (2)
```

Since `X` is a smooth surface, the three corner terms

```text
Hom(H^b(E),H^a(E) tensor L),
Ext^1(H^a(E),H^b(E) tensor L),
Ext^2(H^a(E),H^b(E) tensor L)                              (3)
```

cannot support or receive a differential from page two onward.  They
therefore survive in derived Hom degrees `-w`, `w+1`, and `w+2`,
respectively.  Taking `L=omega_X^{-k}`, any nonzero group in derived degree
`d` gives through (1)

```text
Ext_R^{3k+d}(X_E,X_E) != 0.                                (4)
```

There is a broad consequence particular to the ten-point blow-up.  If the
bottom and top cohomology sheaves both have positive rank, Riemann--Roch and
`K_X^2=-1` give

```text
chi(H^a(E),H^b(E) tensor omega_X^{-k})
 = -(rank H^a(E) rank H^b(E))/2 k^2 + O(k).                (5)
```

The Euler characteristic is negative for all large `k`, so the middle group
in (3) is nonzero.  Hence every such object has infinitely many positive
self-returns over `R` and cannot witness numerical GARC by eventual
self-Ext vanishing.

## 2. Projected exceptional line bundles

Write

```text
A=O_X(-2F),       B=O_X(-F),       C_j=O_X(-D_j),
F_i=i^*O_X(E_i),  S_i=O_{E_i}(E_i)=O_{P^1}(-1).
```

Iterating Mattoo's projection triangles gives

```text
0 -> S_i -> M_i -> C_i direct-sum (direct-sum_{j!=i} C_j^2) -> 0,

0 -> M_i -> H^0(N_i) -> B^6 -> 0,
H^1(N_i)=B^38,

0 -> H^0(N_i) -> H^0(F_i) -> A^12 -> 0,
0 -> B^38 -> H^1(F_i) -> A^113 -> 0,
H^2(F_i)=A^114.                                           (6)
```

The mutation dimensions behind (6) are

```text
dim Ext^1(C_i,S_i)=1,       dim Ext^1(C_j,S_i)=2  (j!=i),
dim Ext^1(B,S_i)=6,         dim Ext^1(A,S_i)=12,
dim Ext^2(B,C_j)=2,         dim Ext^2(A,C_j)=5,
dim Ext^2(A,B)=3.
```

In particular `S_i` embeds in `H^0(F_i)`.  The bottom corner of (3) contains

```text
Hom(A^114,S_i tensor omega_X^{-k})
 ~= H^0(P^1,O_{P^1}(k-13))^114.
```

Consequently

```text
dim Hom_X^{-2}(F_i,F_i tensor omega_X^{-k}) >= 114(k-12),
Ext_R^{3k-2}(X_{F_i},X_{F_i}) != 0               for k>=13. (7)
```

Thus the exact infinite progression begins in degrees
`37,40,43,46,...`.  The displayed dimensions are lower bounds; the
cohomology filtrations and nonvanishing are exact.

## 3. Projected skyscrapers

For `G_x=i^* kappa(x)`, the same mutation calculation gives amplitude
`[-1,2]`,

```text
H^2(G_x)=A^60,
```

and a filtration of `H^{-1}(G_x)` beginning with the ideal sheaf `I_x` and
having successive line-bundle quotients among

```text
C_1,...,C_10,B,A.                                         (8)
```

Put `L_k=A tensor omega_X^{-k}`.  Negative plane degree gives
`H^2(L_k)=0` and `Ext^2(V,L_k)=0` for every line-bundle quotient `V` in
(8).  The ideal-sheaf sequence gives a surjection

```text
Ext^1(I_x,L_k) -> Ext^2(kappa(x),L_k) ~= C.
```

It propagates through the filtration, so the permanent `E_2^{1,3}` corner
has dimension at least `60`.  Therefore

```text
Hom_X^4(G_x,G_x tensor omega_X^{-k}) != 0,
Ext_R^{3k+4}(X_{G_x},X_{G_x}) != 0                 for k>=0. (9)
```

At `k=0`, this recovers Mattoo's exact 60-dimensional degree-four group.

## 4. The two-cohomology family

Let

```text
P=i^*(iota_* L),       C in |-nF|,       n>=3,
deg(L)=g(C)-1.
```

Mattoo proves

```text
iota_*L embeds into H^0(P),       H^1(P)=A^(3n).            (10)
```

The permanent `E_2^{2,1}` corner in (3) surjects, after Serre duality, onto

```text
H^0(C,L tensor O_X(2F+(k+1)K_X)|_C)^(3n).
```

Here `F^2=1`, `K_X.F=-3`, and `C=-nF`, so the extra degree on `C` is
`n(3k+1)`.  Riemann--Roch on `C` yields

```text
dim Hom_X^3(P,P tensor omega_X^{-k}) >= 3n^2(3k+1),
Ext_R^{3k+3}(X_P,X_P) != 0                       for k>=0.  (11)
```

At `k=0`, the lower bound is Mattoo's exact degree-three dimension `3n^2`.

## 5. Sources and remaining constructional boundary

Mattoo's surface and divisor conventions are at arXiv:2510.26107v1,
`Arxiv-10.29.25-Submission.tex` lines 101--104; the exceptional collection
and phantom are at lines 113--150; the projection complex used in (6) and
(8) is at lines 251--284; the internal Ext dimensions are at lines
354--362; the projected-skyscraper computation is at lines 364--406; and
the cohomology and self-Homs of (10) are at lines 727--750 and 795--824.
The Happel and orbit conventions underlying (1) are in
Chan--Darpö--Iyama--Marczinzik, arXiv:2012.11927v4,
`arxiv-source.tex` lines 497--520 and 1489--1497.

A future object over this same trivial extension must have rank zero at at
least one extremal cohomological degree and must satisfy, for all large `k`,

```text
Hom(H^b,H^a tensor omega^{-k})=0,
Ext^1(H^a,H^b tensor omega^{-k})=0,
Ext^2(H^a,H^b tensor omega^{-k})=0.                         (12)
```

The first plausible class is therefore a cone or projected torsion object
whose extremal rank-carrying mutation blocks cancel, ideally leaving
torsion sheaves on disjoint supports.  No explicit object currently passes
(12).  The calculation does not prove that `T(Gamma)` satisfies numerical
GARC; it only eliminates these modules and the positive-rank extreme class.

## Canonical implications

- Close all three explicit Mattoo families as numerical-GARC/Auslander-
  condition witnesses over the symmetric trivial extension.
- Use the corner test (3) before computing a full orbit self-Ext algebra.
- Exclude every derived object with positive-rank bottom and top cohomology
  sheaves by the quadratic Riemann--Roch obstruction (5).
- Reopen the anti-canonical compiler only with an object that passes all
  three eventual extreme orthogonality tests in (12).
