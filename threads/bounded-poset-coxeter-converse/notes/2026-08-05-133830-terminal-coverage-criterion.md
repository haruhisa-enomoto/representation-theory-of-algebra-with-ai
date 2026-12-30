Date: 2026-08-05T13:38:30+09:00
Agent: codex
Type: proof

# Terminal coverage characterizes Auslander--Gorenstein algebras

## Statement

Let `A` be a finite-dimensional algebra over a field and use finitely
generated right modules. For an indecomposable injective `R` of finite
projective dimension `d`, write

```text
0 -> P_d(R) -> P_(d-1)(R) -> ... -> P_0(R) -> R -> 0
```

for its minimal projective resolution. The terminal term is allowed to be
decomposable.

Then `A` is Auslander--Gorenstein if and only if:

1. every indecomposable injective has finite projective dimension; and
2. every indecomposable projective is a direct summand of `P_d(R)` for at
   least one indecomposable injective `R`, where `d = pd(R)`.

The nontrivial implication weakens the proof at arXiv:2608.03856v1, TeX lines
451--520. That proof assumes the terminal term is indecomposable and that the
resulting assignment is a bijection. The induction actually needs only the
surjective incidence relation in condition 2.

## Proof of the nontrivial implication

For each indecomposable projective `P`, choose once and for all an
indecomposable injective `R(P)` such that

```text
d(P) = pd R(P) < infinity,
P is a direct summand of P_{d(P)}(R(P)).
```

No injectivity of `P |-> R(P)` is assumed.

### Radical-image lemma

If `d(P)>0` and `id N<d(P)`, every homomorphism `f:P->N` has image in
`rad N`.

Put `T=P_{d(P)}(R(P))` and let `u:T->P_{d(P)-1}(R(P))` be the terminal
differential. Extend `f` by zero on a chosen complement of `P` in `T`, giving
`F:T->N`. Minimality gives

```text
u(T) is contained in rad P_{d(P)-1}(R(P)).
```

If `C=coker(u)`, dimension shifting and `id N<d(P)` give

```text
Ext^1_A(C,N) = Ext_A^{d(P)}(R(P),N) = 0.
```

Applying `Hom_A(-,N)` to `0->T->P_(d(P)-1)->C->0` shows that `F`
factors through `u`. Homomorphisms carry radicals into radicals, so

```text
f(P) is contained in F(T) and in rad N.
```

This is precisely the paper's lemma at lines 451--471, with its terminal
projective replaced by one direct summand of a possibly decomposable terminal
term.

### Simultaneous induction

For every `r>=0`, prove simultaneously:

```text
(A_r)  id Omega^r(I) <= r
       for every indecomposable injective I;

(B_r)  if P is an indecomposable summand of P_r(I), then
       d(P) <= r and id P <= r.
```

For `r=0`, `(A_0)` is immediate. If `P` is a summand of the projective cover
`P_0(I)->I`, its component does not have image in `rad I`. The radical-image
lemma therefore rules out `d(P)>0`. Hence `d(P)=0`. In this case `R(P)` is
both projective and injective, its degree-zero terminal term is `R(P)` itself,
and indecomposability plus `P` being a summand of `R(P)` gives
`P` isomorphic to `R(P)`. Thus `id P=0`.

Assume the assertions below degree `r`. From

```text
0 -> Omega^r(I) -> P_(r-1)(I) -> Omega^(r-1)(I) -> 0
```

the previous cases of `(A)` and `(B)` give injective dimension at most `r-1`
for the middle and right terms. The long Ext sequence against the semisimple
module `A/rad A` gives `id Omega^r(I)<=r`. This is `(A_r)`.

Now let `P | P_r(I)`. Its component in the projective cover
`P_r(I)->Omega^r(I)` does not have radical image. Since `(A_r)` gives
`id Omega^r(I)<=r`, the radical-image lemma forces `d(P)<=r`.

If `d(P)<r`, then `P` is a summand of `P_{d(P)}(R(P))`, so `(B_{d(P)})`
from the earlier
induction degree gives `id P<=d(P)<r`. If `d(P)=r`, use the terminal exact
sequence

```text
0 -> P_r(R(P)) -> P_(r-1)(R(P)) -> Omega^(r-1)(R(P)) -> 0.
```

The previous cases of `(A)` and `(B)` bound the injective dimensions of the
last two displayed terms by `r-1`; the long Ext sequence gives
`id P_r(R(P))<=r`. Since `P` is a direct summand, `id P<=r`. This proves
`(B_r)`.

### Auslander condition and finite self-injective dimension

There are only finitely many indecomposable injectives and all have finite
projective dimension, so their sum `D(A)` has a finite minimal projective
resolution. Assertion `(B_r)` gives

```text
id P_r(D(A)) <= r
```

in every degree. Dualizing is the Auslander condition for `A^op`. The
left-right symmetry of that condition gives it for `A`. Moreover, finite
projective dimension of the indecomposable injective right modules dualizes
to finite injective dimension of the indecomposable projective right
`A^op`-modules, hence of the regular `A^op`-module. The classical criterion
used at arXiv:2608.03856v1, TeX lines 352--360 and 514--519, now makes `A`
Iwanaga--Gorenstein. Thus `A` is Auslander--Gorenstein.

The two classical inputs and the side translation were independently checked
in the repository's
[v1 paper audit](../../ar-map-characterization-paper-review/notes/2026-08-05-121233-v1-proof-audit.md).

## Converse and dual form

If `A` is Auslander--Gorenstein, the Auslander--Reiten terminal map is
well-defined and bijective by arXiv:2608.03856v1, TeX lines 363--520. Its
terminal terms are indecomposable and cover all indecomposable projectives,
so conditions 1 and 2 follow.

Apply the proved equivalence to `A^op` and dualize. One obtains the equivalent
left-right reversed criterion:

1. every indecomposable projective has finite injective dimension; and
2. every indecomposable injective occurs as a direct summand of the terminal
   term in the minimal injective coresolution of some indecomposable
   projective.

For an algebra of finite global dimension, the finiteness clause on either
side is automatic. Hence terminal coverage alone characterizes Auslander
regularity in that setting.

## Application to the campaign

Incidence algebras of finite posets have finite global dimension. Therefore
the bounded-poset Coxeter converse reduces to proving that the Coxeter pivot
permutation forces coverage of all indecomposable injectives by terminal
terms in minimal injective coresolutions of indecomposable projectives. This
is weaker than constructing a pointwise inverse Auslander--Reiten map and is
stable under Euler cancellations in individual Coxeter rows.

## Canonical implications

- Add claim 1 to this thread.
- Use terminal injective coverage, rather than pointwise pivot/terminal
  equality, as the active bridge from the Coxeter condition to Auslander
  regularity.
