# Ordinary coherent tests on a simple quotient of a tilted heart

Date: 2026-12-22T06:48:04+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field. Fix a maximal interval I=[u,s]
of tors A avoiding all functorially finite classes. Put f=s^⊥,
W=s∩u^⊥, h=f[1]∗s the small tilted heart and

    L=h/W,     q:h→L,         d=rank A−rank W.

By [the Serre correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md)
and [interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md)
L is Serre simple, meaning it is nonzero with no nonzero proper
Serre subcategory. It has no simple objects. Indeed an object
of length one would generate the whole category by filtrations,
giving rank one, whereas K₀(L) has rank d≥3. Here and below
K₀ of an abelian category uses short exact sequences. The rank
calculation uses the quotient sequence, the alternating ordinary
class formula and independence of W-simple classes by E-finiteness.

Take a real function θ as in [coatom separation](2026-12-22-063043-wide-intervals-and-multiplicities-of-simples-in-the-tilted-heart.md).
Every nonzero size on L, meaning a nonnegative real additive
function, is faithful and has this form on alternating classes.
There are such sizes. Let ℙ_A be the category of coherent
covariant tests on mod A and write H_X=Hom_A(X,−). Define
the unnormalized module profile

    n_θ(X) = −θ[X/sX] = max_{Y⊆X} θ[Y] − θ[X].                 (1)

This is [the profile in the second variance](2026-12-21-235236-the-diagonal-derivative-of-the-real-e-pairing.md)
at θ. It is a limit of scaled ordinary module profiles over k
by E-finiteness. It need not be assumed to satisfy the two tests
defining the common core of I. Let D_{n_θ} be ℙ_A modulo the
tests of zero size, and 𝒵_{n_θ} the arbitrary modules satisfying
those tests.

## The results

1. There is a fully faithful exact functor

       D_{n_θ}ᵒᵖ → L,             H_X ↦ q((X/sX)[1]),           (2)

   with image the subobjects of the q(F[1]) for F∈f. The
   image is closed under **all subobjects and quotients**.
   The category D_{n_θ} is Hom-finite, Serre simple, has no
   simples and is independent of θ as a quotient of ℙ_A.
   It has no nonzero nonnegative integral size.
2. Put J=sA, the s-radical of the regular left module, and
   C=A/J. This is the quotient acting faithfully on f. Put
   s_C=s∩mod C and use the analogous notation for u_C,W_C.
   Then I_C=[u_C,s_C] is again a maximal interval avoiding
   functorially finite points, of the **same corank**. We have

       D_{n_θ}ᵒᵖ ≃ h_{s_C}(C)/W_C.                             (3)

   Under this identification (2) is induced by restriction of
   scalars. It induces an isomorphism of **ordered** K₀ groups,
   with positive monoids the classes of objects. Thus (1) as θ
   varies, together with zero, gives every size on D_{n_θ}.
   If A itself belongs to f then (2) is an equivalence.
3. The category 𝒵_{n_θ} is the [minimal definable category](2026-12-22-022538-minimal-definable-categories-of-pure-injectives-at-wide-intervals.md)
   attached to the common closed rigid set of I. In particular
   (2) computes the coherent tests of that category by ordinary
   kernels in a tilted heart. In an approximating net of scaled
   finite modules, the evaluations of a fixed test have limiting
   size zero exactly if that test vanishes on one, equivalently
   all, nonzero members of this definable category.

There is a dual version with the outgoing profile
m_θᵒ(X)=max_{Y⊆X} θ[Y], using the opposite algebra and
finite k-duality. The quotient algebra in that version acts
faithfully on u. The use of both variances here is different
from the [two-term test category](2026-12-21-234010-canonical-two-term-profiles-and-their-abelian-categories.md),
which gives the whole category L before any restriction of
scalars.

## Subobjects in the tilted heart

There is an exact contravariant functor E:ℙ_A→h sending H_X
to (X/sX)[1]. Indeed this last expression is the tilted
degree-zero cohomology of X[1], right exact on ordinary
modules. For a map X→Y the corresponding projective resolution

    0 → H_{coker} → H_Y → H_X → G → 0

therefore gives E(G) as the kernel of the indicated map of
shifts. These resolutions prove exactness by the projective
presentation construction, or by the horseshoe lemma. Taking
q and θ gives (1), hence the prescribed kernel on tests by
additivity. Thus (2) is exact and faithful.

Every subobject of q(F[1]) lifts to a subobject of F[1].
Its quotient upstairs is again of the form F′[1] for F′∈f,
by ordinary cohomology. The map F[1]→F′[1] comes from a
module map, so the subobject is qE(G) with G a quotient of
H_F. More generally this lifting as a quotient works inside
any qE(H). Indeed present H as a quotient of H_X. Any desired
subobject in qE(H) is one of q((X/sX)[1]), lifted by some
quotient of H_X using the preceding construction and X→X/sX.
Push out the two quotients of H_X to take their intersection
after qE. This proves the claim, including the actual inclusion.
Hence the image is closed under subobjects and quotients.
The graph of a map between two image objects lifts as a
subobject of their sum. Since the faithful exact functor
reflects isomorphisms, the projection is invertible upstairs,
proving fullness.

