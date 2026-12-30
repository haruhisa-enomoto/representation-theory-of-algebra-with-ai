# Uniform regular Ext detection over a self-injective degree-zero algebra

Date: 2026-09-10T10:41:26+09:00
Agent: /root/fresh_nakayama_route; uniform bound by /root
Status: proved/agent; independently audited by /root and /root/fresh_gsc_route; extremal-map argument and its independent delta audit by /root/fresh_arc_route
Conventions: arbitrary coefficient field; finite left modules; nonnegative algebra grading; a positive internal shift adds to module degrees.

## 1. Statement

Let Gamma be a finite-dimensional nonnegatively graded algebra and
R=Gamma_0. Assume that R is self-injective, and that
Gamma is projective as both a left and a right R-module. Then every
nonzero finite graded Gamma-module M has

    Ext_Gamma^i(M,Gamma) != 0 for some
    0 <= i <= D <= r g,                               (1)

where r is the number of simple R-module types, g=max{d:Gamma_d!=0},
and D=g+h-d depends only on Gamma. Here F(z) is the matrix defined
below, d=deg det F(z), and h is the maximum degree of its nonzero
adjugate entries. In particular, the bound is independent of both
the dimension and grading width of M.

No finite injective dimension of Gamma and no finite projective
dimension of M are assumed. The graded module structure on M is
essential to this proof. In particular, the generalized Nakayama
conjecture holds for Gamma, since every simple Gamma-module is a
graded module concentrated in degree zero. Consequently infinite
dominant dimension forces Gamma to be self-injective.

The projectivity assumptions on restriction to R are separate from
R being self-injective. No assertion below derives them for the
canonical endomorphism algebra in the Tachikawa-I problem.

## 2. Matrices and exactness on R-modules

Choose pairwise orthogonal primitive idempotents e_1,...,e_r,
one from each isomorphism type of indecomposable projective R-module,
and let
S_1,...,S_r be the corresponding simple left R-modules. They are
not required to be one-dimensional over k. For a finite graded left
R-module W, define
the column vector

    h_W(z)_i = sum_d [W_d:S_i] z^d.

Put V=Gamma_+=direct_sum_(d>0) Gamma_d. It is an R-bimodule,
projective on each side because it is a direct summand of Gamma on
each side. The functor V tensor_R - is exact. Its action on graded
composition vectors is the polynomial matrix T(z) defined by

    T(z)_(i,j) = h_(V tensor_R S_j)(z)_i.

Thus T(0)=0, and

    h_(V tensor_R W)(z)=T(z) h_W(z).                  (2)

Define a second polynomial matrix F by

    F(z)_(j,i) = sum_d dim_k Hom_R(S_i,Gamma_d e_j) z^d.

Every Gamma_d e_j is projective, hence injective, over R. Therefore
Hom_R(-,Gamma_d e_j) is exact and

    H_(Hom_R(W,Gamma)e_j)(z)
       = ( F(z) h_W(z^-1) )_j.                       (3)

The notation on the left takes all homogeneous R-linear maps, with
an internal degree q map sending W_d to Gamma_(d+q). The right
idempotent action is postmultiplication in Gamma. Thus (3) counts
the actual right-corner dimensions of the regular Hom, not merely
dimensions in an auxiliary Grothendieck group.

Each indecomposable projective R e_j has a simple socle and the
socles run through all simple types exactly once. Consequently
F(0) is the permutation matrix of these socle types weighted by the
positive numbers dim_k End_R(S_i). In particular
det F(z) is nonzero. This uses self-injectivity of R and does not
require its ordinary Cartan matrix to be nonsingular.

The chosen idempotents need not sum to one. The corresponding
Gamma e_j still generate add(Gamma): equivalences between primitive
idempotents already realized in R remain equivalences in Gamma.
Thus detection with one of these regular summands suffices. No
basicness or splitting assumption on R is needed.

## 3. The normalized relative bar resolution computes regular Ext

Use the normalized relative bar resolution of M for the split
extension R subset Gamma:

    B_n=Gamma tensor_R V^(tensor_R n) tensor_R M,
    ... -> B_2 -> B_1 -> B_0 -> M -> 0.               (4)

