# Invariance of infinite almost torsion bricks under surviving algebra quotients

Date: 2026-12-22T07:40:05+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [annihilator ideal](2026-12-22-073844-annihilator-ideals-of-infinite-labels-and-corank-under-algebra-quotients.md) of I=[u,s] for
a finite-dimensional E-finite algebra A over any field k.
Let J⊆J_I, B=A/J, q the restriction of torsion classes, and
K=[qu,qs] the corresponding maximal interval avoiding all
functorially finite classes. Write W=s∩u^⊥ and W_B=W∩mod B.
As before P(u),N(s) denote the two lists of relative simples.

## The conclusions

1. For **every** G over B the following comparisons hold
   under the listed hypotheses. For any P∈P(u), N∈N(s),

       Ext¹_B(P,N) → Ext¹_A(P,N)

   is an isomorphism. One may replace N by G when every
   finite submodule of G embeds into a member of N(s).
   In particular this applies to the whole pure subquotient
   category for K. Dually one can replace P using finite
   quotients.
2. For each t∈I one has equality under restriction of scalars

       B^B_{qs}(qt) = B^A_s(t)                                 (1)

   of the [categories with pure heart subquotients](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md).
   The ordinary module subquotients in their shifted heart
   description are identical. In particular **the entire
   semibrick** of infinite almost torsion types with
   annihilator s at t is exactly the one with annihilator
   qs at qt. This includes their ordinary endomorphism rings,
   the field of the family and all the pure filtrations.
   The equivalences for moving along the two intervals agree
   and the universal extensions by the wide categories agree.
3. Taking J=J_I, one can therefore make every one of these
   infinite bricks faithful simultaneously, with the same
   category in (1) and the same corank. In this quotient
   every sufficiently long label of **either** list is
   faithful. Every object of the two lists over the original
   algebra is a module over this same quotient.

We do not assume that every module in the common core is
annihilated by J. Statement (1) concerns a specific hereditary
subcategory, which for t=u lies in that core.

## Multiplying an extension

An extension of a B-module P by a B-module N as A-modules
determines the map

    β : J⊗_A P → N,     j⊗x ↦ j x̃,

where the tilde denotes a lift to the middle module. This is
independent of choices, additive and k-linear on extension
classes, and natural by pullback and pushout. Its vanishing
is exactly the condition that the extension be defined over
B. Restriction on Ext¹ is injective since the subcategory
is full.

