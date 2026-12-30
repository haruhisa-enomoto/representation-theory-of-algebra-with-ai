Date: 2026-07-21 01:35:15 JST
Agent: codex
Type: proof and structural reduction

# Defect completion, interval quotients, and stable splitness

## 1. Outcome

This note gives an algebra-independent description of the entire partner
lattice for a fixed half.  It strengthens the coverage criterion of Claim 73
and explains exactly what remains when coverage fails.

Fix `T∈L_Q(A)` and put

```text
F₀=φ(T),   Z₀=T∩F₀,   t=t_T,
D(T)=ind A \ (T∪F₀),
I_T=[F₀,mod A]⊆L_S(A).                              (1.1)
```

The members of `D(T)` are the trace defects from Claim 73.  For every
`G∈I_T`, define

```text
c_T(G)={X:t(X)∈T∩G}.                               (1.2)
```

Then `c_T(G)` is the least partner of `T` containing `G`, and on
indecomposables it has the simple pointwise form

```text
c_T(G)
 =add(ind G ∪ {X∈D(T):t(X)∈G}).                    (1.3)
```

Thus

```text
G is a partner of T
iff for every X∈D(T), t(X)∈G ⇒ X∈G.                (1.4)
```

The map `c_T` is not merely a closure: it preserves arbitrary meets as well
as all joins into its fixed lattice.  Consequently

```text
Partners(T)≅I_T/ker(c_T)                            (1.5)
```

as complete lattices.  This gives an exact upper-interval quotient model for
every fixed half, with no representation-finiteness or Gen-finiteness
hypothesis.

The quotient controls ordinary limits sharply.  Meet-irreducibles transfer
literally from `I_T`.  Join-irreducibles transfer through the bottom elements
of the congruence fibers.  For an arbitrary defect set, the canonical
upper-interval representatives are exactly the JIs generated under `Cogen`
by their nondefect part.
If `D(T)` is finite, every noncompact ordinary JI has this property, so
completion cannot create or destroy a join-limit family; it may only shift
its representative on `D(T)`.

Finally, the coverage condition `D(T)=∅` has a conceptual interpretation.
In the ideal quotient by the minimum middle `Z₀`, the induced pointed torsion
theory is objectwise split.  When that quotient is abelian, this is the usual
`Ext¹`-vanishing condition for a split torsion pair.

## 2. Exact defect completion

### Theorem 2.1

For `G∈I_T`, put `Z_G=T∩G`.  Then the class in (1.2) is a pretorsion partner
of `T` and is the least such partner containing `G`.

For every indecomposable `X`,

```text
X∈c_T(G) iff
  X∈G,      when X∉D(T),
  t(X)∈G,   when X∈D(T).                            (2.1)
```

Consequently, (1.3)--(1.4) hold.  Equivalently, `G` is a partner precisely
when on every defect the two membership conditions agree:

```text
X∈G iff t(X)∈G.                                    (2.2)
```

The implication from left to right is automatic for every submodule-closed
`G`; only the reverse implication is a partner condition.

#### Proof

Since `G` is submodule-closed and `Z_G⊆G`,

```text
T∩Cogen Z_G⊆T∩G=Z_G.
```

The reverse inclusion is tautological, so

```text
Z_G=T∩Cogen Z_G.                                   (2.3)
```

Moreover `Z₀⊆Z_G`.  Claim 42 therefore makes

```text
α_{Z_G}(T)={X:t(X)∈Z_G}                            (2.4)
```

a partner of `T`.

If `Y∈G`, then `t(Y)⊆Y`; submodule closure puts `t(Y)` in `G`, while the
definition of trace puts it in `T`.  Thus `G⊆α_{Z_G}(T)`.  If `P` is any
partner containing `G`, then

```text
Z_G=T∩G⊆T∩P,
```

and reconstruction gives

```text
α_{Z_G}(T)⊆α_{T∩P}(T)=P.                            (2.5)
```

This proves minimality and identifies `c_T(G)` with (2.4).

If `X∈c_T(G)\G`, then `X∉T`, because `X∈T` would give `t(X)=X∈G`.
Also `X∉F₀` because `F₀⊆G`.  Hence `X∈D(T)`.  Conversely, for `X∈D(T)`,
the trace already lies in `T`, so

