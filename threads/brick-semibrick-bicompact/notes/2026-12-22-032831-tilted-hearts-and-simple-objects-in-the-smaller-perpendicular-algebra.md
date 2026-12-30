# Tilted hearts and simple objects in the smaller perpendicular algebra

Date: 2026-12-22T03:28:31+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [smaller algebra of a left finite semibrick](2026-12-22-032358-the-completion-lattice-as-a-torsion-interval-in-smaller-rank.md)
S over any field. For a torsion class δ⊆K of mod B write

    b=b_δ,    a=a_δ,    d=(b∩f₀)[1] ⊆ H=h_{t₀}≅mod Γ.

Write h_c for a small tilted heart in degrees −1,0 over
the appropriate algebra. Denote the lists of simples in
the two degrees by P(c) and N(c)[1]. Use N∞(c)[1] for the
infinite shifted simples after Ind-completion. The other
simples are still the finite ones. Indeed a simple in the
large torsion class in degree zero has finite dimension by
generation from finite modules and the heart monomorphisms
from finite torsion submodules. Finitely presented simples
stay simple by local coherence.

## The comparison

There is a fully faithful exact functor

    h_δ → h_b / W,       W=Filt S in degree zero,                (1)

closed under subobjects and quotients, with every object
of the target an extension of two in the image. These
properties hold also for every corresponding Serre quotient
and for Ind-completions. Thus (1) identifies the Serre
lattices of the small categories, the K₀ groups of each
corresponding pair of Serre subcategories and the simple
types with their endomorphism rings, including in the large
categories. In particular:

* Under E-finiteness of A, at **every** δ⊆K the wide intervals
  of mod B through δ form a finite lattice, identified with
  the wide intervals of A containing [a,b]. These are all
  intervals through δ in the full torsion lattice of B,
  without restricting their upper endpoint to K.
* In the topology of indecomposable injectives, after
  identifying points with the same opens, this deletes the
  isolated points for S at b. The ranks of remaining classes
  measured by K₀ differences on covers are unchanged. Thus
  if h_b has p simple types and the large heart at b has
  m distinct topological classes of infinite simple envelopes,
  the corresponding numbers at δ are p−|S| and m.

There are explicit formulas on simples, valid even without
E-finiteness. Keep the notation M_X[1]=LX of the
[arbitrary-module equivalence](2026-12-22-032507-infinite-cores-and-maximal-intervals-after-fixing-a-semibrick.md).

    P(b) = S ⊔ {M_X : X∈P(δ)}.                                (2)
    G ↦ q(G[1]) gives N(b) ≅ N(δ) and N∞(b) ≅ N∞(δ).          (3)
    X ↦ M_X gives N∞(δ) ≅ N∞(a),
                N(δ)∩K ≅ N(a)∖S.                              (4)

The last bijections preserve all pure extension groups
in the ordinary module categories. It uses the **lower**
endpoint a, while (3) uses b. In particular the relative
torsion interval over B records the remaining positive
simple list at every completion and all the infinite
shifted simples at the lower translations.

## Realization and subquotients

