# First-layer return transport across a bitransit seam

Date: 2026-09-01T10:16:47+09:00
Refactored: 2026-09-01T10:34:07+09:00
Agent: Codex
Status: proved/agent

## Statement

Let `A` be a basic representation-finite algebra.  Write products from left
to right.  Let `c` and `d` be distinct objects, let

```text
delta:c->d
```

be full and bitransit, and put `R_c=e_cAe_c` and `R_d=e_dAe_d`.  Choose
generators `sigma` and `rho` of the first radical layers of these two
truncated-polynomial algebras so that

```text
sigma delta = delta rho != 0.                            (0.1)
```

Fix ray-transversal bases containing `sigma` and `rho`.  Then every
`r:d->c` satisfies

```text
[sigma](delta r) != 0    iff    [rho](r delta) != 0.     (0.2)
```

When these equivalent conditions hold, all three source-path products are
nonzero ray products:

```text
[delta][r]=[sigma],      [r][delta]=[rho],
([delta][r])[delta]=[delta]([r][delta]) != 0.            (0.3)
```

Moreover the products themselves are compatible first-layer
representatives.  Namely, with the local names

```text
sigma_r = delta r,       rho_r = r delta,                (0.4)
```

associativity gives the literal nonzero equality

```text
sigma_r delta = delta rho_r != 0.                        (0.5)
```

Thus one first-layer return coefficient supplies both endpoint layers, the
required stable source paths, and compatible representatives.  No scalar
rescaling and no cancellation of algebra elements or rays is needed.

Here `[sigma](-)` and `[rho](-)` denote basis coefficients, while brackets
around morphisms in products denote rays.

## 1. Effective endpoint filtrations

Set

```text
I_c = {a in R_c : a delta=0},
I_d = {b in R_d : delta b=0}.
```

Bitransitivity gives a unital algebra isomorphism

```text
theta:R_c/I_c -> R_d/I_d,
theta(a+I_c)=b+I_d  iff  a delta=delta b.                (1.1)
```

Indeed, both endpoint corners generate the same cyclic space `U(delta)`,
and evaluation identifies their effective quotients.  The two quotients are
local truncated-polynomial algebras, so `theta` preserves their radical
filtrations.

Neither endpoint annihilator contains the first radical layer: equation
`(0.1)` says that the first parameters act nontrivially on `delta`.  Every
ideal in a truncated-polynomial algebra is a radical power.  Consequently

```text
I_c subseteq (rad R_c)^2,
I_d subseteq (rad R_d)^2.                               (1.2)
```

For `r:d->c`, put

```text
a=delta r in rad R_c,       b=r delta in rad R_d.
```

Associativity gives `a delta=delta b`, hence
`theta(a+I_c)=b+I_d`.  By `(1.2)`, passage to the effective quotients does
not alter the first radical layers.  Therefore

```text
a in rad R_c \ (rad R_c)^2
       iff
b in rad R_d \ (rad R_d)^2.                            (1.3)
```

In a truncated-polynomial corner, an element of the radical has a nonzero
coefficient at the selected first parameter exactly when it lies outside
the square of the radical.  This proves `(0.2)`.

## 2. Stability of the source paths

The filtration argument alone is not enough: in characteristic two an
ordinary nonzero product may still have zero ray product.  Here this is
excluded by a short middle-radical calculation.

Because `delta` is bitransit, transport `(1.1)` identifies the first
endpoint radicals and gives

```text
delta(rad R_d)=(rad R_c)delta=R(delta).                  (2.1)
```

First consider the common product in `(0.1)`.  By `(1.2)`, `sigma delta`
is in the first nonzero endpoint layer below `delta`, whereas

```text
D(sigma,delta)
 = R_c sigma(rad R_c)delta R_d
 subseteq (rad R_c)^2 delta R_d.                        (2.2)
```

Thus `sigma delta` does not belong to `D(sigma,delta)`, and
`[sigma][delta]` is a nonzero ray product.  The equality `(0.1)` and the
same argument at the other endpoint also give
`[sigma][delta]=[delta][rho]`.

Assume the conditions in `(0.2)`, so `a=delta r` and `b=r delta` lie in the
first radical layers.  For the middle-radical spaces defining ray
multiplication, `(2.1)` gives

```text
D(delta,r)
 = R_c delta(rad R_d)rR_c
 subseteq (rad R_c)aR_c
 subseteq (rad R_c)^2,                                  (2.3)

D(r,delta)
 = R_d r(rad R_c)delta R_d
 subseteq R_d b(rad R_d)
 subseteq (rad R_d)^2.                                  (2.4)
```

