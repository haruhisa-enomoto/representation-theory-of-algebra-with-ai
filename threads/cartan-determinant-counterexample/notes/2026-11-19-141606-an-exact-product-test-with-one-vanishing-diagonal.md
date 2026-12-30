# One absent diagonal host Tor gives an exact multiplication test

Date: 2026-11-19T14:16:06+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

Use the
finite host B, two external summands, quotient G and host Tor groups
T_i(a,b)=Tor_i^B(Y_a,X_b) of Claim 140. Assume T_*(2,2)=0, with no
restriction on T_*(1,1). Then G has finite global dimension if and only if
the actual compositions

    sum_(i+j=q-1) T_i(1,2) tensor T_j(2,1) -> T_q(1,1)

are isomorphisms for every q. A negative finite quotient of a positive
host through this mechanism therefore requires BOTH diagonal host Tor
families nonzero.

Necessity. Write R=T_E(W) for the minimal connective return dg algebra,
so H_+(R)=T[1], H_0(R)=E=k². Its homology is proper because B is
finite-global-dimensional. If G has finite global dimension, W is
finite-dimensional. Kill the second idempotent by adjoining one free
letter h=e_2 h e_2 in degree one with dh=e_2; denote the resulting dg
algebra by K. It is still finite semifree over E, with smooth
diagonal by the finite filtration on universal bimodule differentials
(the derivative of dh is zero). In particular smoothness holds despite
the constant term in the differential.

As chain complexes K fits into the triangle
 R e_2 tensor^L_(e_2 R e_2) e_2 R -> R -> K,
where the first arrow is multiplication. Indeed words containing h's
are literally the suspended unnormalized two-sided bar on the corner.
Removing one h via dh makes exactly the bar faces, with the last
map to the zero-h part the displayed multiplication. The two-sided bar
computes the derived tensor. By hypothesis the corner has homology k,
so its augmentation is a quasi-isomorphism. Derived tensor over the
corner accordingly has homology H(R e_2) tensor_k H(e_2 R), with
induced arrow the ordinary homology product. Equivalently use the
two-sided bar spectral sequence and the vanishing of positive corner
homology. Thus K is proper; outside the (1,1) corner the first arrow
is already an isomorphism on homology. H_0(K)=k. The connected smooth
proper connective dg theorem used in Claim 84 makes K quasi-isomorphic
to k. In the (1,1) corner the cone of the multiplication is therefore
k in degree zero and acyclic above it. Since both factors are strictly
positive in this corner, that multiplication is an isomorphism onto the
entire positive diagonal. This is exactly the claimed family of maps.

Sufficiency. Write U,V for the two off-diagonal homology spaces.
In H(R) the product VU at vertex 2 is zero. If multiplication identifies
U tensor V with the positive diagonal at 1, every further product involving
that diagonal is zero by associativity and VU=0. Thus H(R), including
its grading, is the path algebra on U,V modulo all VU paths. The
ordinary minimal resolutions of its simples have length at most two:
in the arrow ideal of an arrow, the only possible nonzero projective
kernel is the sum of the allowed complementary arrow ideals, all
projective since forbidden pairs VU have no overlaps. The corresponding
graded resolution has finite total size. Apply the length spectral
sequence to the bar of R: its second page Tor^{H(R)}(E,E) has finite
total dimension, so the abutment does too (all reduced factors have
strictly positive suspended degree). By the last-letter resolution of
Claim 140 this bounds the total dimension of W, hence the quotient
kernel-pair Tor vanishes eventually. Claim 129 gives finite global
dimension. In that case the ordinary block Euler determinant of H(R) is
one by the product isomorphism. Equivalently, the determinant lemma
using the host matrix yields det C(G)=det C(B).

If B->B/J_a has an algebra section, the diagonal T_*(a,a) vanishes:
in the split extension by X_a tensor Y_a, the bar on its own endpoints
splits by return count, into shifted tensor powers of
Y_a tensor^L_(B/J_a) X_a of all positive lengths. Any nonzero middle
homology would make host Tor unbounded. Consequently *both* individual
deletions must be nonsplit to reverse the finite sign for two summands.

## The active composition occurs in finite hosts

Take the directed chain 0->1->2, with arrows a,b, and a shortcut z:2->0.
To these add a directed bypass from 2 to 0 of even length k>=2,
with a single doubled arrow and otherwise single arrows, its intermediate
vertices new. In B kill every quadratic path except ab. Every forbidden
cycle would have to traverse the allowed pair ab, so B has finite global
dimension (the simple resolutions in a quadratic monomial algebra follow
strings of forbidden adjacent arrows). The two-sided socle paths ab and z
span the two simple external kernels in that order. Tensor of two simples
in degree zero tests equality of vertices. In positive degrees host Tor
counts precisely the forbidden strings between their vertices. Hence

    T(t)=[[t+2t^k,1],[1,0]].

Here T_(1,1) contains z and the two long bypasses. Composition of the two
off-diagonal degree-zero classes going through object 2 inserts the
kernel arrow z and represents that nonzero diagonal Tor_1 class. The
opposite composition inserts ab, a one-bar boundary. The multiplication
test excludes finiteness exactly because the bypasses remain outside the
image. The quotient is the original even radical-square-zero cycle with
one doubled arrow, of determinant -1. Omitting the whole bypass instead
gives T(t)=[[t,1],[1,0]]: the same nonzero return composition is now
surjective and the test certifies finite global dimension (in fact the
quotient is the radical-square-zero directed 3-vertex line).
