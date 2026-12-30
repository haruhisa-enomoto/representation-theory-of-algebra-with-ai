# Canonical self-Tor vanishing and Kronecker extraction

Date: 2026-09-09T06:38:52+09:00
Agent: /root, with /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent. The lead checked the ordinary-module and action
arguments; the two GSC agents independently checked the pencil calculation
and scalar-extension descent.

Use the minimal canonical n=2 setup of claim 91: T=D(A),
id(_A A)=pd(T_A)=2, and 0→W→T_0→Z_2→0 is the minimal right
add(T)-approximation of the second right cosyzygy of A. Thus
W∈T^{perp>0}, pd W≤2, Ext^{≥2}(W,W)=0, and W has no injective
summands. The full bimodule action is the one in claim 93 and its
[underlying action proof](2026-09-09-045428-canonical-ext-actions-diagonal-corners-and-target-grade.md).
The self-Tor assertion in section 3 holds without a hypothesis on the
stable endomorphism algebra. The remaining sections concern the exact
split Kronecker stable endomorphism algebra. No such canonical W is
constructed here.

Let S be the split two-arrow Kronecker algebra over any field k:

    S=k e_1+k e_2+k f_1+k f_2,
    f_r=e_1 f_r e_2,
    J_S=k f_1+k f_2,    J_S^2=0.

Let alpha:A->S be the canonical map, and let E=Ext^1(W,W) be its
endomorphism bimodule. On restriction along alpha, E is the canonical
A-bimodule L. Use the audited properties

    HH_0(A,E)=HH_1(A,E)=0,
    Hom_left-A(E,A)=0,
    E belongs to Fac(add D A) as a right A-module,
    Tor_0^A(E,E)=Tor_1^A(E,E)=0.

Assume both primitive diagonal corners E_11 and E_22 are nonzero.
Here E_ij=e_i E e_j.

## 1. Both positive diagonals force alpha to be surjective

Put R=im alpha. Its projection to S/J_S=k^2 is either the scalar
diagonal k or all of k^2. In the first case

    R=k 1+U,    U=R intersect J_S,

is local with residue k and square-zero radical U. Since E is a
nonzero R-bimodule, E/(U E+E U) is nonzero: otherwise iteration of
E=U E+E U would make E zero. All commutators vanish in this quotient,
so HH_0(R,E) is nonzero. But HH_0(R,E)=HH_0(A,E)=0, a contradiction.

Suppose instead that R projects onto k^2. Choose an element of R
with diagonal entries (1,0). It has the form e_1+v with v in J_S
and is already idempotent. It is conjugate to e_1 by the unit 1-v:

    (1-v)e_1(1+v)=e_1+v.

After this simultaneous conjugation of the two idempotents, R has
the form

    k e_1+k e_2+U,    U subset J_S.

If R is proper, dim U is zero or one. In dimension zero it is the
diagonal algebra. Its coinvariants retain both diagonal corners of E,
so cannot vanish. Diagonal dimensions are unchanged by conjugation:
eta|->u eta u^(-1) identifies the corresponding corners.

In dimension one R is the split one-arrow triangular algebra. Apply
the [triangular coupling lemma](2026-09-09-060114-triangular-stable-endomorphisms-force-a-rigid-summand.md) of claim 95 to E restricted
to R. For
its conjugated idempotents e'_1,e'_2, the source column E e'_1 is
a left A-direct summand of E and therefore has zero Hom into A.
The target row e'_2 E is a right A-direct summand of E and therefore
belongs to Fac(add D A). These assertions hold because the left
and right endomorphism actions commute; no A-linearity of the
conjugation map itself is required. HH_0(R,E)=0, so that lemma says
one of the two diagonal corners is zero. Both are conjugate to the
assumed nonzero corners, again a contradiction.

Thus all proper images are excluded and

    alpha:A->S is onto.                               (1)

Every step is valid over an arbitrary field. The argument uses only
split k^2 and square-zero arrow spaces, with no eigenvalue extension.

