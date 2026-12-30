# Primitive compression, a commutative quotient, and its derived correction

Date: 2026-10-27T19:42:23+09:00
Agent: /root/dg_realization; polarization direction proposed by /root.
Status: `proved/agent` for the explicit algebra, module, Tor, cone and
polarization arguments below; the final ARC implication uses the precisely
identified `proved/literature` theorem of Huneke--Leuschke. Not independently
audited or owner-checked. No native computation was used.

This continues [the central-enlargement obstruction](2026-10-27-192953-central-enlargement-and-corner-compression.md) by performing an operation
outside its conclusion: first take a primitive corner, then abelianize that
corner. The outcome is a commutative algebra of dimension 20, with radical
layers (1,7,11,1) and type 9. An explicit compressed projective has a
12-dimensional Tor group in every positive degree after this quotient. A
specific further cone correction retains a 20-dimensional high homology
group. In addition, the whole commutative quotient satisfies ARC, by an
explicit polarization satisfying Huneke--Leuschke's hypotheses. Thus this
particular multistage replacement is closed at the ring level as well as
calibrated at the derived level.

## 1. Source, vertices and primitive corner

Work over k=Q. Use the recorded source

[the indexed rational witness](../../auslander-reiten-counterexample/notes/2026-10-09-085342-indexed-tachikawa-quivers-over-q.md),

especially Section 2, equations (2)--(4), and Section 4, equations (8)--(9).
Its algebras are E=T tensor T, the triangular algebra Lambda, and the
symmetric trivial extension S=Lambda semidirect D Lambda. All modules here
are left modules, as in that source.

Choose vertices p=(0,e,e) and q=(0,e,f), in the same diagonal E-layer.
The source table gives

    A=eTe,
    R0=p Lambda p=A tensor A,
    Rhat=pSp=R0 semidirect D R0.

Here A has basis 1,x,y,w,xy,xw,yw,xyw and presentation

    x^2=y^2=w^2=0,
    xy=2yx,   wx=-2xw,   wy=-(1/2)yw.                 (1)

In the source table w=z*, xy=2z, xw=y*, yw=2x*, and
xyw=2e*. These identities prove (1) and independence of its eight ordered
monomials. Consequently dim R0=64 and dim Rhat=128.

This compression is genuinely different from abelianizing S itself:
abelianization need not commute with taking a noncentral corner.

## 2. Abelianization of a trivial extension

For any finite algebra U, let J be its two-sided commutator ideal. Put

    W_U=Z(U) intersect ann_left(J) intersect ann_right(J).

There is an isomorphism of commutative algebras

    (U semidirect DU)^ab = (U/J) semidirect D(W_U).     (2)

Indeed, the commutator ideal has U-part J. Its dual-module part is

    J(DU)+(DU)J+span{u phi-phi u : u in U, phi in DU}.

The displayed space, together with J, is an ideal. Multiplying a dual
commutator by another U-element stays in it by the commutator Leibniz
identity, modulo the two J-terms. Its annihilator under the perfect
pairing DU times U is precisely W_U: the two J-terms impose the two
annihilator conditions, and the linear commutators impose centrality.
The splitting U/J -> (U semidirect DU)^ab is inherited from U. This proves
(2), including its bimodule structure, not merely a dimension identity.

For A in (1),

    J_A=rad(A)^2=span(xy,xw,yw,xyw),
    A/J_A=K3=k[x,y,w]/(x,y,w)^2,
    ann_left(J_A)=ann_right(J_A)=rad(A)^2,
    W_A=span(xy,xyw).                                (3)

The annihilator assertions follow by multiplication against the three
degree-two monomials: every nonzero degree-one component pairs nontrivially
with one of them. Within rad(A)^2, xy commutes with all generators,
whereas xw and yw have nonzero commutators; xyw is the socle. This proves
the last equality. On W_A, x and y act by zero, and w sends xy to xyw.
Thus W_A is the regular module for k[w]/w^2 through the indicated quotient.

For R0=A tensor A, its commutator ideal is
J_A tensor A+A tensor J_A. The common annihilator is
rad(A)^2 tensor rad(A)^2, its center is Z(A) tensor Z(A), and hence

    W_R0=W_A tensor W_A.

These tensor-intersection statements follow by choosing vector-space
complements to the named subspaces in each factor. In particular, no
flatness assertion about a quotient is being used.

Let

    C16=K3 tensor K3,
    D4=k[w1,w2]/(w1^2,w2^2).

Then W_R0 is the regular D4-module, with x1,y1,x2,y2 acting by zero.
Since D4 is symmetric, its k-dual is isomorphic to itself as a D4-module.
Formula (2) therefore gives the following explicit ring:

    R20=Rhat^ab=C16 semidirect D4.                    (4)

## 3. Presentation and structure of R20