The differential is the alternating sum of adjacent products,
including the left multiplication and the final action on M. This
is an exact augmented complex; it is the standard normalized bar
contraction for the split R-bimodule Gamma=R direct_sum V. All
terms and maps retain their actual internal gradings and Gamma
actions.

Let W_n=V^(tensor_R n) tensor_R M. Although B_n need not be
projective over Gamma, it is acyclic for Hom_Gamma(-,Gamma): take a
projective R-resolution of W_n. Since Gamma_R is projective,
induction is exact and produces a projective Gamma-resolution of
Gamma tensor_R W_n. Adjunction gives

    Ext_Gamma^q(B_n,Gamma)=Ext_R^q(W_n,Gamma)=0
        for every q>0,                               (5)

because _R Gamma is injective. Thus the ordinary Hom complex of
(4) computes all regular Ext groups. This can be justified by
successive dimension shifts in (4), or by its first-quadrant
acyclic-resolution spectral sequence. Its terms are

    Hom_Gamma(B_n,Gamma)=Hom_R(W_n,Gamma).

The finite-dimensionality of each term ensures that the ordinary
Ext in a fixed homological degree is the direct sum of its internal
homogeneous pieces.

## 4. Completed Euler identity and detection

Let a=min{d:M_d!=0} and L=max{d:Gamma_d!=0}. Every homogeneous
component of W_n has degree at least a+n. Therefore

    Hom_R(W_n,Gamma)_q=0 whenever q>L-a-n.             (6)

For each fixed internal degree q, the Hom complex is finite. Its
Euler characteristic consequently equals that of its cohomology.
Let E_M(z) denote the column whose j-th component is

    sum_(n>=0) (-1)^n H_(Ext_Gamma^n(M,Gamma)e_j)(z).

This is a well-defined vector of Laurent series bounded above,
that is, a vector over Z((z^-1)). By (2), (3), and (6),

    E_M(z)
      = F(z) sum_(n>=0) (-1)^n T(z^-1)^n h_M(z^-1)
      = F(z) (I+T(z^-1))^-1 h_M(z^-1).               (7)

The inverse of I+T(z^-1) exists over Z[[z^-1]], since T(0)=0.
The polynomial matrix F(z) is invertible over Q(z), and hence
over Q((z^-1)), since its determinant is nonzero. A nonzero M
has a nonzero vector h_M(z^-1). Formula (7) is therefore nonzero,
proving (1).

Here is the uniform bound in (1), supplied by /root and independently
checked by this note's author. Use g=L, and write d=deg det F and
h=max deg adj(F)_(i,j), omitting zero entries. Invert (7):

    h_M(z^-1)=(I+T(z^-1)) F(z)^-1 E_M(z).             (8)

The first matrix on the right has no positive powers of z, while
the entries of F(z)^-1 have highest exponents at most h-d in their
expansions at infinity. If delta is the highest nonzero exponent
of E_M, comparison with the highest exponent -a of h_M(z^-1)
therefore gives

    delta >= d-h-a.

A nonzero coefficient of the Euler vector at delta requires a
nonzero regular Ext group in that internal degree. By (6), its
homological degree n satisfies

    n <= g-a-delta <= g+h-d = D.

All entries of F have degrees at most g, so h <= (r-1)g and d>=0,
giving D<=rg. The determinant expansion through a row gives
d<=g+h, so D>=0. The adjugate is nonzero even when r=1, in which
case it is the one-by-one matrix with entry one.

For split semisimple R, F(z) is precisely the transpose of the
usual graded Cartan matrix. Formula (8) and its bound reduce to
HI80. The extension here is the self-injective nonsemisimple
degree-zero algebra and the actual Hom-acyclic relative resolution.

There is no convergence argument at z=1 and no assumption that the
sum of ordinary dimensions of all Ext groups is finite.

For the final statement of Section 1, let S_i be a simple Gamma-
module and take a minimal injective coresolution of _Gamma Gamma.
The socles of its terms are killed by the differentials, so
Hom_Gamma(S_i,-) has zero differential. By (1), the injective
envelope of S_i occurs in some term. If all those terms are
projective, every indecomposable injective is projective. There are
r indecomposable projective and r indecomposable injective types,
so the two classes coincide, and Gamma is self-injective.

