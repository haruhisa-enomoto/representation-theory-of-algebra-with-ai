# Braided Hopf covers and cluster counts for quantum complete intersections

Date: 2026-09-11T19:52:02+09:00
Agent: /root
Status: proved/agent

[Independent integrated audit](2026-09-11-195202-braided-hopf-cover-independent-audit.md): PASS. No owner verification or
publication-novelty certification is claimed. This extends the
[quantum exterior count](2026-09-11-193335-quantum-exterior-cluster-counts-and-classification.md)
using the [rigid grading theorem](2026-09-11-191132-rigid-perfect-gradability-and-positive-singularities.md)
and the source-checked cluster realization in the
[tensor-unit note](2026-09-11-184003-cluster-tilting-tensor-units-and-summand-counts.md).

## Statements

Let E be a finite-dimensional nonnegative cohomologically graded algebra,
with zero differential, E_0=k, E_1=0 and DE=E[L] as dg bimodules, L>=3.
Suppose E also carries a Z^s grading, with E_0 in extra degree zero,
making it a Hopf algebra with bijective antipode in the category of
Z^s-graded complexes braided by

    u tensor v |-> (-1)^(|u||v|) chi(g,h) v tensor u,

for a bicharacter chi. No symmetry of chi or cocommutativity of E is
assumed. Set d=L-1 and C=pvd E/per E. Every nonzero d-rigid object
of C is isotypic; its endomorphism algebra is separable over k.
Every basic d-cluster-tilting object has one indecomposable summand.

Consequently let r>=2, a_i>=2, and q_i positive even integers. Choose
c_ij in k^times, with c_ji=c_ij^-1 and

    product_(j!=i) c_ij^(a_j-1)=1 for every i.

Then the same conclusion holds over every field for

    E=k<x_1,...,x_r>/(x_i^(a_i), x_i x_j-c_ij x_j x_i),
    |x_i|=q_i, d_E=0, L=sum_i (a_i-1)q_i.

Thus arbitrary truncation exponents are allowed, not only squares.
For a_i=2 over algebraically closed characteristic zero, the earlier
classification still makes the basic cluster-tilting objects exactly
the shifts of k. No such classification is asserted here for higher
exponents.

## 1. The graded cover and its characters

Claim 162 gives every rigid object of C a finite zero-differential
representative carrying the prescribed Z^s grading. Let D be the
idempotent completion of the corresponding colored dg singular
category, and U:D -> C forget the extra grading. The finite-model
argument and the positive orbit calculation in claims 162 and 163
give a natural composition-compatible formula

    Hom_C(UX,UY[i])
      = direct_sum_g Hom_D(k_g tensor X,Y[i]).             (1)

The sum has finite support. Here k_g is the trivial module with
cohomological degree zero and color g. Left tensor by k_g does not
change the underlying right E-action, so U(k_g tensor X)=UX coherently.
The orbit proof uses only the graded algebra and is independent of
the symmetry or cocommutativity of a chosen Hopf structure.

For completeness, first prove (1) on finite bigraded modules by
decomposing stable maps and their projective factorizations by color,
and applying the cohomological orbit formula. Extend across finite
triangles and retracts, using the finite cohomological filtration of
colored dg models. This also proves U conservative.

Finite colored modules form a rigid monoidal category, by the Hopf
dual actions and bijectivity of the antipode. The diagonal tensor is
exact over k. It descends to a rigid monoidal structure on D. One
way to see that perfect objects form a two-sided tensor ideal is to
filter finite colored dg models by cohomological degree: the factors
are shifted trivial characters. Both E tensor k_g and k_g tensor E
are shifted free modules, the former with a grading-character twist
of the regular action. Finite triangles and retracts give the claim.
Finite duals preserve perfects. The finite colored module category is
Frobenius: its one-dimensional top socle is color homogeneous and
gives a homogeneous Frobenius pairing. Exact Hopf duality is a
contravariant equivalence, so it sends projectives to injectives,
which are projective. Extend across shifts, triangles and retracts.
The ordinary cohomological suspension, with color zero, has its usual
tensor comparison. No braiding on D is required.

