# Twisted and repetitive folding obstructions for the Krah object

Date: 2026-08-05T00:12:32+09:00
Agent: codex

## Status and scope

This note tests whether replacing KLS's ordinary one-periodization by a
twisted orbit can turn Krah's full-rank nonsilting presilting object into a
nonzero presilting object of a singularity category, thereby attacking the
Singular Presilting Conjecture.

Two natural compilers are closed:

1. every degree-zero automorphism or invertible-bimodule twist of the Krah
   tilting algebra has finite order modulo inner automorphisms, and therefore
   restores a positive-degree identity map in the orbit; and
2. every standard Nakayama-times-rigid repetitive-category twist gives the
   `O_X` summand of the Krah object an explicit positive self-map.

The skew dual-number construction below is nevertheless a reusable ordinary
finite-dimensional realization of a twisted derived orbit.  The exact
remaining repetitive scope consists of exotic strictly-positive
automorphisms not reducible to the standard form.

## 1. The tilting algebra has finite Picard group

Let `X=Bl_10(P^2)` at the ten general points used by Krah and let
`Gamma=End_X(T)` be a basic tilting algebra.  KLS record the tilting bundle,
finite global dimension, and equivalence

```text
Perf(X) ~= Perf(Gamma)
```

at arXiv:2608.00177v1, `draft6.tex` lines 767--784.  Tilting invariance of
Hochschild cohomology is explicit in arXiv:1003.4201v1,
`arxiv-source.tex` lines 1281--1296, while HKR is stated in
arXiv:0904.4330v1, `arxiv-source.tex` lines 2689--2701.  Hence

```text
HH^1(Gamma) ~= HH^1(X)
            ~= H^0(X,T_X) direct-sum H^1(X,O_X).
```

Both summands vanish.  The second vanishes because `X` is rational.  For the
first, a connected automorphism of `X` acts trivially on the discrete Picard
lattice, hence preserves every exceptional-divisor class and its unique
effective representative.  It descends to an element of `PGL_3` fixing the
ten blown-up general points individually; already four general points force
that element to be the identity.  Thus `Aut^0(X)=1` and `H^0(T_X)=0`.

The Lie algebra of the finite-type complex algebraic group `Out(Gamma)` is
`HH^1(Gamma)`.  It follows that `Out(Gamma)` is zero-dimensional and finite.
For a basic algebra, the canonical map gives

```text
Out(Gamma) ~= Pic(Gamma);
```

see Chan--Darpö--Iyama--Marczinzik, arXiv:2012.11927v4,
`arxiv-source.tex` lines 403--416.  Therefore neither an ordinary algebra
automorphism nor an invertible ordinary bimodule supplies an infinite-order
degree-zero twist.

## 2. Finite twist order restores a positive identity

Let `phi` be an automorphism and put

```text
F=phi^*[1].
```

Choose `p>0` such that `phi^p` is inner.  Then `F^p~=[p]`.  For every nonzero
object `Q`, the `m=-p` summand of the orbit Hom gives

```text
Hom_{D^b(Gamma)/F}(Q,Q[p])
  contains Hom_{D^b(Gamma)}(Q,F^{-p}Q[p])
  ~= End(Q) != 0.
```

Thus no nonzero object in this pure twisted-shift orbit is presilting.  In
particular, an automorphism or invertible-bimodule twist cannot preserve the
presilting property of Krah's object after folding.

## 3. An ordinary skew dual-number realization

The corresponding orbit does have a useful ordinary algebra model.  Set

```text
B_phi = Gamma direct-sum {}_1 Gamma_phi
      ~= Gamma[epsilon;phi]/(epsilon^2),
epsilon a = phi(a) epsilon.
```

This is a finite-dimensional Iwanaga--Gorenstein algebra of dimension
`2 dim(Gamma)`.  Minamoto--Yamaura's criterion for a trivial extension
`Lambda direct-sum C` is at arXiv:1710.01469v1,
`arxiv-source.tex` lines 3104--3258.  Here the invertible bimodule
`C={}_1Gamma_phi` makes the two comparison morphisms isomorphisms already at
exponent zero and the remaining injective-dimension conditions are finite.

Their generalized Happel theorem, arXiv:1812.03746v2,
`arxiv-source.tex` lines 1185--1210 and 2625--2720, gives

```text
stable CM^Z(B_phi) ~= D^b(Gamma),
```

with grading shift corresponding to `- tensor_Gamma C[1]=phi^*[1]`.
After forgetting the grading, the stable Hom formula is

```text
stable Hom_{B_phi}(Fold(P),Fold(Q)[n])
  ~= direct-sum_m Hom_{D^b(Gamma)}(P,F^m Q[n]).
```

Thus the twisted orbit of the Krah object is realized nontrivially inside the
singularity category of an ordinary finite-dimensional algebra, with no Chen
quotient.  Section 2 nevertheless gives it a positive self-map.

The terminology is important.  `B_phi` is generally Iwanaga--Gorenstein,
not Frobenius or self-injective.  The self-injective twisted trivial extension
uses `(D Gamma)_phi`; its orbit functor includes the Serre functor and belongs
to the repetitive case below.

## 4. Standard repetitive twists also fail

Let `hat(Gamma)` be the repetitive category and take a standard admissible
generator

```text
g=nu_{hat(Gamma)}^r hat(phi),       r>=1,
```

where `hat(phi)` is the rigid lift of an algebra automorphism.  The repetitive
category and its finite `r`-fold orbit algebra are described in
arXiv:2012.11927v4, `arxiv-source.tex` lines 437--470.  Under Happel's
equivalence and the Serre/grading-shift relation at lines 500--520, `g`
induces

```text
F ~= phi^*(nu[1])^r
```

on `D^b(Gamma)`.  With `p` as in Section 2, `F^p~=(nu[1])^{rp}`.

Krah's presilting object contains `O_X` as a summand
(arXiv:2304.01269v2, `phantom_on_rat_surface.tex` lines 338--341).  On the
surface, `nu=(-) tensor K_X[2]`.  Consequently orbit exponent `-2p` and the
positive degree

```text
n=6rp+1
```

give the self-map space

```text
Hom_X(O_X,F^{-2p}O_X[n])
  ~= H^1(X,O_X(-2rp K_X)).
```

This group is nonzero.  Put `s=2rp`.  Mattoo's emptiness bound at
arXiv:2510.26107v1, `Arxiv-10.29.25-Submission.tex` lines 205--215 gives
`h^0(-sK_X)=0`, and `h^2(-sK_X)=h^0((s+1)K_X)=0` by Serre duality and
negative degree.  Since `K_X^2=-1`, Riemann--Roch yields

```text
h^1(-sK_X)=s(s+1)/2-1=rp(2rp+1)-1>0.
```

Therefore the whole Krah object is not presilting after any standard
Nakayama-times-rigid repetitive folding.

This calculation does not classify exotic strictly-positive automorphisms of
`hat(Gamma)` which are not reducible to
`nu_{hat(Gamma)}^r hat(phi)`.  That is the exact unclosed repetitive scope;
neither its existence for this `Gamma` nor preservation of Krah's
presilting vanishings is presently established.

## Canonical implications

- Exclude all pure automorphism and invertible-bimodule twisted shifts of the
  Krah tilting algebra from the Singular Presilting counterexample route.
- Exclude standard Nakayama-times-rigid repetitive folding of the whole Krah
  object.
- Retain the skew dual-number algebra as a reusable compiler for other
  objects or targets.
- Treat exotic strictly-positive repetitive automorphisms as an exact scope
  gap, not as a candidate known to exist.