Use a generator t for the square-zero ideal D4 in (4). Then R20 is the
commutative quotient on seven degree-one generators

    x1,y1,w1,x2,y2,w2,t

with relations

    (x1,y1,w1)^2=0,  (x2,y2,w2)^2=0,
    t^2=0,  tx1=ty1=tx2=ty2=0.                      (5)

All products between different three-variable blocks survive; tw1,tw2,
and tw1w2 also survive. A basis consists of the 16 standard monomials of
C16 and t,tw1,tw2,tw1w2. Consequently

    H_R20(z)=1+7z+11z^2+z^3,
    m^4=0,   m^3=k tw1w2,   type(R20)=9.             (6)

The socle consists of the eight degree-two C16 monomials other than
w1w2, and tw1w2. Thus R20 is not Gorenstein and is outside the radical-
cube-zero theorem used for the previous ordinary quotient route.

There is also a useful ordinary pullback description

    R20 = C16 fiber_product_D4 (D4[t]/t^2),            (7)

where C16 -> D4 kills x1,y1,x2,y2. The second factor is an eight-dimensional
commutative complete intersection. The C16-factor is not D4-free; (7)
does not meet the earlier flat coefficient-reduction hypotheses.

The quotient Rhat -> R20 is not a homological epimorphism. Its kernel is
a nonzero nilpotent ideal I of the local algebra Rhat, and
Tor_1^Rhat(R20,R20)=I/I^2 is nonzero. The following computation records
the much larger, all-degree defect on a specific source projective.

## 4. An explicit source projective after compression

Compress the S-projective Sq to obtain

    W=pSq=U direct_sum DV,
    U=pEq=A tensor eTf,   V=qEp,                    (8)

of dimension 64. The A-module eTf has basis u,v,j*,t* and is cyclic
generated by u. The source table yields

    xu=yu=v,  wu=j*,
    xj*=t*,  yj*=4t*,  wv=-2t*.

It follows that

    eTf = A/A(y-x).                                  (9)

For completeness, right multiplication on A by ell_c=y-cx has rank
four for every nonzero c. On the ordered basis it is

    1 -> y-cx,
    x -> xy,            y -> -(c/2)xy,
    w -> -(1/2)yw+2c xw,
    xy -> 0,
    xw -> -(1/2)xyw,    yw -> c xyw,    xyw -> 0.     (10)

Thus A/A(y-x) has dimension four, and the cyclic surjection to eTf
is an isomorphism.

The complete resolution of (9) has one free A in every degree and maps
given by right multiplication by

    ell_i=y-c_i x,   c_i=(-1/2)^(i-1), i in Z.         (11)

Our convention is d_i:P_i -> P_(i-1). For left-free modules these are
right-multiplication maps. Thus d_i d_(i+1) is right multiplication by
ell_(i+1)ell_i. The identity

    ell_a ell_b=-(b/2+a)xy

proves that consecutive maps compose to zero. Each has rank four by
(10), so the complex is exact in every degree. The augmentation at
degree zero has cokernel (9). This is an all-degree proof, not an
extrapolation from a finite rank sample.

To pass from U to W, multiplication gives an isomorphism

    V -> Hom_R0(U,R0),   v |-> (u |-> uv).

It is injective because the Frobenius pairing of E restricts to a
nondegenerate pairing pEq times qEp: the source Nakayama automorphism
fixes p and q. Both sides have dimension 32, since the corner R0 is
Frobenius. Dualizing gives

    DR0 tensor_R0 U -> DV,
    phi tensor u |-> (v |-> phi(uv)),

an isomorphism compatible with the trivial-extension action. Therefore

    W = Rhat tensor_R0 U.                            (12)

The algebra Rhat is free of rank two on each R0-side. Tensoring the
resolution (11) with the first A-factor and then with Rhat gives a
complete rank-one Rhat-free resolution of W, with maps right
multiplication by y2-c_i x2. In particular this constructs the required
derived replacement of the nonprojective compressed module W. Merely
treating pSq as a projective over pSp would be incorrect.

## 5. The actual derived base change has an infinite tail

Apply R20 tensor_Rhat^L - to (12). Its nonnegative projective resolution
becomes the rank-one complex over R20 with maps

    ... -> R20 --(y2-c_3 x2)--> R20
               --(y2-c_2 x2)--> R20
               --(y2-x2)-----> R20.                 (13)

Each multiplication map in (13) has rank four. On C16 its image is
K3 tensor k(y2-c_i x2); it kills tD4. Its kernel is the fixed ideal

    J0=(x2,y2,w2,t)
       =(K3 tensor (x2,y2,w2)) direct_sum tD4,
    dim J0=16.                                      (14)

