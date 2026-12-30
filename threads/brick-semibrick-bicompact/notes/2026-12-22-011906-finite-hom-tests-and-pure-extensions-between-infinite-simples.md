# Finite Hom tests and pure extensions between infinite simples

Date: 2026-12-22T01:19:06+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over a field k with n simple
classes. Fix a torsion pair (t,f) in finite left modules,
with 𝒯=Gen t and ℱ=t^⊥ in all modules. We take the infinite
almost torsion modules H for this pair, so H[1] is simple
in the large HRS heart. In particular H∈ℱ and H/N∈𝒯 for
every nonzero submodule N. All results through the first
three sections only require these two properties, except that
in the calculation for distinct modules we use Hom-orthogonality.
Put κ=|k|^{ℵ₀}. Write

    s_H = {X finite : Hom(X,H)=0},
    b_H = {X finite : dimₖ Hom(X,H)<∞}.

Both are torsion classes containing t, by the left exact
sequence of Hom. We order the s_H by inclusion, so going
up means having **fewer** finite sources with a nonzero map.
Call these torsion classes the annihilators. See also the
[interval from infinite multiplicities](2026-11-28-085000-recovering-a-torsion-pair-from-infinite-multiplicities.md).

## Simultaneous enlargements

For every nonzero finite U⊆H and every finite part of H there
is a finite V⊆H containing both with V/U∈t. Indeed H/U is
a union of finite t-submodules. For finitely many nonzero
U_j one can arrange V/U_j∈t simultaneously. First require
each enlargement to contain all the U_j and the prescribed
part, then take the sum. Modulo any one enlargement the
others add only quotients of members of t.

When A is E-finite one may impose V/U∈t for **every** nonzero
submodule U of a fixed finite nonzero B⊆H simultaneously.
For each U take a V_U as above containing B. On the Grassmannian
of submodules of B of the same dimension, the condition
V_U/U′∈t holds on an open neighborhood of U. In fact some
compact class a⊆t contains V_U/U. It is functorially finite,
so a={}^⊥J for a finite J, and vanishing of Hom into J is
open. This uses the compact torsion criterion
and the [Grassmannian argument](2026-11-25-224654-endomorphisms-of-finitely-generated-objects-in-tilted-hearts.md).
Use quasi-compactness on the k-points (a subspace of a
Noetherian space), finitely many dimensions and again take
the sum. Every V_U/B belongs to t. Hence V/V_U∈t and all
required quotients are in t.

In particular for E-finite A and two such modules H,K,

    s_K⊆s_H   ⇔   every finite submodule of H embeds in K.       (1)

Indeed for B⊆H nonzero choose V as just constructed. There
is a nonzero map V→K since V∉s_H. Its restriction to B is
monic, since killing a nonzero U⊆B would make it factor through
V/U∈t. The converse follows by taking images. Thus equal
annihilators mean identical finite submodule types.

## How many annihilators can occur?

For **any** algebra, from a finite list H₁,…,H_m with pairwise
distinct s_i=s_{H_i}, one can make a finite semibrick of size
m. It can avoid any prescribed finite list of bricks. If A
is E-finite then

    #{s_H} ≤ n−1                                                (2)

in positive rank, and all m finite bricks can be taken of
arbitrarily large dimension. No assumption about the number
of modules realizing an annihilator enters here.

Order the list so s_j⊄s_i when i<j. At step i, for each j>i
take a finite module in s_j outside s_i and take the image
of a nonzero map to H_i. This gives a nonzero finite
U_j⊆H_i belonging to s_j. Choose a common enlargement V_i
as above so V_i/U_j∈t. Thus V_i∈s_j for j>i. If the list
of constraints is empty start from any nonzero finite submodule.

Also require Hom(V_i,Y)=0 for each earlier V_l and each
prescribed brick Y belonging to f. Here is the reason one
can do this. For any finite Y∈f, Hom(H_i,Y)=0 since a map
has nonzero kernel and factors through a torsion module.
Enlarge the starting V_i further with quotient in t. All
restrictions on Hom into Y are injective. The extensions of
maps from the starting V_i to these larger submodules give
a downward directed family of subspaces of a finite-dimensional
space. Its intersection is zero, since uniqueness makes
compatible lifts into a map on the union H_i. So a single
enlargement gives zero, and one can use sums for the finite
list. These further enlargements preserve membership in all
the s_j required above.

We now have Hom(V_i,V_j)=0 in both directions for distinct
indices, by the choice just made and V_j⊆H_j. In each V_i
take the image B_i of an endomorphism of least positive rank.
It is a brick, since a nonzero noninvertible endomorphism of
the image could be composed with the surjection and inclusion
to lower the rank. It is both a submodule and a quotient of
V_i, so orthogonality persists. Also B_i∈f and no prescribed
brick can occur. Under E-finiteness there are only finitely
many bricks in bounded dimension. Avoid these, including all
ordinary simples. Now [Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction)
gives (2).

### A finite semibrick testing every principal downset

After (2) take the list to include one representative at
**every** annihilator. One can make the choices B_i above
satisfy

    Hom(B_i,K)≠0   ⇔   s_K⊆s_i

