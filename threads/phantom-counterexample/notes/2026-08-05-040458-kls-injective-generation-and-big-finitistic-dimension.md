# Injective generation and big finitistic dimension for the KLS algebra

Date: 2026-08-05T04:14:09+09:00
Agent: codex

## Status and conclusion

The statements below are `proved/agent`.  For the exact finite-dimensional
Kong--Liu--Shen algebra `A`, injectives generate on both module sides:

```text
Loc(Inj A)=D(Mod-A),
Loc(Inj A^op)=D(Mod-A^op).                                (1)
```

Rickard's theorem then gives finite big finitistic dimension on both sides.
Thus the KLS Han counterexample is positive for the Injectives Generate and
Big Finitistic Dimension conjectures.

There is a genuine complication hidden by this positive answer: the standard
idempotent derived tensor is unbounded below, so Cummings's published bounded-
tensor criterion does not apply.  A uniform injective-dimension lemma for the
cohomology of the recollement kernel supplies the replacement.

## 1. Algebraic input and side conventions

Use right modules and write the KLS construction as

```text
Lambda = Gamma tensor_C C[epsilon]/(epsilon^2),
M      = Lambda direct-sum N,
A      = End_Lambda(M),
e      = idempotent of the Lambda summand,
C      = A/AeA ~= stable End_Lambda(N).
```

Then `eAe~=Lambda`, `Ae~=M` as an `A-Lambda` bimodule, and
`eA~=Hom_Lambda(M,Lambda)`.  KLS prove that `Lambda` is
Iwanaga--Gorenstein and that `C` is a finite-dimensional directed algebra of
finite global dimension.  The opposite directed order gives the same for
`C^op`.  Put

```text
h=max(gldim C,gldim C^op),       t=h+2.
```

The fold resolutions audited in P7 give

```text
id_A S <= t
```

for every simple right `C`-module `S`, and the opposite calculation gives the
same uniform bound for simple right `C^op`-modules.

Every arbitrary right `C`-module also has `A`-injective dimension at most
`t`.  Indeed, the finite radical filtration of `C` gives every module a
uniformly finite filtration with semisimple layers.  Each layer is an
arbitrary direct sum of the finitely many quotient simples.  Since a
finite-dimensional algebra is noetherian, Bass--Papp makes direct sums of
injectives injective; direct-summing the length-`t` resolutions and then
inducting through the radical filtration proves

```text
sup{id_A X : X in Mod-C} <= t.                          (2)
```

Cummings records this radical-filtration passage in arXiv:1904.13284v3,
`7_reductions.tex` lines 175--199.

## 2. Uniform cohomology bound lemma

**Lemma.**  Let `R` be a ring and `X in D^-(Mod-R)`.  If one integer `t`
satisfies

```text
id_R H^q(X) <= t       for every q,
```

then `X` is quasi-isomorphic to a bounded-above complex of injectives.
Consequently `X in Loc(Inj R)`.

**Proof.**  Let `b=sup{q:H^q(X)!=0}` and put
`X_n=tau^{>=-n}X`.  Finite Postnikov induction, using length-`t` injective
resolutions of the cohomology modules, represents each `X_n` by a bounded
injective complex `I_n` with the uniform cutoff

```text
I_n^q=0 for q>b+t.                                      (3)
```

The transition maps may be represented by chain maps because the bounded
targets are K-injective.  Form

```text
H=holim I_n
 =Cone(1-shift: product I_n -> product I_n)[-1].         (4)
```

Products of injectives are injective, and (3) makes (4) a bounded-above
complex of injectives.  For every fixed `q`, the inverse system
`H^q(X_n)` is eventually constant with value `H^q(X)`.  Its `lim^1`
vanishes, so the Milnor sequence proves `X~=holim X_n~=H`.

Rickard's Proposition 2.1(h), arXiv:1804.09801v1, `injgen.tex` lines
180--205 and 234--237, puts every bounded-above complex whose terms lie in a
localizing subcategory into that subcategory.  Apply it to `Loc(Inj R)`.
This argument does not assume that a localizing subcategory is closed under
homotopy inverse limits.  QED.

## 3. The idempotent kernel

The idempotent gives the dg recollement

```text
D(B_dg) --i_*--> D(A) --j*=(-)e--> D(Lambda)
```

