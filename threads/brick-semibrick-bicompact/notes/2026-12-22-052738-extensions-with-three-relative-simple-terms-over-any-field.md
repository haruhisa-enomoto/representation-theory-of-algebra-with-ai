# Extensions with three relative simple terms over any field

Date: 2026-12-22T05:27:38+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let (t,f) be a torsion pair in mod A. Call a nonzero
P∈t **positive** when every proper submodule lies in f,
and a nonzero N∈f **negative** when every proper quotient
lies in t. These are the two sorts of relative simples.
All are bricks. A nonzero map from t to a positive label
is epic, and one from a negative label to f is monic.

Suppose A is E-finite over an arbitrary field k and

    0 → U → B → V → 0                                           (1)

has U negative, V positive and B of **either** sign.
Write D=End U, E=End V, F=End B and use k-dimensions
d,e,f₀ respectively. Put

    H=Hom(U,B),     P=Hom(B,V),     T=Ext¹(V,U),     C=Hom(U,V),

and use corresponding lower case letters for k-dimensions.
Use products in composition order. The previous
[one-dimensionality proof](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md)
applies over algebraically closed fields. Its exact
dimension assertions can fail even on scalar bricks
over other fields.

## Every nonsplit extension has middle term B

All nonzero i∈H are monic. If B is negative this follows
since B∈f. If B is positive, the image is proper by size
and hence in f. Dually every nonzero p∈P is epic.
Every quotient B/iU has class [V] and lies in t for
either sign of B. By the equal-class Hom test of
[Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction)
it maps nontrivially to V, hence isomorphically.
Dually ker p≅U. Also Hom(V,B)=Hom(B,U)=0, by the
label property and size for one sign and the torsion
pair for the other.

For any nonsplit extension Z of V by U take a nonzero
map B→Z by the equal-class test. Its composite to V is
nonzero, hence epic with kernel U. On that kernel the
map to U in Z must be nonzero or the extension splits.
It is an isomorphism, so B→Z is an isomorphism. In
particular a single relative middle term determines
the middle module of **every nonzero extension class**,
including classes not in the same orbit of the two
endpoint automorphism groups.

## The dimensions and the products

We have the identities

    h + e = p + d = t₀ + f₀ = w,                               (2)

where t₀=dimₖ T. Among d,e,f₀ the two smallest agree and
the third is a multiple of them. If these smallest and
largest values are a and b, then w=a+rb for an integer
r≥1. Define

    m = h−d = p−e.

The submodules of B that occur in (1) are the points of
the projective space of the right D-space H. There is
exactly one iff m=0. In that case f₀=min(d,e) and
t₀=max(d,e). For all the triples we have the dichotomy

* If m=0, then c is either 0 or max(d,e). No nonzero
  element of C kills a nonzero element of T under either
  Yoneda product.
* If m>0, then c=m. All products in both orders between
  C and T vanish. Every member of C extends along every
  nonzero i and lifts along every nonzero p.

To prove these assertions take any exact triangle of
maps i,p,ξ corresponding to (1). Every nonzero i,p or
ξ in the three spaces occurs in such a triple, by the
first part. In C we have

    pH = ker(ξ·) = ker(·ξ) = P i                              (3)

by the two Hom exact sequences and the
[mixed product theorem](2026-12-22-052617-mixed-yoneda-products-over-division-rings.md). These kernels
are nested for different nonzero ξ, and have the same
dimension h−d=p−e. Thus they are a single E–D
subbimodule L of dimension m.

Inside Ext¹(V,B) one also has

    i T = H ξ.

Indeed p_* kills H ξ by (3), which gives one inclusion.
The map p^* kills i T since (iη)p=0 for η∈T by
the mixed product theorem for B,V applied to
p(iη)=0. This gives the other inclusion. The two
dimensions are t₀−e and h−f₀ by the Hom exact
sequences and Hom(B,U)=Hom(V,B)=0. This proves (2).
The same reasoning gives T p = ξ P. Now d divides
h,t₀, hence e−f₀. Cyclically each of d,e,f₀ divides
the difference of the other two. The largest therefore
forces equality of the two smaller ones, and is a
multiple of their common value. The formula for w
follows from the divisibilities and h≥d, h≥f₀,
p≥e, p≥f₀. When m=0, f₀ divides d,e, so is the
smaller value and (2) gives t₀.

