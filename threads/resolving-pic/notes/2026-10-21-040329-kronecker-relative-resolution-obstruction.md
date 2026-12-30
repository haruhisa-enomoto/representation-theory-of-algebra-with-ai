# A failed finite-syzygy criterion and a nonterminating AR-kernel closure

Date: 2026-10-21T04:03:29+09:00
Agent: /root/tensor_goodness (construction); /root (integration)
Status: `proved/agent`, not independently audited or owner-checked.
Scope: every field k. No novelty claim.

This is a counterexample to automatic finite projective dimension in the
finite endomorphism algebra of
[the preceding relation-rank note](2026-10-21-040329-finite-syzygy-euler-relations-and-resolution-criterion.md).
It is not a counterexample to PIC. The resolving category below is all
of mod A, and its two projective and two injective classes already count.

## The modules

Use representations of the Kronecker quiver 1 ⇉ 2, with both arrows
acting from the first displayed vector space to the second. Let A be
the corresponding path algebra with this module convention. Write

    P=(k ⇉ k²),       arrows 1↦(1,0), 1↦(0,1),
    Q=(0 ⇉ k).

These are its indecomposable projectives. For n≥1 let

    I_n=(k^n ⇉ k^(n−1)),

with arrows deleting the last and the first coordinate, respectively.
Thus I_1=(k⇉0), and I_1,I_2 are the indecomposable injectives. Finally,
let

    R_l=(k^l ⇉ k^l),       arrows 1 and J_l,

where J_l is the nilpotent Jordan block with ones immediately above
the diagonal. Only l=1,2 is needed.

Take C=mod A, with the complete hereditary pair (mod A,inj A) and
core T=I_1⊕I_2. Since A is hereditary, every first syzygy is projective.
In particular every additive subcategory containing P,Q is Ω-closed
and absorbs the first syzygy of every object.

Consider

    E=add(P⊕Q⊕I_1⊕I_2⊕R_2).

This E already contains the core T and the usual finite extension
generator G=S_1⊕S_2=I_1⊕Q. Every module has a finite filtration by
G-summands. Thus adjoining the finite certificate generator and core
does not change this example.

## The quotient simple has infinite projective dimension

Put M=P⊕Q⊕I_1⊕I_2⊕R_2 and Γ=End_A(M)^op. Let e select P⊕Q and
f select R_2. The simple Γ-module S at f is annihilated by e, so it
is a simple of Γ/ΓeΓ.

The corner fΓf is R=k[ε]/(ε²), since the endomorphisms of R_2 are
the matrices a·1+bJ_2. For H=Hom_A(M,−), restriction by f gives

    fH(X)=Hom_A(R_2,X).

These right End_A(R_2)-modules, equivalently left R-modules since R
is commutative, are as follows:

    X              P     Q     I_1     I_2     R_2
    Hom(R_2,X)     0     0      R       R       R.

Here are direct checks. A map R_2->Q vanishes because the first arrow
of R_2 is invertible. A map R_2->P has first component a row r and
second component (r,0)^t; commutation with the second arrows forces
(rJ_2,0)^t=(0,r)^t, hence r=0. A map R_2->I_1 is an arbitrary
row r. A map R_2->I_2 is determined by a row r and has components

    first vertex:  [ r ; rJ_2 ],
    second vertex: r.

In both cases the row space is a free rank-one module over
k[J_2], under precomposition. The last entry is the endomorphism
ring itself.

Consequently the exact functor f(−) sends every finite projective
Γ-module to a finite free R-module. It sends S to the simple R-module
k=R/(ε). If S had finite Γ-projective dimension, restriction of its
finite projective resolution would give a finite free R-resolution
of k. This is impossible: the minimal R-resolution of k is

    ... --ε--> R --ε--> R --ε--> R -> k -> 0,

whose kernels are always the nonprojective module εR≅k.
Therefore

    pd_Γ S=∞.

The finite-syzygy hypothesis, contravariant finiteness of C, and inclusion
of both G and T do not imply the sufficient condition from the preceding
note. No no-loop theorem or computational calculation is used here.

## One additional regular simple repairs this example

Set

    E'=add(P⊕Q⊕I_1⊕I_2⊕R_1⊕R_2),
    M'=P⊕Q⊕I_1⊕I_2⊕R_1⊕R_2,
    Γ'=End_A(M')^op.

