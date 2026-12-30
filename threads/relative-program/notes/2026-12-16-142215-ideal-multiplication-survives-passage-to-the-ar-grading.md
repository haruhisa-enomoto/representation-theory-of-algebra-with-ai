# Ideal multiplication survives passage to the AR grading

Date: 2026-12-16T14:22:15+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The assertions

Let Λ be any representation-finite Artin algebra, C its category of
finite right modules, J_C the categorical radical. Use the filtration

    F^j X = J_C^j(Λ,X),            F^j Λ = J_C^j(Λ,Λ),                 (1)

via evaluation at 1. Thus F^j X is a submodule of X. Write bars for
the associated graded using (1), including on Λ. For a submodule
Y ⊆ X distinguish gr_X Y, with the **induced** filtration, from
the module with a bar, which uses Y's own filtration (1).
In particular for a two-sided ideal write in I = gr_Λ I.

**Theorem.** The following statements hold.

1. X ↦ X̄ is a bijection on module isomorphism classes, compatible
   with sums and indecomposability, from Λ to Λ̄. Here one forgets
   the grading on the target. It identifies both families of closed
   subcategories, the equidistribution bijection, and the labels
   of all universal approximations from a quotient-closed subcategory
   or to a submodule-closed one.
2. The map I ↦ in I is a lattice isomorphism on two-sided ideals.
   Every ideal of Λ̄ is homogeneous. Under the module bijection
   the hull mod(Λ/I) becomes mod(Λ̄/in I). In fact for every X,

       gr_X(XI) = X̄ (in I),             gr_X ann_X I = ann_{X̄}(in I).  (2)

3. The lattice isomorphism preserves **multiplication** and
   consequently both residuals, where a residual is the largest
   ideal allowed in a product inclusion with one factor fixed:

       in(IJ) = (in I)(in J).                                         (3)

4. Even the valued AR quiver alone, including translation and the
   boundaries, determines the lattice with multiplication. It
   determines the ideal annihilating each label, the isoclasses
   of X/XI and ann_X I for every label and ideal, and the
   composition vectors of all XI. This comparison uses valuations,
   with no division-ring or mesh-tensor identifications required.

The additive realization in 1 uses Iyama as in
[the standard fibre argument, §2](../../normalization-form-refactor/notes/2026-08-26-155330-ar-grade-standard-fiber-and-open-deformation.md)
(proved/agent, there for the algebraically closed case). Equation
(3) concerns **ideals**. The same note, §1, describes a product of
individual elements at a marked fold which disappears on taking
leading terms. Our argument for (3) uses universal quotients and
annihilators and requires no multiplicative basis.

## 2. Universal quotients and universal submodules

