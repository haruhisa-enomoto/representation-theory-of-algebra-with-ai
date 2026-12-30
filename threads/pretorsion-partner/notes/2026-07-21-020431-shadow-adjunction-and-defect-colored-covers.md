Date: 2026-07-21 02:04:31 JST
Agent: codex
Type: proof and structural refinement

# Shadow adjunction and defect-colored covers

## 1. Outcome

Claims 75--76 describe the fixed-`T` partner lattice as a complete quotient
of the upper Cogen interval.  This note identifies the two canonical sections
of that quotient and colors every ambient cover by its behavior under
completion.

Fix `T∈L_Q(A)` and write

```text
F₀=φ(T),   Z₀=T∩F₀,   t=t_T,
D=D(T)=ind A\(T∪F₀),
I=[F₀,mod A]⊆L_S(A),
K=Partners(T)                                           (1.1)
```

in natural inclusion order.  Let

```text
c:I→K,
c(G)=add(ind G∪{X∈D:t(X)∈G})                           (1.2)
```

be defect completion, and for `P∈K` put

```text
b(P)=Cogen(add(ind P\D)).                              (1.3)
```

The first result is the adjoint triple

```text
b ⊣ c ⊣ ι,                                             (1.4)
```

where `ι:K→I` is inclusion.  Thus `b` is a join-preserving lower-shadow
section, `ι` is the upper fixed section, and `c` is the meet- and
join-preserving quotient/retraction.  Every congruence class has the canonical
interval

```text
b(c(G)) ⊆ G ⊆ c(G).                                   (1.5)
```

Every cover `G≺H` in `I` adds one unique indecomposable `X`.  It is
contracted by `c` exactly when `X∈D`; otherwise its image is a cover in `K`
and `X∈T\Z₀`.  Hence ambient covers have two intrinsic colors:

```text
defect root       X∈D       → vertical, contracted,
middle root       X∈T\Z₀    → horizontal, visible.     (1.6)
```

Every partner cover has a unique canonical horizontal lift.  It adds one
middle root `X`, followed by exactly the defect modules whose traces become
available after adjoining `X`.  The formula gives no general finiteness
conclusion for that defect halo.  Finally,
each congruence fiber is itself a finitary anti-exchange geometry on its
optional defect modules.  Thus the quotient separates the ambient geometry
into middle directions and defect directions without asserting a product
decomposition.

No representation-finiteness or Gen-finiteness hypothesis is used.

## 2. The lower-shadow adjunction

### Theorem 2.1

The map `b:K→I` is monotone and satisfies

```text
b(P)⊆G  iff  P⊆c(G),                                  (2.1)

c(G)⊆P  iff  G⊆P.                                    (2.2)
```

Consequently (1.4) holds, `c∘b=id_K`, and `b` preserves arbitrary joins:

```text
b(⋁_{K,i}P_i)=⋁_{I,i}b(P_i).                         (2.3)
```

The composite

```text
δ=b∘c:I→I                                             (2.4)
```

is a join-preserving interior retraction onto `b(K)`, with

```text
δ(G)=Cogen(add(ind G\D)).                            (2.5)
```

Its fibers equal those of `c`, and every one is

```text
c⁻¹(c(G))=[δ(G),c(G)].                               (2.6)
```

Neither `b` nor `δ` is asserted to preserve meets or the top element.

#### Proof

First let `P⊆Q` in `K`.  Meet preservation of `c` gives

```text
c(b(P)∩b(Q))=P∩Q=P.                                  (2.7)
```

The class `b(P)` is the minimum of the `P`-fiber, so

```text
b(P)⊆b(P)∩b(Q)⊆b(Q).                                 (2.8)
```

Thus `b` is monotone.

If `b(P)⊆G`, applying `c` gives `P⊆c(G)`.  Conversely, if `P⊆c(G)`,
monotonicity and fiber minimality give

```text
b(P)⊆b(c(G))⊆G.                                      (2.9)
```

