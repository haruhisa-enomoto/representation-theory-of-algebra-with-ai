# A dense zero-class tuple with an actual four-dimensional action

Date: 2026-10-10T04:16:31+09:00
Agent: /root/regular_ext_construction; tuple direction proposed
by /root. Status: proved/agent, not independently audited or owner-checked.
No computations or data outputs. Section 6 proves that every finite
mortal lifetime for this exact tuple is at most one. Periodic witnesses
remain undecided.

## 1. The fixed source and generator

Use the ordinary A10 and the generator G from canonical claim51:

    a1,a2:U→V,    b1,b2:V→U,    ai bj=0,
    xji=bj ai,
    T=U⊕V,
    f=[[x22,b1],[a1,0]],
    G=Cone(f:T→T).

Thus f^3=0, G is an indecomposable generator, and [G]=0. Its actual
chain model has T in degrees -1 and 0. The forty-dimensional dg
endomorphism algebra D has degrees -1,0,1, with differential the
graded commutator with f. We retain that differential.

The source equivalently has an exceptional pair E,F with F=V and
E=Cone(V^2→U), the map being (b1,b2). Its formal morphism space is

    Hom(E,F)=kα1⊕kα2 in degree 0
               ⊕ kβ1⊕kβ2 in degree 1.

There are no composable nonidentity arrows. Choose signs of the βi so
that U is represented by Tw(E⊕F^2,d=(β1,β2)). The αi represent the ai,
and the two inclusions F→F^2 represent the bi.

## 2. Actual noncommuting closed maps on G

A degree-zero endomorphism of G is a pair (s,t) on its terms, satisfying
f s=t f. Define

    c=(s=b1,t=0),         η:T in degree -1 → T in degree 0,
    η=Id_T and |η|=1.

The map c is closed because f b1=0; η is closed for degree reasons.
Their strict chain compositions satisfy

    c^2=0,  η^2=0,  cη=0,  ηc=b1≠0.                         (2.1)

Thus the actual chain action defines an injective morphism of dg
algebras from the four-dimensional formal algebra

    L=k⟨c,η⟩/(c^2,η^2,cη),     |c|=0, |η|=1, d=0.            (2.2)

Its basis is 1,c,η,ηc. Its radical has cube zero but nonzero square;
it is noncommutative, and is not the formal square-zero coefficient
covered by claim42.

There is an essential qualification: ηc is a BOUNDARY in D. Namely
for the degree-zero pair z=(projection of T onto V,0),

    d_D(z)=f·projection_V=b1=ηc.

In particular the cohomological image of (2.2) does not retain its
noncommutative product. This does not replace its actual dg action by
a formal commutative one: making such a replacement would require
coherent homotopies, including their higher compatibility. Neither
formality nor nonformality of D or that action is asserted.

The maps c and η themselves have nonzero cohomology classes. A boundary
in degree zero is a pair (h f,f h). Producing the b1 coefficient in
the first component requires a nonzero U scalar of h, which also
produces a nonzero a1 coefficient in the second; radical corrections
have length at least two and cannot remove it. Thus c is not a
boundary. Every degree-one boundary f s-t f has entries in the
ordinary radical, whereas η has identity vertex coefficients.

## 3. A concrete enhanced functor and its compact adjoint

Define A on the free two-object source by

    A(E)=A(F)=G,
    A(α1)=Id_G,  A(α2)=c,
    A(β1)=A(β2)=η.                                           (3.1)

These are closed maps of the required degrees, and there are no source
composition relations to check. The finite free-path diagonal therefore
constructs a perfect bimodule implementing A. Its right adjoint is
compact because the source and target are smooth and proper.

This is an actual nonzero zero-K0 functor. Its image generates the
whole category because it contains G. It kills the nonzero object
Cone(α1:E→F), whose source class is [F]-[E]≠0. Thus A^R is
conservative, A is not conservative, and every eventual unit test fails.
Claim52 then also excludes an eventual counit. This last conclusion is
an application of the existing mixed-Kronecker theorem, not a new proof.

For orientation, (3.1) factors through Perf(L). First send E,F to the
regular right L-module with the displayed arrow action, then tensor
with the left L/right-source module G using (2.2). No compactness of
the adjoint of this INDIVIDUAL intermediate functor is asserted: L is
not known here to be smooth. Compactness is asserted for the composite
A by the finite smooth source argument.

## 4. A small formula for the first return of the generator

More generally let A send both E,F to G, α1 to Id, α2 to an arbitrary
closed degree-zero map, and βi to arbitrary closed degree-one maps Bi.
There is a useful exact cancellation before any endomorphism expansion.

Write U=Tw(E⊕F1⊕F2,d=(β1,β2)) and add F3 to form T. Then f has
components

    E→F2:α2,   E→F3:α1,   F3→F1:Id.

In Cone(f) the last component cancels the cells F3[1] and F1. The
remaining six-cell model for G is

    E, F2, F3, E[1], F1[1], F2[1],

with differential components

    E→F2:β2,
    E[1]→F1[1]:-β1,
    E[1]→F2[1]:-β2,
    E[1]→F2:α2,
    E[1]→F3:α1.

The signs on the shifted internal differentials are the cone signs.
All squares are zero because the arrows are in a two-object directed
source. Applying A makes the last component an identity between G[1]
and G. Cancel that pair. No differential enters its source cell, so
the other outgoing entries cause no new correction on the remaining
cells. The exact resulting decomposition is

    A(G) ≅ Cone(B2:G→G[1])[-1] ⊕ G[1]^2.                    (4.1)