Every simple of Γ'/Γ'eΓ' now has finite Γ'-projective dimension.
We prove this using the internal right almost-split maps at its four
nonprojective objects.

Some elementary Hom facts used below are

    Hom(I_a,I_b)=0 for a<b,
    End(I_a)=k,
    Hom(I_a,R_l)=0,
    Hom(R_1,R_2)=k·s,       Hom(R_2,R_1)=k·q,
    rad End(R_2)=k·sq.

Here s is the inclusion onto the span of the first basis vector at
both vertices, q is the quotient with kernel that span, and sq=J_2.
The assertions follow by imposing commutation with the two displayed
arrow matrices.

At R_1 the map

    q:R_2 -> R_1

is internally right almost split, with kernel R_1. Maps from P,Q
factor through it because they are projective and q is surjective.
Maps from the I_a vanish, while the other Hom spaces are as just
displayed.

At R_2 take

    (s,t):R_1⊕P -> R_2,

where t has first component 1↦e_2 and second component sending
the two standard basis vectors of P_2=k² to e_2,e_1. Its first
vertex component is invertible and its second is surjective, so its
kernel is Q. The radical endomorphism of R_2 factors through s;
maps from projectives factor by surjectivity; the remaining Hom spaces
show the right almost-split property.

At I_2 take

    g:R_2 -> I_2,
    g_1=1_(k²),       g_2=(1,0).

It is surjective, with kernel Q. The displayed row description shows
that Hom(R_2,I_2) is generated by g under End(R_2), while maps from
R_1 factor through its inclusion into R_2. Also Hom(I_1,I_2)=0 and
End(I_2)=k. This proves the internal right almost-split property.

At I_1 the two coordinate rows give the internal right almost-split
map

    I_2² -> I_1,

whose kernel is I_3. Maps from R_2 factor through g, since g is the
identity at vertex 1, and the other required factorizations follow
from the preceding maps and projectivity.

Although I_3 is outside E', it has a proper E'-resolution of length
one:

    0 -> Q² -> R_2⊕P --v--> I_3 -> 0.                    (1)

Explicitly, the R_2 component of v has matrices

    h_1(u,v)=(u,v,0),       h_2(u,v)=(u,v).

The P component sends its first-vertex basis vector to (0,0,1);
its second-vertex map is then forced by the arrows, sending the
two basis vectors to (0,0) and (0,1). Thus v is invertible at
vertex 1 and surjective at vertex 2, with kernel Q².