```text
X∈c_T(G)
iff t(X)∈T∩G
iff t(X)∈G.                                        (2.6)
```

Outside `D(T)`, completion therefore changes nothing.  This proves
(2.1)--(2.2).  ∎

### Corollary 2.2: localization of the pair criterion

For `G∈I_T`, Claim 1's trace/reject identities need be checked only on the
defect modules `D(T)`.

Indeed, if `X∈T`, then `t(X)=X`, so the reject identity is tautological,
while quotient closure of `T` gives

```text
t(X/r_G(X))=X/r_G(X)=t(X)/r_G(X).
```

If `X∈F₀⊆G`, then

```text
r_G(X)=r_G(t(X))=0,
```

and again both identities are automatic.  Theorem 2.1 says that their
collective content on the remaining indecomposables is exactly (1.4).

### Corollary 2.3: the split-projective-generator form

If `T=Gen M` with `M` the basic Gen-minimal, equivalently split-projective,
generator, Claim 58 gives

```text
F₀={Y:t_M(Y)∈Cogen(τM)}.                            (2.7)
```

Hence

```text
D(T)
 ={X∈ind A:t_M(X)≠X and t_M(X)∉Cogen(τM)},         (2.8)
```

and the whole fixed-half lattice has the concrete description

```text
Partners(T)
 ={G∈L_S(A):
      F₀⊆G and
      [t_M(X)∈G ⇒ X∈G for every X∈D(T)]}.           (2.9)
```

Thus `M` describes not only the minimum partner but every available second
half.

## 3. The complete interval quotient

### Theorem 3.1

The map

```text
c_T:I_T→Partners(T)                                (3.1)
```

is an extensive closure retraction, the left adjoint of the inclusion, and a
surjective complete lattice homomorphism.  In particular, for every family
`{G_i}⊆I_T`,

```text
c_T(⋂_iG_i)=⋂_ic_T(G_i),                           (3.2)

c_T(⋁_{I_T,i}G_i)=⋁_{Partners(T),i}c_T(G_i).        (3.3)
```

Consequently (1.5) holds and `ker(c_T)` is a complete lattice congruence.

#### Proof

Theorem 2.1 says exactly that `c_T` is the least-partner closure on `I_T`,
so it is a retraction onto its fixed points and is left adjoint to their
inclusion.  This proves (3.3).

For meets, use (1.2):

```text
X∈c_T(⋂_iG_i)
iff t(X)∈T∩⋂_iG_i
iff t(X)∈T∩G_i for every i
iff X∈⋂_ic_T(G_i).                                  (3.4)
```

Thus (3.2) holds, including the nullary operation.  ∎

Directed joins of partners are their ordinary directed unions in `I_T`.
Indeed, if `G=⋃_iG_i` and `t(X)∈G`, finite length and directedness put the
finitely many indecomposable summands of `t(X)` in one `G_i`; partnerhood of
that stage puts `X` there as well.  This observation will be used for
compactness below.

### Corollary 3.2: the nondefect-shadow model

Put

```text
U_T=ind A\D(T)=ind T∪ind F₀.                         (3.5)
```

Then the congruence kernel simply forgets defect membership:

```text
c_T(G)=c_T(H)
 iff ind G∩U_T=ind H∩U_T.                           (3.6)
```

Indeed, equality of the completions forces equality off `D(T)` by (2.1).
Conversely, if the two classes agree there, then for every defect `X` all
indecomposable summands of `t(X)` lie in `T⊆U_T`; hence `t(X)∈G` iff
`t(X)∈H`, and (2.1) gives equal completions.

There is consequently a defect-free closure model.  On subsets of `U_T` put

```text
κ_T(S)=U_T∩ind Cogen(F₀∪add S).                     (3.7)
```

The natural partner lattice is isomorphic to `Fix(κ_T)` via

```text
P ↦ ind P∩U_T,

S ↦ add(S∪{X∈D(T):t(X)∈add S}).                  (3.8)
```

