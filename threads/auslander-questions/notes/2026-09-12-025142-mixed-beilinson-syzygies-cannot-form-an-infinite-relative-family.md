# Mixed Beilinson syzygies cannot form an infinite relative family

Date: 2026-09-12T02:51:42+09:00
Agent: /root
Status: proved/agent; a construction obstruction, not a resolution of AUS-036

Let k be any field, X=P²_k, T=O⊕O(1)⊕O(2), and
B=End_X(T). Use finite right modules throughout this note. Thus
the B-modules here are the left B^op-modules of Claim 28.
Put S=T(B)=B⊕DB, the symmetric trivial extension, and let
ι:mod B→mod S be inflation. Write

```text
P_m=Hom_X(T,O(m)),       m≥0.
```

The algebra S has dimension thirty, three simples, and Loewy
length four. In the stable category of S, Ω is an equivalence;
Ω^r below denotes the representative without projective direct
summands, for every integer r, including cosyzygies when r<0.

**Theorem.** Let R⊆mod S be a full additive summand-closed,
functorially finite rigid subcategory. Then only finitely many
isomorphism classes among

```text
{ Ω^r(ιP_m) : r∈Z, m≥0 }
```

belong to R. In particular, neither relative family of an AUS-036
subcategory of mod S contains infinitely many of these modules.
The field is arbitrary.

The syzygy degree may vary independently with m. The result also
allows arbitrary additional objects in R. It extends the earlier
obstruction for an inflated family, but does not assert finiteness
for every rigid approximation category over S.

## Rigid approximants after inflation, over every field

For a finite right S-module N define the coherent sheaf

```text
L_S(N)=(Res_B N)⊗_B T.
```

This is an ordinary tensor product. It is the zeroth cohomology
of the inverse Beilinson equivalence applied to Res_B N.

**Lemma.** If Ext¹_S(N,N)=0, then L_S(N) is locally free,
possibly zero.

**Proof.** It suffices to prove this after extension to an
algebraic closure K of k. Rigidity and the tensor construction
commute with this scalar extension; local freeness descends
faithfully flatly.

The linearization of T gives an algebraic GL₃(K) action on B_K.
It extends to S_K by

```text
g·(b,f)=(g·b, f∘g^(-1)),       b∈B_K, f∈D_K B_K.
```

This formula respects the trivial-extension multiplication.
Restriction to B_K and tensoring with T_K commute with the
action, with the corresponding pullback convention on X_K.

A rigid finite S_K-module has an open change-of-basis orbit in
its representation variety. The tangent quotient is Ext¹, and
the automorphism group is the smooth open subset of units in
its finite-dimensional endomorphism algebra. Thus the subgroup
of GL₃(K) preserving the isomorphism class of N_K contains an
open neighborhood of the identity. Its cosets are open; the
irreducibility of GL₃ forces this subgroup to be the whole group.

Consequently g^*L_S(N)_K≅L_S(N)_K for every g. The non-locally-free
locus is a closed invariant subset of P²_K. It is proper by
generic freeness and therefore empty by transitivity on closed
points. This argument works in every characteristic. ∎

In particular, rigidity of Res_B N is not needed. Extending the
group action to S is what permits the every-field conclusion;
the arbitrary-transfer theorem of Claim 28 used uncountability
instead.

Fix the rational point x=[1:0:0] and put R_x=Hom_X(T,O_x).
The Beilinson equivalence gives

```text
L_S(ιP_m)=O(m),          L_S(ιR_x)=O_x,
Hom_S(ιP_m,ιR_x)=Hom_X(O(m),O_x)=k.
```

The last equality is the map induced by L_S, so this functor is
faithful on this particular endpoint Hom space. There is no
assertion of faithfulness on arbitrary morphisms.

For each finite rigid N choose b so that L_S(N) embeds in a
finite sum of O(b). Such an embedding follows by globally
generating a twist of the dual vector bundle. If m>b, every
composition

```text
ιP_m → N → ιR_x
```

is zero: after L_S its first map is zero, and the endpoint Hom
map is injective. The same reasoning can be carried out over K
and descended if desired.

It follows that a contravariantly finite rigid subcategory of
mod S contains only finitely many ιP_m. Otherwise its right
approximation N→ιR_x would have to factor a nonzero map from
one of the ιP_m with m>b(N).

## Approximation properties pass through the stable category

We will use a general fact for a finite-dimensional self-injective
algebra S. If R is rigid and functorially finite, then
R⁺=add(R∪proj S) has the same properties. Its image in the
stable category is functorially finite and rigid, and the same
is true after applying any fixed power of Ω.

For completeness, ordinary approximations descend to stable
approximations. Conversely, suppose a stable right approximation
of M is represented by f:N→M. Append a projective cover p:P→M.
Any map from an object of the lifted subcategory differs from a
factorization through f by a map factoring through a finite
projective Q. Every Q→M lifts along p, so (f,p):N⊕P→M is an
ordinary right approximation. Dually append an injective envelope
M→I to a representative of a stable left approximation. A map
M→Q with Q projective-injective extends along this envelope,
giving the ordinary left factorization. All projectives are
included in the lifted subcategory.

The identity

```text
Ext¹_S(U,V)=Hom_stable S(U,Ω^(-1)V)
```

