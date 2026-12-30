# A classification-free inward-port transit lemma

Date: 2026-08-27T03:38:33+09:00
Agent: codex

## Theorem

Let `A` be a basic representation-finite algebra over an algebraically closed
field.  Write products from left to right.  Let

```text
μ:b→c,                     ν:c→a
```

generate the full Hom-spaces as endpoint bimodules.  Assume that `μ` is
controlled by its target `c` but not by its source `b`, and that `ν` is
controlled by its source `c` but not by its target `a`.  Write

```text
R=End_A(c)=k[t]/(t^N),          rad R=(t).
```

Then

```text
μ t²=0                 or                 t²ν=0.       (T.1)
```

Moreover,

```text
dim_k μ R ν ≤1.                                          (T.2)
```

The same conclusion holds for any inward pair of nonzero morphisms `f,g` in
place of the full generators.  In invariant notation,

```text
f (rad End_A(c))²=0
       or
(rad End_A(c))² g=0.                                   (T.3)
```

This is the inward-port form of Roiter's transit lemma.  The proof below is
classification-free, characteristic-independent, and uses no mildness
induction.  Its only infinite-type sources are the two elementary categories
of Claim 27.

## 1. Coefficient coordinates and one-way port estimates

Target control of `μ` and source control of `ν` give

```text
A(b,c)=μ R,                    A(c,a)=Rν.             (1.1)
```

Delete the terminal zero powers in these cyclic modules.  We may therefore
use the chain coordinates

```text
μ,μt,μt²,…,                 ν,tν,t²ν,… .         (1.2)
```

For `s∈End_A(b)`, write

```text
sμ=μθ(s)
```

in the effective quotient of `R`.  Associativity makes `θ` a unital
algebra homomorphism.  If the image of `rad End_A(b)` had a nonzero
coefficient at `t`, that image would contain `t` times a unit and would
generate the effective truncated-polynomial algebra.  The source would then
also control `μ`.  Hence the one-way hypothesis gives

```text
(rad End_A(b))μ ⊆ μt²R.                              (1.3)
```

Dually,

```text
ν(rad End_A(a)) ⊆ Rt²ν.                              (1.4)
```

There are also return estimates in the middle corner.  If some
`h∈A(c,b)` made `hμ` have a nonzero `t` coefficient, then

```text
hμ=t u
```

for a unit `u∈R`.  Replace `μ` by the same-ray generator
`μ'=μ u⁻¹`.  Then `hμ'=t`, and

```text
μ't=(μ'h)μ'.                                          (1.5)
```

Since `t` generates `R`, equation `(1.5)` moves every target action to the
source, contradicting the one-way hypothesis.  Thus

```text
A(c,b)μ ⊆ (t²).                                         (1.6)
```

The dual argument gives

```text
ν A(a,c) ⊆ (t²).                                         (1.7)
```

These four estimates are elementary consequences of inward port control.

## 2. If the outer ray product is nonzero, the source `D` splits

Assume for contradiction that

```text
μt²≠0≠t²ν.                                             (2.1)
```

First suppose that `ray(μ)ray(ν)≠0`.  Claim 9 says that `μν` is a
stable nonzero product and that every middle-radical insertion is strictly
below its ray:

```text
μ(tR)ν ⊆ R(μν).                                      (2.2)
```

Use the five-vertex source `D` of Claim 27, with arrows

```text
l→m : μ,          u→m : t,
m→r : ν,          m→d : t.                       (2.3)
```

All four length-two images `μν,μt,tν,t²` are nonzero.  The middle
three are nonzero because of `(2.1)`, and the first is stable by assumption.
Thus `(2.3)` defines a functor `F_D:D→A` nonzero on every nonzero
Hom-space.

We now construct the Hom retraction directly.  On diagonal Hom-spaces use
the residue map.  On the nonidentity source Hom-spaces use the following
coefficient projections:

```text
source pair        distinguished image        projection

(l,m)              μ                          [μ]
(l,r)              μν                         [μν]
(l,d)              μt                         [μt]
(u,m)              t                          [t]
(u,r)              tν                         [tν]
(u,d)              t²                         [t²]
(m,r)              ν                          [ν]
(m,d)              t                          [t].       (2.4)
```

Here the brackets mean the coefficient in the ray-chain basis of Claim 9;
for `[μν]` choose a ray transversal containing `μν`.  Use zero on all
source-zero Hom-spaces.

It suffices to check naturality under the four source arrows.  Multiplication
by the two copies of `t` merely shifts the power coordinates in `(1.2)`.
Endpoint radicals have zero top coefficient.  The only cross terms which
could hit a displayed coefficient are:

```text
[t](hμ),             h∈A(c,b),
[t](νq),             q∈A(a,c),
[μν](μrν),          r∈rad R.                 (2.5)
```

The first two vanish by `(1.6)` and `(1.7)`, and the last by `(2.2)`.
For completeness, the generator audit is:

```text
source arrow   expected nonidentity outputs       only exceptional zero output

μ : l→m       μ, μν, μt                         [t](hμ)
t : u→m       t, tν, t²                         none
ν : m→r       ν, tν, μν                         [t](νq)
t : m→d       t, t², μt                         none.      (2.6)
```

In the `μν` entries, a positive middle power gives the third expression
in `(2.5)`.  Every omitted context has zero source Hom and zero target
projection, or is an endpoint residue/power shift in `(1.2)`.  Thus no
unlisted factorization assertion is being used.  The audit `(2.6)` gives