To see this, the shadow of any `G∈I_T` is fixed by (3.7): since
`Cogen(ind G∩U_T)⊆G`, closing its shadow creates no new nondefect
object.  Conversely, if `κ_T(S)=S`, then
`B=Cogen(F₀∪add S)` lies in `I_T` and has shadow `S`; its completion is
the second class in (3.8).  Formula (2.1) proves the displayed reconstruction.
Thus (3.6) identifies the quotient not only abstractly but as the closure
lattice of nondefect shadows.  Defect traces determine how a shadow is
reinserted into `mod A`, not the order among the shadows.

## 4. Congruence fibers and their bottom elements

For a partner `P`, define

```text
P°=add(ind P\D(T)),
b_T(P)=Cogen(P°).                                   (4.1)
```

### Proposition 4.1

The congruence fiber over `P` is the interval

```text
c_T⁻¹(P)=[b_T(P),P]⊆I_T.                            (4.2)
```

In particular, `b_T(P)` is the unique minimum and `P` the unique maximum of
the fiber.

#### Proof

Every `G` in the fiber agrees with `P` outside `D(T)` by (2.1), so it
contains `P°` and hence contains `Cogen(P°)`.  Thus `b_T(P)` is below every
fiber member.

It remains to show that `c_T(b_T(P))=P`.  If `X∈P∩D(T)`, partner
reconstruction gives `t(X)∈P`.  Every indecomposable summand of `t(X)` lies
in `T`, hence outside `D(T)`, so

```text
t(X)∈P°⊆b_T(P).                                    (4.3)
```

Completion therefore contains `X`.  If `X∈D(T)\P`, reconstruction gives
`t(X)∉P`; since `b_T(P)⊆P`, completion does not add `X`.  Outside the defect
set, completion agrees with its input.  Hence it adds exactly the missing
defects of `P` and yields `P`.

Finally, if `b_T(P)⊆G⊆P`, monotonicity gives

```text
P=c_T(b_T(P))⊆c_T(G)⊆c_T(P)=P,
```

so the entire interval is the fiber.  ∎

## 5. Exact irreducible and compactness transfer

Write `K_T=Partners(T)` in natural inclusion order.
Here `JI` and `CJI` exclude the bottom element, and compactness or
cocompactness is always relative to the displayed lattice.

Claim 65 makes `L_S(A)` algebraic, and so is its principal filter `I_T`:
every `q∈I_T` is the directed join of the relative compact elements
`F₀∨k`, where `k` ranges over the compact elements of `L_S(A)` below `q`.
Indeed, if `F₀∨k` lies below a directed join in `I_T`, compactness of `k`
puts it below one member, which already contains `F₀`.  This supplies the
algebraicity used below.

### Theorem 5.1: join side

For every partner `P`,

```text
P∈JI(K_T)  iff b_T(P)∈JI(I_T),

P∈CJI(K_T) iff b_T(P)∈CJI(I_T).                    (5.1)
```

Moreover,

```text
P is compact in K_T
iff b_T(P) is compact in I_T.                       (5.2)
```

Thus every ordinary noncomplete natural JI of a fixed-half lattice has a
unique ordinary noncomplete upper-interval JI at the bottom of its congruence
fiber.  No defect set, finite or infinite, creates a limit JI without such an
interval lift.

#### Proof

Put `b=b_T(P)`.  If `P` is join-irreducible and `b=G∨H` in `I_T`, applying
`c_T` gives

```text
P=c_T(G)∨c_T(H).
```

One closure, say `c_T(G)`, is `P`.  Fiber minimality gives `b⊆G`, while
`G⊆b`; hence `G=b`.  Thus `b` is join-irreducible.

Conversely, assume `b` is join-irreducible and

```text
P=A∨_{K_T}B,
```

with `A,B≤P`.  Put `a=A∩b` and `d=B∩b`.  Meet preservation gives

```text
c_T(a)=A,   c_T(d)=B.                               (5.3)
```

Therefore `c_T(a∨d)=P`.  Since `a∨d⊆b`, fiber minimality forces
`a∨d=b`.  Join-irreducibility of `b` gives `a=b` or `d=b`, and (5.3) then
gives `A=P` or `B=P`.  Hence `P` is join-irreducible.  The same proof with an
arbitrary family gives the complete statement.

