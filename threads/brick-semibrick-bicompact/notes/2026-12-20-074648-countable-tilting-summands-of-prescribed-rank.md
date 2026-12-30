# Countable tilting summands of prescribed rank

Date: 2026-12-20T07:46:48+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New construction in the December 19 Démonet campaign.
Uses Claims 95, 100 and 102, the density calculation of
2026-12-12-064243, the strict upper sector of 2026-12-13-015418,
and the two proofs 2026-12-16-212127 and 2026-12-16-212642 of
Claim 102. No independent audit.

Use the minimum model B with simple target F, rank simplex J
with vertices μ₁,…,μ_r, strict separator θ and tilting module
W of Claim 102. Write A=F⊗_B−, ℬ={}^⊥f, and

    𝒰={C finite : pd C≤1, Ext¹(C,t)=0}.

Consider the full subcategory of Add W on the unions of countable
ascending sequences of members of 𝒰 with successive quotients in 𝒰.
It is closed under countable direct sums, by interleaving finite
filtrations. We refer only to this subcategory in the classification
below. Its objects induce countable sums of finite projectives over F
by Claim 102. The rank vector d(P) has i-th coordinate equal to the
sum of μᵢ on their classes, allowing ∞.

## Result

Every vector in (0,∞]^r occurs as d(P) without any escape assumption.
More precisely, for each C∈𝒰 we may choose

    0 → C → P → Q → 0

where both P,Q belong to the subcategory, the initial term in the
filtration of P is C, and d(Q) is any prescribed such vector.
In particular, for C=B this gives a 1-tilting module P⊕Q with
Gen(P⊕Q)=ℬ and d(P⊕Q)=(1,…,1)+2d(Q).

**Under escape**, rank vectors classify isomorphism in this
subcategory. Thus every nonzero object in it is a 1-tilting module
generating ℬ, of any prescribed strictly positive rank vector.
One may split it into a direct sum for any finite or countably
infinite decomposition of its rank vector into strictly positive
vectors. Every object of this subcategory other than zero is
decomposable. A direct summand taken in all of Add W has not been
assumed to have a filtration of this kind.

## Projective ranks

The rank vector is independent of the chosen sum by taking suprema
on finite projective summands. Each finite summand embeds split
into some finite partial sum. Also finite projectives over F are
classified by their projective K₀ classes. Indeed stable
isomorphisms descend to a common finite stage by using all matrix
entries of the isomorphisms, inverses and idempotents there.
Then use cancellation over the finite dimensional algebra.
Consequently a finite projective X embeds as a summand into
another Y whenever their difference [Y]−[X] is strictly positive
at every vertex of J by Claim 100.

For **infinite** sums of nonzero finite projectives, equality
of rank vectors implies isomorphism. Embed each finite partial sum
of the first as a summand of a large enough partial sum of the
second with strict slack in every coordinate. At the next step
embed this second partial sum as a summand of a still larger
partial sum of the first, prescribing the inverse on the part
already matched. Use the same strictly positive differences
on the complements. Alternate with cofinal partial sums. The
resulting maps are inverse on the unions. Now apply Claim 102
on infinitely generated induced projectives and, under escape,
lifting isomorphisms. The remaining tilting assertion follows by
using countably many copies. Their rank vector has all entries
infinite, as does that of a countable sum of copies of W.
Hence Add P=Add W, and the original tilting sequence for W is
also one with terms in Add P.

## Approximating a vector with one upper presentation

Take any product of nonempty bounded open intervals in (0,∞)^r,
and fix a finite V∈f. There is an upper presilting presentation
of integral class g arbitrarily close in direction to θ such that

    (g[μᵢ])ᵢ lies in the product,      V ∈ Sub N_g.

Indeed, integral weights evaluated at the μᵢ are dense in ℝ^r.
For example use the duals of the simple bases at the stages,
as in 2026-12-12-064243. Their vectors of values span ℝ^r and
tend uniformly to zero since the minimum simple dimension tends
to infinity. Rounding in a basis selected from them gives the
density. Fix an integral z with values in the product. Choose
integral g=sθ+z+o(1) as s→∞ by recurrence in the real torus.
For this recurrence take the differences of pairs of arbitrarily
widely separated integer multiples converging to the same point.

The evaluations at μᵢ eventually have the prescribed bounds.
These directions are upper since θ has zero face J on the closure
of normalized t-vectors and z is strictly positive on J.
Use compactness on this closure and the local integral coverage.
For large s the finitely many composition vectors of nonzero
submodules of V are strictly g-negative. This gives the second
test by the strict torsion-free class formula. By the upper
presentation calculation of 2026-12-13-015418, M_g has projective
dimension ≤1, N_g=τM_g∈f, and A(M_g) is a finite projective
of class g. In particular M_g∈𝒰. Full chambers are unnecessary.

## Successive extensions with small total rank

For any C'∈𝒰 and finite V∈f as above, first choose the vector
for M_g arbitrarily small in every coordinate. Every nonzero
a:C'→V has Ext¹(M_g,a)≠0. By duality this amounts to some
nonzero composite with a map V→N_g, using V∈Sub N_g. Thus we
can take at most dim Hom(C',V) classes in Ext¹(M_g,C') for
which no nonzero a kills them all. At each step choose a class
reducing the dimension of the common kernel. The extension of C'
by the corresponding number of copies of M_g as quotient kills
all maps to V on restriction to C'. This enlargement stays
in 𝒰 and the added rank is simultaneously as small as desired.

Start at C and repeat with a countable sequence of finite tests
V∈f covering every member of f by embeddings into finite sums of
tests. Take the τMᵢ used to construct W, with each index occurring
infinitely often. At each step make the added rank just described
less than a quarter of the remaining amount in each finite
coordinate. Add also a split summand M_g from a new upper
presentation, with rank between one third and one half of that
remaining amount in each finite coordinate, and between one and
two in each infinite coordinate. The second addition preserves
the vanishing on restriction. The total addition converges
coordinatewise to the prescribed d(Q).

The union P has no maps to f by construction, and its quotient
Q=P/C has none either. Both belong to Add W by the same extension
of splittings along the filtrations as in 2026-12-16-212127.
Induction adds exactly the classes of the factors because the
induced inclusions split. For C=B, every map to a member of ℬ
extends across P and both P,Q are Ext-projective in ℬ, giving
the stated tilting property.