Put P=add{k_g:g in Z^s}. As in the earlier color proof, P is the
semisimple monoidal category of finite-support Z^s-graded vector
spaces and is a d-cluster-tilting subcategory of D. Its faithful
strong monoidal functor W to finite-dimensional vector spaces forgets
color. These facts use End_C(k)=k, the cluster-tilting property of k
and (1). In the orthogonality argument, a homogeneous basis gives a
finite evaluation map whose underlying map is an isomorphism in
add k; conservativity then makes it an isomorphism in D. The same
construction gives both P-approximations.

## 2. Both dual orders, without symmetry

Choose a left dual X* of X, with

    ev:X* tensor X -> 1,     coev:1 -> X tensor X*.

Suppose UX is d-rigid. For 1<=i<=d-1, adjunction and (1) give

    Hom_D(k_g,(X tensor X*)[i])
      = Hom_D(k_g tensor X,X[i]) = 0.

Thus A=X tensor X* belongs to P. To handle the other order B=X*
tensor X, use the other orthogonal, rather than interchange factors:

    Hom_D(X* tensor X,k_g[i])
      = Hom_D(X,X tensor k_g[i]).                         (2)

For right modules, U(X tensor k_g) has its E-action twisted by
a_h |-> chi(g,h)a_h. On a vector of color h the rescaling by
chi(g,h)^(-1) defines a degree-zero E-isomorphism

    U(X tensor k_g) -> UX.

Indeed the factor chi(g,deg a) from the twisted action cancels the
same factor in chi(g,deg m+deg a)^(-1). Cohomological signs add
nothing because k_g has degree zero. This is compatible with the
differential and extends to the derived quotient and its retracts.
The right side of (2) is a homogeneous summand of a zero underlying
Hom space. Therefore B also belongs to P.

If X is nonzero, ev is nonzero by the triangle identity. It splits
in semisimple P: choose e:1 -> X* tensor X with ev e=id_1. The
internal endomorphism algebra A has multiplication

    mu=id_X tensor ev tensor id_(X*).

Inserting e gives an A-bimodule section

    s=id_X tensor e tensor id_(X*):A -> A tensor A.

Both bimodule identities follow from associativity and tensor
interchange; no swap of tensor factors occurs. Thus A is a separable
algebra object in P.

## 3. The ordinary endomorphism algebra and the count

Adjunction identifies the color-g fiber of A with

    Hom_D(k_g tensor X,X).

Formula (1) identifies W(A) with End_C(UX) as an ordinary algebra.
Explicitly the product of components f:k_g X -> X and h:k_l X -> X
is f composed with (k_g tensor h). Under U this is ordinary
composition. The multiplication does not interchange characters,
so there is no bicharacter correction or projective cocycle.

The strong monoidal functor W preserves the bimodule section.
Consequently End_C(UX) is a finite-dimensional separable k-algebra,
and hence semisimple.

Suppose a d-rigid object had two nonisomorphic indecomposable
summands M,N. Lift them by claim 162 to X,Y. Semisimplicity makes
Hom_C(M,N)=0. The cross object Y tensor X* belongs to P, because
its Hom from every k_g in the forbidden degrees is the corresponding
homogeneous part of Hom_C(M,N[i]). Its fiber is Hom_C(M,N)=0,
so it is zero. The split evaluation X* tensor X -> 1 makes Y a
retract of

    (Y tensor X*) tensor X = 0.

This contradicts conservativity and N!=0. Notice that this argument
uses Y tensor X*, and keeps the displayed tensor order throughout.
Thus every nonzero d-rigid object is isotypic. Every basic
d-cluster-tilting object is nonzero and d-rigid, giving its count one.

## 4. Primitive braided truncations

For the quantum complete intersection, the ordered monomials
product_i x_i^(b_i), 0<=b_i<a_i, form a basis. The coefficient of
product_i x_i^(a_i-1) is a nondegenerate Frobenius trace. Its
Nakayama scalar on x_i is product_(j!=i)c_ij^(a_j-1), which is one
by assumption. All cohomological degrees are even, so DE=E[L] also
holds as dg bimodules. The source-checked cobar realization in claim
161 therefore applies: C is the cluster category of a smooth
connective L-CY dg algebra with H^0=k, with canonical object k.

First suppose k contains the roots used below. Give x_i color e_i
in Z^r, set chi(e_i,e_j)=c_ij for i!=j, and choose the diagonal
values as follows. In characteristic zero, choose chi(e_i,e_i) of
exact order a_i. In characteristic p>0, write a_i=m_i p^(v_i)
with p not dividing m_i, and choose its exact order to be m_i;
when m_i=1 choose one.

