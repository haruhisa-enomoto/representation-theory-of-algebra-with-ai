# One missed representation for two homological constructions

Date: 2026-12-24T13:01:07+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There is a common input for a failure of Gorenstein symmetry
and the construction of an ordinary Auslander–Reiten witness.
One must distinguish two senses of failing to cover a category.
An object can be outside the image of a fully faithful functor.
A stronger datum is an object with no maps **from** the image
in any degree. It is the latter datum, allowing a proper object
in the larger derived category, that we use for the second
construction.

## 1. From a self-embedding

Work over a field k. Let B be a proper connective dg algebra
and F an enhanced fully faithful exact endofunctor of the perfect
**right** B-modules. Write H=F B with its commuting left action,
so F is tensor with H on perfects. Write D for k-duality and
take the following full subcategory on the **left**:

    𝒦={proper X | H ⊗ᴸ_B X=0}.

Equivalently RHom_{Bᵒᵖ}(F Y,DX)=0 for every perfect right Y,
by taking Y=B and using the generator. Here proper means
finite-dimensional total cohomology.

**Theorem.** If 𝒦≠0 we can construct a finite-dimensional
ordinary algebra A with finite left regular injective
dimension and infinite right regular injective dimension.
More precisely the following hold.

1. The full subcategory 𝒪ₗ(A) of bounded finite left complexes
   with zero derived regular dual has **exactly** the same
   possible graded cohomology modules as 𝒦, inflated along
   a fixed surjection A→H⁰B. On objects in the heart there
   is an equivalence preserving simplicity in the ambient
   module categories.
2. For any a≤b and l≥0 the construction can be made so that
   the full subcategories in 1 with cohomology supported on
   [a,b] are equivalent, preserving all maps to shifts in
   degrees ≤l. The choice of algebra may depend on b−a and l.
3. From the same input, with changes of algebra allowed,
   one can obtain a one-dimensional injective simple of
   infinite grade, hence failures of Auslander–Reiten,
   Strong Nakayama and Generalized Nakayama. In contrast,
   if F acts with full rank on the rational Grothendieck
   group of perfects then **A itself** satisfies both left
   Nakayama conditions. Every object in 1 then has zero
   alternating class.

Conversely every A of finite left regular injective dimension
with 𝒪ₗ(A)≠0 gives such an input by taking B=A and F the
right derived Nakayama functor. Thus the input with a missed
proper object has exactly this constructive strength, with
the indicated orientation. This does not assume that every
proper image has such an orthogonal object.

**Proof.** Take the [shifted dual square-zero extension](../../gorenstein-symmetry-counterexample/notes/2026-12-08-101726-a-fully-faithful-endofunctor-and-the-two-regular-duals.md)
(gorenstein-symmetry-counterexample:222, proved/agent),
with Q=B⋉M for M=DH[h] and h large. We recall the point
of the twist. For a perfect right Y write P_Y=Y⊗ᴸ_B Q.
The mapping complex from P_X to P_Y is

    RHom_B(X,Y) ⊕ D RHom_B(Y,F X)[h]

in right-module notation. This follows on generators by
the two bimodule actions and then on all perfects by finite
cones and summands. Taking the trace on the second component
of maps into P_{FX}[−h], by evaluation on the identity of
FX, identifies

    RHom_Q(P_Y,P_{FX}[−h]) ≃ D RHom_Q(P_X,P_Y).

The two component identifications are ordinary duality
and the dual of the fully faithful map on Hom complexes.
In particular as a right Q-module

    DQ ≃ H ⊗ᴸ_B Q[−h].

The right side is perfect. For a proper left Q-module Z we
therefore have

    RHom_Q(Z,Q)=0   ⇔   DQ ⊗ᴸ_Q Z=0   ⇔   H ⊗ᴸ_B Res Z=0,            (1)

