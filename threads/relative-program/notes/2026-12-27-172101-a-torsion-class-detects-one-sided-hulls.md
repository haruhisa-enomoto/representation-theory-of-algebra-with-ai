# A torsion class detects which hulls contribute on just one side

Date: 2026-12-27T17:21:01+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## The result

Use the conventions and hypotheses of the full-hull theorem.
In particular C has enough projectives P and injectives I and AR–Serre
duality over a commutative Artinian ring. No finiteness condition on the
sets P and I is required. Let T be a finite deflation-closed family,
B its hull. Thus B = S(T), where S closes under inflations into sums.
Write mod T for finite contravariant modules over T, or equivalently
finite right modules over the endomorphism algebra of a basic generator.
Write h_t = T(−,t) and let D be Artin duality.

Choose p projective with a deflation onto a generator of T. Take l
representing the inverse AR translate of that generator modulo I. Put

    W = D C(p ⊕ l,−)|T,         U = {F in mod T : Hom(F,W)=0}.

**Theorem.** B is contravariantly finite in C, and there is an
additive equivalence

    B/[T] ≃ U.

Moreover the following conditions are equivalent.

1. Some finite inflation-closed family has hull B.
2. B is functorially finite in C.
3. The torsion class U is functorially finite in mod T.
4. U is generated under quotients and extensions by a single finite module.

Thus a hull with finite inputs on both sides contributes the same
counts at **every** finite size. If a hull with a finite input contributes
unequally, it contributes on just one side across all finite sizes.
There is a dual version starting with a finite inflation-closed input.
The quotient in the equivalence is an additive quotient. The theorem
does not identify the inherited conflations with short exact sequences
in a module category.

## 1. Presentations and the quotient

Each X in B has a conflation

    X ─i_X→ t₀ ─f_X→ t₁    with class δ_X,                  (1)

where t₀,t₁ lie in T and i_X is a left T-approximation. Indeed append
such an approximation to an inflation into T and use deflation closure
for the third object. Let F_X be the cokernel of h(f_X).

For any presentation h_a → h_b → F → 0 by f:a → b in T, membership in
U says precisely that C(p ⊕ l,f) is onto. Lifting from p suffices
for f to be a deflation by cancellation, since b is a summand of a sum
of the chosen generator. For such a deflation lifting from l means
exactly that the first map of its conflation is a left T-approximation.
In detail, pullback of its extension along all maps from l vanishes
iff pushout along all maps from its first term to T vanishes. This is
naturality and nondegeneracy of the AR pairing, since τl represents
the generator of T modulo I. The Hom sequences give the assertion.
It follows that F_X belongs to U and that all of U occurs.

Maps X → X′ extend to maps of (1) by approximation and the
extriangulated axioms. Conversely all maps of modules lift to maps of
the presentations, hence to maps of conflations. To see the precise
ambiguity, induce F_X to C by the same presentation using C(−,t).
Induction is fully faithful by restriction and adjunction. Its image
here is a defect. The dual defect is

    C(X,−)/[T](X,−)

by the approximation property. Defect duality sends the map of induced
defects to the map on these quotients obtained by precomposition
(Lin, source lines 591–632).
Yoneda on C/[T] gives the claimed equivalence, including independence
of the lifts. In particular the statement covers zero middle terms.

## 2. Right approximations always exist

For Y in C choose Z with τZ representing Y modulo I. For X in B all
maps X → I factor through T. Thus there are natural identifications

    C/[T](X,Y) ≅ (C/[I,T])(X,τZ)
               ≅ D coker C(Z,f_X)
               ≅ Hom_{mod T}(F_X, D C(Z,−)|T).                       (2)

For the middle isomorphism use the image of C(Z,t₁) in E(Z,X) by
pullback of δ_X. Its dual is the quotient of the costable Hom by
maps extending along i_X, precisely the ideal through T. For the last
isomorphism use the presentation of F_X.

A torsion class in a finite module category has right approximations.
In each module the sum of images from the class is a finite sum,
is itself in the class, and its inclusion suffices. Apply this to
the last target in (2). By §1 the approximating module comes from an
object of B. Lift the corresponding map to C and append a right
T-approximation of Y. This gives a right B-approximation.

It follows already that (1) of the theorem implies (2) by applying
the dual result to the other input. Conversely (2) implies (1) by
the full-hull theorem, §6
applied in B.

