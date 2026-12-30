# The least dimension and universal pure embeddings at an infinite label

Date: 2026-12-22T14:45:04+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use I=[u,s] at an E-finite algebra A over any k and the
[notation ℳ,𝒞,𝒩](2026-12-22-144348-one-embedding-decides-all-bounded-systems-of-equations-at-an-infinite-label.md).
Let L/k be the [field of the infinite semibrick](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md).

## The dichotomy

The least k-dimension of a nonzero object in the minimal
definable category ℳ=𝓜_I is either ℵ₀ or max(ℵ₀,|k|).
If it is countable, ℳ contains the full images of the
[universal pure embeddings](2026-12-22-080558-making-all-embeddings-of-module-categories-pure-on-the-finite-submodule-class.md)
for **every** at most countably dimensional locally finite-
dimensional L-algebra R. In detail one has k-linear fully
faithful exact functors

    Ψ : Mod R → Mod A

with image in ℳ, preserving colimits and taking exact sequences
to pure exact sequences. Every embedding Ψ(V)→Y with Y∈𝒞 is
pure. Throughout I the shifted images are closed under all
subobjects and quotients of the large tilted heart, with
transport acting by the identity. For V≠0 one has

    dimₖ Ψ(V) = max(ℵ₀,dimₖ V).

In particular there is a simultaneous almost torsion brick in ℳ
iff ℳ admits a nonzero object of countable dimension. When this
holds one has |k|^{ℵ₀} types of such bricks with **each**
permitted endomorphism division ring, and both critical modules
of the [comparison theorem](2026-12-22-083544-the-same-brick-in-two-classes-of-critical-modules.md)
for every such realization. The reverse dimension implication
uses the [size of simple shifts](2026-12-22-012311-module-categories-with-all-subobjects-in-a-large-tilted-heart.md).

For uncountable k the following are equivalent as well.

1. Some nonzero Y∈ℳ has dimension <|k|.
2. Restriction from F⊗ₖk(t₁,…,t_d) to F preserves singular
   elements of finitely presented right modules for every d,
   with F the operator algebra at I.
3. For each N∈𝒩 and d there is one embedding into a negative
   deciding all systems with constants in N and size ≤d as
   in the [uniform assertion](2026-12-22-144348-one-embedding-decides-all-bounded-systems-of-equations-at-an-infinite-label.md).
4. ℳ contains the above images for every R.

Failure would give a single polynomial family of systems as
in the [matrix condition](2026-12-22-144243-rational-function-fields-and-the-least-dimension-in-a-minimal-definable-category.md).
The dichotomy does not assert that both cases occur.

## Proof

For countable k use the universal pure embeddings already cited.
For uncountable k, 1⇒2 and the upper bound on the least
dimension follow from the matrix condition, and 2⇒3 is the
uniform assertion. Taking R=L gives 4⇒1. The construction
below proves 3⇒1 by taking R=L. Under 2 use the additional assertion on finite powers to prove 4.

Use the [coefficient construction](2026-12-22-021825-module-categories-over-the-center-field-on-every-wide-interval.md)
at u, with K the infinite simple brick having End K=L as
there. Use nested finite-dimensional L-subalgebras R_i with
union R and bases r_{i,l} containing 1. Choose the finite
L-stable parts B_i⊆X_i⊆K with the requirements of that
construction. We make an extra choice for the row of maps
a_{i,l}:X_i→K.

Embed X_i into N∈𝒩 by the finite submodule theorem, and use
3 to get an embedding N→N′ deciding all tests of size ≤i.
When using 2 impose also the assertion on all finite powers.
Write j:X_i→N′ for the composite. Choose maps v_l:N′→K
with their images a direct sum and each monic. This is
possible by [the multiplicity tests](2026-12-22-025519-two-sided-tests-and-orthogonality-in-common-cores.md).
Set a_{i,l}=v_l j. These are L-linear on X_i by its choice.
Require B_{i+1} to contain all the images of N′ as well as
the other prescribed finite parts, and take

    Ψ(V) = colim_i (B_i⊗_L V,   Σ_l a_{i,l}⊗r_{i,l}).

The rows are monic, so all the conclusions of that construction
apply. Every coherent test vanishing on ℳ vanishes on Ψ(V).
Indeed the transition factors on each component through the
chosen embedding of negatives, which kills its values for i
sufficiently large. To interpret this factorization one can
expand in L-bases of V as below. Coherent tests commute with
sums and directed colimits. Thus the images lie in ℳ and the
assertions throughout I follow by the
[simultaneous realization](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md),
using the tests on the finite wide simples.

Under 2 we now check purity of arbitrary embeddings into 𝒞.
Let b:Ψ(V)→Y be such an embedding. Consider an element of
Φ(Ψ(V)) killed by b, for a test Φ presented by h:U→W as
in the uniform assertion. Represent it at B_i⊗_L V, for
i≥max(dimₖ U,dimₖ W). Choose a finite-dimensional L-subspace
of V supporting this element, with basis x_1,…,x_m. Let
z_a∈Φ(B_i) be the coordinates. Choose a basis y_1,…,y_q
of a finite-dimensional subspace containing all r_{i,l}x_a
and write

    r_{i,l}x_a = Σ_c λ_{cla} y_c.

On expanding the transition the resulting element is the
image under the map

    (N′)^{q·dim_L R_i} → B_{i+1}⊗_L V,
    (w_{cl}) ↦ Σ_{c,l} v_l(w_{cl})⊗y_c

of the tuple with entries

    Φ(j|_{B_i}) ( Σ_a λ_{cla} z_a ).

Here λ acts by the scalar endomorphism of B_i. The formula
uses L-linearity of v_l j on X_i and needs no L-action on
N or N′. The displayed map is monic by independence of the
y_c and the monic row of the v_l. Follow it into Ψ(V) and
then Y. The tuple dies in Φ(Y), so by the power assertion
it was already zero at the sum of copies of N′. The original
class therefore died at the very next transition. This proves
purity, since we have tested every finite system.

For 3⇒1 the same vanishing argument before the purity check
puts Ψ(L) for R=L in ℳ, with dimension ℵ₀. This closes the
circle. The count and the division rings follow by
using the algebras and simple modules of the simultaneous
realization, and the critical module comparison applies by
the absolute purity just proved.
