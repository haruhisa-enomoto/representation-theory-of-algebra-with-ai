# Completing a stable mesh from a configuration

Date: 2026-12-16T14:44:17+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A polynomial inverse in every degree

Let D be an idempotent-complete Hom-finite triangulated category
of finite type with Serre
equivalence over a commutative Artinian base, as in
[the configuration criterion](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md). On a shift orbit
of components use the same notation

    V = labels,   L = radical nilpotency index,   P = Ω,   U = τ,
    K(z) = 1 − zM + z² U,           B(p,q) = (q,Mq−Up).

Use normalized coordinates, and write S for the Serre permutation.
Take a (−d)-Calabi–Yau configuration A, d ≥ 1. Thus A consists
of orthogonal division objects, with no maps from A to ΩⁱA for
0 < i < d. Every nonzero object maps nontrivially into some ΩⁱA
for 0 ≤ i < d. Put

    m = (d+1)(L+1)−2,          ν = S Σᵈ,             ε = (−1)^{d+1}.

Write ν also for its permutation on A. At each a in A insert a
new vertex p_a and arrows of valuation (1,1)

    a → p_a → σa,                      σ = τ⁻¹.

Keep all stable pairs, adding the path through p_a to the mesh
ending at σa. This is the usual operation on configurations.
See Jin, lines 573–579
and Chan–Koenig–Liu, lines 796–840
for its relation to Riedtmann's realization theory. The labels
used for insertion in the ordinary algebra convention are the
radicals of the projectives.

Write E for the matrix with columns e_a, indexed by a in A.
The resulting matrix and its inverse block are

    K⁺(z) = [ K(z)     −z E ],               C(z) = ((K⁺)⁻¹)_{p,p}.
            [ −z Eᵗ U    1  ]

**Theorem.** One has

    det K⁺ = 1,     det C = det K,     C(z) = ε z^m C(z⁻¹)ᵗ ν⁻¹.     (1)

