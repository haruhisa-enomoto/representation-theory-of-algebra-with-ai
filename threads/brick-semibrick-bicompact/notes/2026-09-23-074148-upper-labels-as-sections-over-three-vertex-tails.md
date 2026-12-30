# Upper labels as sections over three-vertex tails

Date: 2026-09-23T07:41:48+09:00
Agent: /root
Status: proved/agent

## Scope and conclusions

Work over k=C and use either localized algebra A^+ or A^± and its
augmentation brick B from the
[localization construction](2026-09-23-050442-localization-encodings-and-short-boundary-completions.md).
The four vertices are 1,2,3,4, the arrows are e_i,x_i,y_i,v_i:i->i+1,
and modules are right modules. This note treats all possible upper
modules satisfying

    Hom_A(B,U)=Ext_A^1(B,U)=0.                              (1)

It makes no choice of other lower labels and imposes no dimension bound.

Let C be the full subquiver algebra on vertices 2,3,4, let L be the
restriction of U, and let V=(0,1,1,1) be the proper tail of B. Put

    P=P_1,       R=rad P,       K=ker(P->B),
    H=Hom_C(K,L),       W=Hom_C(V,L),
    h=dim H,       w=dim W,       r=dim End_C(L).

The modules R,K,V are supported on C, with 0->K->R->V->0 exact.
Our conclusions are:

1. Modules satisfying (1) with fixed tail L exist exactly when
   Hom_C(R,L)->H is surjective. Their isomorphism classes are the
   Aut_C(L)-orbits on its affine space of linear sections, of dimension hw.
   In particular U_1 is forced to have dimension h.
2. If such a U is a brick with an open A-orbit, then

       r=1+hw.                                             (2)

   Equality only asserts openness in this fixed-tail family; it does
   not by itself prove an open orbit in the full representation variety.
3. Identify W with the common kernel of x_2,y_2,v_2 in L_2 and put
   s=rank(e_2|W). Every module satisfying (1) obeys

       h>=2w,       dim L_2>=w+3s.                         (3)

   If w>0 and s=0, none of its fixed-tail lifts has an open A-orbit.

Consequently, in any bicompact pair with B on its lower boundary,
at least one upper label U satisfies w>0, s>0, (2), and (3).
In particular dim U_2>=4 and dim End_C(L)>=3. Its three-vertex
restriction cannot be a brick. These are necessary restrictions,
not a nonexistence theorem for arbitrary completions of B.

There are explicit small families satisfying (1) and w=s=1:
their dimension vectors are (11,4,1,0) over A^+ and (10,4,1,0)
over A^±. They are infinite semibricks but have non-open orbits.
Thus (1) and receipt of V alone do not exclude an upper candidate.

## A general section description

This part uses only that vertex 1 is a source, that P is its projective,
and that B=P/K has simple top at that vertex. Since P is projective,
applying Hom_A(-,U) to 0->K->P->B->0 gives

    0 -> Hom_A(B,U) -> U_1 -> Hom_C(K,L)
      -> Ext_A^1(B,U) -> 0.                                (4)

Therefore (1) identifies U_1 with H. An A-module with tail L and
first space H is the same as a linear map

    H -> Hom_C(R,L):

its value on a vector specifies all maps out of that first vector.
The identification in (4) says precisely that this map is a section
of restriction to K. From 0->K->R->V->0 its kernel is W. When a
section exists, all sections form the affine space

    sigma_0+Hom_k(H,W).                                    (5)

Every point in (5) supplies actual arrow matrices satisfying the
relations of A, and (4) verifies (1) for every point.

An automorphism g of L acts naturally on Hom_C(R,L), H and W.
It acts on sections by g_R sigma g_H^(-1). Every isomorphism between
two A-lifts restricts to such a g; its first component is forced
to be g_H by (4). Conversely this compatibility defines an
A-isomorphism. The stabilizer of a section is exactly Aut_A(U).