## 5. Exact remaining Tachikawa boundary

Under the local graded Tachikawa-I vanishing, HI101 gives a
nonnegative grading on Gamma=End_A(A direct_sum DA[L]) with
Gamma_0 the self-injective radical-square-zero two-cycle unless A
is self-injective. The full vanishing also gives infinite dominant
dimension of that canonical algebra. If Gamma were projective on
both sides over Gamma_0, the theorem above would close this case.

Section 6 sharpens this boundary: a hypothetical non-self-injective
graded local TC1 algebra actually forces both restriction modules
to be nonprojective. The missing inference is therefore substantial;
it cannot be inserted as a formal consequence of the canonical
construction. No proof of graded Tachikawa I or of the full
conjecture, and no publication novelty, is claimed.

## 6. Full vanishing forces a strict extremal-map rank defect

Keep the conditional local graded TC1 setting of Section 5, and put
Q=DA[L]. Let u:A->Q and v:Q->A be nonzero degree-zero extremal maps.
In the non-self-injective case, HI101 proves uv=vu=0. Suppose, as an
additional premise, that the actual two-periodic complex

    ... -> A --u--> Q --v--> A --u--> Q -> ...        (9)

is exact. Since dim A=dim Q, this is equivalent to
rank(u)+rank(v)=dim A. Then both restriction-projectivity assumptions
of Section 5 follow from full TC1. Here is the precise use of that
full hypothesis.

Write X=ker u=im v and Y=ker v=im u. There are graded degree-zero
exact sequences

    0->X->A->Y->0,   0->Y->Q->X->0.                  (10)

Because Ext_A^{>0}(Q,A)=Ext_A^{>0}(Q,Q)=0, their long exact
sequences make the positive Ext groups from Q into X and Y
two-periodic, preserving internal degree. Each fixed internal
degree of Ext_A^n(Q,X) or Ext_A^n(Q,Y) vanishes for sufficiently
large n: over A with A_0=k, the generators of a minimal graded
resolution of Q have degrees increasing at least by one per step,
whereas X and Y have bounded graded support. Periodicity therefore
forces all these positive Ext groups to vanish. Applying
Hom_A(Q,-) to (9) is consequently exact.

Similarly, (10), projectivity of A and the full regular vanishing
of Q make Ext_A^{>0}(X,A) and Ext_A^{>0}(Y,A) two-periodic in each
internal degree. The same minimal-resolution support argument
forces them all to vanish. Thus Hom_A(-,A) preserves exactness
of (9). Hom_A(-,Q) preserves it automatically by injectivity of Q.

The two columns of Gamma=End_A(A direct_sum Q), under the left
Gamma_0 action by postcomposition, are obtained by applying
Hom_A(A,-) and Hom_A(Q,-) to (9). The two rows, under right
precomposition, are obtained by applying Hom_A(-,A) and
Hom_A(-,Q). We have proved exactness in all four cases. A module
over the radical-square-zero two-cycle is projective precisely when
the alternating two-arrow complex of its vertex spaces is exact:
split the two kernels and images as vector spaces to decompose it
into the two indecomposable projectives. Consequently Gamma is
projective on both sides over Gamma_0. Section 1 would then apply.

There is also a direct contradiction, supplied by /root/fresh_arc_route
and independently checked by this note's author and /root. We have
already proved Ext_A^{>0}(Y,A)=0. Applying Hom_A(Y,-) to (10), using
this vanishing and injectivity of Q, makes Ext_A^{>0}(Y,X)
two-periodic with zero internal shift. The same fixed-degree support
argument forces these Ext groups to vanish. In particular
Ext_A^1(Y,X)=0, so the first sequence in (10) splits. Both X=im v
and Y=im u are nonzero, contradicting indecomposability of the
regular module over the local algebra A.

Thus a hypothetical non-self-injective graded local TC1 algebra
must satisfy the strict inequality

    rank(u)+rank(v) < dim A.                          (11)