A nonzero full abelian subcategory of L closed under subobjects
and quotients is Serre simple. Indeed the filtration closure in
L of any Serre subcategory of it is Serre in L and intersects
the given subcategory in just that Serre subcategory. Also
simplicity of individual objects would be preserved. The image
in (2) is nonzero since f≠0 and W is in degree zero. Thus the
claims about Serre subcategories and simples follow. Hom-finiteness
follows from [Hom-finiteness of L](2026-12-21-234212-projectives-and-exact-functors-of-the-real-heart-quotient.md#hom-finiteness).
An integral size would be faithful if nonzero, forcing length.
Independence of θ follows already from qE.

## Passing to an algebra with faithful torsion-free class

The ideal J is exactly the annihilator of f. Indeed sA is
invariant under right multiplications, acts trivially on f
by evaluating maps from A and the quotient module C belongs
to f. Torsion decompositions restrict to C by subquotients.
The restriction functor on bounded derived categories sends
the tilted heart for s_C into h and is exact on these hearts.
It is faithful there since it reflects zero objects.

Every object of h_{s_C}(C) embeds into F[1] with F∈f. Here
are details. An object is given by a triangle

    V[1] → Z → T → V[2],         V∈f,  T∈s_C.

Choose an epimorphism P→T of C-modules with P projective and
kernel K. Then P,K∈f since C∈f. The last map of the triangle
is the splice of the projective presentation step and an ordinary
extension of K by V, of middle term F∈f, by dimension shifting.
Equivalently factor T→V[2] through K[1]. The octahedral axiom
gives a triangle Z→F[1]→P[1]→Z[1], as desired.

On passing to L the kernel on this smaller heart is W_C
in degree zero. Every subobject of q(F[1]) still lifts, since
the quotient map upstairs goes to another F′[1] with F′∈f,
hence again a C-module. The graph argument gives a fully
faithful functor after dividing by W_C, with exactly the same
image as (2). This proves (3). By the Serre correspondence
over C the interval is a coatom. Its quotient has no simple
objects, so by the [cover criterion](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md)
its corank is greater than one. Apply interpolation over C,
which is E-finite by the semibrick criterion.

## Integral classes

Since the image of (2) generates L by finite filtrations, the
K₀ map of (3) into L is onto even on the positive monoids. Use
ordinary composition coordinates, so the groups are respectively

    K₀(mod C)/⟨W_C⟩   and   K₀(mod A)/⟨W⟩.

This follows from the tilted class formula and the quotient
sequence. For clarity, in a Serre quotient the class modulo the
kernel is well-defined by representing isomorphisms by fractions
and lifting short exact sequences by subobject lifting.

Call an ordinary simple lost if it is not a C-module. For each
lost index i its A-projective cover P_i belongs to s. Indeed its
free quotient, if nonzero, would be a C-module with that top.
A W-simple B is either a C-module or has JB=B. In fact JB
is a sum of images of J, so is in s, and the subobject of B is
in u^⊥. In the latter case B has a lost top constituent.
The surviving W-simples are exactly the W_C-simples, since all
subquotients of C-modules are C-modules.

In the matrix of the W-simple classes on the lost ordinary
coordinates each row has at most one nonzero entry. Indeed
Hom(P_i,−) on W is represented by P_i/uP_i in W. If nonzero
this is indecomposable projective there, since its endomorphism
ring is a quotient of the local ring End P_i by lifting
endomorphisms. Thus there is at most one W-simple receiving a
nonzero map. Every column for a lost W-simple is nonzero by
the preceding paragraph. Surjectivity of the K₀ map says that
these columns generate the whole lattice on the lost coordinates.
Their disjoint supports force a permutation matrix, each positive
entry one. It follows that every relation between retained
coordinates from W already comes from W_C. This is injectivity
and proves the corank and size assertions.

## Identifying the definable category

Take a point of the common closed rigid set as in the
[minimal definable category theorem](2026-12-22-022538-minimal-definable-categories-of-pure-injectives-at-wide-intervals.md#identifying-the-points).
It gives an injective E₀ of the large heart at s annihilating
W. Its ordinary degree −1 cohomology Y is the underlying
module of the point. Indeed in the injective copresentation
convention of that theorem one shifts the copresentation by one
and takes tilted degree zero. Its degree −1 term in ordinary
cohomology, the kernel of the copresentation, is in s^⊥ and
is unchanged by this truncation. For each X we have naturally

    Hom((X/sX)[1],E₀) = Hom_A(X/sX,Y) = Hom_A(X,Y),

using the two ordinary cohomologies of E₀. Hom into E₀ on
the small heart factors exactly through L and is nonzero,
hence faithful by Serre simplicity. Applying it to qE(G)
therefore computes G(Y) by presentations and detects precisely
the zero tests for n_θ. This proves 3 since the definable
subcategory generated by this point is minimal and nonzero.
