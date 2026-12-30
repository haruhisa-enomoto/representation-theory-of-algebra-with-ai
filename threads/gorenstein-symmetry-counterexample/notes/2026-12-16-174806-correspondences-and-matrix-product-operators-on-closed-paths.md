# Correspondences of the substitution and matrix product operators on closed paths

Date: 2026-12-16T17:48:06+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be a split basic finite-dimensional directed algebra over any
field k. Let C be a finite bimodule projective on the right with
strictly positive multiplicity matrix T, and Q its right-module
dual. Use the [orbit algebra](2026-12-16-165136-a-nondegenerate-zeta-pairing-when-all-ordinary-euler-numbers-are-zero.md)
𝒟=L_A(Q), with C in weight 1 and Q in weight −1. Write E=𝒟₀,
and use P for the scalar graph algebra with D=P₀. Its edges e:i←j
are the chosen summands e_j A of e_i C. The vertex algebra is I.
No full faithfulness assumption is needed.

Consider a finite A-bimodule M with a bimodule map

    M⊗_A C → C⊗_A M.                                                   (1)

One can compose two such rules by passing C first through the
right-hand factor, then through the left. In the graph case A=I,
an invertible rule is the inverse of the structure map of a
specified conjugacy as in [Abrams–Ruiz–Tomforde](https://arxiv.org/abs/2311.02896v1),
local arxiv-source.tex lines 430–458 and 860–907. Here arbitrary
maps are allowed. We invert the substitution, divide out nilpotent
rules, and take the derived tensor over the resulting ring E.

**Theorem.** The resulting category of correspondences has a
bounded finite-length heart and a monoidal derived tensor. Its
integral Grothendieck ring K_A is isomorphic to the ring K_I
computed solely from the graph. In the notation defined below the
isomorphism is

    [M] ↦ δ⁻¹ [restriction of M],             δ=[E] in K_I,             (2)

where δ−1 is nilpotent of exponent at most the number of vertices.
The same normalization identifies an action on the one-sided
categories used in the zeta pairing. Under (2), the invertible
correspondence 𝒟₁ acts on length-m closed paths by one-step
rotation, **for every m**.

In detail, let W_m be the k-space on based closed walks of length
m≥1 in the graph and let R_m be cyclic rotation. There are unital
ring maps

    Θ_m : K_A → End_{k[R_m]} W_m.                                      (3)

They are trace formulas on finite matrices. The k-span of the
image at every individual m is the whole algebra. In characteristic
zero they jointly embed K_A, even after tensoring with k, and
allow arbitrary simultaneous values at finitely many lengths after
tensoring with k. For finite fields the exact compatibility on
traces is given in §5. Retaining determinant polynomials detects
the integral classes in **all** characteristics.

In particular the same ring acts for all the encodings of arrows
with these multiplicities. There is a direct link with the lift
problem: **every** perfect E-bimodule complex equipped with an
isomorphism to its Morita translate is an object of this category.
This includes the [partial diagonal at infinity](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md)
in the refutation. Its separate homology modules have finite length
with their translation actions. [Correction](2026-12-16-175435-forgetting-the-return-preserves-finite-length-and-a-trace-gcd-counts-the-summands.md):
the original remark here allowing infinite length after forgetting
the shift was false. The underlying E-bimodule also has finite length.

## 1. The category after inverting the substitution

Put

    S=⊕_{j∈ℤ} 𝒟_j ⊗ₖ (𝒟_{−j})ᵒᵖ,        S₀=Eᵉ,
    S^g=⊕_{j∈ℤ} P_j ⊗ₖ (P_{−j})ᵒᵖ.

Thus the ring of [the two Novikov directions](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md)
also has a module interpretation. Left S-modules are E-bimodules
Z equipped with an isomorphism

    Z ⊗_E 𝒟₁ → 𝒟₁ ⊗_E Z.                                               (4)

Indeed the action of S₁ gives an isomorphism
𝒟₁⊗_E Z⊗_E 𝒟_{−1}→Z by strong grading. Invert this and tensor
on the right with 𝒟₁. All other action maps are forced and exist
by composing (4) and its inverse. The same statement holds for
the scalar rings.

The algebra S is itself the orbit algebra formed over Aᵉ using
C⊗ₖ Qᵒᵖ. This bimodule acts on finite A-bimodules by

    M ↦ C ⊗_A M ⊗_A Q.

It is right projective with positive multiplicities T⊗T, and
Aᵉ is again directed, using the reversed order on the opposite
factor. To verify the algebra assertion use the rectangular
presentations of the weight pieces. At weight zero the finite
terms are A_s⊗A_sᵒᵖ for A_s=End_{right A}(C^{⊗s}), by duality
of projective modules. At weight j the two rectangles go from
length s to s+j and back. Inserting the dual bases is exactly
advancing s, and equal-length indices are cofinal. Composition
of matching rectangles is multiplication. This proves the
assertion with S^g the scalar graph for pairs of edges.

Use the [positive-direction length category](2026-12-16-165136-a-nondegenerate-zeta-pairing-when-all-ordinary-euler-numbers-are-zero.md#2-the-two-length-categories)
for this pair graph and base Aᵉ. Write 𝓑_A for that Serre
subcategory of S-modules. It consists of modules finitely generated
over the positive tensor algebra and is equivalent to finite pairs

    M → C ⊗_A M ⊗_A Q

modulo pairs with nilpotent iteration. By right projective duality
these are exactly (1) modulo nilpotence. In particular the category
is abelian of finite length and Hom-finite. The object L(M) has
underlying E-bimodule

    colim_s C^s ⊗_A M ⊗_A Q^s,                                         (5)

where powers denote tensor powers. The map is applied at M in
the middle. The actions at stage s are by the two A_s factors.
They agree in the colimit with the action of S₀ since the dual
basis operators between prefixes are precisely those endomorphisms.
The case M=A with unit rule gives E. Likewise C with the identity
on C⊗_A C gives 𝒟₁. The reverse rectangles give 𝒟_{−1}, using
Q⊗_A C→A→C⊗_A Q in (1). These identifications use multiplication
of weights as the isomorphisms (4).

Take 𝓑_A into the full subcategory 𝓑_A^b of D(S) with bounded
cohomology in that Serre category. This category has its inherited
bounded t-structure, hence Grothendieck group K₀(𝓑_A). Its objects
are perfect over S by the length-category theorem. The map to
K₀(per S) is zero. The group here retains information by using the
smaller category.

## 2. Tensor products and perfect complexes with a translate

Use the derived tensor over E, composing the two commutations (4).
It is a derived bifunctor on bounded objects, for instance by
bounded-above free resolutions over S, whose terms are projective
over E on both sides. Associativity and the unit E are compatible
with (4), by passing a single factor 𝒟₁ through the whole word.
To see closure in 𝓑_A^b it suffices by truncations to consider
L(M),L(N) as in (5). Their h-th Tor is given by (5) on

    Tor_h^A(M,N)

with map to C⊗_A Tor_h^A(M,N)⊗_A Q induced on homology by

    M⊗ᴸ_A N → (C⊗_A M⊗_A Q)⊗ᴸ_A (C⊗_A N⊗_A Q)
             → C⊗_A (M⊗ᴸ_A N)⊗_A Q.                                 (6)

The middle Q⊗ᴸ_A C contracts by evaluation. Indeed compute by the
two-sided bar over k at a common stage s, and take the filtered
colimit. At s cancellation Q^s⊗ᴸ_{A_s} C^s≃A gives exactly the
transport of the finite Tor group. To advance a stage one first
applies the two maps on (5), then changes the middle ring. After
cancelling the old Morita factors this last map is
Q⊗ᴸ_A C→Q⊗ᴸ_{A₁} C≃A, as in (6). On the bar resolution the
contraction is induced by evaluation, zero in positive bar degrees.
The outer C,Q tensors preserve homology by projectivity. These
maps commute with inserting and deleting common outer prefixes,
so the shift actions are those of (5). This proves closure since
A has finite global dimension. We write K_A for the resulting
Grothendieck ring. The identical computation with just one exterior
factor proves that these correspondences act by derived tensor
on the bounded positive-direction length category of 𝒟 and, on
the other side, the corresponding right-module category using
negative weights. On the latter use the inverse orientation for
the right action as in the [zeta pairing](2026-12-16-165136-a-nondegenerate-zeta-pairing-when-all-ordinary-euler-numbers-are-zero.md).

Here are details for the right-hand action. In the conventions
of the pairing a right object has a finite map Y→Y⊗_A Q and
underlying colimit Y⊗_A Q^s. Tensor with (5) at each common
stage, cancelling Q^s C^s. Formula (6) drops its first C and
the left outer variable. The result again has the specified
right return map. On left objects the other exterior Q is dropped.

Now let Z be any perfect E-bimodule complex with an isomorphism
Z≃𝒟₁⊗_E Z⊗_E 𝒟_{−1} in D(Eᵉ). It gives an object of 𝓑_A^b.
Indeed descend Z to a finite projective complex X in some A-stage
as in [the descent of partial diagonals](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md#3-descending-from-infinity).
The argument there for untruncated maps works for arbitrary
bounded degrees. Translate back by this stage index, using the
given isomorphism repeatedly. We can arrange that Z=J₀ X where
J₀ is induction in both variables to E. In these coordinates the
isomorphism is a map J₀ X→J₁ X, equivalently a map
J₁ ΓX→J₁ X, for

    ΓX=Q⊗ᴸ_A X⊗ᴸ_A C.

Descend the map and inverse at a sufficiently late stage. Replacing
X by Γ^s X and translating by s gives a chain homotopy equivalence
ΓX→X of finite projective complexes. Its adjoint is a chain map
X→C⊗_A X⊗_A Q. Use (5) on this complex. On restriction to Eᵉ the
result is Z with the given isomorphism. To check this, its stage
maps into the colimit induce the sequence

    J₀ X → J₁ X → J₂ X → ⋯

by the adjunction just used. Its colimit is (5), as one sees by
first forming (5) on restriction to a fixed A_iᵉ, then cofinally
advancing both the stage and the induction target to the same
finite index. More explicitly the terms in this double colimit
at i≤s are the transports to A_s of Γ^{s−i}X. Increasing i applies
the indicated comparison, and on i=s the maps at consecutive
diagonal indices are the adjoints above. Increasing s is extension
of scalars with its unit. The diagonal is cofinal, proving the
identification. Each map of the displayed sequence is an equivalence,
so the asserted underlying complex and translation follow. On
homology (5) holds term by term with the finite groups H_h X,
proving the claim.

## 3. Removing the coefficients

Restriction U along S^g⊂S takes 𝓑_A to 𝓑_I. This follows already
from (5) since restricting the structure maps to the vertex
algebra is the graph formula. In particular U induces an additive
isomorphism of Grothendieck groups by the [one-direction tensor
comparison](2026-12-16-165136-a-nondegenerate-zeta-pairing-when-all-ordinary-euler-numbers-are-zero.md#3-a-pairing-on-the-groups)
applied to Aᵉ. Write n for the number of vertices of A. The unit
in the scalar category is D, and

    δ=[U E]=1+[E/D],                 (δ−1)^n=0.

Indeed the scalar commutations (4) on E agree with those restricted
from the larger algebra since multiplication identifies
P₁⊗_D E and E⊗_D P₁ with 𝒟₁ by strong grading of P.
The inclusion D→E is equivariant. The last identity holds
already on modules by the [strict-chain tensor calculation](2026-12-16-164741-a-tensor-nilpotent-extension-of-the-scalar-graph-and-its-successive-quotients.md)
and flatness over D.

Apply the normalized relative bar resolution for D⊂E. Its terms,
after the outer tensors with Z,Z′, are

    U Z ⊗_D (E/D)^{⊗_D h} ⊗_D U Z′,            0≤h<n.

They compute the derived tensor over E since all D-modules are
flat, and compute its restriction with the prescribed shift
since multiplication and the unit for this bar are equivariant.
This also follows by first using free S-resolutions of Z,Z′.
Thus the formula for classes is

    [U(Z⊗ᴸ_E Z′)] = [U Z] δ⁻¹ [U Z′].                                 (7)

This proves (2) as a unital ring isomorphism, including in positive
characteristic. The same bar gives the formula with one outer
variable a left or right object from the pairing. For instance
[U(Z⊗ᴸ_E X)]=[U Z]δ⁻¹[U X] for a left object. With the normalization
δ⁻¹[U X] on left classes and [U Y] on right classes, (2)
intertwines both actions. Finally [U𝒟₁]=δ[P₁], giving the asserted
class of the translation.

## 4. The closed path matrices

In the scalar category use a finite system of spaces M_{ij} and
transition matrices

    B_{e,f}: M_{ij} → M_{i′j′}             (e:i←i′, f:j←j′).

These are the coefficients of the finite map in (5), with c_e on
the left and q_f on the right. It is a representation of the
pair quiver read in the order of appending edges. Modding out
nilpotents removes exactly the vertex simples. For based closed
words γ,η of the same length m, write

    Θ_m(M)_{γ,η}=tr(B_{e_m,f_m} ⋯ B_{e₁,f₁}),                        (8)

where γ=e₁⋯e_m, η=f₁⋯f_m. Thus for a one-vertex graph this is
the periodic matrix product operator formula, in the terminology
of [Bultinck et al.](https://arxiv.org/abs/1511.08090v2), local
AnyonsPEPS.tex lines 65–73 for background on periodic operators.
We impose no injectivity, projection or positivity condition.
In general the vertex spaces enforce admissibility of the words.

Cyclic invariance of trace gives commutation with R_m. The matrix
is additive on short exact sequences and zero for nilpotents.
The tensor formula (6) is particularly simple. The composite has
spaces ⊕_j M_{ij}⊗N_{jl}, and matrices summing B_{e,f}⊗B′_{f,g}
over the matching intermediate edges f. Taking the trace for a
closed pair of words sums over **closed** intermediate words.
This gives ordinary matrix multiplication in (8). The unit D
gives the identity, and P₁ has the edge spaces themselves with
the identity rule in (1). On an edge state h, the transition for
(e,f) requires h=e and leaves state f. Hence (8) has entry one
if f_j=e_{j+1} cyclically and zero otherwise. Take this convention
for the rotation matrix R_m.

For general A apply (8) after (2). The k-linear span for fixed m is
the full commutant: the indicator matrices of orbits of pairs of
closed walks form a basis. For a pair of least common period h|m,
use a cycle of h states, one per position, allowing just the edges
of this pair in order, all transports one. There is exactly one
allowed starting state for each distinct pair in the orbit, even
when the two individual words have smaller periods. This gives
precisely its indicator.

For detection in characteristic zero use a finite set of
pair-quiver simples different from the vertices. After extension
to an algebraic closure their composition factors for distinct
simples are disjoint and nonvertex, by the finite-dimensional
image argument in [the determinant tests](2026-12-16-165136-a-nondegenerate-zeta-pairing-when-all-ordinary-euler-numbers-are-zero.md#4-why-closed-paths-detect-integral-classes).
In the product of the absolutely simple matrix blocks the images
of positive-length paths span the full product by semisimplicity.
Nonclosed paths have zero trace. Thus the traces on closed paths
separate the corresponding characters over k, proving the
injection also after tensoring with k. For integral detection
over any field, take instead each polynomial

    det(1−z B_{e_m,f_m} ⋯ B_{e₁,f₁})

multiplicatively on classes. These separate by the same determinant
tests on the pair graph, or by dividing out a common characteristic
power in any proposed relation over the algebraic closure and
taking traces.

## 5. Prescribing finitely many operators

For k infinite, take finitely many lengths. The operators can be
prescribed arbitrarily in the indicated commutants after k-linear
extension. Indeed fix a primitive cyclic word of pairs of length h.
For each repetition count b considered, the corresponding orbit
entry of (8) on the h-state cycle with one transport scaled by c
is c^b. All other primitive words have zero entries. The functions
c↦c^b for distinct positive b are linearly independent on k.

For k finite of order q the exact extra conditions on the k-linear
span are equality of the values on each based pair and its q-fold
repeat, and their iterates, whenever the lengths are considered.
Necessity follows from tr(H^q)=tr(H) over this field. For sufficiency,
for each primitive orbit again treat its repetition counts b
separately. One may include all smaller counts too by first
extending the data compatibly. Let p be the characteristic, q=p^f.
Work in increasing order of the prime-to-p part a of b. Use the
cycle wound a times, scaling its last arrow by c. On counts b its
trace is zero unless a|b, and is then a c^{b/a}. It has no effect
on smaller prime-to-p parts. For the current a it remains to
prescribe the values on a p^s for 0≤s<f, subject only to which
lengths are included. The functions c↦c^{p^s} for these indices
are independent over k by their degrees <q. The other values are
forced by the q-repeat condition. This proves sufficiency.

For the five-level graph the words in these formulas are the
periodic rectangle codes of [the torus cut at its marked points](2026-12-16-122322-a-punctured-torus-for-the-entire-multiplicity-matrix.md),
with the boundary multiplicities there. In particular it is the
based codes, including distinct boundary codes, which carry these
operators.