For (3.1), B2=η. Formula (4.1) shows explicit growth and preserves
copies of G in every iterated generator image. By itself it does NOT
prove kernel stabilization or conservativity on a coefficient: the
induced action on morphisms between these summands matters. Section 6
uses that actual action to prove stabilization for (3.1).

## 5. Present use and limit

The root's conservative-quotient inheritance argument in section 8 of
[the conservative quotient note](2026-10-10-040731-three-vertex-source-and-conservative-quotient-inheritance.md) excludes
using this A, or ANY dense nonconservative A, in that triangular gluing.
The tuple and its small actual action are retained as independent
construction data. This note does not reopen the excluded interface,
assert a shifted periodic object, or claim unbounded mortality.

## 6. Exact coefficient detection closes unbounded mortality for this tuple

Put

    Eη=L/(c,ηc)=k[η]/η^2,   |η|=1.

There is an actual exact sequence of LEFT dg L-modules

    0→Eη --ι--> L --π--> Eη→0,
    ι(1)=c,  ι(η)=ηc.                                      (6.1)

The image is precisely the ideal (c,ηc); the indicated map is L-linear
because left multiplication by c vanishes on both basis elements and
left multiplication by η sends c to ηc. All differentials are zero.
Consequently the functor

    -⊗L^L Eη : D(L-right)→D(k)

is conservative. Indeed tensoring (6.1) shows that vanishing of that
object forces P=P⊗L^L L to vanish. No minimal-model, commutativity,
or proper-target assumption is involved in this detection lemma.

Let b:Perf(L)→C be the actual tensor functor with G and its left L
action. Let a:C→Perf(L) be the projective-image functor from section 3,
so A=ba, and put H=ab. First b is conservative. The ordinary A10
projective complex G may be reduced modulo its ordinary radical. All
entries of f and of c then vanish, whereas η remains the identity
from its degree -1 term to its degree 0 term. Therefore, as LEFT
dg L-modules (forgetting the remaining two semisimple vertex labels),

    G⊗A10 (A10/rad A10) ≅ Eη[1]^2.                          (6.2)

If b(P)=0, associativity of derived tensor and (6.2) give
P⊗L^L Eη=0, hence P=0 by (6.1). G is a bounded complex of ordinary
projectives, so the displayed reduction computes the required derived
tensor. This proves conservativity on perfect objects; the same
argument applies whenever the derived tensor functors are defined on
the unbounded categories.

Next H is conservative, with a different and explicit test that
retains the noncommuting action. Let k be the left augmentation module
placed on the right of the tensor product, and consider the LEFT dg L-module

    B=H(L)⊗L^L k=a(G)⊗L^L k.                               (6.3)

Use the eight-cell model Cone(f:U'⊕F3→U'⊕F3), where
U'=Tw(E⊕F1⊕F2,d=(β1,β2)). Its image under a is finite semifree as
a right L-module, so ordinary tensor computes (6.3). Tensoring the
RIGHT coefficients with k sends β1,β2 and α2 to zero, but α1 to1.
Thus B has four coordinates E,F1,F2,F3 in degree -1 and four in
degree 0, and its differential is

    E_source→F3_target,   F3_source→F1_target,

with both maps equal to1. The inherited LEFT action is

    c:F3_source→F1_source,
    η:each source coordinate→its matching target coordinate,

and all other c-components zero. In particular ηc is the map
F3_source→F1_target. Its boundary homotopy is the source projection
onto F3, as required by section 2; it has not been discarded.

The F2 source and target coordinates form a strict LEFT dg L-module
direct summand of B. Its differential is zero, c acts by zero, and
η acts as the identity from degree -1 to degree 0. Hence

    B ≅ Eη[1] ⊕ B3                                         (6.4)

as actual dg L-modules, with B3 the remaining three-coordinate block.
The nontrivial c-action and the ηc-boundary homotopy both remain in B3.

For P in Perf(L), associativity gives

    H(P)⊗L^L k ≅ P⊗L^L B.

If H(P)=0, its direct summand P⊗L^L Eη[1] is zero by (6.4), so
P=0 by (6.1). This proves H conservative without replacing it by its
underlying class or by a split scalar functor.

Finally, for every n≥1,

    A^n = b H^(n-1) a,
    ker(A^n)=ker(a)=ker(A).                                 (6.5)

The first equality is the actual composition factorization; the second
uses the two conservativity results just proved. The nonzero killed
cone from section 3 has lifetime one, and no object has a larger finite
lifetime. Thus this exact dense tuple cannot provide the required
unbounded mortality for an enlarged construction.

The image H(L)=a(G) of the regular generator has zero class in the
intrinsic K0 of Perf(L), as is visible from its finite-free model or
from (4.1). This observation together with
conservativity does not settle whether H has a nonzero shifted
periodic object. Nor do (6.1)--(6.5) classify all thick subcategories
of Perf(L), or prove that every nonzero outgoing functor from it is
conservative. Those are separate questions.

## Canonical implications

The explicit dense zero-K0 return through the formal noncommutative
four-dimensional coefficient is nonconservative but has all its kernel
powers equal. Its actual coefficient functors b and ab are conservative,
so the displayed action supplies no finite lifetime above one. This is
a calculation for this strict action, including its boundary homotopy;
it is not a classification of the coefficient or of its periodic objects.