It remains to see how much of C is accounted for by L.
Every nonzero map U→V is monic or epic by the signs of
any image which would be simultaneously a proper
quotient and a proper submodule. They cannot be
isomorphisms, so use the monic case by duality. Suppose
a∈C lies outside L. For any nonzero b∈C there is a
nonzero map V/bU→V/aU by equal classes. Precompose
with V→V/bU. Its boundary in T under the short exact
sequence at a is killed by pushout along a. Therefore
it vanishes by (3) for all nonzero extension classes.
The map lifts to a nonzero element e′∈E carrying
bU onto aU, so e′b=a d′ for some nonzero d′∈D.
This excludes any nonzero b∈L. It also shows that
all nonzero elements of C form one orbit.

In the latter case c≤d+e−1. Over infinite fields this
follows by dimension of the orbit, with a scalar
stabilizer of dimension at least one, or by covering
the parametrization with charts normalizing one
nonzero coordinate in the first factor. Over 𝔽_q
use q^c−1≤(q^d−1)(q^e−1)/(q−1). Since c is a
positive common multiple of d and e and one divides
the other, c=max(d,e). This completes the proof.

## A cubic field example

Let L/k be any extension of degree three. Use the
two-simple triangular algebra whose representations
are (X,Y,j) with X an L-space, Y a k-space and
j:X_k→Y k-linear. It is representation-finite. Here
are details to include inseparable extensions.
A mixed indecomposable has j epic and its adjoint
X→Hom_k(L,Y) monic, since defects split off summands.
At the k-vertex change j to the inclusion of its
kernel, reversing the arrow. At the L-vertex the
alternative operation is to take the cokernel of
the adjoint, again reversing the arrow. In the second
description use Hom_k(L,Y)≅L⊗_k Y by any nonzero
functional on L and the nondegenerate multiplication
pairing. Taking the kernel or cokernel back recovers
the original object. The endomorphisms are unchanged
by the same diagrams. Ordinary duality returns to the
initial orientation, up to the same identification
of the dual of L with L.

For x=dim_L X, y=dimₖ Y, the changes are respectively

    (x,y) ↦ (x,3x−y),          (x,y) ↦ (y−x,y).

Use the first if 2y>3x and the second otherwise,
reducing total size x+y until a vertex simple remains.
The positive definite form 3x²+y²−3xy is invariant,
so takes value 1 or 3 and permits only finitely many
pairs. Reversibility and the specified choice at
each pair prove finiteness.

Take U=(0,k), V=(L,k,v), B=(L,k²,b) with b onto and
v a nonzero scalar projection after b. At the torsion
pair defined by requiring all nonzero quotient weights
3x−y to be positive, U is negative, B and V positive.
Indeed all their proper submodules are supported at
the scalar vertex. There is a sequence (1). The two
endomorphism rings of B,V are k since a multiplier
preserving a nonzero proper k-subspace of L must be
in k, by primality of the degree. Thus d=e=f₀=1.
But h=2, so p=t₀=2. The nonzero extension lines are
distinct even up to endpoint automorphisms. All give
the same middle module.

## Why the pair theorem needs different ends

In general (1) cannot be chosen with Hom(U,V)=0
for a prescribed nonsimple relative label B. Take an
algebraically closed field and the quiver 1→2→3
with a loop x at 3 and sole relation x²=0. Use
representations with maps in arrow direction.

This algebra is brick-finite. A brick meeting 3 can
be written as a flag of two subspaces in the space
at 3, together with its square-zero operator. Indeed
a kernel of the first arrow splits off, and so does
a kernel of the second using a complement adapted
to the image of the first. An endomorphism is a
centralizing operator preserving both subspaces.
For dimension n at 3 the centralizer has dimension
at least n²/2 by the Jordan form. The flag imposes
at most n²/3 conditions, since for consecutive
block sizes a,b,c it imposes ab+ac+bc. Thus n²/6≤1
and n≤2. In dimension two even the centralizer of
a single Jordan block has just two orbits of lines,
and the scalar-operator case is immediate. Modules
away from 3 give the one-arrow problem.

Take B uniserial with factors 1,2,3,3 from top to
bottom, given by the first vertex projective. Use
weights (4,1,−2) and require positivity on all
nonzero quotients for t. Then B is positive because
each proper nonzero submodule has negative weight
and so do all its nonzero submodules. Its only
negative submodule is S₃. The length-two submodule
has an S₃ quotient and the length-three one has a
quotient with factors 2,3 of weight −1 in f.
The corresponding quotient B/S₃ is positive but
receives a nonzero map from S₃. Even allowing
repetition, a filtration by an orthogonal pair of
opposite relative labels is impossible. Its bottom
would be S₃ and its top a positive quotient receiving
no S₃. The length-two quotient has the positive
submodule S₂, and the length-one quotient cannot
account for the 2-factor. The [pair theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md)
uses the orthogonal pair S₃ and the length-two
quotient here.