In particular its canonical Gamma is NOT projective over Gamma_0
on either side. On the left, its A-column is (9), with nonzero
homology by (11). On the right, its Q-row is Hom_A((9),Q).
Since Q is an injective cogenerator, this functor detects every
nonzero homology module, so that row also fails the projectivity
test. No assertion deriving equality of the ranks from TC1 has
been proved; (11) records a necessary structure of a hypothetical
counterexample. The relative-bar theorem remains a separate
positive class theorem.

## 7. The existing Hilbert restrictions do not force that premise

There is a small exact countertest to obtaining (9) solely from
the numerical restrictions in HI101. Let

    B=k<x,y>/(x^2,y^2,yx),   A=B tensor_k B,

with the total positive grading. This is local of dimension sixteen,
with h_A(t)=(1+t)^4 and one-dimensional degree four. The exact
Hom calculation in HI101 and the tensor-product Hom isomorphism give

    H_(Hom_A(DA,A))(t)=t^4(1+t)^4
                       =h_A(t)^2/h_A(t^-1).

Its extremal degree-four Hom space is one-dimensional. After the
shift Q=DA[4], the two extremal maps are tensor products of the
maps for B. In HI101, u_B has rank three and v_B has rank one.
Thus the actual maps for A satisfy

    rank u=9,   rank v=1,   dim A=16.

Both compositions vanish, but (9) has homology of dimension six
at each of its two terms. In particular Gamma is not projective
over Gamma_0 on either side, by the column and injective-cogenerator
row tests just proved.

This is not a TC1 witness. Kunneth and HI101's exact dimensions
dim Hom_B(DB,B)=4 and dim Ext_B^1(DB,B)=3 give

    dim Ext_A^1(DA,A)=3*4+4*3=24.

The countertest retains the canonical DA and all the displayed
necessary Hilbert data, and it isolates the new restriction premise.
It does not show that full TC1 cannot force exactness of (9).
The proof is symbolic; no algebra-engine computation is involved.

## 8. Relation to the earlier graded theorem

For a split semisimple degree-zero algebra, the socle matrix F is the
transpose of the graded Cartan matrix. Thus this theorem includes the full
bound and hypotheses of the earlier
[graded Cartan theorem](2026-09-09-162138-a-graded-cartan-bound-for-strong-nakayama-detection.md),
while allowing a self-injective, nonsemisimple degree-zero algebra and
nonsplit coefficients. The restriction projectivities replace the automatic
flatness and injectivity over a semisimple algebra.

The same earlier note records the classical antecedents and their source
checks. Wilson, *The Cartan Map on Categories of Graded Modules* (1983),
uses rad B equal to the positive-degree part; see the existing derivative
`references/derived/text/wilson-cartan-graded-modules.txt`, lines 196–200.
Fuller–Zimmermann-Huisgen, *On the Generalized Nakayama Conjecture and the
Cartan Determinant Problem* (1986), likewise uses this convention; see
`references/derived/text/fuller-huisgen-zimmermann-gnc-cartan-1986.txt`,
lines 113–120 and 398–412. Those statements do not directly identify the
self-injective-degree-zero extension proved here. This targeted comparison
is not a publication-novelty certification.

Over an algebraically closed field, the previously source-checked
Amiot–Oppermann rigid-implies-gradable theorem applies to the present
finite-dimensional graded algebra too: [arXiv:1010.1129v1](https://arxiv.org/abs/1010.1129v1),
`references/items/arxiv/1010.1129v1/source/arxiv-source.tex`, lines 491–496;
the algebraically closed hypothesis is at line 264. Consequently a hypothetical nonzero
module with every regular Ext group, including Hom, zero must be nongradable
and have nonzero first self-Ext. No claim that arbitrary modules are gradable
is made.

## Canonical implications

This strengthens HI80 at its existing coordinate: the new theorem retains
the earlier uniform bound in the semisimple case, extends the allowable
degree-zero algebra, and proves Generalized Nakayama and the Nakayama
implication for the stated whole-algebra class. It does not prove Strong
Nakayama for nongradable modules or establish either restriction-projectivity
hypothesis for the hypothetical canonical Tachikawa algebra. HI101 also
records the strict rank defect proved in Section 6: both canonical
restrictions of a hypothetical non-self-injective graded-local TC1 witness
are nonprojective. No new classical resolution is recorded.
