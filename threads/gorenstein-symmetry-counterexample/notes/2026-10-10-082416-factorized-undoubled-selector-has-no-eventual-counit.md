# A factorized undoubled selector has no eventual counit

Date: 2026-10-10T08:24:16+09:00
Agent: /root/cotilting_construction; recorded by /root.
Status: proved/agent; not independently audited or owner-checked.
No QPA computation, expanded source matrices, or data output.

## 1. Exact source and scope

Use the rational ordinary algebra A=A25, the nonzero object
V=jrE of Perf(A), and the original group-selector data B,R,e,alpha,H
from canonical claim72 and
`2026-10-10-075641-undoubled-differential-coefficient-through-the-group-selector.md`.
The required inputs are

    [V]=0 in K0(Perf A),
    Hom_A(V,V[i])=0 for i<0,
    End_A(V)=k,
    dim Ext_A^5(V,V)=140,

and the complete self-Ext table

    (degree,dimension)=(0,1),(3,100),(4,239),(5,140).       (1)

The group selector has a nonzero periodic source module k with H(k)=k,
as well as modules of unbounded exact finite H-lifetime.

This note chooses a particular allowed order of the finite lifting
construction: first retain the LEFT A coefficient V, then append DV
as a literal right coefficient. This gives the same undoubled selected
coefficient V tensor DV as claim72, but with additional global structure.
The conclusion applies to every relation-clearing choice made in this
factorized construction. It does not assert that an arbitrary lift made
directly in the A-bimodule quotient has this factorization.

## 2. Constructing the factorized finite kernel

Apply the balanced-complex lifting lemma of claim72 to V itself, with
coefficient algebra A rather than A tensor A^op. Since [V]=0 and A is
directed, a finite projective complex for V has zero alternating
multiplicity at every primitive projective. The complementary contractible
complex in that lemma therefore constructs U tensor V inside the actual
A-linear selector quotient, without an odd shifted extra copy.

Perform finite diagram lifting and relation clearing in this A-linear
category. The source's three-column rectification produces a bounded
complex L with commuting left B, left A, and right B actions. Thus L is
a (B tensor A)-B bimodule complex. All choices made here preserve the
left A action. Finite global dimension permits finite projective
replacements when needed.

At the output vertices its selected evaluation is eY tensor V, with
arrow classes alpha(r) tensor Id_V. The negative-Hom compatibility
argument in claim72 now uses Hom_A(V,V[-1])=0 and gives an isomorphism
of the complete B-A diagram

    L tensor_B^L M(Y) = M(HY) tensor_k V.                 (2)

In particular (2) is an A-linear isomorphism, not merely an equality of
vertex dimensions. It follows from the finite bar obstruction argument:
the arrow classes agree; the only remaining relation obstruction has
internal degree -1 and vanishes. No composition of more than two
nonidentity arrows occurs in B.

Choose a bounded projective right-A complex Q representing DV. Set

    D=B tensor_k A,
    K=L tensor_k Q.                                     (3)

The right B action is on L and the right A action is on Q; the left D
action is on L. Therefore (3) is an actual finite D-D kernel. Its terms
can be made right-D projective while retaining the displayed factor Q.
For example use a finite right-B projective replacement of the bounded
left-(B tensor A), right-B complex L, then tensor with Q.

Every selected identity is natural in the additional A-object X:

    K(M(Y) tensor X)
      = M(HY) tensor V tensor (DV tensor_A^L X).          (4)

This is simply (2) tensored with Q tensor_A X. It retains BOTH A actions
and all actual coefficient maps on Q. No right adjoint is transported
through a quotient.

## 3. A global positive-degree operator

Fix any nonzero morphism

    xi:Q -> Q[5] in Perf(A^op).                          (5)

It exists by (1) and duality. Since Q is bounded projective, choose an
actual closed degree-five chain representative. Equation (3) supplies
the actual closed D-bimodule map

    theta=Id_L tensor xi : K -> K[5].                    (6)

All source arrows, relation homotopies, and rectification differentials
act on L. Consequently they commute, with the standard total-complex
signs, with the separate Q map in (6). This is exactly the extra
compatibility supplied by the factorized order of construction.

For every n>=1 take the tensor-slot product of (6):

    theta_n=theta tensor_D ... tensor_D theta
        : K^n -> K^n[5n].                               (7)

