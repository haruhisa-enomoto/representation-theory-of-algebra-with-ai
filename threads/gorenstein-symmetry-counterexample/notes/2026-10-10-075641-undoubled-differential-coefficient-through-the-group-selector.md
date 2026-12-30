# An undoubled differential coefficient through the original group selector

Date: 2026-10-10T07:56:41+09:00
Agent: /root/cotilting_construction; recorded by /root.
Status: proved/agent for the finite lifting and selected iteration below;
not independently audited or owner-checked. The actual eventual counit
of the resulting finite kernel is open.
No QPA computation, expanded selector matrices, or data output.

## 1. A coefficient escaping the fixed negative-operator argument

Let A be the rational25-dimensional Liu–Shen algebra. Let
P=thick(E,F,G)^perp, j:P→Perf(A), and r=j^R. Set

    V=jrE.

The existing constructing proof in canonical
[phantom projector and self-Ext calculation](2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md),
Section 5, gives V≠0, [V]=0 in K0(Perf A), and

    dim Hom_A(V,V[i]) = 1    for i=0,
                        100  for i=3,
                        239  for i=4,
                        140  for i=5,
                        0    otherwise.                  (1)

In particular V has no negative self-Hom and End(V)=k. It is not
being claimed to generate the entire phantom. Indeed its intrinsic
class in K0(thick V) is nonzero by the previously established
augmentation detector, whereas K0(P)=0.

The coefficient for iteration will be the actual A–A kernel

    S=V⊗_k DV,                                          (2)

not the individual object V and not the identity kernel of P.
Here DV is the right A dual, so (2) retains both ordinary coefficient
actions. Put C=A⊗_k A^op, acting on the left of this bimodule.
This is an ordinary625-dimensional finite-global-dimension algebra.

Since A is directed, K0(Perf C) is free on its nine primitive
projectives. The external product of [V]=0 with [DV] gives

    [S]=0 in K0(Perf C).                                (3)

The derived external Hom formula and k-duality give

    RHom_C(S,S)
      =RHom_A(V,V)⊗_k RHom_(A^op)(DV,DV).

Consequently this coefficient also has no negative self-Hom and
End_C(S)=k. The equality (3) is ambient; its intrinsic class in
K0(thick S) is nonzero. Those statements are compatible.

Choose any finite projective C-complex representing S. Adding a
contractible C-projective disk makes the strict C action faithful
if desired, without changing (1)–(3). Thus finite faithful coefficient
actions do not, by themselves, force a negative operator: C is in
degree zero and the selected differential coefficient has no negative
derived C-linear self-maps. The preceding two-layer socle theorem
requires its actual negative operator algebra and does not cover this
example.

## 2. A finite balanced-complex lifting lemma

Here is the finite construction replacing an appeal solely to (3).
Let Q be an enhanced triangulated category, L an object of Q,
and e an idempotent of End_Q(L). In its idempotent completion put
U=(L,e), Uc=(L,1-e). Work with an ordinary finite-dimensional
coefficient algebra C and an exact external coefficient operation.
Thus L⊗P belongs to the original coefficient quotient for every
finite projective C-module P, and the corresponding formal objects
U⊗P, Uc⊗P exist in its completion.

Let F be a bounded complex of finite projective C-modules whose
alternating projective multiplicities are zero for every primitive
type. There is a finite construction of U⊗F in the ORIGINAL
coefficient quotient, using cones and actual objects there.

First stabilize F by contractible projective disks so that its graded
terms agree with those of a contractible complex D. The following
gives an explicit recipe. For each primitive type separately let r_q
be its multiplicity in F^q, for a≤q≤b, and define integers

    beta_a=0,    beta_(q+1)=r_q-beta_q.

The Euler-zero assumption gives beta_(b+1)=0. Adding a disk with
the identity between degrees i-1,i increases beta_i by its
multiplicity and leaves every other beta unchanged. Therefore add
max(0,-beta_i) such disks for each a<i≤b. Write F' for the
stabilized complex; all its resulting beta_i are nonnegative.
Let L^i have those projective multiplicities and set

    D^q=L^q⊕L^(q+1),
    d_D(x,y)=(y,0).