## 2. The Hochschild arrow map is an isomorphism

The relative Hochschild exact sequence and surjectivity in (1) imply
HH_1(S,E)=0; zeroth homology is already zero. The length-one bimodule
resolution of S then identifies its Hochschild differential as

    E_21+E_21 -> E_11+E_22,
    (eta_1,eta_2) |->
       (f_1 eta_1+f_2 eta_2,
        -eta_1 f_1-eta_2 f_2).

It is an isomorphism. In particular, writing

    a=dim E_11, b=dim E_22, c=dim E_21, d=dim E_12,

one has

    2c=a+b.                                           (2)

Without (1), HH_1(A,E)=0 alone would not imply this assertion about
the endomorphism algebra.

## 3. The self-Tor vanishings descend to S

For completeness, the canonical degree-one Tor vanishing requires
the actual source presentation and is proved as follows. Write
E=Delta tensor_R T with R=End_A(T), retaining its specified right
R source action. A finite right R-presentation of Delta tensors to

    T^u -> T^v -> E -> 0.

The target-side grade of E gives
D Tor_i^A(T,E)=Ext_left-A^i(E,A)=0 for i=0,1. Let K be the image
of the first map in this presentation. It is a quotient of T^u, so
K tensor_A E=0. The sequence 0->K->T^v->E->0 then gives

    E tensor_A E=Tor_1^A(E,E)=0.

Injective generation alone proves the degree-zero statement; the
finite source presentation is what controls the image K and proves
degree one.

Let I=ker alpha. Since both actions on E factor through S, the
ordinary tensor products over A and S agree. Therefore
E tensor_S E=0. The change-of-rings spectral sequence

    Tor_p^S(E,Tor_q^A(S,E)) => Tor_(p+q)^A(E,E)

gives the low-degree exact sequence

    Tor_2^S(E,E)
      -> E tensor_S Tor_1^A(S,E)
      -> Tor_1^A(E,E)
      -> Tor_1^S(E,E) -> 0.

The leftmost term is zero because S is hereditary, and the middle
Tor over A is zero canonically. Hence

    Tor_1^S(E,E)=0,
    E tensor_S (I/I^2) tensor_S E=0.                  (3)

For the second identity use
Tor_1^A(S,E)=(I/I^2) tensor_S E, obtained by tensoring
0->I->A->S->0 and noting that I acts trivially on E.

Since S has global dimension one, the two vanishings together give

    E tensor_S^L E=0.                                (4)

## 4. Explicit corner restrictions from the descended tensor complex

The standard bimodule resolution of the two-arrow algebra S, tensored
with E on both sides, gives an isomorphism

    direct-sum_(r=1,2) E e_1 tensor_k e_2 E
        -> (E e_1 tensor_k e_1 E)
             +(E e_2 tensor_k e_2 E),                 (5)

whose r-th component sends x tensor y to

    (-x tensor f_r y, x f_r tensor y).

Injectivity is Tor_1^S(E,E)=0 and surjectivity is E tensor_S E=0.
Taking the four outer idempotent corners gives

    2ac=a^2+cd,
    2bc=b^2+cd,
    2ab=d(a+b),
    2c^2=c(a+b).

Together with (2), these reduce to

    cd=ab.                                            (6)

Thus two positive diagonal corners require a nonzero reverse corner
E_12 as well. In particular, the reverse-Ext-zero two-type pattern
cannot occur in this canonical Kronecker stratum with both diagonal
Ext groups nonzero.

The full map condition (5), and not just its dimension consequences,
is available for the classification in Section 5 and the cone
criterion audited in Section 6.

## 5. Classification after the regular-family obstruction

The singular-pair classification was proposed by /root/gsc_n2; the
irreducible-family obstruction to the regular case is /root's
argument. Both are independently checked below.

By (4) and field duality,

    Hom_left-S(M,N)=Ext_left-S^1(M,N)=0                (7)