```text
E(F(p)hF(q))=pE(h)q
```

for every source path `p,q` and every ambient morphism `h`.  Thus `(2.4)` is
a natural two-variable Hom retraction.

Claims 4 and 27 transfer representation-infinite type from `D` to `A`, a
contradiction.  Therefore the outer ray product cannot be nonzero under
assumption `(2.1)`.

## 3. If the outer ray product is zero, the source `E` splits

We are left with

```text
ray(μ)ray(ν)=0.
```

Claim 24 permits same-ray generator choices with

```text
μν=0.                                                     (3.1)
```

The nonvanishings `(2.1)` survive these unit changes.  The return estimates
now improve by one power.  If `hμ` had valuation exactly two, then

```text
hμ=t²u
```

for a unit `u∈R`, and `(3.1)` would give

```text
0=hμν=t²uν,
```

contrary to `t²ν≠0`.  Dually, valuation two in `νq` would give
`0=μνq=μt²u`, contrary to `μt²≠0`.  Hence

```text
A(c,b)μ ⊆(t³),              ν A(a,c)⊆(t³).        (3.2)
```

Use the seven-vertex source `E` of Claim 27.  Map its arrows by

```text
u→u' : ν,        u→m : t,        l→m : μ,
m→r : ν,         m→d : t,        l'→d : μ.          (3.3)
```

Its sole relation maps to `μν=0`.  Its other length-two paths map to
`tν,t²,μt`, all nonzero by `(2.1)`.  Thus `(3.3)` is nonzero on every
nonzero source Hom-space.

Define a coefficient retraction by the following table, together with
residue maps on diagonals and zero on source-zero Hom-spaces:

```text
source pair        distinguished image        projection

(u,u')             ν                          [ν]
(u,m)              t                          [t]
(u,r)              tν                         [tν]
(u,d)              t²                         [t²]
(l,m)              μ                          [μ]
(l,d)              μt                         [μt]
(m,r)              ν                          [ν]
(m,d)              t                          [t]
(l',d)             μ                          [μ].       (3.4)
```

Again, checking the six source arrows is enough.  Ordinary power shifts and
endpoint-top projections handle all expected products.  The only additional
coefficients created by the duplicated outer arms are

```text
[μt](sμ),            s∈rad End_A(b),
[tν](νv),            v∈rad End_A(a),
[t](hμ), [t²](hμ),
[t](νq), [t²](νq).                                (3.5)
```

The first two vanish by `(1.3)` and `(1.4)`; the remaining four vanish by
`(3.2)`.  Products through the missing pair `(l,r)` cause no condition:
both sides of naturality are zero because this is exactly the source relation
`μν=0`.  The complete generator audit is:

```text
source arrow    expected nonidentity outputs      exceptional zero outputs

ν : u→u'       ν                              [tν](νv), [t](νq), [t²](νq)
t : u→m        t, tν, t²                       none
μ : l→m        μ, μt                          [t](hμ)
ν : m→r        ν, tν                          [t](νq)
t : m→d        t, t², μt                       none
μ : l'→d       μ                              [μt](sμ), [t](hμ), [t²](hμ). (3.6)
```

The omitted contexts are again endpoint residues, power shifts, or
source-zero pairs on which the projection is identically zero.  Therefore
`(3.4)` is a natural Hom retraction.

Claims 4 and 27 now transfer representation-infinite type from `E` to `A`,
again contradicting the hypothesis.  This contradiction proves `(T.1)`.

## 4. The one-dimensional sandwich consequence

Suppose first that `μt²=0`.  Equations `(1.3)` and `(1.4)` give

```text
(rad End_A(b))μ Rν=0,
μ Rν(rad End_A(a))⊆μ R t²ν=0.                   (4.1)
```

Thus `μ Rν` lies in the endpoint socle of `A(b,a)`.  Claim 1 makes this
Hom-space endpoint-uniserial, so its socle has dimension at most one.  If
`t²ν=0`, the dual calculation gives the same conclusion.  This proves
`(T.2)`.

## 5. Reduction from arbitrary inward morphisms

Let `f:b→c` be target-only and `g:c→a` source-only, and assume
`ft²≠0≠t²g`.  Choose full Hom generators `μ,ν`.  Endpoint
uniseriality writes `f` and `g`, up to units, as lower layers of those
generators.  Use the effective endpoint coordinates of Claim 11.  At the
full `A(b,c)` layer, the source and target radical parameters act by powers
`z^p` and `z^q` of one effective parameter, and `min(p,q)=1`.  Passing to a
nonterminal lower layer does not change these leading exponents.  Because
`f` is target-controlled and two further target-radical steps survive, we
must have `q=1`; if `p=1` also held, that same lower layer would be
source-controlled.  Hence `p>1`, so the full generator `μ` is target-only.
The dual argument makes `ν` source-only.

The assumed nonvanishings for `f,g` imply `μt²≠0≠t²ν`, contrary to
`(T.1)`.  This proves `(T.3)`.

No step used the characteristic.

## Canonical implications

- The two-object Bongartz--Gabriel list is unnecessary for the transit
  lemma, including the cases where an outer morphism factors through the
  third object.
- The proof is one dichotomy on the outer ray product, followed by two
  explicit coefficient retractions and the dimension certificates of
  Claim 27.
- Critical-path propagation may now use the transit lemma with no excluded
  source theorem in its dependency closure.
