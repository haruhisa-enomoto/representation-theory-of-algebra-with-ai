# Several changes of period and the cohomology of an H-space

Date: 2026-12-26T17:09:31+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.
The H-space and Lie group inputs in §6 are classical.

Let P be a finite poset, k a field of characteristic zero. Choose
any classes α₁,…,α_s in the cohomology of its order complex, with

    |α_i|=d_i+1,          d_i≥2 even.

There is an ordinary finite-dimensional algebra A with an exact
functor j from representations of P whose ordinary derived maps
between local systems V,W are computed, with composition, by

    Ω(P;Hom(V,W))[t₁,…,t_s],         |t_i|=d_i,      dt_i=ω_i,           (1)

using piecewise polynomial forms, with ω_i closed representatives
of the classes. If every component of P has Euler characteristic
zero we can arrange that **all these same maps survive unchanged
in the singularity category**, with bounded regular duals. This
second statement uses the earlier Euler characteristic zero
theorem. The construction uses no pre-existing ARC witness.

The formula for ordinary maps and the exterior algebra test below
are familiar in this project. Compare [the path variables and
the punctured space](2026-12-06-114618-singular-maps-by-descent-and-the-punctured-space-of-path-variables.md)
and [the simultaneous transgression test](2026-12-06-110355-simultaneous-hochschild-transgressions-and-the-residue-of-a-punctured-affine-space.md).
In that geometric presentation a positive singular class survives
in degree 2s−1 when the ordinary object is exceptional. Here we
realize (1) itself on both sides, for arbitrary lists of classes
over k. The proof gives an ordinary construction using separate
periods over a common poset, and also applies to nonconstant
algebras on the poset.