To check that (1) remains exact under Hom_A(M',−), only surjectivity
onto Hom_A(M',I_3) needs checking. Maps from P,Q lift because v is
surjective. There are no maps from I_1 or I_2 to I_3. Every map
R_2->I_3 is h composed with an endomorphism of R_2: its components
have the row form

    first vertex:  [ r ; rJ_2 ; 0 ],
    second vertex: [ r ; rJ_2 ].

Every map R_1->I_3 factors through h and s. Hence v is a right
E'-approximation, as required.

Applying Hom_A(M',−) to these internal almost-split presentations
gives projective resolutions of the corresponding Γ'-simples.
The simples at R_1,R_2,I_2 have projective dimension at most two.
Equation (1) gives pd H(I_3)≤1, so the simple at I_1 has projective
dimension at most three. These are all simples of Γ'/Γ'eΓ'.

Thus a selective finite repair works here. The preceding relation-rank
criterion applies to E' and recovers rank K_0(mod A)=2.

## The missing R_1 is already visible in an AR kernel

For the original E, the internal right almost-split map at R_2 is

    (J_2,t):R_2⊕P -> R_2,

where t is the same map used above. The nilpotent endomorphism
generates rad End(R_2), and projective maps lift through this
epimorphism, so it is right almost split. Its kernel is R_1⊕Q.

Indeed, at vertex 1 a kernel element has P-coordinate zero and
R_2-coordinate in ke_1. At vertex 2 its two parameters can be chosen
as the two coordinates of R_2; the first arrow includes the
vertex-1 copy of k into the first parameter and the second arrow
is zero. This is R_1⊕Q.

Adjoining this kernel therefore supplies exactly the additional R_1
needed above. Adjoining the finite certificate objects alone did not.

## Adjoining every AR kernel does not terminate

The finite repair above does not justify closing under all internal
AR kernels. In this same example that procedure grows forever.

For m≥2 put

    E_m=add(P⊕Q⊕R_1⊕R_2⊕I_1⊕...⊕I_m).

Thus E_2=E'. Every E_m is finite, Ω-closed, absorbs every first
syzygy, and contains G,T. We show that adjoining all kernels of
internal right almost-split maps at its nonprojective indecomposables
produces exactly E_(m+1).

For 1≤j<m, let u,v:I_(j+1)->I_j delete respectively the last
and first coordinate at each vertex. Then

    (u,v):I_(j+1)² -> I_j

is the internal minimal right almost-split map, with kernel I_(j+2).
Here are details avoiding any reliance on an assumed exact structure
on E_m. The two maps form a basis of Hom(I_(j+1),I_j). Maps
I_a->I_j for a≤j vanish unless a=j, in which case all nonisomorphisms
vanish. Maps with a>j+1 factor through u,v: in the coordinate
description they are the j-row truncations of successive shifts,
and each such truncation factors through one of the two adjacent
truncations. Equivalently, their Hom space has dimension a−j+1
with the consecutive shift maps as a basis.

A map R_l->I_n is specified by an arbitrary row r of length l,
with first-vertex rows

    r, rJ_l, ..., rJ_l^(n−1)

and second-vertex rows through rJ_l^(n−2). Postcomposition with
u preserves r, so every map R_l->I_j factors through u, for
l=1,2. Maps from P,Q lift since (u,v) is surjective. This proves
the required factorizations from every E_m-object. Minimality follows
from linear independence of u,v and End(I_(j+1))=k.

For completeness, the kernel identification is vertexwise explicit.
In the first vertex of I_(j+1)², the kernel of (u,v) consists of

    ((−z_1,...,−z_(j+1)), (z_0,...,z_j)).

The same formula one dimension shorter holds at the second vertex.
The arrows delete the last and first z-coordinates respectively.
This is precisely I_(j+2).

At the largest preinjective I_m, the internal right almost-split map
instead has the form

    R_2⊕P^(m−2) -> I_m,

with projective kernel Q^(m−1). To see this, use the map R_2->I_m
whose first-vertex rows are (1,0),(0,1),0,...,0, and use the P
summands to hit the remaining first-vertex basis vectors. At m=2
the second-vertex component of the R_2 map is the row (1,0);
for m≥3 its first two rows are the identity. The combined map is
invertible at vertex 1 and surjective at vertex 2, so the kernel
has the stated form. It is right almost split because maps from
the smaller I_a vanish, all maps from R_2 are generated by the
displayed one under End(R_2), maps from R_1 factor through R_2,
and projective maps lift.

The internal maps at R_1,R_2 remain the ones already calculated,
since Hom(I_a,R_l)=0. Their kernels belong to E_m. Hence the only
new indecomposable kernel after adjoining all of them is I_(m+1),
coming from the map at I_(m−1). This proves the assertion

    E_2 ⊊ E_3 ⊊ E_4 ⊊ ... .

In particular, even a successful finite choice E' need not be closed
under internal AR kernels. Such closure is strictly more demanding
than the finite proper-resolution condition, and blanket kernel
adjoining has no termination guarantee from finite ordinary syzygy
type.

## Provenance and remaining scope

All calculations above are elementary matrix proofs over an arbitrary
field. No QPA computation or data output was produced. The standard
Kronecker matrices agree with the conventions used in the existing
[coherent-progenerator Kronecker note](2026-10-08-211003-coherent-progenerator-kronecker.md); the formulas
needed here are proved directly rather than cited as a new literature
claim.

This uses a four-dimensional hereditary algebra, but C=mod A is
representation-infinite. No representation-finite example with the
same failed condition is asserted. The result is enough to refute
automatic finite Γ-projective dimension, even after inclusion of
the finite certificate generator and core, and to refute automatic
termination of the internal-AR-kernel closure procedure.

Selective enlargement can work, as R_1 shows. A general method for
choosing finitely many repairs without introducing an unending
closure requirement remains open.

## Canonical implications

Claim 27 gains a concrete obstruction to automatic finite projective
dimension for quotient simples, and to termination of blanket AR-kernel
adjoining. The finite repair proves that the latter closure is stronger
than the sufficient relative-resolution condition. Neither obstruction
refutes PIC; the category here is mod A. The constructing agent supplied
the argument, and the lead integrated it without an independent audit.