from Cummings, arXiv:1904.13284v3, `7_reductions.tex` lines 60--83.  Put

```text
K=i_*i^*(A).
```

Its recollement triangle is

```text
Ae tensor^L_Lambda eA -> A -> K -> .                    (5)
```

Moreover,

```text
Im(i_*)=Loc(K).                                          (6)
```

To see (6), `i_*i^*` is exact and coproduct-preserving and `A` generates
`D(A)`, so its whole image is contained in `Loc(i_*i^*A)`.  Conversely,
`Im(i_*)=ker(j*)` is a localizing subcategory containing `K`.

The first term of (5), and hence `K`, lies in `D^-(A)`.  Since `j*` is the
exact functor `(-)e` and `j*K=0`, every cohomology module satisfies

```text
H^q(K)e=0.
```

Thus every `H^q(K)` is a right `C`-module and has `A`-injective dimension at
most `t` by (2).  The lemma gives

```text
K in Loc(Inj A),
Im(i_*) subset Loc(Inj A).                               (7)
```

## 4. Gluing and the opposite side

Since `Lambda` is Iwanaga--Gorenstein, injectives generate over `Lambda` by
Rickard's Theorem 3.2 (`injgen.tex` lines 299--314).  Cummings's recollement
gluing proposition, `6_recollements.tex` lines 129--153, now combines this
with (7).

The dg left term causes no additional hypothesis.  Directly, if `I` is an
injective `Lambda`-module, then

```text
j_*I=Hom_Lambda(Ae,I)
```

is `A`-injective because the left adjoint `j*=(-)e` is exact.  The
recollement triangle for `j_!I -> j_*I` has its third term in `Im(i_*)`, so
`j_!I` lies in `Loc(Inj A)`.  Since the `Lambda`-injectives generate and
`j_!` preserves coproducts, `Im(j_!)` lies there.  The standard triangle

```text
j_!j*X -> X -> i_*i^*X ->
```

then puts every `X in D(A)` in `Loc(Inj A)`.  This proves the first equality
in (1).  Applying exactly the same argument to `A^op`, `Lambda^op`, and
`C^op` proves the second.

Rickard defines big finitistic dimension using arbitrary modules and proves

```text
injectives generate => Big FinDim < infinity
```

for finite-dimensional algebras at `injgen.tex` lines 456--490 and 495--554.
Hence both big finitistic dimensions of `A` are finite.

## 5. Why the standard bounded-tensor criterion fails

For every KLS fold summand there is a periodic projective sequence

```text
0 -> N_i -> Q_i -> N_i -> 0.
```

Writing `N_j^vee=Hom_Lambda(N_j,Lambda)`, the resulting resolution gives

```text
Tor_q^Lambda(N_i,N_j^vee)
  ~= stable Hom_Lambda(N_j,N_i)       for every q>=1.     (8)
```

On the diagonal the right side is `C`, the scalar field.  Since these groups
are direct summands of the cohomology of
`Ae tensor^L_Lambda eA`, that tensor is unbounded below.  Cummings's
sufficient bounded-tensor theorem (`7_reductions.tex` lines 96--105 and
203--218) therefore cannot be invoked verbatim.  The proof above is a genuine
replacement, not a disguised application of that criterion.

The fold sequence and stable-endomorphism calculation are in KLS,
arXiv:2608.00177v1, `draft6.tex` lines 950--980 and 1038--1052.

## 6. Marked enlargement boundary

For the enlarged algebra

```text
A_i=End_Lambda(M_0 direct-sum Fold(F_i)),
```

the new quotient simple has nonzero self-Ext in infinitely many positive
degrees by P8, and hence infinite `A_i`-injective dimension.  Thus (2) fails
for this quotient, while the Tor tail (8) remains unbounded.  Neither the
argument above nor Cummings's printed criterion decides injective generation
or Big Finitistic Dimension for `A_i`; no object in `(D A_i)^perp` has yet
been produced.

## Canonical implications

- Close the exact original KLS algebra as a counterexample candidate for
  Injectives Generate and Big Finitistic Dimension, on both sides.
- Retain the uniform-cohomology lemma as a reusable way to glue injective
  generation when the standard idempotent tensor is unbounded below.
- Treat the marked enlargement, rather than the original algebra, as the
  remaining injective-generation frontier.