This proves (2.1).  Equation (2.2) is the defining least-fixed-point
adjunction for the closure `c`.  Hence (1.4) holds, and the left adjoint `b`
preserves all joins, proving (2.3).

Claims 75--76 show that completion changes membership only on `D`; hence

```text
b(c(G))
 =Cogen(add(ind c(G)\D))
 =Cogen(add(ind G\D)),                               (2.10)
```

which is (2.5).  The remaining assertions follow from the fiber interval of
Claim 76.  ∎

### Corollary 2.2: operations on middles

For `P∈K`, put `Z_P=T∩P`.  Its lower shadow is

```text
b(P)=Cogen(F₀∪Z_P).                                  (2.11)
```

Indeed, on indecomposables

```text
ind P\D=ind F₀∪ind Z_P.                              (2.12)
```

Consequently arbitrary joins and meets of partners have middles

```text
Z_{⋁_{K,i}P_i}
 =T∩Cogen(F₀∪⋃_iZ_{P_i}),                            (2.13)

Z_{⋂_iP_i}=⋂_iZ_{P_i}.                               (2.14)
```

In (2.13), `F₀` may be replaced inside the `T`-intersection by `Z₀`:

```text
T∩Cogen(F₀∪C)=T∩Cogen(Z₀∪C)                         (2.15)
```

for every `C⊆T`.  To prove the nontrivial inclusion, embed a `T`-object into
a finite sum of `F₀`- and `C`-objects.  The image of every component map from
a `T`-object to an `F₀`-object is simultaneously a quotient of a `T`-object
and a submodule of an `F₀`-object, hence lies in `Z₀`; replacing those targets
by their images preserves injectivity.  Thus (2.13) is exactly the intrinsic
relative Cogen closure from Claims 62--64.

## 3. Defect coloring of ambient covers

### Theorem 3.1

Every cover `G≺_I H` has a unique root `X∈ind A` such that

```text
ind H\ind G={X}.                                     (3.1)
```

Moreover,

```text
c(G)=c(H)  iff  X∈D.                                 (3.2)
```

If `X∉D`, then

```text
c(G)≺_K c(H),                                        (3.3)
```

and necessarily `X∈T\Z₀`.

#### Proof

The Cogen closure on an isoclass skeleton is anti-exchange by Claim 65, and
the same is true after contraction by the closed base `F₀`.  Choose
`X∈ind H\ind G`.  The closed class `Cogen(G∪{X})` lies strictly above `G`
and below `H`, so the cover forces it to equal `H`.  If a second
`Y∈ind H\ind G` existed, then

```text
X∈Cogen(G∪{Y}),   Y∈Cogen(G∪{X}),                   (3.4)
```

contradicting anti-exchange.  This proves (3.1).

By Claim 75, two members of `I` have the same completion exactly when they
agree off `D`.  Since a cover differs only at `X`, this proves (3.2).

Suppose now that `c(G)<c(H)`.  If a partner `R` lay strictly between them,
then

```text
G⊆H∩R⊆H,

c(H∩R)=c(H)∩R=R.                                    (3.5)
```

The ambient cover makes `H∩R` equal to `G` or `H`; after completion either
choice contradicts the strict inequalities.  Hence (3.3) holds.  Finally a
cover root is outside `G⊇F₀`; if it is also outside `D`, it lies in
`T\F₀=T\Z₀`.  ∎

Thus the complete congruence has a module-theoretic edge coloring: precisely
the defect-rooted directions disappear, and every nondefect-rooted direction
survives as a cover.  Different noncanonical ambient covers can still map to
the same partner cover; the next section selects the unique lift whose lower
endpoint is already a partner.

## 4. Canonical partner-cover lifts and defect halos

### Theorem 4.1

For every partner `P`, completion gives a bijection

```text
{H∈I:P≺_I H}  ↔  {Q∈K:P≺_K Q}.                     (4.1)
```

