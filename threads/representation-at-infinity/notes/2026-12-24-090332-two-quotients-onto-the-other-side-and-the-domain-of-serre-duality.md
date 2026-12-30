# Two quotients onto the other side and the domain of Serre duality

Date: 2026-12-24T09:03:32+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Retain the notation of [the first quotient](2026-12-24-085811-recovering-the-opposite-singularity-category-by-an-ideal-of-arrows.md).
For A finite-dimensional over any field k, suppose

    T = D_sg(A)             is Hom-finite.

Use finite left modules for T. Write D for k-duality and

    U = D_sg(Aᵒᵖ)ᵒᵖ ≃ Dᵇ(A-mod)/Kᵇ(A-inj)

using D. Write q for the map from modules to T and j for the
one to U. For each integer n, T_n consists of all qM[−n] up to
isomorphism. Let

    B = ⋂_{n≥0} T_n.

This is the essential image of K_ac(A-proj) under fully faithful
evaluation E and it is thick, by [the two limits](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md#3-a-uniform-comparison-when-t_a-is-hom-finite)
and the description there by families.

## 1. Statement

For a classical generator G consider two ideals of arrows in T,

    J⁻ = { f | Hom_T(f,G[−m]) = 0 for m≫0 },
    J⁺ = { f | Hom_T(G[−m],f) = 0 for m≫0 }.

**Theorem.** Both have eventually constant powers, independent of
G in the limit. For the sum of the simples both limits are reached
by the Loewy length. They give two cohomological quotient functors

    F,R : T → U,             Ann F = I⁻,          Ann R = I⁺,

where I⁻, I⁺ denote the respective limits. Both lift to dg
quasi-functors. There are formulas

    I⁻ = { f | Hom_T(f,T_n)=0 for some n },
    I⁺ = { f | Hom_T(T_n,f)=0 for some n }.

Their kernels on objects are given by testing identities directly
in J⁻ and J⁺. If X has right Serre dual Y in T, then R Y≅F X[1].
Thus even in the absence of Serre duality one has a pair of
functors to a common category for this comparison.

**Representability on the other side.** Every k-linear homological
or cohomological functor on U taking finite-dimensional values
is representable. On B both F and R are fully faithful. More
precisely

    { Z | Hom_U(−,Z) is pointwise finite } = F B,
    { Z | Hom_U(Z,−) is pointwise finite } = R B,

up to isomorphism, with the pairing

    D Hom_U(R X,−) ≅ Hom_U(−,F X[1])              (X∈B).                (1)

In particular these are exactly the image and domain of right
Serre duality on U. The identities hold against all of U, with
no assumption on its Hom dimensions. For the right singularity
category itself reverse the roles of sources and targets.

## 2. The second functor

The assertions for F and I⁻ are in the first quotient note.
Recall the description there. For each X∈T choose the acyclic
complex J X of finite right projectives corresponding to
Hom_T(X,−). The complex uses homological indexing, Q(n) for
coker(Q_{n+1}→Q_n), and

    h_Q(qM) = H₀(Q⊗_A M)

for its homological functor, also on bounded complexes. Let E'
be evaluation on the right, given by Q(0). Thus F X[1] in U
corresponds to E' J X.

Use the same construction on the functor D Hom_T(−,Y), writing
Q^Y for its acyclic complex. Set

    R Y = E' Q^Y             viewed in U.

This again gives an exact functor and a dg lift, using pointwise
k-duals of the dg Hom diagram and the [diagram and tail
description](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md#1-a-general-formula).
Indeed dualizing the complexes gives the complexes of the dual
diagram by naturality. Their cohomology in each degree is finite,
as required to land in complexes of termwise finite vector spaces
up to homotopy. Then take tails. If Y is right Serre dual to X,
the two homological functors agree. By the [pointwise finite
functor theorem](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md) the complexes agree up to
isomorphism in the homotopy category, giving R Y≅F X[1].

Use cohomological indexing on I^Y=D Q^Y and put
C^n_Y=Zⁿ I^Y=D Q^Y(n). Thus I^Y is acyclic injective and

    R Y ≅ j C^n_Y[−n],            Hom_T(qM[−n],Y)
       ≅ Hom_K(M[−n], I^Y)
       = Hom_A(M,C^n_Y) / { lifts through I^{Y,n−1} }.                (2)

Here K means the ordinary homotopy category, and the subspace
in the quotient uses the differential to the cycles. The Hom
formula follows by duality and degreewise finiteness. It is
natural on bounded derived complexes by [the injective calculation](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md#1-injective-complexes-detected-one-term-at-a-time).
In particular a connecting morphism acts by the usual extension
of maps along injective terms. Denote by

    v_n:Y^n=q C^n_Y[−n] → Y

the class of the identity in (2). Every map from T_n to Y
factors through v_n.

## 3. A formula using cosyzygies

For a module M use a fixed injective resolution with successive
cosyzygies M_n starting with M₀=M. For Z=jM[s] put

    Z^n = q M_n[s−n],               j M_n[s−n] ≅ Z.

Use the boundaries of the resolution for these identifications
and for the transitions δ_{m,n}:Z^m→Z^n, m≥n. Their composite
comes from the length m−n extension between the two cosyzygies.
Use the convention in which acting on maps to cycles is extension
along the injectives, with a common sign change in the boundary
and identification if needed.

We have a natural formula

    Hom_U(Z,R Y) = colim_n Hom_T(Z^n,Y).                               (3)

Indeed at level n by (2) a map M_n→C^{n−s}_Y gives a class
on the right by reducing modulo lifts through the preceding
injective. On the left we take the colimit of costable maps,
i.e. modulo all injectives, by stabilization on the right and
duality. The comparison to costable maps is surjective. Its kernel
dies after one transition. If a map factors through an injective,
extend the first factor to the injective containing M_n and take
the second factor into the cycles. This gives zero on the next
cosyzygies, even before passing to the quotient. The comparisons
commute with the transitions by the action of boundaries in (2).
This proves (3). Every object of U has a presentation jM[s].
One may use any injective resolution, by comparison, including
the one continuing an acyclic complex of injectives.

Taking Z=R X with this last choice, (3) becomes

    Hom_U(R X,R Y) = colim_n Hom_T(X^n,Y).

Here R f is represented by f v_n, since a map of the acyclic
complexes acts on cycles. This proves the asserted description
of Ann R by the classes T_n.

## 4. Fractions with split denominators

Take the uniform integers a,c as in [Section 2 of the first
quotient](2026-12-24-085811-recovering-the-opposite-singularity-category-by-an-ideal-of-arrows.md#2-the-adjoint-on-stable-modules).
Maps between module images lift after a syzygies and any stable
map killed in T dies after c syzygies. In (3) write

    p_n:Z→R Z^n

for the map corresponding to the identity on Z^n. Thus a
representative g:Z^n→Y gives Rg p_n and Rδ_{m,n} p_m=p_n.
For Z=R X, one has Rv_n p_n=1.

We recall a comparison for the extension e of length d=m−n≥1
giving δ_{m,n}. For any module map t:ΩᵈW→Ωᵈ M_m one can find
a module map h:W→M_m such that in Extᵈ(W,M_n)

    h*e = class of  ΩᵈW → Ωᵈ M_m → M_n,                              (4)

using t followed by the stable map of the extension. Indeed
the boundary Hom(W,M_m)→Extᵈ(W,M_n) is onto by dimension shift
on the injective terms, and its kernel consists of maps lifting
through the last injective. The composite on the right gives
an Ext class by projective dimension shift. For this construction
choose **actual** maps representing t and the extension. In the
Ext quotient one kills maps extending to the previous projective.

For any representative t the construction gives h by surjectivity.
The image of (4) in T is independent of the representative
since maps through projectives vanish there. In using (4) to
deduce equality **modulo injectives** we will need more than
stable equality. The following observation supplies it. If
a difference between two maps ΩᵈW→Ωᵈ M_m factors through a
projective, after applying one further Ω it has a lift which
is zero. For equality of extension classes at the fixed d,
one can instead use a representative obtained by applying Ω
to a comparison one step earlier. In detail, for composable
actual maps whose composite factors through a projective,
choose lifts of that composite through the projective so its
syzygy is zero. The difference from the composite of any
chosen lifts on the next syzygies extends to the preceding
projective. Such a difference does give zero in the Ext
quotient. This is the comparison of lifts in a diagram of two
projective presentations.

First p_n is split monic for n≥a+c+1. Suppress s by shifting.
At level n the map comes from α:M_n→C=C^n_{Z^n} representing
the identity on Z^n. Thus v_n:qC[−n]→Z^n is left inverse to
qα[−n]. Lift v_n at n−1 syzygies. The composite with the
corresponding lift of α is the stable identity by the bound c.
Apply one more syzygy and use this map ΩⁿC→Ωⁿ M_n as t in (4)
with the extension from M₀ to M_n. The composite t Ωⁿα differs
from the identity by a map extending to the preceding projective,
by the preceding observation applied to the difference at n−1.
Consequently hα gives the same class as the identity under
the injective boundary map, by naturality of projective
dimension shift. Their difference factors through an injective.
This gives a left inverse to p_n in U. Thus each object of U
is a summand of an R-image.

Next Rδ_{m,n} factors through p_n whenever d=m−n≥max(1,a).
Again take s=0. Represent R Z^m as jC[−m] for C=C^m_{Z^m}.
Lift the map

    v_m:qC[−m]→Z^m=q M_m[−m]

at d syzygies. Use this lift as t in (4). Its image in T, after
adjusting the shifts, gives

    δ_{m,n} v_m = δ_{m,n} qh[−m].

Indeed composition with a d-extension in T is calculated by
the associated map from the d-th syzygy, by the projective
resolution triangles. In (3) for source jC[−m], the two sides
correspond to Rδ_{m,n} and p_n jh[−m], with j M_m[−m] identified
with Z. This proves the factorization.

For Z=R X it follows that

    Rδ_{m,n} = p_n Rv_m,

with v_m:X^m→X. To justify the equality from
the factorization, here p_n is split monic with left inverse
Rv_n. Compose on the left by Rv_n and use v_n δ_{m,n}=v_m.
Thus given α:R X→R Y, represented by g:X^n→Y, we obtain

    α Rv_m = R(g δ_{m,n}),              Rv_m split epic.

This proves the split fraction criterion of [Krause](https://arxiv.org/abs/math/0308291v2)
in the same form as in the [first quotient note](2026-12-24-085811-recovering-the-opposite-singularity-category-by-an-ideal-of-arrows.md#4-split-fractions),
with the variances exchanged. In particular R is a cohomological
quotient in both variances.

## 5. The power of the second ideal

Suppose g:W→Y^m, W∈T_m, satisfies v_m g=0. If m=n+a+1, then

    δ_{m,n} g = 0.                                                      (5)

Write W=qM[−m]. Lift g after a syzygies. Composing with
δ_{m,n+1} gives a representative by a module map

    ΩᵃM → C^{n+1}_Y

at level n+1, since the a-extension acts by the map from the
a-th syzygy. Its image under (2) is zero. Thus this map lifts
through the preceding injective of I^Y. The last boundary
δ_{n+1,n} kills it, as required.

Complete v_n to a triangle Y^n→Y→K_n→Y^n[1]. The map Y→K_n
belongs to I⁺ by the right approximations v_n. In the map of
triangles from stage m=n+a+1 to n over Y, the map K_m→K_n is
also in I⁺. Indeed maps from W∈T_{m+1} to K_m and K_n inject
into the maps to Y^m[1] and Y^n[1] respectively, by surjectivity
on maps to Y. Their images lie in the kernels for the shifted
v's. Apply (5) to W[−1]. Finally any map f:Y→Z in I⁺ satisfies
f v_n=0 for some n, hence factors through Y→K_m→K_n. This
proves (I⁺)²=I⁺.

Now I⁺⊆J⁺ for any chosen generator, while the same induction
on extensions as in the [power argument](2026-12-24-085811-recovering-the-opposite-singularity-category-by-an-ideal-of-arrows.md#5-why-powers-stop)
gives (J⁺)^l⊆I⁺ for the sum of the simples, with l the Loewy
length. For a general G first build that sum in a finite number
of steps. This proves the assertions on powers and the object
kernel.

## 6. Pointwise finite functors in both variances

Recall the pairing for acyclic complexes P of finite left and Q
of finite right projectives,

    h_P(E' Q) ≅ h_Q(E P),

by [dimension shifting in Tor](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md#2-pointwise-finite-functors-and-duality-of-the-evaluations).
Here h_P on U is contravariant. With Y=E P we get

    h_P(F X[1]) ≅ Hom_T(X,Y),
    D h_P(R X) ≅ Hom_T(Y,X).                                          (6)

Every pointwise finite cohomological functor on U is some h_P,
and the homological ones are precisely their duals.

For either quotient in this note restriction is fully faithful
on additive functors in either variance. Indeed naturality on
images implies naturality for every map between images by the
split fraction formula, using cancellation by a split mono or
epi. For a contravariant functor the split arrow reverses too.
Extend uniquely to the summands by inclusion and projection.
For independence of the chosen presentation use naturality
for maps between the ambient images obtained by composing
with the projections and inclusions.

Consequently if an additive functor on U restricts to a
representable Hom_T(Y,−) under R, it is represented by R Y.
Indeed natural transformations from it to every other functor
are evaluation at R Y, by full faithfulness and Yoneda.
The other variance works the same way. By (6) this gives

    h_P ≅ Hom_U(−,F Y[1]),             D h_P ≅ Hom_U(R Y,−).

The identifications are the Yoneda ones from (6), so applying
F or R gives the isomorphisms on maps, including

    Hom_T(X,Y) ≅ Hom_U(F X,F Y),
    Hom_T(Y,X) ≅ Hom_U(R Y,R X)                         for Y∈B.

This proves the two descriptions of the representing objects
and (1), since E has image B.

If Serre duals are defined by a representing isomorphism alone,
finiteness still follows here. All individual Hom spaces in U
have at most countable dimension by the stabilization formula.
The dual of an infinite-dimensional such space has uncountable
dimension. For instance k^ℕ contains an uncountable independent
set of indicators of infinite almost disjoint sets, using paths
in the binary tree and numbering its vertices. Thus a representing
isomorphism for the pointwise dual forces pointwise finiteness.

## 7. Recovering B and the two-sided finiteness test

We obtain two purely functorial descriptions

    B = { Y | Hom_T(I⁻,Y)=0 } = { Y | Hom_T(Y,I⁺)=0 }.                (7)

Here the first vanishing means that all maps in I⁻ act by zero
on Hom_T(−,Y), and likewise for the second. The inclusions
from B follow from the tests by T_n. Conversely a representable
satisfying the first condition factors along F by the cohomological
quotient property. The resulting functor is pointwise finite,
since the target category is covered by summands of images.
By Section 6 it is represented by F Z with Z∈B. Restrict back
to T to see Y≅Z. The second condition uses R in the same way.

For example if I⁻⊆I⁺ then every Y∈B has a right Serre dual in
B **against all of T**. Indeed D Hom_T(Y,−) kills I⁻ by (7),
so use the same argument with F. Reverse inclusion gives left
duals in B. If T has a Serre autoequivalence, I⁻=I⁺ by applying
Serre duality to the tests J⁻ and using independence of the
generator. The finite power is essential to that argument.

The following are equivalent, still assuming T Hom-finite.

* U is Hom-finite.
* I⁻=0, or equivalently I⁺=0.
* Every finite left module has finite delooping level d₁.
* Tᵒᵖ is k-linearly triangle equivalent to the singularity
  category of some finite-dimensional algebra.

Indeed (7) identifies either vanishing with B=T, equivalent to
Hom-finiteness on the other side by [the one-sided criterion](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md#4-a-criterion-on-one-side-for-hom-finiteness-on-both).
In that case both levels d_r and d'_r on the left are uniformly
bounded even as r varies, by the common threshold for occurrence
in acyclic complexes there. Conversely, by [the delooping
criterion](2026-12-24-065720-isomorphisms-of-families-igusa-todorov-invariants-and-delooping.md#4-delooping-and-density)
or directly by shifting a witnessing retract in T, finiteness
of d₁ on every module makes qM[1] a summand of a module image
for each M. Iterate to see the same for every object of T.
For any Y, all shifts Y[j] are then summands of a family of
module images. By [the family description](2026-12-24-065540-when-an-ordinary-singular-equivalence-gives-an-equivalence-on-the-opposite-side.md#2-recovering-coherent-lifts-from-ordinary-categories)
the image of the comparison to the product is thick. Thus
(Y[j])_{j∈ℤ} lies in it and Y∈B.

For the last equivalence the forward implication is the
duality in the one-sided criterion. More generally any k-linear
triangle functor

    D_sg(C)ᵒᵖ → T

for a finite-dimensional algebra C has image in B. For a module
over C its negative shifts in D_sg(C) are unshifted syzygies.
This whole family belongs to the thick closure of the families
of sums of a fixed generator, by the common bound on the radical
filtrations. Taking opposites and applying the functor carries
that description to T. Thus all the positive shifts of its image
in T belong as a family to the comparison image. The negative
ones already do by syzygy after one common shift. This proves
membership in B and gives the converse.

## Canonical implications

The two descriptions give the same triangulated category U even
when their kernels are different. They identify both partial
Serre subcategories on the right by the same full subcategory B
of the Hom-finite category on the left. This also covers B=0.
In that case no nonzero object on the right has pointwise finite
maps in either one of the two directions.