For (5.2), first suppose `b` is compact in `I_T`.  Since inclusion
`K_T→I_T` preserves directed joins, its left adjoint `c_T` sends compact
elements to compact elements; hence `P=c_T(b)` is compact in `K_T`.

Conversely, write `b` as the directed join of the compact elements below it
in the algebraic interval `I_T`.  Applying `c_T` expresses `P` as the
directed join of their closures.  Compactness of `P` gives a compact
`k≤b` with `c_T(k)=P`.  Fiber minimality gives `b≤k`, so `b=k` is compact.
This proves (5.2).  A compact binary JI in a complete lattice is completely
join-irreducible, so the final limit assertion follows from (5.1)--(5.2).
∎

### Corollary 5.2: exact survival locus for arbitrary defects

Completion and fiber bottom restrict to inverse bijections

```text
{q∈JI(I_T):q=Cogen(add(ind q\D(T)))}
  ↔ JI(K_T),

q ↦ c_T(q),   P ↦ b_T(P).                              (5.4)
```

The same statement holds with `JI` replaced by `CJI`.  After restricting to
noncompact elements it gives the exact ordinary noncomplete JI
correspondence for every defect set, finite or infinite.

Indeed, completion changes membership only on `D(T)`.  Hence for every
`q∈I_T`,

```text
b_T(c_T(q))
 =Cogen(add(ind c_T(q)\D(T)))
 =Cogen(add(ind q\D(T))).                            (5.5)
```

Thus the displayed cogeneration condition says precisely that `q` is the
bottom of its congruence fiber.  Theorem 5.1 now gives both directions and
shows that the two displayed maps are inverse.  Its compactness equivalence
gives the noncompact restriction.  ∎

More generally, without assuming that `q` itself is irreducible, (5.5) gives

```text
c_T(q)∈JI(K_T)
 iff Cogen(add(ind q\D(T)))∈JI(I_T),                 (5.6)
```

with the analogous `CJI` and compactness tests.  Thus a nonminimal member of
a fiber may have irreducible image; (5.4) singles out the unique canonical
representative rather than every preimage of that irreducible.

In particular, an interval limit JI fails to survive as the canonical lift
exactly when it contains genuinely defect-supported information: deleting
all defect indecomposables and closing under `Cogen` makes it smaller.  This
is an exact criterion, not merely a finite-defect approximation.

At the complete level this specializes to the known point-hull theorem.
Claim 65 and relative anti-exchange identify the CJIs of `I_T` as

```text
q_X=Cogen(F₀∪{X}),   X∉F₀.                         (5.7)
```

The point-closure extreme property gives

```text
Cogen(add(ind q_X\D(T)))=q_X
 iff X∉D(T)
 iff X∈T\Z₀.                                        (5.8)
```

Indeed, if `X∈D(T)`, deleting the defects deletes the indispensable root
`X`; if `X∉D(T)`, the retained class still contains `X` and hence
cogenerates all of `q_X`.  Corollary 5.2 therefore recovers precisely Claim
64's partner point hulls indexed by `ind(T\Z₀)`.

### Theorem 5.3: meet side

For every partner `P`,

```text
P∈MI(K_T)  iff P∈MI(I_T),

P∈CMI(K_T) iff P∈CMI(I_T),                          (5.9)
```

and

```text
P is cocompact in K_T
iff P is cocompact in I_T.                          (5.10)
```

Thus natural meet-irreducibles transfer literally, not merely through a
fiber endpoint, and no finiteness condition on `D(T)` is required.

#### Proof

The forward implication in (5.9) uses meet preservation.  If

```text
P=G∩H
```

in `I_T`, then

```text
P=c_T(G)∩c_T(H).
```

If `G,H` are both strict above `P`, extensivity makes `c_T(G),c_T(H)` strict
above `P`, contradicting meet-irreducibility in `K_T`.  The reverse
implication is immediate because partner meets are ambient intersections.
The same argument works for arbitrary families and proves the complete
statement.

If `P` is cocompact in `I_T`, (5.10) follows because filtered partner meets
are the same ambient meets.  Conversely, suppose `⋂_iG_i⊆P` for a filtered
family in `I_T`.  Monotonicity and (3.2) give