## 3. From approximations in the hull to approximations of modules

Let L = C/[I,T]. It is a dualizing variety by
the costable argument
and deletion of finitely many objects. For the latter, finitely
presented modules over the quotient are exactly the finitely presented
modules upstairs vanishing on the deleted objects. Representables of
the quotient have presentations upstairs by the finite approximations.
Conversely take an upstairs presentation and project it, using vanishing
to factor through the quotient. Pointwise duality preserves vanishing.

On L consider the covariant functor to mod T given by

    X ↦ G_X,         G_X(t) = D L(X,τt).

It restricts to X ↦ F_X on B by (2), naturally also in t. For a
fixed M in mod T the functor Hom(M,G_−) on L is finitely presented,
being a kernel between finite sums of dual representables. If B is
functorially finite, restricting it to B/[T], a full subcategory of
L by (2), gives a finitely generated functor. Indeed left approximations
restrict each covariant representable to a finitely generated functor.
Via §1 finitely many generators now give a left U-approximation of M.

## 4. From approximations of modules to approximations in the hull

Suppose U is covariantly finite. We construct a left B-approximation
of Y. Take a left T-approximation q:Y → a and take d:a → b in T
through which all maps out of a into T killing q factor, with d q = 0.
Use generators of the module of such maps to a generator of T. Put
M = coker h(d).

For a map s:Y → X with X in B write

    i_X s = u q,                  f_X u = v d

with u:a → t₀ and v:b → t₁. This square induces M → F_X. Take a
fixed left U-approximation M → F_A, with A in B, and lift it to
a square u₀,v₀ from d to f_A. As f_A u₀ q = 0, lift u₀ q to a
fixed s₀:Y → A. Factor M → F_X through F_A and lift the second
map to a map of conflations with first component e:A → X and
other components e₀,e₁. Equality on cokernels gives

    v − e₁ v₀ = f_X w,            u − e₀ u₀ − w d = i_X z

for w:b → t₀ and z:a → X, by projectivity and the weak kernel
property. Thus i_X(s − e s₀ − z q) = 0.

**The remaining maps killed by i_X.** We give the argument since
inflations in C need not be monic. For each indecomposable t in T
fix a conflation

    Ωt ─k→ p_t → t      with class ω,      p_t projective.

Use sums of these choices. For t=t₁ choose a map h:Ωt → X
with h_*ω = δ_X by projectivity. Every map s′:Y → X killed by i_X
has the form h r with k r = 0. Indeed, by the
common-target construction of Nakaoka–Palu, lines 1470–1523,
pulling (1) back to p_t gives a split conflation and a conflation
Ωt → X ⊕ p_t → t₀ whose first map has components h and k up to
signs and whose second map restricts to i_X on X. Apply weak exactness
to (s′,0). Changing h by a map through k has no effect.

Choose for each indecomposable t a fixed left U-approximation
h_t → F_{A_t}. Write its value at the identity as the class of a
map c:t → t₁(A_t), and choose h₀:Ωt → A_t with

    (h₀)_*ω = c^*δ_{A_t}.

Again use sums, so these are choices from just finitely many objects.
For t=t₁ factor the canonical h_t → F_X through this approximation.
Lift F_{A_t} → F_X to a map of conflations with first component
e′:A_t → X and last component b′. Then b′c differs from the identity
by a map through f_X. Hence

    (e′ h₀)_*ω = (b′ c)^*δ_X = δ_X.

Consequently h − e′ h₀ extends along k and h r = e′ h₀ r. Appending
a left approximation into the finite additive category generated by
the A_t to (q,s₀) gives a left B-approximation of Y. This proves
the equivalence with (3).

## 5. Compactness

The torsion-free half of the pair for U is generated by W under
submodules and extensions. For clarity, this closure is a torsion-free
class by the image argument on filtrations. Its left orthogonal is
exactly U, and in a length category taking the right orthogonal back
recovers the class. Thus the equivalence of (3) and (4) is precisely
[Asai bicompactness over Artin algebras](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md)
(asai-bicompact:1, proved/agent).

## Canonical implications

For the [finite-size question](../CAMPAIGN.md), all hulls that occur
on both sides have a common bijection by the full-hull theorem. The
remaining hulls are detected by torsion classes over Artin algebras
which are cocompact but not compact. This is an exact test of the
obstruction to matching inside one hull. It does not by itself compare
the total counts from different hulls.
