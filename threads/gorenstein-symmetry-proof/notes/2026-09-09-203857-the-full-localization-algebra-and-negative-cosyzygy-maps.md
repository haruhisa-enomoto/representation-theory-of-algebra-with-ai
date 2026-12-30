# The full localization algebra and backwards cosyzygy maps

Date: 2026-09-09T20:38:57+09:00
Agent: /root/fresh_gsc_route; independently audited by /root/fresh_arc_route and /root
Status: proved/agent; full frozen proof and primary source passage independently checked

Let A be finite-dimensional over an arbitrary field. Use finite right
modules, put T=DA, and assume n=pd(T_A)=id(_A A)<infinity. Write C_j
for the minimal right cosyzygies of A, with C_0=A and exact sequences

    0 -> C_j -> I_j -> C_(j+1) -> 0.

Set C=C_n. Let ell denote the canonical localization onto T^perp in
D(Mod-A), and L=ell(A), as in GSC claims 13 and 102. The result here
retains the multiplication and both A-actions in the former vector-space
comparison, and identifies the negative degrees at a finite stage too.

Write Hom_bar(X,Y) for Hom_A(X,Y) modulo maps through finite injective
right A-modules. All uses of stable maps below refer to this injective
quotient, not the quotient by projectives.

## 1. Statement

Put S=End_A(C)/[injectives]. Then the multiplication on the canonical
localization identifies

    H^0(L)=S,
    H^q(L)=Ext_A^q(C,C)                  for q>0,        (1)
    H^(-r)(L)=Hom_bar(C_(n+r),C_n)       for r>=0.       (2)

In particular the nonnegative part is an isomorphism of graded algebras,

    H^(>=0)(L) = S direct_sum Ext_A^(>0)(C,C),           (3)

with the ordinary Yoneda multiplication in positive degrees and the
ordinary target/source endomorphism actions, factored through S.

The precise multiplication on H*(L) can be defined without choosing a
strict dg-algebra model for the cone. Use the unit A -> L and locality to
identify Hom_D(A)(L,L[q]) with Hom_D(A)(A,L[q])=H^q(L), and transport
graded composition. This is also the multiplication supplied by the
actual idempotent localization monad. Thus (3) is not a claim about an
unspecified multiplication on a cone.

Let alpha:A=End_A(A) -> S be the map induced by the n-th cosyzygy
functor modulo injectives, using left multiplication on the regular
right module. Under (1), the A--A action on each positive degree is

    a*x*b = alpha(a)_* (alpha(b)^* x).                    (4)

Here the first action is pushout in the target C, and the second is
pullback in the source C. Thus the comparison retains both actual
canonical actions. Surjectivity of alpha is not asserted.

## 2. Cosyzygy is fully faithful on the required perpendicular class

Put B={X : Ext_A^i(T,X)=0 for all i>0}. Dimension shifting gives

    Ext_A^i(T,C_j)=Ext_A^(i+j)(T,A)=0

for j>=n and i>0. Hence C and all its later cosyzygies lie in B.
The category B is closed under cosyzygy.

Let Sigma be the cosyzygy functor modulo injectives. If Y belongs to B,
then for every finite module X the natural map

    Hom_bar(X,Y) -> Hom_bar(Sigma X,Sigma Y)              (5)

is an isomorphism. Here is the direct lifting proof.

Choose 0->X->I_X->Sigma X->0 and 0->Y->I_Y->Sigma Y->0.
Given a map f:Sigma X->Sigma Y, its composite with I_X->Sigma X
lifts to I_X->I_Y because Ext_A^1(I_X,Y)=0. Restriction to X gives
a map X->Y inducing f. Thus (5) is onto.

For injectivity, suppose an induced map Sigma X->Sigma Y factors
as Sigma X->J->Sigma Y with J injective. The second map lifts to
J->I_Y because Ext_A^1(J,Y)=0. Subtract the resulting map
I_X->Sigma X->J->I_Y from a lift of X->Y. Its image lies in Y,
so the original map X->Y factors through I_X. This proves (5).