```text
⋂_ic_T(G_i)=c_T(⋂_iG_i)⊆c_T(P)=P.                  (5.11)
```

Cocompactness in `K_T` gives `c_T(G_i)⊆P` at one stage, and extensivity gives
`G_i⊆P`.  Hence `P` is cocompact in `I_T`.  ∎

In ambient pretorsion order the fixed-`T` fiber is reversed.  Therefore
Theorem 5.3 gives all of its ordinary and complete join-irreducibles directly
from the upper interval, while Theorem 5.1 controls its meet-irreducibles by
fiber bottoms.

## 6. Finite defects and exact limit preservation

Assume now that

```text
d=|D(T)|<∞.                                         (6.1)
```

Put

```text
B(T)=D(T)∪⋃_{X∈D(T)}ind(t(X)).                      (6.2)
```

Then partnerhood is determined by the finite Horn system

```text
ind(t(X))⊆ind G ⇒ X∈G,   X∈D(T),                   (6.3)
```

so it depends only on membership inside the finite set `B(T)`.  Also

```text
c_T(G)\G⊆D(T),                                     (6.4)
```

and every congruence fiber has at most `2^d` elements.

### Theorem 6.1

Completion induces a bijection

```text
{noncompact JIs of I_T}
  ↔ {noncompact JIs of K_T},

q ↦ c_T(q),   P ↦ b_T(P).                          (6.5)
```

Thus finite defects preserve the ordinary noncomplete JI family exactly up
to finite movement inside the congruence fibers.  Theorem 5.3 says separately
that the noncomplete MIs are exactly those upper-interval MIs which satisfy
the Horn partner conditions, with no movement of their representatives.

#### Proof

It remains only to show that every noncompact JI `q` of `I_T` is the minimum
of its fiber.  Let `h=b_T(c_T(q))`.  If `h<q`, then (6.4) makes `q\h` finite,
and

```text
q=h∨(F₀∨⋁_{X∈ind(q\h)}Cogen X).                    (6.6)
```

The second factor is compact relative to `I_T`.  It is strict below `q`,
since otherwise `q` would be compact.  Equation (6.6) would therefore be a
binary decomposition of `q` into two strict factors, a contradiction.
Hence `h=q`.  Theorems 5.1 and (5.2) now show that `c_T(q)` is a noncompact
JI and that (6.5) consists of inverse maps.  ∎

Finite movement cannot be replaced by literal same-element preservation.
Here is an abstract sharp warning satisfying all the lattice properties
above.  Let

```text
L=0⊕((ω+1)×2),                                     (6.7)
```

the ordinal sum of a new bottom with the product, and define

```text
c(0)=0,
c(n,ε)=(n,1).                                      (6.8)
```

This is an extensive complete meet- and join-preserving closure with fibers
of size at most two.  Its fixed lattice is the chain

```text
0<(0,1)<(1,1)<⋯<(∞,1).
```

The top `(∞,1)` is a noncompact JI there, but in `L`

```text
(∞,1)=(∞,0)∨(0,1)                                  (6.9)
```

is reducible.  Its fiber bottom `(∞,0)` is the corresponding ambient
noncompact JI from (6.5).  This is an abstract lattice warning, not a claimed
module-category realization.

## 7. Fixed-second-half dual

Fix `F∈L_S(A)` and put

```text
T₀=ψ(F),   Z₀'=T₀∩F,
q_F(X)=X/r_F(X),
D*(F)=ind A\(T₀∪F),
I_F=[T₀,mod A]⊆L_Q(A).                              (7.1)
```

For `G∈I_F`, its least fixed-`F` first-half partner is

```text
c_F(G)
 =add(ind G∪{X∈D*(F):q_F(X)∈G}).                   (7.2)
```

Thus `c_F:I_F→Partners(F)` is the dual complete quotient/retraction.  The
Horn test is

```text
q_F(X)∈G ⇒ X∈G,   X∈D*(F),                         (7.3)
```

For a partner `P` of `F`, the dual fiber bottom is

```text
b_F(P)=Gen(add(ind P\D*(F))),

c_F⁻¹(P)=[b_F(P),P]⊆I_F.                             (7.4)
```