Consequently

    Tor_0^Rhat(R20,W)=M0=R20/(y2-x2),  dim M0=16,
    Tor_i^Rhat(R20,W)=J0/(y2-c_(i+1)x2),
    dim Tor_i^Rhat(R20,W)=12 for every i>=1.          (15)

Giving the free generator in homological degree i internal degree i,
the positive Tor groups, after removing that shift, have Hilbert series

    3z+8z^2+z^3.                                    (16)

Thus the exact derived image of this particular old projective cannot
be represented by a bounded complex of ordinary R20-modules.

The ordinary truncation M0 is already unsuitable for ARC. From
0 -> (y2-x2) -> R20 -> M0 -> 0 and (14),

    Hom_R20((y2-x2),M0)=ann_M0(J0),  dim=8,
    Hom_R20((y2-x2),R20)=ann_R20(J0), dim=12.

For the first dimension, the C16-part has basis space
K3*x2 plus span(x1,y1)*w2, of dimension six after imposing y2=x2;
the ideal tD4 contributes span(tw2,tw1w2), of dimension two. For the
second, replace K3*x2 by K3*span(x2,y2), giving dimension ten in C16
and again two in tD4. The restriction map from Hom(R20,M0) is zero,
whereas that from Hom(R20,R20) has image (y2-x2), of dimension four.
Hence

    dim Ext_R20^1(M0,M0)=8,
    dim Ext_R20^1(M0,R20)=8.                         (17)

Both ARC vanishings fail, by explicit symbolic calculations.

## 6. A concrete further cone correction and its obstruction

Allow the initial parameter in (13) to vary. Write C(c) for the
nonnegative complex whose i-th differential is

    y2-c(-1/2)^(i-1)x2,  c in k^times.

All its positive homology spaces have dimension 12 as in (15).
Multiplication by w2 defines a strict chain map C(c) -> C(d) for
every pair c,d, because w2 kills every displayed differential. One
may shift the internal grading on the target to make this map degree
zero. On each positive homology group its rank is exactly two:
it kills K3 tensor (x2,y2,w2), and on tD4 sends t to tw2 and tw1 to
tw1w2. Neither of these two images belongs to the boundary ideal.

The long exact sequence of the mapping cone therefore gives

    dim H_i Cone(w2:C(c)->C(d))=(12-2)+(12-2)=20
    for every i>=2.                                 (18)

This is an explicit dg correction, and an exact calculation of its
failure to cancel the tail. It does not merely repeat Tor_1 nonvanishing.

There is also a useful restriction on unshifted scalar comparisons.
Suppose c!=d and f:C(c)->C(d) is any degree-zero chain map of the
underlying ungraded complexes, with scalar entries f_i in R20. Taking
the linear parts of the chain equations shows that their constant
terms a_i satisfy a_i=a_(i-1) and c a_(i-1)=d a_i. Thus all a_i=0.
Every f_i belongs to m, so the induced map cannot be an isomorphism
on a positive homology group: it sends its nonzero lowest coefficient-
degree-one part into coefficient degree at least two. In particular
no single such cross-parameter cone can have all sufficiently high
homology zero.

This does not exclude arbitrary matrix-valued finite diagrams,
internal/cohomological shifts, or coupled higher operations. None of
those more general cancellation assertions is claimed here.

## 7. R20 itself satisfies ARC

More generally, let e>=1 and let F be any collection of two-element
subsets of {1,...,e}. Then the finite commutative algebra

    Q[z1,...,ze]/(z_i^2 for all i,
                 z_i z_j for {i,j} in F)             (19a)

satisfies ARC for every finite module. The argument below is written
for the e=7 instance R20. Replacing seven by e and twenty by the number
of allowed squarefree monomials proves the full assertion (19a)
without any additional hypothesis on F. This is a reusable exclusion
inside the present campaign, not an allocation of another target.

This ring-level conclusion uses the following exact literature input:
Craig Huneke and Graham J. Leuschke, *On a conjecture of Auslander and
Reiten*, arXiv:math/0305001v2. In the local source

    references/items/arxiv/math-0305001v2/source/arxiv-source.tex