Its inverse sends a partner cover `P≺Q` to

```text
H=P∨_I b(Q).                                         (4.2)
```

The class `H` is the unique ambient cover of `P` mapped to `Q`.

#### Proof

For `P≺_K Q`, put `H=P∨_I b(Q)`.  Join preservation gives

```text
c(H)=P∨_KQ=Q.                                        (4.3)
```

In particular `H>P`.  If `P<G<H`, then `P≤c(G)≤Q`.  The partner cover
forces `c(G)=P` or `Q`.  The first is impossible because `P` is the maximum
of its own fiber; the second puts `b(Q)⊆G`, whence `H=P∨b(Q)⊆G`, also a
contradiction.  Thus `P≺_I H`.

Conversely, let `P≺_I H`.  It cannot be contracted, since
`c(H)=P` would imply `H⊆P` by extensivity.  Theorem 3.1 gives
`P≺_Kc(H)`.  Fiber minimality gives `b(c(H))⊆H`, so

```text
P<P∨b(c(H))⊆H.                                      (4.4)
```

The ambient cover forces equality with `H`.  This proves both directions and
uniqueness.  ∎

### Corollary 4.2: legal roots

Put `Z=Z_P=T∩P`.  Legal roots above `P` admit two equivalent descriptions:

```text
Leg_T(P)
 ={X∈ind(T\Z):add(ind P∪{X})∈L_S(A)}

 ={X∈ind(T\Z):
     T∩Cogen(Z₀∪Z∪{X})=add(ind Z∪{X})}.             (4.5)
```

They biject with the partner covers of `P`.  For `X∈Leg_T(P)`, set

```text
H_X=add(ind P∪{X}),
Z_X=add(ind Z∪{X}),
Q_X=c(H_X)={Y:t(Y)∈Z_X}.                             (4.6)
```

Then `P≺_KQ_X`, every partner cover is obtained uniquely this way, and

```text
ind(Q_X\P)
 ={X}∪Halo_P(X),                                    (4.7)

Halo_P(X)
 ={Y∈D\ind P:t(Y)∈H_X}
 ={Y∈D:t(Y)∈Z_X and t(Y)∉Z}.                        (4.8)
```

In particular,

```text
T∩Q_X=Z_X=add(ind Z∪{X}).                            (4.9)
```

Thus every partner cover adds exactly one middle indecomposable and then all
newly forced defects.  Although every individual trace has finite length, no
finiteness assertion is made here for the family `Halo_P(X)`.

#### Proof

Theorem 4.1 and Theorem 3.1 show that the canonical ambient lift is
`H_X=add(ind P∪{X})` for a unique `X∈T\Z`.  This gives the first description
in (4.5).  Under the middle order-isomorphism, the same cover adds the one
root `X`; Claims 62--64 and (2.15) say exactly that `Z_X` is closed under the
displayed relative Cogen closure, which gives the second description.

Completion is identity off `D`.  For a defect `Y`, reconstruction says

```text
Y∈Q_X iff t(Y)∈H_X,

Y∈P   iff t(Y)∈P.                                   (4.10)
```

Since `t(Y)∈T`, these conditions are respectively `t(Y)∈Z_X` and
`t(Y)∈Z`.  Equations (4.7)--(4.9) follow.  ∎

If `T=Gen M` with `M` the basic split-projective generator, Claim 58 and
Claim 75 replace `t`, `F₀`, and `D` in (4.5)--(4.8) by the explicit data

```text
t=t_M,
F₀={Y:t_M(Y)∈Cogen(τM)},
D={Y:t_M(Y)≠Y and t_M(Y)∉Cogen(τM)}.                (4.11)
```

Hence `M` controls the cover roots and their entire defect halos.

## 5. The vertical geometry inside one congruence fiber

Fix `P∈K`, put `Z=Z_P`, `B=b(P)`, and define its optional-defect set

```text
E_P=ind P\ind B.                                     (5.1)
```