Thus the whole inverse of K⁺ is polynomial. The block C has
constant term one and top coefficient ε ν⁻¹ in degree m.
The modules presented by K and by C are isomorphic, also over
the integers in the actual multiplicity coordinates and after
any base change. In particular [the cyclic groups of the lift](2026-12-16-143638-the-grothendieck-group-along-the-integer-lift.md#5-the-integral-correction-for-a-cyclic-cover)
can be computed on the chosen configuration.

* For d = 1 the new mesh category, with the original stable
  species, is a module category of a representation-finite
  selfinjective Artin algebra. Its additive stable category
  identifies with gr D. The block C is the graded Cartan matrix
  in the AR grading, up to the stated normalization.
* For **every** d > 1 the polynomial inverse has a negative
  coefficient at degree 2L+1. It cannot count the Hom layers of a
  strict τ-category with these meshes. The assertion of polynomial
  inversion at such d concerns the formal matrix.

The argument is intrinsic to the separated slice. The proof for
d = 1 gives an additive graded realization, with arbitrary residue
division rings. It makes no identification of triangulated
structures on the ungraded D.

## 2. Compression of the shift

Let F_j be the coefficient of z^j in K⁻¹ as a series at zero.
Take F_{−1}=0. Then

    B^j (0,e_x) = (F_{j−1} e_x,F_j e_x),        j ≥ 0.

Write b for the Euler form of the separated slice, so
b((p,q),(r,s)) = pᵗr + qᵗs − (Mp)ᵗs. Put v_x = (0,e_x),
let V₀ have columns v_a, and define D₀ w = (b(w,v_a))_a.
Thus D₀ V₀ = 1. The Schur complement at the new vertices is

    D(z) = C(z)⁻¹ = 1 − z² Eᵗ U K(z)⁻¹ E
                   = D₀(1−zB)⁻¹ V₀.                                (2)

Indeed F_j−M F_{j−1} is zero for j = 1 and −U F_{j−2} for j ≥ 2.

Here is the role of the configuration. The [triangular list](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md#4-triangularity-and-detection)
says precisely that V₀,BV₀,...,B^{m−1}V₀ is a basis in blocks,
with b(v_a,B^j v_t) = 0 for 0 < j < m. Since B preserves b,
the columns of

    B⁻¹ V₀, ..., B^{−m+1} V₀

form a basis of ker D₀. Indeed they lie in that kernel by the
vanishings, and adjoining V₀ gives a translate of the full basis.
Compress B to the kernel by projecting along V₀. It takes the
displayed blocks toward the first, which goes to zero.
**The compression is nilpotent.**

Use 1−zB in the decomposition im V₀ ⊕ ker D₀. Its determinant
is det K by the two-by-two form of B. The second diagonal block
has determinant one by nilpotence, and the first block of its
inverse is D(z). Taking Schur complements gives
det K · det D = 1. The left side is det K⁺ by (2). This proves
polynomiality and the two determinant identities.

For the module assertion, let R₀ be the polynomial ring in the
chosen coordinates and take the quotient

    (R₀^V ⊕ R₀^A) / (K⁺ R₀^V + R₀^A).

Projection gives coker K, and applying (K⁺)⁻¹ first gives coker C.
In the integral convention conjugate by the diagonal with entries
√c_x, using c_{p_a}=c_a and taking integral multiplicities in
each column. All the matrices in the presentation and the inverse
of K⁺ are then integral, since its determinant is one.
The same argument works over any coefficient ring and on cyclic
specialization.

## 3. Reversing the polynomial

Write c for the source-first Coxeter element. Set
Φ(z) = Eᵗ K(z)⁻¹ E. Its coefficient at j has entries
b(v_a,B^j v_t). It is the identity at zero and vanishes in
degrees 1,...,m−1. Moreover B^m = ε c ν⁻¹ on both copies by
[the cut calculation](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md#3-every-root-is-a-radical-layer-pair).
Using b(u,cv) = −b(v,u), in degrees m+j we get

    Φ(z) = 1 − ε z^m D(z) ν⁻¹.

On the other hand K(z⁻¹)ᵗ = z⁻² K(z) U⁻¹ by rotation. Substituting
in (2) gives D(z) = 1 − Φ(z⁻¹)ᵗ. Thus

    D(z) = ε z^{−m} ν D(z⁻¹)ᵗ,

as rational matrices. Inverting proves the last assertion of (1).

For d > 1 choose a in A and put x = Σ^{d−1}a. In the polynomial
H(z) of actual radical layers in D, all entries from x to A
are zero by d-orthogonality. The entries from x to ΩA are zero
except at Ωνa = Sx, where the entry is z^{L−1}. Indeed apply
Serre duality and shift both terms by Ω^{d−1} to use
orthogonality in A, then use the last layer in (5) of
[the configuration proof](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md#2-moving-the-cut-in-a-finite-triangulated-category).
Since K⁻¹ = H(z)(1+z^{L+1} P)⁻¹, the first nonzero term from
x to A in K⁻¹ is −z^{2L} in the indicated column. The upper
right block of (K⁺)⁻¹ is z K⁻¹ E C. Thus its row x first
contributes −1 at p_{νa} in degree 2L+1.

For example take a semisimple triangulated category on d objects
with cyclic shift and one chosen object. Then L = 1, m = 2d.
For d = 2 the added path fills just one of the two empty meshes,
and C(z) = 1 − z⁴.

## 4. Realization when d = 1

Use the actual AR species of D, with the paired arrow bimodules
and mesh tensors as in [the simultaneous reflection proof](2026-12-16-130743-simultaneous-reflection-of-defects-over-the-residue-division-rings.md#2-reflection-with-bimodules).
At p_a use the division ring of a and regular rank-one arrow
bimodules, identifying this ring with that at σa by the AR
identification. When that original middle is empty, use the
identification from the equivalences of the triangulated
category. Add the corresponding tensor to the old mesh tensor.
This gives perfect pairings again, with the new summand paired
only with itself. Take the graded tensor category on the extended
species modulo these mesh relations, with finite path sums. Use
its additive hull and denote it by M⁺. At this point paths may
have arbitrarily large degree.

Killing the p_a by their identities recovers gr D. Indeed this
leaves precisely the original mesh presentation by
[Iyama, *τ-Categories I*](https://doi.org/10.1007/s10468-005-0968-5),
Theorems 5.2 and 9.2 with 9.2.1
(text, lines 1017–1052 and 1722–1803).
The empty-mesh relations there are zero. The degreewise mesh
identification suffices since the stable radical is nilpotent.

Every vertex of M⁺ receives a nonzero path class from a new
vertex, and maps nontrivially into some new vertex. For example
there is a nonzero map from σA to any stable label, since the
detection conditions for d = 1 are invariant under the equivalence
σ. Take a nonzero graded class and lift it to M⁺. Prepending
p_a → σa preserves nonvanishing. This arrow is the only outgoing
arrow up to the regular bimodule at p_a and no relation starts
there. All relations in paths starting at p_a are therefore
relations in the suffix. The dual proof uses the maps into A
and the unique incoming arrow of p_a.

We give the strictness argument to avoid assuming in advance that
M⁺ is finite. For each vertex x the outgoing arrows and their
paired arrows give x → B_x → Z_x, with Z_x = σx at stable x,
zero at the new vertices. The second map is a weak cokernel of
the first. Indeed modulo relations in the suffix, the only
remaining relations start at x and are generated by the mesh
there. With division rings, take a left basis of each outgoing
bimodule over its target and the corresponding dual basis into
σx. Decomposition by first arrow gives this presentation, since
the relation bimodule has rank one over the end division ring.
Dually the first map is a weak kernel. These are statements in
each degree. Multiplication has no relations in degree one.

Evaluate maps on paths from the new vertices and call the resulting
covariant functor F. It detects each vertex. The second map
B_x → Z_x is onto on F by last-arrow factorization, since Z_x
has no new summands. We recall the [ladder argument](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#3-why-4-holds)
in a form using only degree. If a matrix g : X → Y of arrows
is onto on F, factor it through X → B_X by a degree-zero matrix
B_X → Y. This matrix splits onto Y, since a complementary summand
would contradict detection. In the resulting coordinates write

    B_X = X′ ⊕ Y,         l = (b,g)ᵗ,         p = (g′,h).

Here l,p are the two mesh maps on X. The new arrow matrix g′ is
onto on F, since g′b+hg = 0 and p,g are onto there. If fg = 0
for a homogeneous f, weak cokernel exactness factors (0,f) through
p. Thus f = f′h with f′g′ = 0 and f′ of degree one less. Repetition
gives zero. This proves epicity, including for sums of homogeneous
maps by taking degrees. Apply it to B_x → Z_x. Dually use the
maps into the new vertices to prove monicity of the first map.
The same proof applies to the sink and source at a new vertex
with the missing term zero, or directly use the absence of the
corresponding relation.

The Hilbert series of M⁺ is now exactly (K⁺)⁻¹ by the degreewise
exact sink presentations. By §2 it is polynomial. The positive
degree ideal is consequently nilpotent, the degree-one arrows
are the irreducibles, and the graded category is a finite strict
τ-category. Idempotents split in the additive hull since they
are conjugate to their degree-zero parts by nilpotence.

Its two boundaries are exactly the p_a. Every last layer out of
a projective ends at an injective by monicity of the other sources.
Thus (1) gives d_{p_a}=m for every a. Their sum is m |A| = 2|V|
by the configuration theorem. The [one-sided abelian criterion](2026-12-16-142706-a-radical-length-criterion-for-a-finite-strict-tau-category-to-be-abelian.md)
makes M⁺ a module category, selfinjective since its two boundaries
agree. Using the sum of the p_a as projective generator realizes
it over the original Artinian base. Its stable quotient is gr D
as shown above. Its radical grading is the path grading since
the category is generated in degree one over the vertex rings.
This proves the remaining assertions.

## Canonical implications

The complete exceptional basis of a configuration makes the
extended mesh unimodular. A single signed reciprocity holds in all
degrees. In degree one the same matrix and the equality test for
strict categories reconstruct a selfinjective module category,
without the classification of configurations.