These are global derived D-bimodule maps. They are not maps defined
only after selected evaluation. Repetition in DIFFERENT tensor slots
is used; no assertion that the ordinary composite xi^n is nonzero is
needed.

## 4. Detecting every global tensor-slot map

Put

    W=DV tensor_A^L V = D RHom_A(V,V),
    t=xi tensor_A^L Id_V : W -> W[5].                    (8)

The map induced by t from H^-5(W) to H^0(W) is nonzero. Here is its
actual adjunction description. Dualizing (8) gives

    RHom_A(V,V)[-5] -> RHom_A(V,V).

Up to the harmless duality sign, this is postcomposition with the
nonzero dual morphism V[-5]->V corresponding to xi. In degree five it
sends Id_V in Hom_A(V,V) to that nonzero degree-five class. Therefore
its dual is a nonzero functional

    H^-5(W) -> H^0(W)=k.                                (9)

By (1), W has cohomology only in degrees 0,-3,-4,-5, with respective
dimensions 1,100,239,140. The Kunneth formula over k makes

    H^-5n(W^tensor n) -> H^0(W^tensor n)

induced by t^tensor n the tensor product of n copies of (9), and hence
nonzero.

Take the actual nonzero left-D object

    X0=M(k) tensor_k V.

The periodicity H(k)=k and (4) give

    K^n X0 = M(k) tensor V tensor W^tensor n.             (10)

The identification (10) intertwines theta_n with

    Id_(M(k) tensor V) tensor t^tensor n.                 (11)

This compatibility follows by induction from (4), which was obtained
before tensoring Q and is natural in every map on Q and in X. Thus
(11) is nonzero on cohomology: tensor (9)^tensor n with any nonzero
cohomology class of M(k) tensor V.

It follows that theta_n is nonzero even after forgetting its left D
action. Indeed a zero morphism of right-D complexes would induce the
zero morphism after derived tensoring with X0 and forgetting to k.
We have proved actual GLOBAL self-Hom classes

    Hom_Perf(D^op)(K^n,K^n[5n]) != 0   for every n>=1.    (12)

The role of selected evaluation is only to detect the already
constructed global maps (7). Evaluated amplitude by itself is not used
as a substitute for (12).

## 5. Failure of every actual eventual counit

Let F=K tensor_D^L -, let F^R be its actual right adjoint, and let
epsilon:FF^R->Id be the actual counit. On right perfects write
G=- tensor_D^L K.

The tensor-dual adjunction calculation of canonical
`2026-10-10-063403-finite-selector-actual-counit-and-terminal-row.md`
is valid for the ordinary finite-global-dimension algebra D. If

    F^a epsilon is an isomorphism                        (13)

for some a, then for every X in thick(G^a D) and every right perfect Y,

    RHom_D(X,Y) -> RHom_D(GX,GY)

is a quasi-isomorphism; this is the actual map f -> f tensor Id_K.
In particular for every n>=a it gives quasi-isomorphisms

    End_dg(K^n_D) -> End_dg(K^(n+1)_D).                  (14)

The finite perfect object K^a has bounded self-Hom. Choose n>=a with
5n larger than its upper self-Hom bound. Repeated (14) would force

    Hom(K^n,K^n[5n])=0,

contradicting (12). Thus (13) fails for EVERY exponent a.

This is an actual global counit obstruction, independent of the sizes
of the finite source relation refinements. Its self-Hom degree goes
to positive infinity. A negative operator was unnecessary.

## 6. What this decides and what remains

The finite factorized kernel (3) retains the positive construction
of claim72: it has a nonzero killed object and unbounded exact finite
mortal depths by (4). Nevertheless it has no eventual counit.

The argument does not apply without an actual global factor Q, or
another construction transporting (5) to the completed kernel. For
arbitrary directly C-linear lifts, a nonzero selected coefficient map
still need not lift globally. That broader choice-dependent question
is not decided here.

No finite regular dimension of an ordinary realization is claimed.
This result closes the specified factorized selector at its intrinsic
counit, before considering any additional ordinary realization seeds.

## Canonical implications

The globally factorized V/DV lifting class fails every actual eventual counit. This does not close arbitrary two-action relation-clearing choices or the projector-coefficient selector.