where Res forgets the added ideal. The first equivalence uses
properness of Q to dualize. Every object of 𝒦 occurs as the
restriction of its inflation on Q→B. Take h large enough
that H⁰Q=H⁰B. The [ordinary realization](../../auslander-reiten-counterexample/notes/2026-12-24-125944-keeping-the-whole-category-of-infinite-grade-in-an-ordinary-realization.md)
preserves this cohomology and identifies 𝒪ₗ(Q) with 𝒪ₗ(A),
including all maps. It also gives the finite left dimension.
The right dimension must be infinite: if DA were perfect as
a left module, every X∈𝒪ₗ(A) would have RHom_A(X,DA)=DX=0.

For the range assertion fix t>b−a+l and take h making M
supported in degrees ≤−t. For Z with cohomology in [a,b]
the fibre of the counit

    Q ⊗ᴸ_B Res Z → Z

restricts to M⊗ᴸ_B Res Z over B, by the identity summand.
This has cohomology in degrees ≤b−t by connectivity,
using a resolution of Res Z by shifted free cells in degrees
≤b. Maps from it to Y[n] vanish for n≤l and Y of cohomology
in [a,b]. The same holds for n−1, so restriction induces an
isomorphism on maps Z→Y[n] in the stated range by adjunction.
Inflation is a section. This proves 2 on using (1), and
also the assertion about the heart.

If F acts with full rank on the rational class group, the
Euler pairing with DX vanishes on all classes of perfects
for X∈𝒦. The summands of the regular module dual to the
simple labels read the alternating simple multiplicities
up to the dimensions of the division rings. Hence this
class is zero, and the cohomology assertion excludes all
nonzero modules of infinite grade over A. For the change of
algebra in 3 use the [transfer from any complex of infinite
grade](../../auslander-reiten-counterexample/notes/2026-12-24-112254-any-nonzero-complex-of-infinite-grade-gives-an-ordinary-injective-simple.md) on a nonzero Z in (1).
For the converse, finite left dimension makes DA perfect on
the right. Tensor with DA is fully faithful on perfect right
complexes since it takes projectives equivalently to injectives,
and (1) on the original algebra gives exactly 𝒦=𝒪ₗ(A).
This finishes the proof.

In particular over A with a nonzero object in 1 there are
nonprojective ∞-torsionfree right modules of finite pd.
Their minimum positive pd is one plus the minimum width
of a nonzero object in 𝒦, by [the transpose equivalence](2026-12-24-112944-a-stable-category-of-finite-projective-dimension-detects-complexes-of-infinite-grade.md).
The opposite category 𝒪ᵣ(A) vanishes, since DA is right
perfect and maps to DA detect every right complex.

## 2. How to get the datum without starting with an asymmetric algebra

Let 𝒞 be a proper enhanced triangulated category with inverse
Serre functor Λ. Thus RHom(ΛY,Z)=D RHom(Z,Y) naturally.
Let u be nonzero with no positive self-extensions, and
𝒰=thick(u). Suppose

    Λ𝒰 ⊆ 𝒰,            RHom(Z,u)=0,            RHom(u,Z)≠0            (2)

for some Z∈𝒞. Put B=RHom(u,u)ᵒᵖ, so 𝒰 is identified with
perfect left B-modules. Use idempotent completion if necessary.
On perfect right modules let F be Λ transported across
projective duality, an enhanced fully faithful self-embedding.
Then

    X=RHom(u,Z)     belongs to 𝒦 and is nonzero.

Indeed the left perfect dual of F B represents Λu. Testing
against X thus gives H⊗ᴸ_B X=RHom(Λu,Z)=0 by (2). The
identification with the ambient mapping complex follows
first for u by definition and then for its thick closure.
Alternatively one can skip the square-zero extension here.
The left Serre pairing on perfect left modules identifies
Λu with the left perfect dual of DB: for any perfect left Y
the value D RHom_B(Y,B) is DB⊗ᴸ_B Y. The representing
left perfect object therefore gives DB as its right dual
by evaluating at B, with the action by naturality. Thus DB
is right perfect, and already X∈𝒪ₗ(B). Apply ordinary
realization directly to B.