shows that a stable shift preserves rigidity. Nonprojective
indecomposables remain indecomposable under Ω; their stable
isomorphism classes determine their ordinary isomorphism classes.
Thus fixed shifts preserve the relevant finiteness question.

## Three shifts amount to a line-bundle twist

Give S=T(B) its usual grading, with B in degree zero and DB in
degree one. Since gl.dim B=2, Happel's equivalence and the
Beilinson equivalence give

```text
Db(coh X) ≅ Db(mod B) ≅ stable mod^Z S.
```

The second equivalence is normalized to send an ordinary
B-module to its inflation concentrated in degree zero. Let K
denote the composite followed by forgetting the grading. Thus
K(O(m))=ιP_m for m≥0, and K(E[1])=Ω^(-1)K(E).

The graded shift (1) corresponds to ν_B[1]. The Serre functor
on Db(coh P²) is E↦E(−3)[2]. Forgetting the grading therefore
gives the natural stable isomorphism

```text
K(E(−3)[3]) ≅ K(E).
```

In particular, for every n,s∈Z,

```text
K(O(n)[s+3]) ≅ K(O(n+3)[s]).                         (1)
```

For example Ω^(-3)(ιP_m)≅ιP_(m+3) stably for m≥0.
The sign in (1) matters: a positive cohomological shift is a
cosyzygy.

The exact literature inputs are as follows.

- Herschend–Iyama–Oppermann, *n-representation infinite algebras*,
  [arXiv:1205.1272v1](https://arxiv.org/abs/1205.1272v1),
  `references/items/arxiv/1205.1272v1/source/arxiv-source.tex`,
  lines 599–625: the Beilinson equivalence and the Serre twist.
- Happel–Keller–Reiten, *Bounded derived categories and repetitive
  algebras*, [arXiv:math/0702302v1](https://arxiv.org/abs/math/0702302v1),
  `references/items/arxiv/math-0702302v1/source/arxiv-source.tex`,
  lines 350–358: the embedding extends the identity on ordinary
  modules in degree zero and is an equivalence in finite global
  dimension. That source uses left modules; apply it to B^op.
- Chan–Darpö–Iyama–Marczinzik, *Periodic trivial extension algebras
  and fractionally Calabi–Yau algebras*,
  [arXiv:2012.11927v4](https://arxiv.org/abs/2012.11927v4),
  `references/items/arxiv/2012.11927v4/source/arxiv-source.tex`,
  lines 497–521: the right-module graded equivalence and the
  correspondence ν_B↔Ω∘(1). Lines 420–435 recall that forgetting
  the grading preserves indecomposability and projective covers.

These inputs identify the functors used here. The approximation
obstruction and its application to AUS-036 are agent proofs, not
statements attributed to those sources. The new Happel–Keller–Reiten
source was fetched with the repository helper; no PDF extraction
or rendering was needed.

## Both directions of an infinite family are excluded

By (1), every object in the displayed syzygy family has a stable
representative

```text
K(O(n)[s]),       n∈Z, s∈{0,1,2}.                    (2)
```

Indeed write −r=s+3q and apply (1) q times to obtain n=m+3q.
There are only finitely many pairs in (2) when n is bounded in
both directions. Hence an infinite set of isomorphism classes
contains infinitely many representatives with one fixed s and
n unbounded above or unbounded below. This argument needs no
uniqueness assertion for the normal form.

If n is unbounded above, apply the fixed stable shift [−s] to
R⁺. Its ordinary lift, including the projectives, is still
functorially finite and rigid by the preceding argument. It
contains infinitely many ιP_n with n≥0, contrary to the right
approximation obstruction.

For the other direction, apply the fixed shift [2−s]. For n≤−3,
the Beilinson image of O(n)[2] is the ordinary module

```text
Q_n=Ext²_X(T,O(n)),
(Q_n)_i = D H⁰(X,O(i−n−3)),       i=0,1,2.          (3)
```

All other cohomology vanishes. Thus K(O(n)[2])=ιQ_n.

The algebra B has an involutive anti-automorphism α which reverses
vertices i↦2−i and preserves each arrow's polynomial label. The
commutativity relations are preserved by reversal. If D_α is
k-duality followed by transport along α, the vertex spaces of
D_α P_t are D H⁰(O(t−2+i)), and its arrow maps are the dual
multiplication maps. Serre duality in (3) consequently gives

```text
Q_n ≅ D_α P_(−n−1).                                 (4)
```

The anti-automorphism extends to T(B) by the dual action on DB.
Hence D_α is a duality on mod S commuting with inflation. It
preserves rigidity and interchanges the two approximation
properties. Applying it to the shifted category produces a
functorially finite rigid category containing infinitely many
ιP_(−n−1). The right approximation obstruction again contradicts
this. Equivalently, the negative direction is excluded by a left
approximation before duality. This proves the theorem.

For the final assertion, Claim 37 proves that both P(C) and I(C)
are functorially finite rigid subcategories for every AUS-036
category C. Apply the theorem separately to them.

## Canonical implications

Claim 28 now excludes arbitrary mixtures of syzygies and cosyzygies
of the inflated Beilinson family over this fixed symmetric algebra,
over every field. Its arbitrary-transfer statement for other
algebras retains its uncountable algebraically closed hypothesis.
The full AUS-036 campaign remains unresolved. In particular, this
proof does not classify arbitrary rigid S-modules or prove a
finiteness theorem for all functorially finite rigid subcategories
of mod S.