In a module category the right adjoint to the inclusion of any
quotient-closed subcategory T takes X to its largest submodule t_T X
in T. Take the sum of all images from T, a quotient of a finite sum
by finite length. Dually a submodule-closed U has universal quotient
q_U X. At a hull B_I = mod(Λ/I) these are ann_X I and X/XI.
All hulls are of this form, by
[the ordinary hull argument](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#6-two-consequences).

Here is the numerical part we will use repeatedly. The valued AR
quiver determines T and U as families of subsets of the labels,
by [the two positivity tests](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#7-input-from-a-finite-extriangulated-category).
The matrices L and R of [the strict approximation theorem](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#4-computing-the-actual-filtration)
then give all the summands of t_T X and q_U X and the degrees
of the components of the approximation maps in suitable coordinates.
Indeed these maps are minimal approximations by universality, and
the theorem counts precisely the bases of their multiplicity
spaces. On labels of the subcategory itself use the identity.
Scaling from the symmetric matrix to multiplicities needs just
ratios of residue lengths, determined by the two valuations on
each connected component. Equivalently use the two integral
conventions for counting summands.

The same data determine all composition vectors. With
K = 1 − zM + z² U₀, where M uses geometric mean valuations and U₀
is partial translation, K⁻¹ gives the radical layers in symmetric
coordinates by the same theorem with T empty. In the integral
convention counting lengths over the source residue division ring,
the sum of the layers at (p,X) for a projective p is the multiplicity
of its top in X. Indeed Hom(p,−) is exact and counts just that simple,
using length over End(p). This identifies simple labels as well.
Thus we can read off both the annihilator of each X, by its least
hull, and the composition vectors of XI by subtraction from X.

## 3. The associated graded category

View G = gr C additively. By [Iyama, *τ-Categories I*](https://doi.org/10.1007/s10468-005-0968-5),
Theorem 5.2 (text, lines 1017–1052),
G has the same strict τ-structure on objects, using initial maps.
Completion is harmless here. The positive degree ideal is nilpotent
with semisimple quotient, so the indecomposable labels are
unchanged and G is idempotent complete. For example, idempotents
are conjugate to their degree-zero parts by units congruent to
one. G is the category of projectives over the endomorphism
algebra of its additive generator, an Artin algebra over R.

The positive additive function on C given by ordinary composition
length is still additive on this τ-quiver. Its negative boundary
is exactly all injectives, since the source at an indecomposable
injective is the quotient by its simple socle. By
[Iyama's realization theorem](https://arxiv.org/abs/math/0307392v1),
lines 677–699, (3), (5) and (6),
G is abelian and a module category. Its projective generator can
be taken to be the old regular module, since the projective labels
are the unmatched columns in the τ-structure. Evaluation there
gives an equivalence

    G → mod Λ̄,                       X ↦ G(Λ,X) = X̄.                  (4)

This proves the first assertion on modules in §1. The two closure
systems, universal approximation labels and all choices in the
recursion agree by §2 and the [restriction and deletion formulas](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md).
We have not assumed that passing to leading terms defines an
additive functor on the unfiltered maps of C.

There is also a concrete map statement. Choose components of
the universal submodule inclusion or quotient by the strict
approximation theorem. Taking the separate initial forms gives
the corresponding universal map in G. For instance for Y in T,
composition with the inclusion identifies C(Y,t_T X) with C(Y,X).
Its shifted associated graded is an isomorphism by strictness,
with one shift per summand. Hence the initial components together
give the right adjoint map for the corresponding T in G. Dually
one gets the universal quotient. In particular the submodule
image after applying (4) is gr_X(t_T X), with the degree shifts
of the component maps. Indeed strictness describes precisely the
induced filtration when evaluated at Λ. Dually the quotient with
its quotient filtration has the indicated shifted summands,
since the initial map to them is already epic by (4). For a
filtered map surjective on the associated graded, successively
lifting the leading layer gives strict surjectivity. Here one
shifts a domain summand up by its component degree for an inclusion
and a target summand down by that degree for a quotient.

## 4. Initial ideals and their products

The image of B_I under (4) is a hull, say B′ with ideal I′.
For X in B_I, multiplication of the filtered module X by I is
zero, so in I ⊆ I′. The quotient of the regular module by I′
is the universal B′-quotient. By §2 and (4) its R-length is
the length of Λ/I. Since taking associated gradeds preserves
length, in I = I′. All hulls correspond in both directions,
so this is a lattice isomorphism. It includes ideals with
nonzero image modulo the radical.

For X arbitrary, filtered multiplication gives

    X̄ (in I) ⊆ gr_X(XI),              gr_X ann_X I ⊆ ann_{X̄}(in I).

Both inclusions are equalities by comparison of lengths, using
the universal quotient and submodule at B_I. This proves (2).

Now put (L:J) = {x in Λ | xJ ⊆ L}. This is a two-sided ideal.
Filtered multiplication gives

    in(L:J) ⊆ (in L : in J).                                         (5)

Modulo L on the original side the residual is ann_{Λ/L} J.
Its R-length is unchanged on passing to the universal submodule
of the corresponding quotient Λ̄/in L. Thus both sides of (5)
have the same length. For any three ideals,

    IJ ⊆ L   ⇔   I ⊆ (L:J)
             ⇔   in I ⊆ (in L : in J)   ⇔   (in I)(in J) ⊆ in L.

Since every ideal upstairs is an initial ideal, this proves (3).
The other residual follows by the same order argument. In
particular the whole ideal multiplication table survives, and
the correspondence identifies the ordinary radical powers of
the two rings, since the radical is the intersection of maximal
two-sided ideals.

## 5. From the valued quiver alone

To compare two unrelated realizations of the same valued
translation quiver, inclusions like (5) are no longer available.
We use the following endpoint fact.

**Lemma.** For a basic representation-finite Artin algebra and
primitive idempotents e,f, the subbimodules of eΛf over eΛe and
fΛf are linearly ordered.

Here are details to keep the base arbitrary. For the field version
of the gluing below see [the nonsplit socle construction, §§1–2](../../no-gap-indecomposable-lengths/notes/2026-10-12-135607-nonsplit-socle-gluing-and-the-minimal-infinite-boundary.md)
(OpenAI assistant in pi, proved/agent). We use a subquotient of
the corner in place of a semisimple tensor-radical layer.

If two subbimodules are incomparable, quotient their sum by their
intersection K and take a simple subbimodule on each side. These
exist by finite length. We obtain M ⊆ eΛf with M/K the direct
sum of two simple bimodules. We may take e,f from a fixed complete
set. For e = f all proper subbimodules are in the radical of the
local corner, so in all cases M lies in J = rad Λ. Each simple
bimodule is killed on the left by eJe and on the right by fJf
by nilpotence. Factor Λ by the ideal generated by K, JM and MJ.
Its (e,f) corner is exactly K inside eΛf, since sandwiching any
generator on both sides into that corner gives a subspace of K.
In the quotient the two summands of M/K are disjoint nonzero
two-sided ideals I₁,I₂ at this same endpoint, killed on both sides
by the radical. Rename the quotient Λ and its radical J.

In the right projective eΛ choose a quotient U by the sum of the
kernels of epimorphisms from I₁,I₂ onto the same simple right module
at f. Their images V,W are independent simple socles in rad U.
For any element with nonzero top coordinate, multiplication by I₁
spans V and multiplication by I₂ spans W. Indeed left multiplication
of each I_j by a nonzero element of the division ring at e is
invertible. Both ideals kill the radical of U on the right.

Take n copies of U and identify W_j with V_{j+1} for j < n by
fixed isomorphisms, imposing no other relations. Call this module
Y and keep the notation for the images. The V_j and W_n remain
independent. On submodules use the operation

    R(H) = {y in Y | y I₁ ⊆ H I₂}.

Starting at Y the successive results are fully invariant and
their tops in Y drop one coordinate at a time, from the first.
Indeed if H consists of the tail starting at j and the radical,
H I₂ is the sum of V_{j+1},...,V_n and W_n. The condition on y
kills its first j top coordinates by the detection property in
each coordinate. This proves the assertion by induction.

An idempotent endomorphism is therefore triangular on the top with
diagonal entries 0 or 1. Its action on V_j modulo later V's has
the same j-th diagonal entry by multiplying a generator by I₁.
Use I₂ on W_j in the same manner. The identification at each
step forces adjacent entries equal. Thus the endomorphism or its
complement is nilpotent on top, hence nilpotent and zero by
idempotence. The modules Y are indecomposable of unbounded top
length, a contradiction. This proves the lemma over any Artinian
base.

Pass to basic algebras for the quiver comparison. This preserves
the ideal lattice with products: at a full idempotent h use
I ↦ hIh with inverse L ↦ ΛLΛ, and insert 1 in ΛhΛ between factors.
For primitive e_s, e_t the length of e_s I e_t over the t-corner
is the t-th composition multiplicity of p_s I, where p_s = e_s Λ.
Consequently the lemma detects ideal inclusion by coordinatewise
comparison of those lengths. The lengths for (L:J) are

    [p_s L : t] + [ann_{p_s/p_s L} J : t].

In this formula brackets mean composition multiplicity and J
again denotes any ideal. Both terms are determined by the valued
quiver and the two hulls by §2. Thus the residual is determined,
and the same product test as in §4 proves assertion 4.

For instance for any two hulls their extension product is determined
as a set of labels by this quiver. More precisely X has a submodule
in B_J with quotient in B_I exactly when X belongs to B_{IJ}.
Necessity follows by applying I and then J. For sufficiency take
the submodule XI. This uses the special universal property of
hulls, with no assumption of extension closure of either one.

## Canonical implications

The hull correspondence for the AR grading is the initial-ideal
map. It identifies products and residuals, as does the numerical
correspondence for any two realizations of the valued AR quiver.
The submodule identities (2) keep the induced filtration distinct
from the intrinsic grading of the abstract submodule.
