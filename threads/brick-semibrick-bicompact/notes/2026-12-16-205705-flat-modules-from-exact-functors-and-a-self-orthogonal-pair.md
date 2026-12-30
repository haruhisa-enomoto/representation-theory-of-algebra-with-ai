# Flat modules from exact functors and a self-orthogonal pair

Date: 2026-12-16T20:57:05+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the minimum model B at (t,f) and the simple target F of
[Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
Modules are left modules. Put 𝒯=lim→ t and use the notation of
[Claim 120](2026-12-16-113110-the-minimal-definable-category-of-exact-functors-at-the-cut.md)

    𝒟 = {Z : pd_B Z≤1, Ext¹_B(Z,t)=0, Hom_B(Z,f)=0}.

Put ℒ=𝒟∩𝒯. Both classes are closed under extensions and
filtered colimits. In fact 𝒟 is definable and extension closure
is immediate from the three tests. For 𝒯 use the torsion pair
in B-Mod.

## Extension of scalars

For every Z∈𝒟 the derived extension of scalars to F is a flat
module of projective dimension at most one in degree zero.

Indeed for **every** right F-module W its finite B-submodules
belong to D t by the opposite perpendicular test. For each
of them, say D T, we have

    D Tor₁^B(D T,Z) = Ext¹_B(Z,T) = 0.

Thus Tor₁^B(W,Z)=0, by passage to the union. Taking W=F shows
that the induced resolution is a resolution. Using this resolution
for the general W gives flatness. The same argument applies
to any target with the right perpendicular condition.

In the rest of the note assume **escape** in Claim 94. Take
the original interval limit R. The preceding assertion also
holds for R and each of its quotients. In addition, for Z∈𝒟,

    R⊗_B Z = Z/tZ,                                                 (1)

where t denotes the large torsion radical. Indeed the quotient
on the right belongs to t^⊥∩{}^⊥f, so belongs to R-Mod by
[Claim 71](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md).
Extension kills 𝒯 and the unit is invertible on R-modules.

## A countable lift

Every countably generated flat left module over R or over
**any** quotient of R, in particular F, is realized by extension
of scalars from some countably dimensional Z∈𝒟.

First choose a nonzero countably dimensional L∈ℒ as in
[Claim 112](2026-12-16-071710-inverting-one-countable-presentation-and-taking-the-trace-in-the-large-heart.md).
There is a countably dimensional extension

    0 → B → Z₀ → L^(J) → 0,           Z₀∈𝒟,

with J countable. To see this, use as components of the class
the coordinate functionals of a basis of Tor₁^B(DB,L), by the
duality with Ext¹_B(L,B). For every nonzero map B→V with V∈f
the induced map Ext¹_B(L,B)→Ext¹_B(L,V) is nonzero, by faithfulness
of Hom_H(L,−) on the finite heart applied to the shifted map.
Here H is the large tilted heart. This operator is the dual of
the corresponding map on Tor, so some coordinate functional has
nonzero image. Hence Hom_B(Z₀,f)=0 by the connecting maps.
The other tests on Z₀ are immediate. This proves the assertion
without requiring a countable list of targets in f. By (1) the
inclusion induces R≅R⊗_B Z₀, and Z₀→R is onto.

Let A be R or a quotient. Write the given flat module as a
sequential colimit of finite free modules A^m. Here are details
for the size assertion. R has countable dimension by the
sequence of interval algebras, so all relations of any finite
tuple have a countable k-basis. A map from a finite free module
to a flat module factors through another finite free module by
a map killing any prescribed finite list of relations on its
images. Indeed tensor the kernel of the right module matrix
of those relations with the flat module. The tuple lies in its
image and uses a finite sum of simple tensors. The first factors
give the required matrix and the second give the new tuple.
Build a sequence adjoining one generator at a time, killing
at each step also the images of the first i relations in the
chosen lists at the first i terms. This gives the desired colimit.

Lift the terms of this sequence to countably dimensional Z_i∈𝒟,
each containing B^m with quotient in ℒ. Start with copies of Z₀.
For a transition A^m→A^n choose a B-map B^m→Z₀^n lifting its
entries, by the surjection Z₀→R→A. Take the pushout along
B^m→Z_i. It contains Z₀^n with quotient Z_i/B^m∈ℒ. It is
therefore a valid next term with its copy of B^n and, after
induction, the map out of Z_i is precisely the prescribed
transition. The colimit gives the lift.

## A large self-orthogonal pair

There also exists a sequence

    0 → B → Z → E → 0,       Z∈𝒟,  0≠E∈ℒ,                         (2)

with U=Z⊕E satisfying Ext¹_B(U,U)=0. In contrast to the preceding
construction this uses large modules.

Starting with Z₀ make successive extensions of the current
module V by sums of L as **quotients**, using all elements of
Ext¹_B(L,V) as the components of the extension. Thus the
transition on Ext¹_B(L,−) is zero. Use unions at limits and
stop at the first uncountable ordinal. Let Z be the result
and E=Z/B. These have the required membership and E is filtered
transfinitely by L, refining the sums. Since L has a countable
projective presentation, any class in Ext¹_B(L,Z) comes from
some earlier stage, by factoring the map from its first syzygy.
It is zero at the next stage. Thus Ext¹_B(L,Z)=0, and the same
holds with target E by pd L≤1. Consequently Ext¹_B(E,U)=0.
Indeed in an extension of E by U, split along the filtration,
extending each partial splitting using Ext¹_B(L,U)=0 and
taking unions. Now use (2) and projectivity of B.

Write Γ=End_B(U) with ordinary composition and e for the
projection onto E. Then as a left Γ-module U is finitely
presented of projective dimension at most one, with

    End_Γ U = B,    Ext¹_Γ(U,U)=0,     Γ/ΓeΓ ≅ Rᵒᵖ.                 (3)

For the first assertions apply Hom_B(−,U) to (2) to get
a resolution by two finite projectives ending in Hom_B(B,U)=U.
Applying Hom_Γ(−,U) recovers the two terms Z→E of (2) by
evaluation. The induced identification of the kernel with B
is precisely the left action.

For the quotient, use R⊗_B−, which takes (2) to the isomorphism
R≅R⊗_B Z. Every endomorphism of R lifts to Z. Choose a lift of
the image of 1 in Z by (1), and extend the resulting map B→Z
to an endomorphism by Ext¹_B(E,Z)=0. All maps factoring through
E induce zero. Conversely suppose a:Z→Z induces zero. Its value
on 1 belongs to tZ, hence to a finite t-submodule T there.
There is an ordinary epimorphism E→T by the
[quotient property](2026-12-16-061809-a-torsion-module-giving-an-exact-functor-and-propagation-of-escape.md).
Lift the value to E and extend B→E to Z→E using Ext¹_B(E,E)=0.
Subtract the resulting map through E→T→Z from a. The difference
kills B and so factors through E as well. This proves (3).

## Two limitations

The module E is **not** flat as a left module over C=End_B E.
Take a nonzero finite t-submodule T⊂E and an epimorphism E→T
as above. Its kernel K cannot belong to 𝒯. Otherwise the map
is epic also in H. This is impossible since T has a nonzero
map to a shifted simple F-module by
[Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
whereas E has none by Claim 112. Let a∈C be the composite to T
and back into E. If E were flat over C, tensoring the kernel of
left multiplication by a on the right regular module would
express K as the sum of images of endomorphisms b with ab=0.
All these images belong to 𝒯, a contradiction.

Also Ext¹_B(E,E^(ℕ))≠0. Use the
[strict decreases](2026-12-16-072257-pure-extensions-between-the-countable-torsion-modules-at-escape.md)
for maps from finite submodules of L to E. As in that proof take
a countable exhaustion T_i⊂L in t and put
A_i=Hom_B(T_i,E), with restriction maps r_ij. After passing to
a subsequence the images in A₀ strictly decrease at each step.
Choose x_i∈A_i whose restriction to A₀ is outside the next image.
In the product of the A_i^(ℕ), take the sequence with x_i in
coordinate i of term i and zero elsewhere. It is not in the
image of the difference map of the colimit presentation. Indeed
the zeroth term of any preimage would have nonzero coordinate i
for every i, by telescoping up to i and using the choice of x_i.
Thus Ext¹_B(L,E^(ℕ))≠0. Now use a first copy of L in the
filtration of E. The remaining quotient has projective dimension
at most one, by extension closure and passage to filtered colimits
for 𝒟, so restriction to this copy is surjective on first Ext.

These assertions do not give flatness for arbitrary F-modules,
nor do they exhibit a tilting module over B.