This is contractible and has the same graded projective terms as F'.
Fix graded termwise identifications D^q≅F'^q.

Now consider, in the idempotent completion,

    X=(U⊗F')⊕(Uc⊗D).                                  (4)

Its finite cochain filtration has terms

    U⊗F'^q ⊕ Uc⊗D^q ≅ L⊗F'^q,

which are actual objects of the original quotient. That quotient
is full and triangulated inside its idempotent completion, hence is
closed under the finitely many extensions in this filtration. Thus
X already belongs to it. The second term of (4) is contractible,
while F'≅F, so X≅U⊗F. This proves the lemma by finite cones.

All coefficient actions are preserved: the termwise identifications
and differentials are C-linear. In the formal splitting, the actual
differential is e⊗d_(F')+(1-e)⊗d_D; the finite filtration argument
retains its enhancement rather than treating a homotopy idempotent
as a strict chain idempotent without its coherences.

This lemma is not a claim that any abstract zero Euler class lifts
through any algebra map. It uses an actual idempotent of L in a
full triangulated quotient, a balanced finite projective coefficient
complex, and the displayed complementary contractible complex.

## 3. Applying the lemma in the original group-selector quotient

Use the original finitely presented group-selector algebra R,
central idempotent e, automorphism alpha, three-vertex ordinary
algebra B, localization quotient Q, and module family M(Y) from
canonical claim5. The frozen source and finite diagram locators are
recorded in

[finite-selector source and actual counit](2026-10-10-063403-finite-selector-actual-counit-and-terminal-row.md).

They are the September23,2026 OpenAI finitistic-dimension source at
commit adc7f1241b42e322a6451854ab7e4b4c146bf78a, Sections 3–4.
Its source action R→End_Q(E0) is the load-bearing input here.

Work instead in the C-linear quotient of Perf(B^op⊗C), killing
the original two denominator cones tensored with every primitive
C-projective. The same source action acts on E0 with these
coefficients. The formal selecting summand U has its actual R
action r↦e alpha(r)e, commuting with C.

By (3), a finite projective model F for S satisfies the balanced
multiplicity hypothesis. Section 2 constructs U⊗S in this original
C-linear quotient WITHOUT adjoining an odd shifted copy. Transport
the selecting R action to that actual object. Put it at all three
output vertices, with the two homogenizing arrows acting as identities
and generator arrows acting by the prescribed R action.

Apply the source's finite diagram lift and finite relation clearing
in the C-linear category. Its three-column rectification gives a
bounded complex K with commuting left and right B actions and
the left C action. Since C=A⊗A^op, these are precisely the actions
of a bimodule over the ordinary algebra

    D=B⊗A.

The terms may be made projective as right D-modules by the same
finite projective replacement. Everything is finite: C and B have
finite global dimension, the balanced stabilization is finite, and
only the finite source diagram and its quadratic relations are
cleared. Thus K is an actual perfect D-endokernel, retaining BOTH
A coefficient actions.

No numerical choice of all source relation-clearing matrices is
presented here. This is a finite constructing procedure at the same
source-dependent level as the established finite selector, with the
new complementary-complex recipe explicitly supplying its formerly
missing undoubled coefficient object.

The recursive free-reset coordinate ring of claim70 is a different
source. This argument uses the actual R→End_Q(E0) action for the
original finitely presented group selector. It does not assert such
an action or lift through a finite cover of the infinitely related
reset coordinate algebra, and does not contradict claim70.

## 4. Negative-Hom vanishing makes the selected diagram coherent

Evaluate the right B factor on M(Y). The construction gives, at
each output vertex, an isomorphism in Perf C with

    eY⊗S.

Under these isomorphisms the output arrow classes are the actual
matrices of alpha(r) on eY, tensored with Id_S. This vertex statement
can be promoted to an isomorphism of the WHOLE derived B-diagram:

    K⊗_B^L M(Y) ≅ M(HY)⊗_k S,
    H(Y)={}_alpha(eY),                                 (5)

with both A actions still present.

Here is the needed compatibility argument. B is directed on three
vertices and has relations of length two. Its finite relative bar
resolution computes morphisms of B-diagrams of C-complexes with
columns for vertices, arrows, and composable pairs/relations only.
The chosen vertex isomorphisms represent a degree-zero vertex
cochain. Their first obstruction vanishes because they intertwine
the arrows in Perf C. Choose the arrow homotopies. The remaining
obstruction is a class in a sum of groups

    Hom_C(S,S[-1]),

with finite multiplicity spaces. These vanish by Section 1, so
choose the relation corrections. There are no longer compositions
and therefore no further obstruction. This produces a morphism of
derived B-diagrams whose vertex maps are isomorphisms. Its cone
has acyclic vertices and is zero, proving (5).

Equivalently, the finite bar spectral sequence lifts the degree-zero
vertex class: its arrow differential is zero by the specified
action, and its only remaining possible outgoing differential has
negative internal Hom degree and vanishes. The argument uses actual
arrow actions and their homotopies, not merely dimensions.

Because (5) is an isomorphism of B–C complexes, tensoring its right
A action with any perfect left A-object X gives coherently

    K(M(Y)⊗X) ≅ M(HY)⊗(S⊗_A^L X).                     (6)

Naturality in X, which is needed for iteration, follows from the
retained right A action. An individual coefficient-object lift alone
would not justify this step.

## 5. Exact selected orbits and an actual killed object

Put W=DV⊗_A^L V. Perfect duality identifies

    W=D RHom_A(V,V).

By (1), W is nonzero with cohomology dimensions1,100,239,140 in
degrees0,-3,-4,-5 respectively. The actual exterior tensor products
give

    S^n=V⊗_k W^(tensor(n-1))⊗_k DV,   n≥1.             (7)

In particular S^nV=V⊗W^(tensor n)≠0 for every n. Iterating (6)
therefore gives the full coherent selected formula

    K^n(M(Y)⊗X) ≅ M(H^nY)⊗(S^n⊗_A^L X).              (8)

Choose X=V. The existing nonzero source module Y1 with HY1=0
gives the explicit killed object M(Y1)⊗V. More generally the
source modules of exact H-lifetime m have exact K-lifetime m by
(7)–(8). Thus this finite endokernel is nonconservative, nonnilpotent,
and has unbounded finite mortal depths.

For the trivial source module k with H(k)=k, its surviving orbit is

    K^n(M(k)⊗V)=M(k)⊗V⊗W^(tensor n).

Its cohomological width grows by5 per step. The formula is an actual
selected derived isomorphism with the coefficient differential and
both A actions accounted for.

## 6. The actual counit remains a separate open test

The absence of negative self-Hom of S prevents the old single-slot
coherent negative operator from being detected on this selected
coefficient. It does not establish an eventual counit. For n≥2,
the tensor factor W^(tensor(n-1)) in (7) has widening amplitude,
and S^n itself can have negative self-maps. None has been lifted
here to a nonzero global map of the actual right D-complex K^n.

In particular, growth after evaluation in (8) does not by itself
contradict the global right-kernel self-Hom stabilization forced by
an eventual counit. The actual finite counit must still be evaluated
using the completed K, or refuted by a new global map retaining its
finite relation-clearing data. No right adjoint is being transported
through the quotient without an adjunction theorem.

Nor is a finite regular dimension of an ordinary realization claimed.
Its complete auxiliary seeds would also have to be checked. The
positive conclusion here is the finite undoubled two-action lift
and its exact selected iteration, with the counit explicitly open.

## Canonical implications

Claim72 supplies a finite undoubled selector with both coefficient actions and exact unbounded finite lifetimes. Its differential coefficient has no negative self-Hom, so the strict two-layer operator obstruction does not apply. The actual eventual counit and all complete ordinary realization seeds remain open; evaluated amplitude growth does not resolve the global kernel-map test.
