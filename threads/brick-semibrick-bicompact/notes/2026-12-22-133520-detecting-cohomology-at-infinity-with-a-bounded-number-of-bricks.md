# Detecting cohomology at infinity with a bounded number of bricks

Date: 2026-12-22T13:35:20+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use [the zero locus P_W](2026-12-22-133116-cohomology-of-representations-at-infinity-from-wide-subcategories.md) for W⊆V wide
over an E-finite algebra over any field. In a module category
model of V let Λ be the set of limits of profiles of **bricks**
of dimensions tending to infinity, with every brick orthogonal
to the prescribed simple list S_W in both directions. Nets
are allowed. For k≥1 put

    P_k = P_W ∩ {convex combinations of at most k points of Λ}.

These are compact spaces since Λ is compact, being the
intersection of the closures under all lower dimension bounds.
In fact Λ=P₁ by bounded dimension of the division rings of
bricks and [Claim 223](2026-12-22-061715-subquadratic-endomorphisms-and-uniform-moving-hom-at-every-pair.md).
One can equivalently form P_k using profile limits of sums
of copies of at most k brick types, with minimum dimension
of the contributing types tending to infinity and subquadratic
endomorphism dimension of the sums. Indeed pass to subnets
of the individual profiles and the dimension fractions, fixing
the number of terms. Conversely approximate the coefficients
by dimension fractions using sufficiently many copies once
the finite bricks have been chosen. Finite Hom constraints on
S_W hold exactly for all summands throughout.

## A uniform number of types

For every i≥0 restriction is injective

    Ȟ^i(P_W,R) → Ȟ^i(P_{i+1},R),

and its image is exactly

    im( Ȟ^i(P_{2i+2},R) → Ȟ^i(P_{i+1},R) ).                     (1)

The same holds in reduced cohomology. In particular the Tor
group in degree d−1−i of [the cohomology theorem](2026-12-22-133116-cohomology-of-representations-at-infinity-from-wide-subcategories.md),
d=r(V)−r(W), is given by (1) in reduced cohomology. For degree
zero one can test a clopen coloring on the single-brick limits
by whether it extends to the two-type space. In this description
one can replace Λ by **any closed subset** meeting the faces
C_I=⋂_{b∈I} C_b for all maximal intervals I in tors V avoiding
functorially finite classes with S_W⊆W_I. Here W_I is the wide
category of I.

Such a restriction is possible. Use the closure of the union
of the finite lists of maximal extreme profiles E_I given by
[Claim 229](2026-12-22-063443-finite-lists-of-brick-profiles-for-every-torsion-pair.md)
for these I. They are limits of growing simultaneous positive
labels, and also limits of growing simultaneous negative
labels, orthogonal to W_I.

## Proof

Use E=Z_W and intersect each face C_b with P_k in
[the nerve comparison](2026-12-22-133443-the-nerve-of-simultaneous-infinite-bricks-and-the-closed-profile-space.md). All tuple tests
are unchanged. Indeed if a finite tuple has common profile,
the corresponding interval in the completion lattice lies
in the restriction of a maximal I as in
[Claim 189](2026-12-22-032507-infinite-cores-and-maximal-intervals-after-fixing-a-semibrick.md).
Thus the tuple intersection contains a member of Λ by the
finite lists just cited. The proof also works with the
indicated closed replacement.

For every such tuple y write D_y for its intersection of
faces. On the fibers the inclusion

    P_k∩D_y → P_{k+1}∩D_y

is contractible in the target. Just join to one point in
Λ∩D_y by segments. All the segments remain on the face,
so satisfy the subquadratic test and the two prescribed
zero conditions, and they cost at most one extra type.

Write A^n_k for the augmented total groups in (2) of the
nerve comparison on P_k. The map

    A^n_{k+n+1} → A^n_k

is zero for n≥0, by raising filtration n+1 times. Also
A^{−1}_k=0. Use (2) and naturality with constant nerve
term H^i(N), identified with Ȟ^i(P_W,R). For k≥i+1 the
map from this term to Ȟ^i(P_k,R) is injective. Indeed
its kernel is the image of A^{i−1}_k, which factors on
passing to k−i through the zero map of these groups, while
the nerve term stays fixed. Likewise any class at k+i+1
has restriction at k with zero obstruction in A^i_k.
It therefore belongs to the image of the nerve term, all
of which already comes from P_W. This proves (1) at k=i+1
and gives the same assertion at every larger k using
k+i+1 on the left. Constants correspond throughout.

## A countable set of coordinates also suffices

Project C(V) to the incoming and outgoing Hom coordinates
on the finite **bricks**. There are countably many by
[Claim 10](../CLAIMS.md#10-endolength-and-scalar-extension).
The affine projection of P_W, even when computed with the
closed convex hull of Λ in place of the whole profile space,
has the same Čech cohomology as P_W under pullback. In fact
a profile belongs to C_b exactly when it satisfies its two
zero tests on the bricks in b and b^⊥ respectively. Use
brick filtrations within each, by taking images and
cokernels of nonunits on the torsion side and the dual
procedure on the other. Thus the projection preserves
the tuple test, and the two variants of (1) in
[the nerve comparison](2026-12-22-133443-the-nerve-of-simultaneous-infinite-bricks-and-the-closed-profile-space.md) apply.

The same argument applies with the countable family of
fractions

    dim τ_c M / dim M

for functorially finite torsion classes c in V, using their
torsion radicals. These extend to continuous affine functions
by [Claim 147](2026-12-21-235042-torsion-radicals-on-module-profiles-and-submodule-faces.md).
A zero value means zero input tests on c, by a finite generator
and evaluation, and a value one means zero output tests on
c^⊥, dually. Thus for each b, require zero on c⊆b and one
on c⊇b, using finite generation on both sides to exhaust
the tests. This also preserves the tuple criterion. In
particular all the cohomology groups in (1) on the full
space P_W for countable coefficients are countable, by
the countable system of finite covers of a compact metrizable
model.