For X=Y=C and any q>0, the final connecting map in an injective
coresolution gives

    Hom_bar(C,Sigma^q C)=Ext_A^q(C,C).                   (6)

Indeed the connecting cokernel initially quotients by maps through
the immediately preceding injective. Every map through any injective
has that form, since maps J->Sigma^q C lift through that predecessor
using Ext_A^1(J,Sigma^(q-1)C)=0. The identifications are induced by
the actual extension triangles. In particular composition after
suspension is the ordinary Yoneda product, not an unrelated
vector-space identification.

Maps through injectives act trivially on positive Ext on both sides:
the target-side assertion uses injectivity; the source-side assertion
uses Ext_A^(>0)(T,C)=0. Thus the S-actions in (3) are well-defined.

## 3. The bounded and unbounded quotients agree on these objects

Each C_j is perfect, because A and every finite injective belong to
per(A). Moreover

    K^b(inj A)=thick(T) is contained in per(A).

The functor

    per(A)/thick(T) -> D^b(mod-A)/K^b(inj A)              (7)

is fully faithful. In fact a denominator roof between perfect endpoints
has middle object perfect: its cone is in K^b(inj A), so this follows
from its triangle. The same argument applies to refinements and
zero relations between roofs. Thus restricting to per(A) loses no
relevant morphisms or identifications.

The canonical functor from per(A)/thick(T) into the unbounded
localization D(Mod-A)/Loc(T), equivalently into T^perp, is also fully
faithful. The compact-localization argument can be checked directly
in this setup. Every map from a perfect object into an object of
Loc(T) factors through an object of thick(T): use the equivalence
F:D(Mod-A)->Loc(T), write a semi-free model of its preimage as the
filtered homotopy colimit of finite-cell complexes, and use compactness
of the perfect source. Applying F takes the finite-cell complexes to
objects of thick(T).

For a roof with cone in Loc(T), factor its map from the perfect
endpoint into that cone through such a finite object. Taking a fiber
gives a perfect middle object and a denominator with cone in thick(T).
This proves fullness. For faithfulness, if a map from a perfect object
becomes zero in the large quotient, a denominator shows that it factors
through an object of Loc(T); apply the same finite factorization to
replace this by an object of thick(T). Hence it was already zero in
the small quotient. No assertion that a localization object is perfect
as an A-module is used.

For clarity concerning the finite-cell assertion: one may choose a
semi-free model whose generators are added in stages 0,1,..., and whose
differentials involve finitely many earlier generators. The closure of
a finite collection under these differentials is finite. Their directed
union is the model, and filtered colimits are exact for modules. This
supplies the compact factorization used above.

## 4. Stabilization computes every degree and its multiplication

The usual stabilization description of the singularity category,
dualized by k-duality, identifies

    Hom_(Db/Kbinj)(X,Y)
       = colim_j Hom_bar(Sigma^j X,Sigma^j Y).            (8)

An exact primary statement is Xiao-Wu Chen, *The singularity category
of an algebra with radical square zero*, arXiv:1104.4006v1, local
`references/items/arxiv/1104.4006v1/source/arxiv-source.tex`, lines
240--278, especially the Keller--Vossieck proposition at 273--278.
That proposition concerns arbitrary artin algebras and modules, not
only the radical-square-zero class studied later in the paper. Its
map is explicitly induced by the quotient functor and is compatible
with composition. k-duality changes left projectives to right
injectives and syzygies to cosyzygies, giving exactly (8). The local
catalog was checked first and the exact source passage was read.

When X,Y are any later cosyzygies of C, all transition maps in (8)
are already isomorphisms by (5). For q>=0 use Y=Sigma^q C and the
canonical quotient isomorphism Sigma^q C=C[q]. For q=-r<0, use
X=Sigma^r C,Y=C. This proves

    Hom_(Db/Kbinj)(C,C[q])
       = Hom_bar(C,C_(n+q))                  if q>=0,
       = Hom_bar(C_(n-q),C)                  if q<=0.    (9)