Neither `a` nor `b` belongs to the final space in its line.  By the
definition of ray multiplication, `(2.3)` and `(2.4)` prove the first two
equalities in `(0.3)`.  The last product in `(0.3)` is nonzero because the
first equality identifies it with the nonzero ray product
`[sigma][delta]`.  Finally, associativity in `A` gives

```text
(delta r)delta=delta(r delta),
```

and the nonzero triple ray product shows that this common element is
nonzero.  This proves `(0.5)`.

## 3. Structural preparation for the source category

Suppose that either coefficient in

```text
[sigma](delta A(d,c)),       [rho](A(d,c)delta)          (3.1)
```

is nonzero, and choose a corresponding `h:d->c`.  Sections 1 and 2 give both
first-layer products, certify all three nonzero source paths, and allow the
local names

```text
sigma_h=delta h,       rho_h=h delta,
sigma_h delta=delta rho_h != 0.                         (3.2)
```

The morphism `h` is full in `A(d,c)`.  To see this, let `eta` be a full
generator.  If `h` belonged to a proper endpoint layer, endpoint control of
`eta` would write it, up to endpoint units, either as `s eta` with
`s in rad R_d` or as `eta t` with `t in rad R_c`.  In the first case,
bitransit transport through `delta` moves `s` to a factor in `rad R_c`; in
the second case that factor is already on the right.  Since `delta eta` is
itself a cross-object radical product in `rad R_c`, both cases put
`delta h` in `(rad R_c)^2`.  This contradicts `(3.2)`.

The morphism `h` is also relative to the six selected source objects.  A
factorization through the left outer object gives

```text
delta h in A(c,b)alpha subseteq (rad R_c)^2,
```

by the established one-way return estimate for `alpha`.  A factorization
through the right outer object gives dually

```text
h delta in beta A(a,d) subseteq (rad R_d)^2.
```

Both contradict `(3.2)`.  A factorization through either endpoint puts the
full generator `h` in a proper endpoint layer.  Hence `h` is a relative
arrow.  All hypotheses needed to define the `A03` source functor have now
been established without using its Hom retraction.

The two return estimates invoked here are proved independently in Section 1
of
[`2026-08-27-033833-classification-free-transit-lemma.md`](2026-08-27-033833-classification-free-transit-lemma.md);
their proof uses only one-way endpoint control.

## 4. The Hom-retraction contradiction

The generator-naturality and stable-alignment argument in
[`2026-09-01-082314-a03-generator-naturality-repair.md`](2026-09-01-082314-a03-generator-naturality-repair.md)
then gives a two-variable Hom retraction from the representation-infinite
source `A03` into `A`, a contradiction.  Therefore

```text
[sigma](delta A(d,c))=0,
[rho](A(d,c)delta)=0.                                   (4.1)
```

The equivalence `(0.2)` is what proves both vanishings at once.

There is no circularity between the two notes.  Sections 1 and 2 here supply
the endpoint transport, compatible representatives, and stable source paths;
Section 3 independently proves that `h` is full and relative.  The cited note
then uses those inputs, together with the four outer coefficient rows, to
construct the Hom retraction.  Only afterward does the present section
conclude the two coefficient vanishings `(4.1)`.

## 5. The nearby relative-arrow calculation

One nearby argument also becomes shorter when kept at the level of endpoint
layers.  If a factorization through the right outer object gives

```text
delta=(delta beta)h=delta(beta h),
```

then `beta h` belongs to `rad R_d`.  Since `delta` is full, it does not
belong to its proper endpoint layer `R(delta)`, whereas

```text
delta(beta h) in delta(rad R_d) subseteq R(delta).
```

This is a contradiction.  A factorization through the left outer object is
excluded dually from

```text
delta=(h alpha)delta in (rad R_c)delta subseteq R(delta).
```

No literal conclusion such as `beta h=1_d`, and no cancellation, is needed.

## Canonical implications

- First-layer returns across a full bitransit seam are transported by the
  effective endpoint isomorphism, so the two terminal `A03` coefficients
  are equivalent.
- The three short middle-radical estimates in Section 2 separately certify
  every nonzero ray product required by the source category; this
  avoids silently identifying ordinary nonzero products with nonzero ray
  products.
- The reverse-seam contradiction now proves both coefficient vanishings in
  one argument and uses neither algebra-element cancellation nor ray
  cancellation.
- This note corrects and refactors the corresponding passages in
  `2026-08-27-035759-reverse-seam-obstruction.md`,
  `2026-08-27-180719-paper-ready-proof-dossier.md`, and
  `2026-09-01-082314-a03-generator-naturality-repair.md`.