for every indecomposable summand M of E as a left S-module and
every indecomposable summand N of D(E_right). In vertex order (X,Y),
the left quiver has two arrows Y->X and Euler form

    <(a,b),(c,d)>=ac+bd-2bc.

This form is nondegenerate. A nonzero N therefore confines the
dimension vectors of all M to one rational ray, and conversely a
nonzero M confines all N to one ray. The two rays need not agree.

First suppose k is algebraically closed. The checked Kronecker
classification gives the following indecomposable types: regular
square blocks of dimension (n,n), and the singular blocks

    P_n: dimension (n+1,n),
    I_n: dimension (n,n+1),    n>=0.

The exact source is Szántó--Szöllősi, arXiv:1309.4710v1, Section 2,
TeX lines 287--353; the exact source and convention match are recorded
below. Only the equal vertex dimensions
of regular blocks are needed. Each singular block is unique for its
dimension vector and has endomorphism ring k. Thus a fixed nonregular
ray contains only one singular indecomposable type.

If either ray is regular, Euler orthogonality forces both to be
the ray (1,1). Choose nonzero summands M,N and take copies so that
their dimension vectors agree. These copies occur in the same
irreducible affine Kronecker representation space. Restricting via
alpha gives an irreducible family of left A-modules on a fixed
vector space.

Here Hom_left-A(M,A)=0 by the target grade of E. On the other hand,
N is torsionless because E_right is injectively generated, and
Ext_left-A^1(N,A)=0 because E_right belongs to T^perp. Thus
Hom_left-A(N,A) is nonzero.

These properties contradict the two-neighbour-rank family argument.
Indeed at an Ext^1(-,A)-vanishing fiber, exactness in degree one of
the fixed-rank free-bar Hom complex makes the ranks of its degree-zero
and degree-one differentials equal their generic ranks. Its Hom into
A therefore has the generic dimension. A Hom-zero fiber forces this
generic dimension to be zero. The chosen torsionless N cannot be
such a fiber. This reasoning works over any field by using the
generic point of the affine representation space.

Consequently each side is isotypic singular. Write E_left=U^h and
D(E_right)=V^l. The Euler values are

    <P_a,P_b>=b-a+1,
    <I_a,I_b>=a-b+1,
    <P_a,I_b>=a+b,
    <I_a,P_b>=-a-b-2.

All four corners of E are positive by (2) and (6). The common-ray
property therefore makes U and V sincere. The zero Euler value in
(7) leaves exactly

    U=P_(n+1), V=P_n,         n>=1,                   (8a)
    U=I_n,     V=I_(n+1),     n>=1.                   (8b)

The omitted mixed solution P_0,I_0 is nonsincere. The adjacent pairs
in (8) really have both Hom and Ext^1 zero. For P_n use the model
with vertex spaces k[t]_(<=n), k[t]_(<=n-1), and arrows inclusion
and multiplication by t. A map P_(n+1)->P_n must commute with these
two inclusions. Its value on 1 determines all powers of t, and the
degree bound on t^n forces that value to be zero. Thus Hom is zero;
the zero Euler value then gives Ext^1=0. Duality with exchange of
vertices gives the assertion for the I pair. The same model gives
End(P_n)=k, and likewise End(I_n)=k.

Now let k be arbitrary. The following elementary evaluation descent was proposed by
/root/gsc_n2 and independently checked by the lead and the second GSC
agent. Put F=an algebraic closure of k. Finite
module Hom, Ext in every fixed degree, Tor, and field duality commute
with scalar extension. A finite injective-generation presentation
extends to one by D_F(A tensor_k F); a torsionless embedding extends
to a projective embedding. Thus the target grade, right Fac(add T)
and T-perpendicularity, and the descended tensor vanishings all
persist. The argument just given over F applies to E_F.

It yields (E_F)_left=(U_F)^h and D_F((E_F)_right)=(V_F)^l for one
of the adjacent singular pairs in (8). The shift-matrix modules U,V
are already defined over k. Consider the natural evaluation map

    U tensor_k Hom_left-S(U,E) -> E.

