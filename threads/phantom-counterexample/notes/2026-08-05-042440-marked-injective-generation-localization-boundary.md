# Marked injective generation: the exact localization boundary

Date: 2026-08-05T04:24:40+09:00
Agent: codex

## Status and conclusion

The statements below are `proved/agent`.  The marked KLS enlargement has a
local dg quotient whose dual does **not** generate, with a completely explicit
one-periodic perpendicular object.  This is genuine progress toward a failure
of Injectives Generate, but it is not yet a counterexample for the ordinary
finite-dimensional algebra: transfer is governed by the localized relative
dualizing module, not by the right-adjoint image of the ambient injective
cogenerator.

The exact periodic-stratum generation test is whether

```text
V = D A_i tensor^L_(A_i) W_i
```

generates `D(W_i)`.  This invariant depends on the ambient gluing and cannot
be recovered from the local phantom endomorphism algebra alone.  The later
note [2026-08-05-080311](2026-08-05-080311-marked-periodic-object-is-not-an-injective-generation-witness.md)
proves that the particular object `W_i` is not perpendicular to `DA_i`, but
does not decide whether `V` generates or whether another perpendicular
object exists.  Moreover,
the periodic stratum cannot refute Big Finitistic Dimension, since it contains
no nonzero bounded-below object.

## 1. Correct two-stage recollement

Work with right modules and write

```text
A=A_i=End_Lambda(M_0 direct-sum X_i),
f=the idempotent of X_i,
e=1-f,
Q=A /^L A e A,
R=RHom_P(F_i,F_i),
W=R tensor_C C[t,t^(-1)],   |t|=1,
eta=t^(-1).
```

The pointed Booth--KLS comparison is

```text
Q ~= tau_(<=0) W.                                      (1)
```

There are two recollements, which must not be conflated.  The local
recollement associated to `f` has right term

```text
eAe=A_0,
```

not `Lambda`.  Deleting the `Lambda`-summand idempotent `p` first gives

```text
B=A /^L A p A,
```

and only then does deleting the residual Krah-exceptional block `r` give
`Q ~= B /^L B r B`.  Thus a single schematic recollement
`Q -> A -> Lambda` is false bookkeeping.

Booth's derived quotient and recollement functors are in
arXiv:1810.10060v3, `dqdefm.tex` lines 790--890.

## 2. The local dual has a concrete perpendicular object

For restriction `i_*:D(Q)->D(A)`, the right adjoint is

```text
i^! = RHom_A(Q,-).
```

Since the degree-zero module `DA` is injective, ordinary Hom computes the
derived Hom and dualizing the left multiplication action gives

```text
i^!(DA)=RHom_A(Q,DA) ~= DQ                              (2)
```

as a right `Q`-module.

The map `Q->W` is the smashing derived localization which inverts `eta`;
Booth's localization statement is at source lines 748--777.  Because `Q` is
nonpositive, `DQ` is supported in nonnegative cochain degrees and `eta` acts
locally nilpotently on it.  The localization telescope is therefore
contractible after tensoring with `DQ`:

```text
DQ tensor^L_Q W = 0.                                   (3)
```

Indeed, the map `1-shift` in the telescope cone has the finite geometric
series inverse on every element.  Extension--restriction adjunction gives

```text
RHom_Q(DQ,W)
  ~= RHom_W(DQ tensor^L_Q W,W)
  =0.                                                   (4)
```

The object `W` is nonzero and one-periodic; using P5 its cohomology in every
degree has dimension

```text
1+254+1735+1482=3472.
```

Thus `DQ` provably does not generate `D(Q)`, and `W` is a concrete object of
`(DQ)^perp`.

## 3. Why this does not transfer automatically to the ordinary algebra

Perpendicularity to `DA` is controlled by the **left-adjoint** image
`i^*(DA)=DA tensor^L_A Q`, not by (2).  This distinction is load-bearing.
Also `i^!=RHom_A(Q,-)` does not preserve coproducts: the restricted
`A`-module `Q` has cohomology in arbitrarily negative degrees and is not
compact.  Cummings's recollement transfer criterion, whose compactness
hypotheses occur in arXiv:1904.13284v3, `6_recollements.tex` lines 205--225,
is therefore unavailable.

For `Y in D(W)`, regarded as an `A`-complex by restriction, put

```text
V=DA tensor^L_A W.                                     (5)
```

Two extension--restriction adjunctions give the exact formula

```text
RHom_A(DA,Y)
  ~= RHom_Q(DA tensor^L_A Q,Y)
  ~= RHom_W(V,Y).                                      (6)
```

Consequently the `W`-local part of `(DA)^perp` is precisely `V^perp`:

```text
Y in (DA)^perp  <=>  RHom_W(V,Y)=0.                    (7)
```

In particular,

```text
W is an A-side witness  <=>  RHom_W(V,W)=0,
a W-local witness exists <=> V fails to generate D(W). (8)
```

An earlier version asserted
`V ~= D RHom_A({}_A W,{}_A A)`.  This is false here: `W` is bi-infinite and
nonperfect over `A`, so tensor--evaluation is unavailable.  The corrected
transpose/coinduction argument is in the later note cited above.  Equations
(5)--(8) nevertheless identify the missing datum: the eta-local part of the
relative inverse-dualizing complex.  The internal quasi-isomorphism (1), even
with all higher products known, does not determine it because it depends on
the embedding and gluing `A->Q`.

An Auslander-algebra guardrail confirms that this is a real distinction:
connective covers of periodic stable endomorphism algebras can occur as local
derived quotients of ordinary algebras of finite global dimension.  Local
failure of generation by `i^!DA` therefore cannot imply ambient failure.

## 4. Big Finitistic Dimension is outside the periodic stratum

Rickard proves

```text
injectives generate for A
  <=> (DA)^perp=0,

Big FinDim(A)<infinity
  <=> (DA)^perp intersect D^+(A)=0
```

in arXiv:1804.09801v1, `injgen.tex` lines 558--624.  Every nonzero
`W`-module is eta-periodic, so its restriction has cohomology unbounded in
both directions.  The only bounded-below `W`-local object is zero.  Even a
positive answer to the first test in (8) could therefore refute Injectives
Generate, but not Big Finitistic Dimension.  The latter would require a
separate eta-torsion witness.

There is no immediate ordinary-corner witness.  Let

```text
C=A/A p A=stable End_Lambda(N_E direct-sum X_i),
D=H^0(Q).
```

Semiorthogonality makes `C` triangular with diagonal blocks the old directed
block `C_0` and `D`.  The fold resolutions and finite global dimension of
`C_0` give

```text
pd_A(D)<infinity,     pd_(A^op)(D)<infinity.            (10)
```

Thus the ordinary marked corner is perfect on both ambient sides; the open
issue is genuinely the bi-infinite localized relative-dualizing complex.

## Canonical implications

- Record the local non-generation theorem (2)--(4), but do not call it an
  ordinary Injectives Generate counterexample.
- Use (8), not `i^!DA=DQ`, for the periodic stratum.  The later transpose
  calculation shows that `W` fails the first test in (8); generation by `V`
  remains open.
- Do not use the periodic object `W` as a Big Finitistic Dimension witness;
  its boundedness is incompatible with that conjecture's criterion.
- Any continuation must compute ambient gluing data or construct an
  eta-torsion bounded-below perpendicular object; further internal
  calculations in `RHom_P(F_i,F_i)` alone cannot decide either question.