for every infinite almost torsion K. For each j with s_j⊄s_i,
even at earlier indices, include the corresponding U_j among
the constraints on V_i. Since V_i maps to H_i, take for B_i
a shortest nonzero quotient of V_i mapping to H_i. It embeds
in H_i and is a negative label at s_i, since all proper
quotients belong to s_i. It is thus a brick. The asserted
test holds by the constraints and by B_i∉s_i. Make the
earlier-target vanishings at step i with the actual B_l
as targets, which still lie in f. For i<j use B_i∈s_j
and B_j⊆H_j to give Hom(B_i,B_j)=0. The same argument
avoids any prescribed finite list.

Moreover B_i can contain a copy of any prescribed finite
submodule of H_i. Include that submodule in V_i and impose
the simultaneous quotient test for all its nonzero submodules.
The quotient to B_i is then monic on the prescribed submodule.
Consequently a single finite semibrick can perform the tests
while its members approximate the full finite submodule
collections of their respective H_i.

## Pure extensions give exactly the order

For countably infinite-dimensional H,K of the indicated kind
with Hom(H,K)=0,

    dimₖ PExt¹_A(H,K) = κ  if s_K⊆s_H, and 0 otherwise.         (3)

In particular this gives every off-diagonal entry between the
infinite almost torsion modules when A is E-finite, by their
[countability and simplicity](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md).
Whenever the pure dimension is κ the ordinary dimension is
also κ.

Exhaust H by nonzero finite U_i with U_{i+1}/U_i∈t as in
the first section. In the [telescope calculation](2026-12-22-004054-the-quiver-of-pure-extensions-of-an-infinite-semibrick.md)
the transition maps on Hom(U_i,K) are injective. If s_K⊆s_H
all terms are nonzero and their inverse limit is zero. Hence
infinitely many drops are strict, giving dimension κ by the
telescope. Otherwise start at the image in H of a finite
module in s_K outside s_H. The first Hom space is already
zero. The upper bound on ordinary Ext comes from a countable
presentation.

For equality s_H=s_K, (3) applies in both directions to
different simple types. For strict inclusion it gives just
one direction. In fact if H,K are distinct almost torsion
and s_K⊆s_H, one has

    b_K ⊆ s_H.                                                 (4)

Otherwise start at the image U⊆H of a finite module in
b_K outside s_H. Then Hom(U,K) is finite-dimensional. Nested
subspaces with zero inverse limit eventually vanish, contrary
to the nonzero spaces above. Thus any one finite test of
positive finite multiplicity at K singles out K among
all objects with the same annihilator.

## The diagonal and finite endomorphism rings

Suppose A is E-finite over any field and H is infinite almost
torsion. Then

    dimₖ PExt¹(H,H) = 0  if s_H⊊b_H, and κ if s_H=b_H.          (5)

In the first case H is the only simple type at s_H by (4)
and its endomorphism dimension divides the least common
multiple d of those of the ordinary simples.

Indeed any positive finite test gives some nonzero finite
U⊆H with Hom(U,H) finite-dimensional. The telescope starting
there stabilizes and gives zero. Conversely if the diagonal
pure extension group vanishes, the telescope from an arbitrary
nonzero finite U stabilizes by the strict-drop calculation.
At some finite stage V⊇U the restriction

    End(H) → Hom(V,H)

is bijective. It stays so for all larger finite W⊆H with
W/V∈t, by injectivity of restriction. Every such W is a
brick, since nonzero endomorphisms extend to automorphisms
of H and are injective on W. Every finite list of endomorphisms
of H preserves some such W. Choose a compact a=Fac P inside
t such that the trace of P in H/V contains all the images
of V modulo V for this list. This is possible since H/V is
generated by t. Take for W the preimage of this trace. It
is finite by Hom(P,H/V)↪Ext¹(P,V), and W/V∈a. Any of the
endomorphisms induces W/V→H/W, necessarily zero since H/W∈a^⊥.
This is the [finite trace argument](2026-11-25-224654-endomorphisms-of-finitely-generated-objects-in-tilted-hearts.md).

The dimension of End(W) divides d by
[Claim 10](../CLAIMS.md#10-endolength-and-scalar-extension).
Restriction injects the subalgebra of endomorphisms of H
preserving W into End(W). That subalgebra is a division ring
since W has finite dimension. Thus End(H) has dimension at
most d by taking finite lists, and then dimension dividing d
by taking a basis. In particular the bijection above yields
a positive finite test. This proves (5).

## A lattice quotient seen by the simples

Let P be the set of distinct s_H at the pair, ordered as
above. There is a surjective lattice homomorphism

    [t,mod A] → {downward closed subsets of P},
    r ↦ {s_H : H∈Gen r} = {s_H : r⊄s_H}.                       (6)

Here we assume E-finiteness for finiteness of P. Indeed
if r⊄s_H then H contains a nonzero finite r-submodule,
and the quotient belongs to 𝒯. This proves the formula.
Arbitrary joins are preserved by it. Finite meets are
preserved by simultaneous enlargement of these submodules.
For a principal downset ↓s_H, intersect all the annihilators
s_K not contained in s_H. Each is outside s_H in the sense
of (6), so the image of this intersection contains s_H and
excludes all the unwanted s_K. Use the top element for an
empty intersection. Taking joins proves surjectivity.

In fact for each s_H and exhaustion U_i with torsion successive
quotients, the classes generated by t and U_i decrease to t
while all their images in (6) contain s_H. For each Y∈f
finite the Hom spaces from U_i to Y eventually vanish, as
in the proof of (2). This proves the meet assertion. Thus
(6) need not preserve infinite meets, and the principal
downsets can be attained arbitrarily close to t from above.