After extending scalars to F it is the evaluation isomorphism onto
the U_F-isotypic module E_F, since End(U_F)=F. Faithful flatness
therefore makes it an isomorphism over k. Applying the same argument
to V and D_k(E_right) shows E_left=U^h and D_k(E_right)=V^l over k.
No descent of a chosen isomorphism and no classification of nonsplit
regular modules is used. These arguments also give End(U)=End(V)=k
by faithful base change, consistently with the direct matrix check.

Finally End(U)=k identifies the multiplicity space
H=Hom_left-S(U,E), with its inherited right S-action, and evaluation
gives an isomorphism of S-bimodules

    E=U tensor_k H.

Since D(E_right) is V-isotypic, Krull--Schmidt applied to
D(H)^(dim U) shows that D(H)=V^r for some r>=1. Consequently

    E=(U tensor_k D V)^r,                             (9)

with U,V one of the two sincere adjacent pairs in (8), over every
field. The evaluation descent above is the field-extension step;
the full arbitrary-field regular classification is not an input.

Equations (8)--(9) are necessary canonical forms for the remaining
positive-diagonal stratum. They do not establish that either form
can be realized by the actual canonical source Ext action.

## 6. Extraction and the classical consequences

Apply the [stable-projective-presentation construction](2026-09-09-063852-rigid-cokernels-from-stable-projective-presentations.md),
section 2, to the left-isotypic singular form just proved. If
U=P_(n+1), use its horizontal matrix with p=n+1, q=n+2. If U=I_n,
use the vertical matrix with p=n+1, q=n. In both cases the actual
cokernel C is noninjective, belongs to T^{perp>0}, is self-orthogonal,
and has pd at most three. If either diagonal corner was zero initially,
the corresponding summand of W already has these properties, with pd
at most two.

Choose a noninjective indecomposable summand C_0 of C. Then T⊕C_0
is self-orthogonal: orthogonality from T uses C_0∈T^{perp>0},
orthogonality into T uses injectivity, and the remaining self-Ext
vanishes by construction. Its basic representative has |A|+1 distinct
indecomposable types. It is a conditional finite-pd Boundedness witness.
Duality also gives a nonprojective left module DC_0 with
Ext_A^{>0}(DC_0,DC_0⊕A)=0, a conditional left Auslander–Reiten witness.

## Literature input

Csaba Szántó and István Szöllősi, *Preinjective subfactors of preinjective
Kronecker modules*, [arXiv:1309.4710v1](https://arxiv.org/abs/1309.4710v1),
section 2. The checked local source is
`references/items/arxiv/1309.4710v1/source/arxiv-source.tex`.
Lines 102–128 give the representation category with two maps V_2→V_1;
287–333 give the singular blocks and their uniqueness; 339–353 give the
square regular blocks, including infinity, over algebraically closed
fields; 361–379 state the decomposition. Our left S-module coordinates
(X,Y) match the explicit representation coordinates (V_1,V_2). The
source calls its modules right modules; its arrow matrices, rather than
that label, fix our convention match.

Only the algebraically closed classification is used from this source.
Section 5 supplies the additional arbitrary-field descent. No nonsplit
regular-block classification is assumed. The catalog was checked before
the source was fetched with the versioned-source helper; the helper
registered its metadata. No PDF extraction was needed.

## Canonical implications

The unconditional canonical conclusion is Tor_1^A(E,E)=0, in addition
to the known tensor vanishing. Under exact split Kronecker stable
endomorphisms, the construction gives the conditional Boundedness and
left Auslander–Reiten witnesses in claim 97, over every field. Actual
occurrence of the canonical kernel remains unproved. The abstract regular
Kronecker bimodule from claim 95 still has its stated tensor and
Hochschild vanishings, but section 5 shows that it cannot satisfy the
full canonical grade, generation and perpendicularity conditions.
No additional classical conjecture is resolved by this note.