lines 180--185 state that a Cohen--Macaulay ring R obtained from a
locally excellent ring S by a locally regular sequence satisfies ARC
for every finite module if S is locally a complete intersection in
codimension one and S is Gorenstein or contains Q. We use the
contains-Q alternative. This is the all-module theorem following the
constant-rank main theorem, not the more restricted preceding statement.
Primary source: [Huneke–Leuschke, arXiv:math/0305001v2](https://arxiv.org/abs/math/0305001v2).

Here is an explicit verification of all its hypotheses, without assuming
that every reduced ring has the requisite codimension-one property.
Write (5) as

    R20=k[z1,...,z7]/(z_i^2, z_i z_j for {i,j} in F),

where F consists of the forbidden cross-pairs listed in (5). Polarize
only the seven squares:

    P=k[z1,...,z7,u1,...,u7]/
      (z_i u_i, z_i z_j for {i,j} in F),
    l_i=u_i-z_i.                                    (19)

Then P/(l1,...,l7)=R20. In fact P is free of rank 20 over
k[l1,...,l7]. To see this, substitute u_i=z_i+l_i. Over the polynomial
coefficient ring in the l_i, the resulting equations

    z_i^2+l_i z_i,  z_i z_j for {i,j} in F

form a monic Groebner basis in the z-variables. A square/pair overlap
reduces to a scalar multiple of the forbidden pair; all square/square
overlaps commute and all pair/pair overlaps are monomial. The standard
monomials are exactly the twenty surviving squarefree monomials of
R20. Hence the l_i form a regular sequence, P is Cohen--Macaulay of
dimension seven, and P is finite type over Q and therefore excellent.

The squarefree presentation in (19) identifies P with the
Stanley--Reisner ring of a simplicial complex whose facets choose
exactly one variable from each pair {z_i,u_i}. Indeed a face cannot
choose both; if a pair is unrepresented, u_i can be added, since it
is adjacent only to z_i in the forbidden-edge graph. The chosen
z-variables must avoid F. Thus every facet has seven vertices, and
every six-vertex ridge lies in either one or two facets.

We now check arbitrary height-at-most-one primes, not only monomial
ones. Let p be a height-one prime of P and F0 a facet whose component
prime p_F0 lies in p. The component ring P/p_F0 is the polynomial
ring k[F0] in seven variables. The image of p has height one. At most
one of those seven variables belongs to p. Variables outside F0
already belong to p_F0, so the set Z of all variables outside p has
cardinality at least six and is contained in F0.

If |Z|=7, the prime meets only that component; its localization is
regular. If |Z|=6, p/p_F0 contains the unique remaining variable and
has height one, so it is precisely the principal prime generated by
that variable. Thus p is the coordinate prime complementary to the
ridge Z. On inverting the variables of Z, and then their nonzero
polynomials, its local ring is either

    K[a]_(a),  or  K[a,b]_(a,b)/(ab),

according as that ridge lies in one or two facets; here K=k(Z).
Both are complete intersections. Height-zero localizations are fields.
This proves that P is locally a complete intersection in codimension
one. All hypotheses of the cited theorem hold, with S=P and R=R20.
Therefore

    Ext_R20^i(M,M direct_sum R20)=0 for all i>0
       implies M is free.                           (20)

For (19a), every facet again chooses one vertex from each of the e
pairs, so its ridges have at most two containing facets. The same
relative Groebner basis proves freeness over e polarization parameters.
This supplies all the same Huneke--Leuschke hypotheses and proves the
stated broader class. No theorem about arbitrary monomial quotients or
arbitrary reduced rings is asserted.

## 8. Relation to the large witness and the remaining transfer interface

Let M be the accepted self-orthogonal nonprojective S-module in the
indexed source. The compression and quotient specify an ordinary module

    M20=R20 tensor_Rhat pM.                           (21)

This is a definite finite rational construction using the source's
indexed matrices; its dimension and Ext groups have not been computed.
The conclusion (20) means that it cannot be a nonprojective ARC witness,
regardless of those presently unknown ranks.

Before (20), one might try to justify (21) by restricting a projective
S-resolution and substituting quotient coefficients. Sections 4--5 show
why that procedure has no blanket justification: the particular
S-projective Sq restricts to the nonprojective Rhat-module W, and its
correct derived base change has the infinite tail (15). The restriction
must first be resolved over Rhat. We do not assert without a separate
source-support calculation that Sq occurs in the chosen source
resolution of M, or that its defect alone survives every possible
differential between source-projective summands.

The reusable engineering information is consequently precise. This
non-epimorphic compression followed by quotient really produces a new
commutative, non-Gorenstein four-Loewy-layer ring. Its derived correction
can be made explicit on a source-projective block, and the simplest
cross-parameter cone fails by the exact number (18). The final ring is
nevertheless excluded by (20). A successful related construction must
also change the final monomial-polarization class; repairing only the
derived tail over this R20 cannot complete the campaign.

The source algebra and large witness are used at their existing
constructing evidence level, without an independent proof audit. The
literature check in Section 7 is a new eligibility check for the ring,
prompted by the parent agent's polarization observation. No expanded large algebra, native module computation or data output
was used.

## Canonical implications

The primitive-compression and subsequent quotient operation produces
the explicit R20, but every finite module over that ring satisfies ARC.
The same polarization proof excludes the entire rational class (19a).
The computed-by-hand infinite Tor tail and the scalar-cone obstruction
remain reusable transfer diagnostics; neither is asserted to be a
calculation of the huge witness itself. Further operations over the
unchanged R20 cannot yield the campaign witness.