Because `B` and `P` have the same nondefect shadow,

```text
E_P⊆D.                                               (5.2)
```

More explicitly,

```text
E_P
 ={Y∈D:t(Y)∈Z and Y∉Cogen(F₀∪Z)}.                  (5.3)
```

The trace condition says that partner completion forces `Y`; the failure of
cogeneration says that submodule closure of the shadow does not already force
it.  These are exactly the defect coordinates that can vary inside the
fiber.

### Theorem 5.1

On subsets of `E_P`, put

```text
γ_P(S)
 =ind Cogen(B∪add S)\ind B.                         (5.4)
```

Then `γ_P` is a finitary anti-exchange closure and

```text
Fix(γ_P) ≅ [B,P]=c⁻¹(P).                             (5.5)
```

The completely join-irreducible elements of this ambient fiber interval are

```text
Cogen(B∪{Y}),   Y∈E_P.                              (5.6)
```

If `G∈[B,P]` is compact relative to this interval, then it has the unique
finite defect basis

```text
si(G)\ind B,                                        (5.7)
```

and

```text
G=Cogen(B∪add(si(G)\ind B)).                         (5.8)
```

No finite basis is asserted for a noncompact fiber element.

#### Proof

The interval `[B,P]` in `L_S(A)` is the contraction by the closed base `B`
and restriction to the closed top `P` of the global Cogen closure.  Claim 65
makes that closure finitary and anti-exchange; both properties pass to the
contraction and restriction, proving (5.4)--(5.5).  Its point closures give
(5.6), and the compact extreme-basis theorem gives (5.7)--(5.8).  The
extreme points outside the contracted base are exactly the relative split
injectives of `G` not already in `B`.  ∎

Every cover internal to `[B,P]` is therefore defect-rooted and contracted by
`c`.  The horizontal partner covers of Section 4 move between fibers; the
vertical covers of this section move inside one fiber.  The fibers need not
be Boolean, and the total interval need not be a product of the shadow
lattice with the vertical geometries.

## 6. Fixed-second-half dual

For fixed `F∈L_S(A)`, put

```text
T₀=ψ(F),   Z₀'=T₀∩F,
q_F(X)=X/r_F(X),
D*=ind A\(T₀∪F),
I_F=[T₀,mod A]⊆L_Q(A).                               (6.1)
```

With

```text
c_F(G)=add(ind G∪{X∈D*:q_F(X)∈G}),
b_F(P)=Gen(add(ind P\D*)),                           (6.2)
```

one has the dual adjoint triple

```text
b_F ⊣ c_F ⊣ inclusion.                               (6.3)
```

Ambient quotient-interval covers are contracted exactly at roots in `D*`;
the visible roots lie in `F\Z₀'`.  Every fixed-`F` partner cover has one
visible root followed by the full defect halo detected by `q_F`.
Each fiber is the corresponding finitary anti-exchange Gen geometry
on optional defects, and compact relative fiber elements have unique finite
relative split-projective bases.  Natural inclusion agrees with ambient
pretorsion order for fixed `F` and is reversed for fixed `T`.

## 7. Canonical implications

- The fixed-half quotient sits in an adjoint triple: partners have canonical
  lower-shadow representatives as well as their canonical fixed upper
  representatives.
- The entire ambient cover set is intrinsically two-colored.  Defect-rooted
  covers are precisely the contracted directions; roots in `T\Z₀` are
  precisely the visible directions.
- Partner covers are one-point mutations of the middle, but their actual
  second-half differences include the whole defect halo, for which no general
  finiteness conclusion is asserted.  Formula (4.8) gives the exact halo.
- Every congruence fiber has its own anti-exchange geometry on the optional
  defects, with point CJIs and finite split-injective bases for compact fiber
  elements.
- These statements are algebra-independent.  When `T=Gen M`, the basic
  split-projective generator gives every root and halo test through `t_M` and
  `Cogen(τM)`.