The unit group Aut_C(L) is open in the vector space End_C(L), so
it has dimension r. At a brick lift the stabilizer has dimension 1.
Its orbit in (5) consequently has dimension r-1. Since (5) has
dimension hw, a brick lift forces hw>=r-1. If its A-orbit is open,
its inverse image in (5) is a nonempty open orbit of Aut_C(L),
forcing equality. This proves (2).

If hw>r-1, every brick lift belongs to an infinite semibrick in
this same family. Here is the usual geometric argument. The brick
locus is open. For a fixed brick lift U, if Hom_A(U,X) had positive
minimum on this irreducible affine family, its dimension would be
one near U. A regular generator of that one-dimensional Hom space
is invertible at U, hence nearby. The orbit of U would then contain
an open subset of (5), contrary to its dimension. Thus Hom_A(U,X)
vanishes on a nonempty open set; the dual argument gives vanishing
of Hom_A(X,U). Repeatedly avoiding these finitely many proper closed
conditions for previously chosen bricks constructs the semibrick.
This is the affine-fibre mechanism of
[Claim 108](../CLAIMS.md#108-linear-arrow-fibres-give-a-brick-orbit-or-infinite-semibrick-dichotomy),
now applied to the section family (5).

## The presentation of K

Write E_i,X_i,Y_i,Z_i for the linear maps of e_i,x_i,y_i,v_i.
Compositions below are written as compositions of linear maps:
the rightmost map acts first, even though paths themselves use
traversal-order products.

The module K is generated by x_1,y_1,v_1 at vertex 2. Relations
e_i a_(i+1)=a_i e_(i+1) move every initial e to the right of a
positive letter. The remaining generating relations on these three
module generators are the first inverse relation, the optional
first v,y commutator, and the two cubic relations starting at 1.
Multiplying a defining relation by an initial e adds no generator:
move that e to the right using the commutation relations. Relations
whose left multiplier already starts with a positive letter are
relations of the C-module action. This proves the stated presentation.

Explicitly, a triple (a,b,c) in L_2^3 represents an element of H
exactly when

    E_2(c-b)-Z_2 b=0,                                      (6)
    (Y_3 Y_2+2X_3 X_2)a+(X_3 Y_2+3Y_3 X_2)b=0,             (7)
    (Y_3 X_2+3X_3 Y_2)a+(X_3 X_2+2Y_3 Y_2)b=0,             (8)

and, for A^±, also

    Y_2 c-Z_2 b=0.                                        (9)

For a section sigma and its corresponding first e-arrow
t:H->L_2, the other first arrows evaluate a,b,c and the commutation
relations say

    X_2 t(a,b,c)=E_2 a,
    Y_2 t(a,b,c)=E_2 b,
    Z_2 t(a,b,c)=E_2 c.                                   (10)

The remaining first-step relations are exactly (6)--(9).

A map V->L is determined by its vector at 2. It extends uniquely
along the e-arrows, and e-commutation checks the later positive-arrow
equations. Hence

    W=ker X_2 intersect ker Y_2 intersect ker Z_2.           (11)

For w_0 in W, both (w_0,0,0) and (0,w_0,w_0) satisfy
(6)--(9). Their images give two independent copies of W in H,
proving h>=2w.

## A rank restriction from the inverse relation

Fix a lift, hence t as in (10), and choose W' complementing
ker(E_2|W) in W. Then dim W'=s and E_2 is injective on W'.
For z in W' put

    a_z=t(z,0,0),       b_z=t(0,z,z).

Equation (10) gives

    X_2 a_z=E_2 z,       Y_2 a_z=Z_2 a_z=0,
    X_2 b_z=0,          Y_2 b_z=Z_2 b_z=E_2 z.              (12)

The triple (0,b_z,b_z+z) is another element of H. Equation (6)
holds by (12), and (9), when imposed, holds because Y_2 z=0
and Y_2 b_z=Z_2 b_z. For (7)--(8), the only possibly nonzero
terms are X_3 E_2 z and 2Y_3 E_2 z. Both vanish, since

    X_3 E_2 z=E_3 X_2 z=0,
    Y_3 E_2 z=E_3 Y_2 z=0.

Thus c_z=t(0,b_z,b_z+z) is defined, and (10) yields

    (Z_2-Y_2)c_z=E_2 z.                                  (13)

The subspaces W, {a_z:z in W'}, and {b_z:z in W'} have direct
sum: apply X_2 and Y_2 and use injectivity of E_2 on W'.
The operator Z_2-Y_2 kills this sum by (11)--(12), while (13)
is injective on {c_z:z in W'}. Adjoining that subspace remains
direct. Their total dimension is w+3s, proving (3).

This uses the localized inverse relation itself. It does not replace
that relation by the homogeneous deformation argument for the original
Sklyanin encoding.

## Vanishing of E_2 on W prevents an open orbit

Suppose w>0 and E_2 W=0. All triples in W^3 then satisfy (6)--(9),
so W^3 is a canonical subspace of H. By (10), t sends this subspace
into W. In particular

    T_sigma:W->W,       z |-> t(z,0,0)

is an endomorphism. Under Aut_C(L), it transforms by conjugation
on W. Therefore trace(T_sigma) is an invariant regular function
on the section space (5).

This function is nonconstant. A change of section is an arbitrary
linear map H->W; its restriction to the copy {(z,0,0):z in W}
can be any endomorphism of W. Choosing one matrix unit with trace
one varies trace(T_sigma) freely. Thus no Aut_C(L)-orbit is open
in the irreducible affine space (5), and no associated A-module
has an open orbit. This argument uses actual families, rather than
an inference from a nonzero self-Ext group.

## Small candidate families

Let I_3 be the ordinary A-injective at vertex 3 and S_1 the source
simple. A nonzero map f:B->I_3 spans Hom_A(B,I_3), since this Hom
space is dual to B_3. It is nonzero at vertex 1: B is generated there.
The module S_1 is injective, and a map q:I_3->S_1 is an arbitrary
linear functional on (I_3)_1. Normalize q so that qf is the fixed
nonzero map B->S_1, and put U_q=ker q. Then

    0 -> U_q -> I_3 -> S_1 -> 0

is exact. Applying Hom(B,-) shows (1), because
Hom(B,I_3)->Hom(B,S_1) is an isomorphism and I_3 is injective.

The tail L is the sink injective (4,1,0) for the Kronecker quiver
on vertices 2,3, inflated to C. Hence End_C(L)=k and w=s=1.
Restriction to C and coinduction identify Hom_A(U_q,I_3) with
End_C(L)=k. Any map U_q->U_q' followed by inclusion in I_3
must therefore be a scalar multiple of the inclusion of U_q.
It is nonzero only when the two kernels coincide. With the chosen
normalization that means q=q'. Each U_q is a brick, and distinct
parameters are Hom-orthogonal.

The previously verified dimensions of I_3 are (12,4,1,0) and
(11,4,1,0); see the
[finite-input manifest](../../../results/brick-semibrick-bicompact/localized-mixed-boundary.md).
Thus the normalized q form affine spaces of dimensions 11 and 10,
with kernels of dimensions (11,4,1,0) and (10,4,1,0), respectively.
Here hw is 11 or 10 whereas r-1=0, so none is open.
The entire family follows from the exact sequence, not from a finite
sample. The structural results above require no computation.

## Canonical implications

For a bicompact pair with B a lower label, V belongs to its torsion-free
class and must map nontrivially to some upper label U. The canonical
cross Hom--Ext conditions give (1), while
[Claim 99](../CLAIMS.md#99-canonical-and-finite-wide-categories-have-open-loci-and-their-simples-have-open-orbits)
requires an open orbit. Therefore that U must have w>0 and s>0,
satisfy r=1+hw and dim U_2>=w+3s>=4, and have a nonbrick tail.

This reduces the unrestricted localization route to tails whose
section spaces meet this orbit condition and whose proper-tail maps
survive the next e-arrow. It does not show that these tails cannot
exist, nor that equality in (2) suffices for a bicompact completion.
The small semibrick families rule out replacing this remaining
condition by mere Hom--Ext perpendicularity and receipt of V.
All full campaign targets remain open; no new catalog claim is added
for this construction-specific reduction.