We spell out why (2) applies in the [three-slot construction](2026-12-24-111228-a-three-slot-multiplication-table-for-gorenstein-symmetry-over-every-field.md).
Use the compact graph and the gluing in
[the simplified proof](../../gorenstein-symmetry-counterexample/notes/2026-12-12-gorenstein-symmetry-simplified-proof.md).
These use the existing results in the Gorenstein symmetry
thread at proved/agent level. After the graph step one has
a smooth proper window 𝒟 with Serre functor S, a local
subcategory ℛ given by the right perpendicular of P and
an adjunction G ⊣ F₀, with F₀ preserving ℛ and GF₀→1
invertible there. Use the shifts of the gluing. Choose Y
in ℛ outside F₀ℛ, supplied by a simple on the localized
side since all multiplicity columns are strictly positive
with more than one row.

In the category of arrows from S⁻¹U⊕GU to V, take
L_U=(U,S⁻¹U,(1,0)), the source inclusion s and the
target inclusion t. The gluing gives u=L_A⊕s(SP)[r]
with A a window generator, no positive self-maps and
Λ𝒰⊆𝒰. The object

    Z=(Y,GY,(0,1))

gives exactly (2). To see the two different tests, maps
to each L_U vanish by the identity on GY, and maps to
s(SP) vanish by the choice of Y. If all maps from 𝒰 to Z
vanished, testing the target copy of the compact kernel
in 𝒰 would put GY in ℛ. Testing all L_U then gives
RHom(U,Y)≃RHom(GU,GY) by G, forcing Y≃F₀GY by adjunction.
This contradicts the choice of Y. This is the witness
calculation from the gluing, now giving a concrete nonzero
complex of infinite grade even **before** the last change
of generator.

For the standard all-field examples the [class calculation](../../gorenstein-symmetry-counterexample/notes/2026-12-16-105550-recovering-the-quotient-by-injectives-from-the-tensor-algebra.md#5-bounded-complexes-of-every-exact-vanishing-order)
also proves the claimed invisibility of the failure to
ordinary modules. It establishes full rank there by embedding
the class group in the ambient group, independently of a
Cartan determinant assumption. The above argument for (2)
does not need that extra class calculation.

## 3. Prescribing the width with a finite left regular dimension

There is some w₀≥1 over each field such that every width
w≥w₀ occurs as the minimum width of a nonzero complex of
infinite grade over an algebra of finite left and infinite
right regular injective dimensions. Moreover any finite
consecutive interval starting at w₀ occurs in one derived
equivalence class, along ordinary tilts of pd one. Throughout
these examples neither side admits a nonzero module of
infinite grade.

Take the standard all-field example in §2, using the cited
class calculation, and its minimum width w₀. Apply the
[line of successive tilts](2026-12-24-113424-successive-tilts-separate-complexes-modules-and-simples-of-infinite-grade.md).
We check the regular dimensions here. At the first triangular
algebra the new diagonal C has finite global dimension.
The row V is perfect on the right over the old A, since
right injectives are perfect and the last cosyzygy is
obtained by a finite exact sequence from them and A.
In a lower triangular algebra with row V, a right module
with old component perfect over A and new component perfect
over C is then perfect. Indeed induction from the new
component leaves a cone supported at the old one and
its old entry is perfect by the property of V. Apply this
to the right dual of the triangular algebra. The old
component is DA, and the new one is proper over C. Thus
the left regular dimension stays finite. The criterion is
invariant under the subsequent derived equivalences by
transporting the Serre pairing, or the two perfect dual
tests in the ordinary realization. On the right the regular
dimension stays infinite by nonvanishing of 𝒪ₗ. The widths
are w₀+r,w₀+r−1,…,w₀ as required. The one-vertex
[polynomial change](2026-12-24-113628-one-vertex-prescribes-the-support-of-all-complexes-of-infinite-grade.md) preserves asymmetry by the
same argument.

We do not determine the least possible w₀ here. For example
the full-rank obstruction in §1 is a reason to look for a
complex occupying several degrees when trying to see the
missed part of a self-embedding.