Take every x_i primitive. In the braided tensor square, if u=x_i
tensor 1 and v=1 tensor x_i, then vu=chi(e_i,e_i)uv. For a root
zeta of exact order m>1, the quantum binomial formula gives
(u+v)^m=u^m+v^m: all middle quantum binomial coefficients vanish,
since [m]_zeta=0 and the smaller factors are nonzero. The case m=1
is immediate. The two powers u^m,v^m commute. In characteristic p,
raising their sum to p^v consequently gives

    (u+v)^(m p^v)=u^(m p^v)+v^(m p^v).

Thus every truncation relation is primitive modulo its ideal.
For the cross relations, the mixed terms of
Delta(x_i x_j-c_ij x_j x_i) cancel because
chi(e_i,e_j)=c_ij and chi(e_j,e_i)=c_ij^-1. The relation ideal is
a homogeneous coideal and an ideal, giving a connected graded
braided bialgebra quotient. The usual recursive connected antipode
has S(x_i)=-x_i and sends each ordered monomial to a nonzero scalar
multiple of its reversed monomial. It is therefore bijective.
This verifies all the first theorem's hypotheses directly.

## 5. Descent to arbitrary fields

For any k, a finite separable extension K contains all the needed
roots: their orders are prime to the characteristic. Let E_K=K
tensor_k E. Claim 162 supplies finite graded representatives for
rigid objects before scalar extension. The positive orbit formula
then gives natural algebra- and composition-compatible isomorphisms

    K tensor_k Hom_C(M,N[i])
      = Hom_(C_K)(M_K,N_K[i]).                            (3)

To verify this term by term, minimal graded covers over the connected
local E remain covers after field extension, since rad(E_K)=K tensor
rad(E). Finite graded Hom kernels commute with scalar extension;
maps factoring through graded free modules form images of linear
composition maps and commute with it as well. Syzygies and
cosyzygies therefore base change, and the finite-support orbit sum
gives (3). In particular nonzero objects with finite graded
representatives stay nonzero and rigidity is preserved.

For d-rigid Z, the algebra End_(C_K)(Z_K) is separable over K by
Sections 1-4. Separability descends to k in this finite-dimensional
situation: an E_Z-bimodule section of multiplication is the solution
of a finite system of linear equations over k, and solvability after
field extension implies solvability before extension. Thus
E_Z=End_C(Z) is separable and semisimple over k.

If Z had nonisomorphic indecomposable summands M,N, this semisimplicity
would give Hom_C(M,N)=0. Their nonzero scalar extensions are
compatible summands of the isotypic Z_K, so Hom_(C_K)(M_K,N_K) is
nonzero, contradicting (3). This proves the all-field count without
an assumption that k contains roots of unity.

## Scope and next boundary

The target remains the existing Hanihara-Iyama constant-summand
conjecture, arXiv:2508.12836v2, source/correspondence.tex:1755-1757,
already in the final paragraph of the 12:20 Hopf note before the
fixed-pool restriction. The universal conjecture remains open.

In particular k[x,y]/(x^3,y^3), with both degrees two, has one
summand in every basic 7-cluster-tilting object over every field.
The failure of a symmetric color braiding in characteristic zero
does not obstruct the argument. A monoidal cover with characters
and both orthogonals suffices. Arbitrary positive symmetric algebras
and general CY dg algebras still need not have such a cover.

The [separate cubic audit](2026-09-11-195202-cubic-stable-annihilation-shortcut-counterexample.md) records a useful limitation
on a different route: the nine-dimensional module with generators u,v and relations
xv=0, x^2u+yv=0 has its radical acting trivially stably, but has
constant Betti numbers two and cannot be a stable sum of syzygies
of k. Its singular period is four, so it is not 7-rigid. This is a
counterexample to that shortcut only, not to the fixed conjecture.

No computation or data file was produced. The primitive Hopf formulas
above are checked directly; no external classification is used for
the enlarged count theorem. No publication novelty is certified.

## Canonical implications

Strengthen claim 163 to the braided Hopf cover criterion and all-field
symmetric quantum complete intersections with arbitrary exponents.
Retain its characteristic-zero classification only for exponent two.
The universal conjecture and the free goal remain open; resolution
counts are unchanged. No claim 164 is added for the closed shortcut.