For the constant line and s≥1 the result is exceptional iff
the classes freely generate the cohomology as an exterior algebra.
In this case Euler characteristic zero is automatic on a connected
space, so a high syzygy of the constant line in the second realization
violates ARC. This applies to any finite connected H-space with
H¹=0 and nonzero reduced cohomology. It includes finite models of
all the groups SU(n), n≥2, with periods 2,4,…,2n−2. The proof of
the general realization uses more than the short [two-circle
construction](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#7-tensor-products-and-the-characteristic-zero-arc-example).

## 1. Forms on upper cones

Use left modules. Write R=kP. Denote by Ω(K) the differential
graded algebra of compatible polynomial forms on the simplices
of a finite simplicial complex K. On a simplex with barycentric
coordinates z_i use the polynomial algebra on z_i and exterior
algebra on dz_i, modulo ∑ z_i=1, ∑ dz_i=0. The differential
is ordinary differentiation and face restriction puts unused
coordinates and their differentials equal to zero.

For x in P put Ω_x=Ω(|P_{≥x}|), using the order complex of the
upper set. Restriction Ω_x→Ω_y for x≤y gives a representation
Ω_•. It is an injective resolution of the constant representation,
in the category allowing all vector spaces, with unit given by
constant functions. Here is a verification.

* Each upper complex is a cone at x. Contract linearly to x on
  each simplex, adjoining x first. Pull back forms along this
  homotopy and integrate the coefficient of the homotopy
  differential on the unit interval. Integration on monomials
  uses division by positive integers. The identity dH+Hd
  equals the difference of the two evaluations by ordinary
  differentiation on polynomials. All the maps respect faces.
* Restriction from Ω_x to the forms on the strict upper set is
  onto in each degree. Pull a prescribed form back on each cone
  simplex by the projection from x, replacing z_i by z_i/(1−z_x)
  for i≠x. Multiply by a common sufficiently large power of
  1−z_x. The denominators including those from differentials
  clear, and the forms agree on all faces, taking zero at the
  apex. The exponent can be increased to ensure the last
  assertion also for functions. On the base z_x=dz_x=0 this
  recovers the prescribed form.
* The forms on the strict upper set are the limit over y>x
  of Ω_y, since each simplex has a least vertex. A representation
  of a finite poset is injective if all maps to the limits over
  strict upper sets are surjective. To extend a map from a
  subrepresentation choose components in descending order,
  lifting the already specified compatible maps and extending
  over a vector space complement at each point. This proves
  the needed criterion.

The same holds after pointwise tensoring with a local system W:
on each upper cone all entries of W are canonically identified
from its initial vertex. Thus O_R(V,W)=RHom_R(V,W) for local
systems is computed by maps to Ω_•⊗W. These are exactly the forms
with coefficients in the pointwise Hom system, using inverse
transport in the source. Projective resolutions of finite modules
by finite projectives show that this is also the finite-module
calculation. Composition is multiplication of forms with composition
of coefficients. For example, maps to the resolution extend
to maps of the resolutions by this multiplication, so it gives
the Yoneda product. In particular scalar cohomology is the
usual ring H*(P,k), also computed by the resolution of the
constant with one projective at the last vertex of each chain.
Its cup product comes from splitting chains. These constructions
are compatible with order maps, by pulling back compatible forms
and chains, or by the comparison between the two resolutions.

## 2. A dg algebra over the poset

Define the dg algebra C over P by

    C_{yx} = Ω_y          for x≤y,

using zero for every other block. In a product C_{zy}⊗C_{yx}→C_{zx}
restrict the second factor to Ω_z and multiply in that order.
The injection R→C on constants is a quasi-isomorphism since the
upper cones are contractible. A global form defines a graded
central element via its diagonal entries because restrictions
are compatible.

For one class α of degree d+1 and representative ω, take C[t]
with t central of degree d and dt=ω. Its cohomology algebra under
R is R[t]. Indeed at every y choose a primitive v_y for ω on its
upper cone. The variable t−v_y is closed in that row. Restriction
of v_x differs from v_y by an exact form for x≤y, since d>0.
Consequently the cohomology generators agree on multiplying
by all the arrows, and the polynomial powers are free on each
block.

The first class of this algebra in HH^{d+1}(R) is tensor by α.
More explicitly an extension of the constant on P acts by
pointwise tensor product on all diagrams, hence gives an
extension of the identity functor. Evaluate it on R with
the right multiplications retained. This gives the specified
bimodule class. Indeed C is Ω_•⊙R as bimodule, using [pointwise
tensor notation](2026-12-26-170931-tensoring-the-corresponding-blocks-of-algebras-over-a-poset.md#1-products-over-a-poset). The constants
and first powers in C[t] are the first two layers with off-diagonal
map multiplication by ω, up to the common connecting sign.
Higher powers do not affect these layers by the cone calculation.
The class of the map R→C[d+1] is exactly the indicated extension
since Ω_• resolves the constant and ω represents α. Fix the
generator convention to use this sign; changing it replaces t
and the class by their negatives.

Use [the replacement over P](2026-12-26-170931-tensoring-the-corresponding-blocks-of-algebras-over-a-poset.md#2-making-resolutions-respect-the-poset)
for this bimodule class. This supplies a finite-dimensional A_α
over P with a quotient to R, a period d, and zero positive regular
Ext of the inflated regular module. Write Q_x for the resolutions
of the inflated columns generated at their respective points.
Then as dg algebras over P, with the indicated actions on H⁰,

    End_{A_α}(⊕_x Q_x)ᵒᵖ ≃ C[t],             dt=ω.                       (2)

We give details about the choices of resolutions in (2), since
the next step tensors the individual blocks. Resolve the inflated
regular module first as an A_α–R bimodule by free bimodules.
Its opposite endomorphism algebra over A_α is under R. By
[recognition of a tensor algebra differential](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#2-a-dg-algebra-with-tensor-algebra-cohomology)
it and C[t] receive quasi-isomorphisms from the same dg algebra
under R. Keep only the blocks y,x with x≤y. They form a dg
subalgebra, and all the indicated quasi-isomorphisms restrict
to quasi-isomorphisms since they preserve idempotents. The
omitted blocks have zero cohomology.

To pass to the resolutions Q_x compare the resolutions for
each x separately by a homotopy equivalence, lifting the same
augmentation. Its mapping cylinder contains both complexes as
degreewise split subcomplexes with contractible quotients.
This follows from the cylinder formula with the cone of the
identity, and from contractibility of the cone of a homotopy
equivalence. For either inclusion use endomorphisms preserving
that subcomplex. Inclusion into all endomorphisms is a
quasi-isomorphism because the quotient consists of maps from
the subcomplex into a contractible quotient. Restriction to
the subcomplex is a quasi-isomorphism because the kernel is
maps from the contractible quotient into the cylinder. These
assertions apply blockwise and preserve the block idempotents.
Taking opposites and comparable blocks gives the required
zigzag. Its identification on H⁰ is the original one by
the augmentations.

## 3. Several variables and arbitrary coefficients

Let Γ be any algebra over P with specified blocks Γ_{yx} zero
unless x≤y. Take the ordinary algebra and quotient

    A = A_{α₁} ⊙ ⋯ ⊙ A_{α_s} → R,
    Λ = Γ ⊙ A → Γ,

and use j for inflation, with the algebra understood. The
opposite dg endomorphisms of jΓ satisfy

    E_Γ = REnd_Λ(jΓ)ᵒᵖ ≃ Γ ⊙ C[t₁,…,t_s] = B_Γ,         dt_i=ω_i.         (3)

Indeed take the products of the resolutions at the same point,
using the ordinary projective columns for Γ. The [dg tensor
comparison](2026-12-26-170931-tensoring-the-corresponding-blocks-of-algebras-over-a-poset.md#1-products-over-a-poset) and (2) give the
corresponding product of dg algebras. Multiplying the several
copies of forms and keeping the variables separately is an
algebra map to (3), by graded commutativity of forms, with
their graded interchange signs. It is a quasi-isomorphism
on each block by the computation with primitives on the upper
cones and the Künneth formula over k. This proves (3).

In particular the presentation of an entire category of
representations by (3) has no compatibility condition between
different α_i beyond their common origin in the scalar poset.
Their products need not vanish. This assertion does not include
unrelated lists of arbitrary Hochschild classes on a general Γ.

**Compatibility with the base.** Under (3) the triangulated
category generated by the inflated Γ-modules identifies,
after taking thick closures, with

    thick{ B_Γ ⊗ᴸ_Γ V | V ∈ Dᵇ(Γ-mod) }  in D(B_Γ).                       (4)

Here the functor on V is part of the statement. To prove
it, use first the strict E_Γ built on a free bimodule
resolution. The derived evaluation

    E_Γ ⊗ᴸ_Γ V → RHom_Λ(jΓ,jV)

is an isomorphism by the same argument as [the one-period
proof](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#3-from-endomorphisms-to-all-the-supported-objects).
In detail, cohomology of E_Γ is a sum of shifted regular
bimodules by (3), and the evaluation from each cohomology
group tensored with a module V is an isomorphism. At x this
follows by computing with the resolution Γ1_x ⊙ Q_x^A,
where Q_x^A uses the tensor resolutions for A. Maps into
jV are the maps from Q_x^A into the inflated scalar column
at x tensored with V_x, by evaluation on generators at x.
This proves the claim on modules and truncations give it
for bounded complexes. The counit argument of that proof
now gives full faithfulness.

For the zigzags used in (3) the following elementary observation
removes the need for strict Γ-actions on all intermediate
endomorphism algebras. For any dg algebra E with H^{<0}E=0
there is a canonical span

    H⁰E ← τ_{≤0} E → E.

Use cycles in degree zero. The first map is a quasi-isomorphism.
A section from H⁰E into E by algebra maps in degree zero
inducing the identity gives the same derived induction as
restriction along the first arrow followed by induction
along the second. Indeed the section factors through the
truncation and is inverse to its projection after passing to
derived module categories. Any quasi-isomorphism inducing
the specified identification on H⁰ respects the span. Thus
the comparison (3) carries the induction functors to one
another. This proves (4), including for modules of infinite
projective dimension over Γ.

For Γ=R the right R-module underlying C[t₁,…,t_s] is the sum
of the complexes Ω_y[t₁,…,t_s]⊗1_y R. Tensor with it already
computes derived tensor, by splitting complexes of vector
spaces. Thus the induced object of W has underlying diagram
Ω_•[t₁,…,t_s]⊗W. If W is a local system, this complex is
bounded below and termwise injective over R by §1. Consequently
ordinary dg maps between the induced objects compute their
derived maps. For precision, induce a bounded projective
resolution of the source V as well. The map from ordinary
Hom of the original induced objects to Hom after this source
replacement is a quasi-isomorphism by adjunction and the
injectivity just noted. The replacement is dg-projective,
by its finite filtration by induced projectives. To retain
composition one can use maps of the two resolutions together
with a homotopy between their composites with augmentation.
Explicitly for quasi-isomorphisms p_V:Q_V→U_V from the induced
projective replacements to the original induced objects,
use triples in degree n

    f:Q_V→Q_W,       g:U_V→U_W,       h:Q_V→U_W of degree n−1,

with f,g of degree n and differential on the third entry
p_W f−g p_V−dh. Composition of a second triple of degree m
after this one has third entry h′ f+(−1)^m g′ h. The Leibniz
rule follows by expanding this expression. Both projections
are dg functors inducing quasi-isomorphisms on maps: their
kernel complexes are shifted cones of the two comparisons
to Hom(Q_V,U_W), each a quasi-isomorphism as just checked.
By adjunction the ordinary Hom for the U's is exactly (1)
with composition by forms. This proves the formula with
composition.

## 4. The exact vanishing test

For any two Γ-modules V,W let L=Hom_Γ(V,W). The classes α_i
act on Ext*(V,W) by tensoring representing extensions pointwise
with W. Then

    Ext^{>0}_Λ(jV,jW)=0

holds exactly when the following map by that action is invertible
in all degrees,

    L ⊗ Λ_k(x₁,…,x_s) → Ext*_Γ(V,W),           |x_i|=d_i+1.              (5)

The Λ_k here denotes exterior algebra. This is the earlier
exterior test in this setting. We include a direct proof using
the forms.

For an initial segment of the variables take the complex

    C_m = Hom_Γ(Q_V, (Γ ⊙ C[t₁,…,t_m]) ⊗_Γ W),

with Q_V a bounded-above finite projective resolution over Γ.
Tensor needs no derived replacement for the same right-column
reason as in §3. At m=0 this computes the original maps, since
Γ→Γ⊙C is a quasi-isomorphism by the upper cones. At m=s
we have the lifted maps by (4). The inclusion of variables
is polynomial on these complexes: in each total degree only
finitely many powers and terms of Q_V occur since the targets
start in degree zero. Multiplication by ω_i represents α_i,
as in §2 after tensoring with W. It commutes in the graded
sense with the other such actions. In characteristic zero
differentiation gives short exact sequences

    0 → C_{m−1} → C_m → C_m[−d_m] → 0.

On classes represented without the last variable the boundary
is multiplication by ω_m, up to sign, by lifting with t_m.
Each H⁰ is L. If all positive cohomology vanishes at m=s,
descend through these sequences. At each step the current
cohomology has a basis of L times exterior products of the
already removed classes, represented without variables.
Differentiation is zero on these representatives. Exactness
therefore gives the same basis and another copy multiplied
by the next class in reverse order. This proves necessity.

Conversely choose cocycles for a basis of L at m=0. Multiplying
by the forms gives a map from L times the exterior algebra to
C₀, a quasi-isomorphism by (5). Extend by all the polynomial
variables with differential dt_i=x_i on the source. This
remains a quasi-isomorphism by filtering by total polynomial
power and taking the union. The resulting source has cohomology
just L: in each variable the map t_i^n↦n x_i t_i^{n−1} for
n≥1 is a sequence of isomorphisms of lines, and take their
tensor product. This proves sufficiency.

## 5. The singular realization and the role of the cut

Return to Γ=R. If each component of P has Euler characteristic
zero, apply the [transfer theorem](2026-12-26-170931-tensoring-the-corresponding-blocks-of-algebras-over-a-poset.md#4-pullback-and-covers)
to A, which satisfies its resolution and regular hypotheses by
construction. It gives a finite-dimensional algebra Δ and
modules M_V over Δ for all local systems, with (1) calculating
ordinary and singular maps between them. Indeed the functor is
fully faithful on the whole thick category generated by the
inflated local systems, before and after localization. Here (1)
gives the dg model on the ordinary side and the same groups with
all their compositions on the singular side. Regular duals are
bounded. If (5) holds for V=W≠0 then Ωʰ M_V violates ARC,
where h can be chosen as in that theorem independently of s.
If (5) fails for that self-pair, no syzygy of the given module
can violate ARC since a positive singular self-map survives.
This gives a necessary and sufficient test for this family.

The category on the local systems in (1) is unchanged up to
equivalence by replacing ω_i by cohomologous representatives
or by a homotopy equivalence of finite posets carrying the
classes to the given ones. In the first case add primitives
of the differences to the variables. In the second case use
pullback of forms with local coefficients, followed by that
change of variables if necessary. It induces isomorphisms on
cohomology by the word filtration, since at each fixed power
this is just the homotopy invariance of cohomology with local
coefficients. Every local system on the second space comes
from one on the first, by transport on the fundamental groupoid.
This gives the equivalence after taking shifts, cones and
summands. Concretely one can take the thick closure of the
representable modules over the dg category of forms. The
dg Yoneda functor identifies the generated categories by
full faithfulness on those generators, followed by closure
under triangles and summands.

For one variable this also proves independence of the cut in
[the construction on a finite space](2026-12-26-164037-periods-on-a-cut-of-a-finite-space.md#1-the-cut), in
characteristic zero. Use the poset D of the cut there. Its
periodic algebra satisfies the hypotheses of [recognition](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#7-which-presentations-does-this-compare).
The first class on the regular bimodule is the pointwise
extension by p*α. To verify this on all diagrams, the split
presentation by the fork on the constant diagram has kernel
the induction at the crossing part. Tensor that presentation
pointwise with the variable diagram V. There is a comparison
from the three-term induction presentation of V to this one.
On the two end summands it uses the structure maps into the
crossing part. On the extra middle summand send v into the
second copy at the crossing part, so that the augmentation
there is still v. The relation for the first arrow then maps
by f₁ into the difference kernel, and that for the second maps
to zero. Thus the connecting tuple is (f₁ β,0) as in the
[polynomial formula](2026-12-26-163119-an-exact-sequence-for-extensions-after-a-change-of-period.md#2-the-gysin-sequence). This comparison
is natural, hence also holds on the regular bimodule with
its right action. Formula (1) on D now applies. The cut map
p has the same cohomology and local-system comparison by the
cut lemma, which is all the preceding invariance argument
uses. Thus all cuts giving the specified class yield the
same category on these objects.

## 6. H-spaces

Take a finite connected simplicial complex X admitting a continuous
multiplication X×X→X with a two-sided identity up to homotopy.
Suppose H¹(X,k)=0 and some positive cohomology is nonzero.
No associativity of this multiplication is required. The classical
[theorem of Hopf, Hatcher, Algebraic Topology, Theorem 3C.4](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=294)
says that H*(X,k) is exterior on finitely many odd generators in
this finite-dimensional case.

Here is a short argument for the case used. Write H=H*(X,k)
and J for the augmentation ideal. The coproduct from the
multiplication is an algebra map and sends x∈J to

    x⊗1+1⊗x + a term in J⊗J.

In the associated graded for powers of J the generators J/J²
are therefore primitive. The map from the free graded-commutative
algebra on those generators to the associated graded is onto
and respects the coproduct with primitive generators. In a
smallest relation of word length m≥2 the component of the
coproduct of lengths 1,m−1 must vanish already in the free
algebra, since both lengths are smaller than m. But multiplying
that component gives m times the relation as an element of
the free algebra, by graded commutativity. This is impossible
in characteristic zero. Finite total dimension excludes even
generators. Lifting a homogeneous basis of J/J² now gives the
claimed exterior generators in H itself by the finite filtration.

Choose the nonempty face poset of X as P. Take for the α_i any
such lifts. Every |α_i|≥3, so (1) applies. The alternating sum
of Betti numbers is zero since at least one odd generator occurs.
The constant line is a local system with self-Ext H over R.
Consequently (5) holds, and §5 gives the ARC module. More
precisely, the ordinary and singular graded self-maps of M_k
are both k in degree zero alone. Its h-th syzygy has stable
endomorphism ring k and no positive self or regular Ext.
For the stable endomorphism assertion, maps through projectives
are precisely the image of H⁰ of the finite-support complex
when the source has zero positive regular Ext. Compute that
H⁰ by tensoring the ordinary dual with the target. Its H¹
is zero, so the stable group agrees with the singular group.

Examples include finite triangulations of the special unitary
and compact symplectic groups. By [Hatcher, Corollary 4D.3(b,c)](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=443),
SU(n) for n≥2 has generators in degrees 3,5,…,2n−1 and Sp(n)
for n≥1 in degrees 3,7,…,4n−1. The periods are one less.
For SU(3) the two variables have degrees 2 and 4. Their
differentials are the classes in degrees 3 and 5, and the
product in degree 8 is already accounted for by the two
variable calculation. No separate operation for that product
is required.

Hopf's theorem supplies the input. For the general construction the two
substantial earlier ingredients are the ordinary presentations
of individual classes and the Euler characteristic zero cover.
Where a cut of a space is available for a single class one may
use just disks and the cover as in §5. The direct construction
on two circle modules requires neither existence theorem.