With this replacement of `Cogen` by `Gen`, all irreducible, compactness,
finite-defect, and limit-transfer statements above dualize verbatim.  Natural
inclusion for a fixed second half agrees with ambient pretorsion order; for a
fixed first half it is reversed.

## 8. Stable-quotient interpretation of coverage

The final result applies to an arbitrary pretorsion pair, not only a minimum
pair.

### Theorem 8.1

Let `(T,F)` be a pretorsion theory, put `Z=T∩F`, and let

```text
π:mod A→Q=mod A/[Z]                                 (8.1)
```

be the ideal quotient.  Claim 36 sends `(T,F)` to a pointed torsion theory
`(πT,πF)` in `Q`.  Then

```text
ind A⊆T∪F
iff (πT,πF) is objectwise split,                    (8.2)
```

where objectwise split means that every object of `Q` is a direct sum of an
object in `πT` and one in `πF`.

The indecomposables outside `T∪F` are exactly the mixed indecomposables of
the stable torsion theory.  If `Q` is abelian, (8.2) is further equivalent to

```text
Ext¹_Q(πF,πT)=0.                                    (8.3)
```

#### Proof

Let `X` be an indecomposable not in `Z`.  Its stable endomorphism ring is

```text
End_Q(πX)=End_A(X)/[Z](X,X).                        (8.4)
```

The denominator is a proper ideal: if it contained a unit, `X` would be a
summand of a `Z`-object and hence would lie in the summand-closed class `Z`.
Every proper ideal of the local ring `End_A(X)` lies in its radical, and its
quotient in (8.4) is again local.  Thus every surviving ambient indecomposable
remains indecomposable in `Q`.  Distinct surviving ambient indecomposables
also remain nonisomorphic: a stable isomorphism `f:X→Y` with stable inverse
`g` makes both `gf` and `fg` equal to an identity modulo a radical ideal,
hence units in the ambient endomorphism rings.  Therefore `f` is already an
ambient isomorphism.  Every quotient object retains its finite ambient
indecomposable decomposition after the zero `Z`-summands are removed.

Relative-orthogonal reconstruction, equivalently Claim 41's replete inverse
images, gives

```text
π⁻¹(πT)=T,   π⁻¹(πF)=F.                             (8.5)
```

Therefore the nonzero indecomposables of `Q` lying in neither torsion half
are exactly the images of `ind A\(T∪F)`.  The quotient has Krull--Schmidt
decompositions inherited from `mod A`, so every object is a torsion/torsion-
free direct sum exactly when every indecomposable lies in one of the two
halves.  This proves (8.2).

If `Q` is abelian, objectwise splitness is the ordinary split-torsion-pair
condition.  Its canonical sequences split exactly when every extension of a
torsion-free object by a torsion object splits, which is (8.3).  ∎

For the minimum pair `(T,φ(T))`, Theorem 8.1 says that Claim 73's trace
dichotomy is precisely stable splitness.  The finite-defect condition means
that this stable torsion theory has only finitely many mixed indecomposable
objects.

## 9. Canonical implications

- Every natural fixed-half partner lattice is a complete lattice quotient of
  the ordinary upper interval above its minimum partner.
- Partner completion and the pair criterion are supported exactly on the
  defect modules `ind A\(T∪φ(T))`; for `T=Gen M`, equations (2.8)--(2.9)
  express the entire lattice using `M` and `τM`.
- Meet-irreducibles and cocompacts transfer literally from the upper
  interval.  Join-irreducibles and compacts transfer exactly through the
  bottoms of the congruence fibers.
- For arbitrary defects, the exact upper-interval representatives of natural
  partner JIs are the JIs `q` satisfying
  `q=Cogen(add(ind q\D(T)))`; the same criterion preserves complete
  irreducibility and compactness.
- Finite defect gives finite congruence fibers and a bijection of the
  noncomplete JIs with their upper-interval counterparts, allowing only
  finite shifts.  Noncomplete MIs are exactly the upper-interval MIs that
  satisfy the defect Horn conditions, with no shift.
- Indecomposable coverage is the module-side form of a split pointed torsion
  theory in the stable quotient; in the abelian case it is ordinary
  `Ext¹(πF,πT)=0`.