Suppose β≠0 with P,N from the two indicated lists. By
[interpolation and its finite estimates](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md#finite-estimates)
take growing P_i∈P(u), N_i∈N(s) such that

    hom(P_i,P) ≥ c |P_i|,           hom(N,N_i) ≥ c |N_i|

for some c>0, with dimensions over k and |−| the ordinary
dimension. Both sequences are annihilated by J. Every nonzero
map on the first side is epic and on the second monic.
Consequently for some c′>0 one can take

    P_i ↠ P^{a_i},       N^{b_i} ↪ N_i,
    a_i ≥ c′|P_i|,       b_i ≥ c′|N_i|.

For instance, in adding a new copy to an embedding project
linearly onto the already embedded sum of r copies and
require this projection to vanish on the new copy. This
costs at most r|N|² conditions. Use k-duality for the other
side. This proof avoids any splitting assumptions on brick
endomorphism rings.

Pull back along each of the a_i components and push out along
each of the b_i components. The resulting a_i b_i classes
in Ext¹_A(P_i,N_i) are independent. Indeed their β-maps
are independent, by surjectivity after tensoring on the
source and the joint injection on the target. On the
intermediate direct sums they place the same nonzero β
in different entries. This contradicts
[the moving Ext¹ bound](2026-12-22-063341-subquadratic-moving-first-extensions-over-every-field.md), since both
sequences approach the common profile set by
[the simultaneous label theorem](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md).
This proves the first comparison.

Now an extension by G as stated comes from an extension by
a finite submodule, since P is finitely presented with finite
syzygies. Push the latter extension out by an embedding into
a member of N(s). Its β vanishes there, hence already on the
finite submodule. Dualizing the finite argument gives the
comparison for extensions of finite quotients of a member
of P(u) by N. More explicitly pull back by a surjection from
such a P and use right exactness of tensor. For an arbitrary
G all of whose finite quotients are quotients of such P,
an extension by finite N has β defined on J⊗_A G. If it is
nonzero, the extension descends by pullback from some finite
quotient of G. Indeed embed N into a finite injective E over
A. Every class is the pullback of E→E/N along a map G→E/N,
which factors through its finite image. The comparison
there gives β=0. This proves 1.

## The easy restriction at all points

Write H_t for the large tilted heart. Restriction from B to
A is exact and faithful between the large tilted hearts at
qt,t. This follows by restriction of torsion decompositions
and filtered colimits, or the derived restriction and the
two cohomologies. For modules over B purity as ordinary
modules is the same over both rings, by the finite equations
test.

Every object M of the right side of (1) is annihilated by J
by the annihilator theorem. The subobjects of M[1] over A
are all shifted and so are the quotients. They are therefore
ordinary submodules with ordinary torsion-free quotient,
hence the same over B. Conversely every heart subobject
over B is also one over A. The same proof applies to
subquotients, so all the purity properties hold over B.
In particular the simple subquotients stay simple. Their
finite annihilator restricts to qs, proving inclusion in
the left side of (1).

## The reverse inclusion at u

Let M belong to the left side at qu. Every finite ordinary
submodule of M embeds in a member of N(qs)=N(s) by the
finite submodule theorem used in the annihilator calculation.
We claim M[1] has no nonzero degree-zero subobject over A at
u. Otherwise there is such an inclusion from a P∈P(u):
any nonzero module in Gen u contains a finite nonzero
u-submodule and then a minimal one. This inclusion into
the degree-zero term is also monic in the tilted heart.

The inclusion P→M[1] then gives an extension of P by M
whose middle module lies in the large u-free class.
By 1 this middle module is annihilated by J, so the same
inclusion exists in the heart over B. This contradicts
the pure subquotient hypothesis.

For an arbitrary subobject of M[1] over A first take its
degree −1 part with shift, which is another subobject.
This gives an ordinary submodule with quotient in the
large u-free class. Hence the resulting shifted subobject
and quotient are the ones over B. Apply the preceding
paragraph to that quotient, still in the same category
over B, to exclude the degree-zero remainder. This proves
that all subobjects are precisely the same, and the argument
works again for their subquotients. All the sequences are
therefore pure. On a surviving simple the finite left Hom
annihilator over A is s, since for a B-module H with
annihilator qs we have

    Hom_A(X,H)=0   ⇔   X/JX∈qs   ⇔   X∈r(qs)=s,

where r is the greatest lift in the [lattice theorem](2026-12-22-073659-surjections-of-torsion-lattices-and-canonical-semibricks.md).
Indeed the largest class restricting to qs consists exactly
of those X whose largest B-quotient belongs to qs, as is
seen also by testing maps to the finite torsion-free side
over B. This proves equality at u.

## Transport and pure extensions

The [equivalences along I](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md)
take M at t to G(M) at s using a universal extension

    0 → M → G(M) → D(M) → 0,       D(M)∈Ind W.

The whole sequence for A consists of B-modules by the
annihilator theorem on both ends of the equivalence.
Consequently D(M)∈Ind W_B since it is a union of finite
W-submodules. The boundary isomorphism

    Hom_A(Y,D(M)) ≅ Ext¹_A(Y,M),          Y∈Ind W,

remains an isomorphism over B on Ind W_B. Indeed all
boundary classes are obtained by pullback over B and
restriction is injective on Ext¹. Thus the inclusions
already proved at every t commute with the equivalences
to the upper endpoints, by their universal characterization.
Equality at the lower endpoints gives equality at the
upper ones and then everywhere. The center field and all
simple types consequently agree.

Ordinary pure extensions between B-modules have middle
terms annihilated by J even when first taken over A. For
any vector in the quotient killed by J, a lift killed by
J exists by lifting the map from the finite module A/J.
Thus the two versions of pure filtrations agree, including
transfinite ones by unions at limits. In fact all pure
extension groups on B-modules agree. Use a pure-projective
resolution over B, still pure over A, with terms summands
of sums of finite B-modules, hence pure-projective over A.

## Pointed modules and the faithful quotient

For every finite A-module V there are natural identifications
of the [pointed modules](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md)

    P^A_t(V) = P^B_{qt}(V/JV),             F^A_t = F^B_{qt}.

The latter is an identification of operator algebras and
their actions. Indeed in the evaluation product defining
the pointed modules use the same nonzero test in (1).
All component maps factor through V/JV. The two products,
images and radicals on the cokernels are identical, since
the torsion pair restricts to Mod B. The identification
therefore preserves the distinguished elements at the two
regular modules and their opposite endomorphism algebras.
The stages coming from functorially finite subpairs match
by the same argument, in both directions by least lifts.

When J=J_I the regular left module B belongs to (qs)^⊥
and its k-dual right-regular dual D(B_B) belongs to qu.
Indeed use any faithful negative and positive from the two
lists. Evaluation embeds B in a finite sum of copies of
the negative, and its dual version exhibits D(B_B) as a
quotient of a finite sum of copies of the positive.
In particular the ambient finite projectives are on the
free side and the ambient finite injectives on the torsion
side throughout K.