For positive q the first line is (6).

The exact canonical coresolution gives ell(C)=ell(A)[n]=L[n].
Using both full embeddings of Section 3 and the locality adjunction,

    Hom_(Db/Kbinj)(C,C[q])
       = Hom_D(A)(L,L[q])
       = Hom_D(A)(A,L[q])=H^q(L).                       (10)

All maps in (8)--(10) come from triangle functors, suspension, and
ordinary graded composition. Consequently (1)--(3) are compatible
with multiplication. More explicitly, to multiply representatives
of arbitrary degrees choose a common later cosyzygy index at which
all source and target indices are nonnegative, suspend the stable
maps to that index, and compose. Equation (5) makes the result
independent of this common choice. This describes the full Z-graded
cohomology algebra, including negative products.

## 5. The canonical actions and primitive corners

For a in A, left multiplication A->A induces alpha(a) on C modulo
injectives. Under ell(C)=L[n], this is exactly ell(a), the canonical
left action of A on L.

On Hom_D(A)(L,L[q]), postcomposition with ell(a)[q] gives the left
A-action and precomposition with ell(b) gives the right action.
For the latter assertion, precompose further with eta:A->L and use
ell(b)eta=eta b. A right A-linear map h:A->L[q] satisfies
h(b)=h(1)b. This proves (4) with the correct two sides.

For completeness, on the negative-degree representative
h:C_(n+r)->C_n the same action reads

    a*h*b = alpha_n(a) composed with h composed with
            alpha_(n+r)(b),                             (4a)

modulo injectives. Here alpha_j denotes the j-th cosyzygy action of
A on C_j. Thus (2) also retains the actual left and right A-actions;
the two actions occur at different cosyzygy stages on that formula.

For any direct-sum decomposition C=I direct_sum M_1 direct_sum ...
direct_sum M_t with I injective and all M_i noninjective, let e_i be
the induced idempotents of S. For every q>0, the full block formula is

    e_j H^q(L) e_i = Ext_A^q(M_i,M_j).                  (11)

These e_i need not come from idempotents of A under alpha. Thus (11)
describes all summand corners, not only the projective-indexed blocks.
If the M_i are indecomposable, their nonzero stable endomorphism rings
are local, so their stable idempotents are primitive. No claim that
alpha is onto, or that any such positive diagonal is zero, follows.

## 6. What this adds and what it does not prove

If L is nonzero, H^0(L)=S is a nonzero unital finite-dimensional
algebra. In the hypothetical infinite-right-id branch, its positive
part has highest degree c=pd C_n-n in {1,...,n-1}, by claim 13.
The present result adds the multiplication, both canonical A-actions,
all summand corners, and the fixed-target description (2) of every
negative degree.

In particular, boundedness below of L is exactly eventual vanishing of

    Hom_bar(C_(n+r),C_n) as r tends to infinity.

Neither that backwards vanishing nor positive self-orthogonality has
been proved. Infinite growth of the dimensions of C_(n+r) does not by
itself imply that these stable maps to a fixed target vanish.
Likewise the full finite-dimensional algebra S need not be semisimple,
and the identification supplies no nilpotence or diagonal-vanishing
criterion beyond the degree bounds already known.

For n=0, C=A is injective and every displayed stable group is zero;
for a terminating coresolution the same applies once its injective
stage is reached. Thus the unital assertion is restricted to L!=0.

This is structural progress toward the canonical vanishing question,
not a solution, and no publication-novelty claim is made. The n=2
target/source-action framework already has related formulas for its
approximation kernel; the present statement is the all-n localization
algebra and its complete negative-degree interpretation.

## Canonical implications

GSC claim 103 records the cohomology algebra, its canonical actions and all negative degrees as finite-stage stable maps. It strengthens the previous vector-space comparison while retaining all conventions and the canonical regular dual. Neither the positive self-Ext nor the backwards stable maps have been shown to vanish. The full classical goal remains active. No computation data files were produced.