First compare h_d[−1] to h_b. This is the same realization
argument as in the fully faithful backward tilt of
[Chen–Han–Zhou, §§2–3](https://arxiv.org/abs/1804.05629v2)
(source lines 161–168, 264, 362–370, 415–428), now for a
partial return from H. We give the details, including the
subobject assertion.

In H, d^⊥ consists of the Z with H⁻¹Z∈b^⊥ by the canonical
sequence. In h_b one has the torsion pair

    (d^⊥, d[−1]).

Indeed for X∈h_b split its H⁰ term at t₀. The quotient
of X given by the t₀-free quotient of that term belongs to
d[−1]. Its kernel is the extension of the t₀ term by the
shifted b-free part, thus lies in d^⊥. Hom vanishes in
the indicated order by the H-degrees. Restrict the bounded
realization Dᵇ(H)→Dᵇ(mod A) to h_d[−1]. This is exact and
hits both halves of the displayed torsion pair fully
faithfully. In the other direction, from d[−1] to d^⊥,
the comparison on Hom is the isomorphism in degree one
for the heart H, and the comparison on Ext¹ is the canonical
injection in degree two.

These comparisons suffice. A subobject in the target of
an object in the image intersects its torsion part and has
image in its free quotient. The former inclusion lifts
since the corresponding quotient of the torsion part is
torsion, and the latter lifts since that image is free.
The remaining choice of subobject is a splitting of a
pullback after dividing by the intersection. The lifted
extension splits by the injection on Ext¹ and the given
splitting lifts by the Hom isomorphism. This is the
[subquotient argument](2026-12-22-031710-wide-restriction-on-subquotients-of-a-tilted-heart.md#the-exact-inclusion).
Faithfulness holds by the two torsion halves and fullness
by graphs. Every object has its two-term filtration by
objects in the image.

For any such exact inclusion the Serre lattice is preserved.
Intersect with the smaller category in one direction. Take
filtration closure in the larger category in the other.
Subquotient closure makes the latter Serre and shows the
two formulas inverse, since filtrations of objects in the
image lift. K₀ on any corresponding pair also agrees.
Send the class of an object to the sum of the classes of
its filtration factors in the smaller category. This is
independent of the filtration by common refinement, using
the isomorphic successive factors in the Schreier refinement
theorem for subobjects in an abelian category. All refinements
of individual factors are internal to the smaller category.
The formula is additive by splicing filtrations. Passage
to Serre quotients and Ind-completions is as in the same
subquotient argument.

## Killing the prescribed simples

The exact corner q:H→mod B carries d into δ and d^⊥ into
δ^⊥. In fact

    Z∈d^⊥ ⇔ qZ∈δ^⊥,

by testing against Lδ, which generates d under quotients.
Thus the derived functor of q is t-exact on the two tilts.
It gives an equivalence

    h_d / W[1] ≅ h_δ.                                          (5)

Here are details. The derived functor is a Verdier localization
by the complexes with cohomologies in W. On bounded complexes
apply L termwise as an inverse modulo this kernel. It is
additive on the homotopy category, takes acyclic complexes
into the kernel by qL≅1, and has counit an isomorphism modulo
the kernel. Thus the functors descend and are inverse. In
the tilted heart the kernel is W[1], since d∩W=0. For an
object in the target heart lift it in the derived category
and take tilted degree zero by t-exactness. For a morphism,
lift a roof and take tilted degree zero on both arrows. The
inverted arrow has kernel and cokernel in W[1]. This proves
fullness on the heart quotient, and exactness and the kernel
give faithfulness.

After shifting h_d by −1 the realization above identifies
W[1] with W in h_b. Applying the subquotient and filtration
argument proves (1). For the statements on wide intervals
use [Claim 166](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md). The Serre subcategory W
corresponds to [a,b]. For the topology use the description
of opens by small Serre subcategories in [Claim 167](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md)
and the finite topology and ranks of [Claim 169](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md).
More explicitly, for the envelope of a large simple the
open attached to a small Serre subcategory contains that
point iff the simple is a subquotient of a member, by
essentiality and injectivity. Under the comparison the test
is unchanged by subquotient closure and the two-term
filtration, using exactness of Hom into an injective envelope. Passage to a
Serre quotient subtracts the removed rank by the K₀
localization sequence. Here the classes of S are independent
already in K₀(h_b) under E-finiteness, so each Serre category
containing W loses precisely |S| in rank.

## Following the labels

In h_b the only simple degree-zero objects in t₀ are S,
by testing with their generating semibrick. Every other
positive simple lies in b∩f₀ by orthogonality to S. Thus
under realization the positive simples at d correspond to
P(b) outside S. The negative simples at d correspond to
S and all the shifted simples at b. This also holds in
Ind-completions. The comparison is exact, preserves all
subquotients and hits all simple types. On objects Z of
the enlarged d^⊥ it is the natural realization as objects
of the large H, since both halves are extended from finite
modules by filtered colimits.

For the corner step, if X∈P(δ) then LX is positive simple
at d. Indeed a nonzero map Z→LX with Z∈d stays nonzero
after q since Z has no quotient in W. It becomes epic with
kernel in δ. Its original cokernel in W must vanish, and
its kernel has no maps to S by Ext¹_H(LX,S)=0. Thus the
kernel lies in d. Conversely a positive simple Z at d has
Ext¹_H(Z,S)=0, since a nonsplit extension has middle in d
by construction and kernel outside d, contrary to simplicity.
Hence Z=LqZ. Taking maps from Lδ and applying q proves the
simple test at qZ. This proves (2).

For the negative list, work in finite or arbitrary modules
and let jY be the image of the natural map from LY to the
right adjoint of q applied to Y. It is the unique lift of
Y with no subobject or quotient in the kernel of q, up to
the natural identification. This follows from the counit
and unit, since each becomes invertible under q. In the
large categories use the induced torsion pairs. The free
side at d is still the inverse image of the free side at δ,
by the same test against Lδ on finite sources.

Recall that G[1] is simple exactly when G is nonzero on
the free side and every nonzero map from G to that side
is monic with cokernel on that side. If Y satisfies this
criterion at δ, a nonzero map from jY to the free side at d
remains nonzero after q, so is monic after q, with free
cokernel there. It was monic already, since jY has no
kernel-category subobject, and its cokernel is free by
the inverse image assertion. Conversely a negative simple
at d outside S has no subobject or quotient in Ind W by
orthogonality to S and finite Loewy length there. Thus it
is jY. Apply j to any nonzero map out of Y to the free
side and then apply q to the monomorphism and cokernel
test upstairs. This proves (3). All identifications preserve
the division rings, and j preserves and reflects finiteness.

For (4) take X∈N∞(δ). Then X∈D_B[δ,δ] since its proper
quotients are torsion. By [core reduction](2026-12-22-032507-infinite-cores-and-maximal-intervals-after-fixing-a-semibrick.md)
M=M_X belongs to D_A[a,b]. In the large quotient of h_b
by W its shift has simple image, by (1) and (5). Indeed
M[1]=LX in the large H and qLX=X. Passing to the
[common quotient at a](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md#moving-inside-a-wide-interval)
identifies this with the image of M[1] there, by directed
unions of finite submodules in b^⊥. At a the kernel is
(Ind W)[1]. There is no nonzero map between it and M[1]
in either direction by the two core tests, using a finite
generator and cogenerator of W. Therefore M[1] itself
is simple there.

Conversely an infinite shifted simple M[1] at a is
orthogonal to W[1] in the heart, so M∈D_A[a,b]. Here we
use b=a∨t₀ and the vanishing to a^⊥ from every infinite
almost torsion module. Its quotient image is simple.
Returning by (1) and (5), the corresponding object is
q(M[1])[1] in the large tilt of B, where q acts in H
before the last shift. This is the inverse formula and
proves the infinite case. For a finite X∈N(δ)∩K the
same proof works. One only needs M_X∈b^⊥ and orthogonality
to W, immediate from the source tests and (1) of core
reduction. Conversely N(a) outside S has the same two
properties by simplicity and b=a∨t₀. This proves the finite
case. All pure extension assertions follow by the bidual
resolutions of core reduction.
