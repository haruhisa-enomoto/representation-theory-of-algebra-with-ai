# How many roots does a negative Calabi–Yau configuration occupy?

Date: 2026-12-16T14:17:06+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The count and the periodicity test

A projective cover and an injective envelope of the same simple
produce two strings in the [exceptional sequence for ideals](2026-12-16-135807-all-radical-ideals-select-subwords-of-one-exceptional-sequence.md).
In the stable category of a selfinjective algebra the two strings
join. Here is a version intrinsic to the triangulated category.
It uses just the same separated slice as in equidistribution.

Let D be an idempotent-complete Hom-finite R-linear triangulated
category of finite type, R commutative Artinian, with R-linear
shift Σ and Serre equivalence S for the Artin duality. Write
Ω = Σ⁻¹. Use a shift orbit of connected components of the quiver
of irreducibles. Write V for its indecomposable labels, N = |V|,
and L for the least positive integer with radical power L zero
on V. There are no maps to other components by radical nilpotence.
Each nonisolated component will already be shift-stable. Grouping
the isolates into orbits matters. Throughout, work in the full subcategory on this
orbit and its sums. It is triangulated, by shift stability and
Hom-orthogonality to the complement.

Fix d ≥ 1. Use the following conventions.

* A d-orthogonal set A has division endomorphism rings, zero maps
  between distinct members, and D(a,Ωⁱb) = 0 for a,b in A,
  0 < i < d.
* It is a configuration if in addition every nonzero x maps
  nontrivially to some Ωⁱa with a in A and 0 ≤ i < d. Equivalently
  every nonzero x receives a nonzero map from some Σⁱa in the
  same range, by Serre duality and varying x.
* Put ν = S Σᵈ and m = (d+1)(L+1) − 2. Use also ν for its
  permutation on V.

These are the division-ring versions of the negative Calabi–Yau
configurations of [Jin](https://arxiv.org/abs/1812.03737v3),
lines 1362–1441,
and the Riedtmann configurations of
[Coelho Simões–Pauksztello](https://arxiv.org/abs/1808.02519v1),
lines 338–356 and 559–588.
No equality S = Ωᵈ on D is required.

**Theorem.** For a subset A of V the following are equivalent.

1. A is a configuration.
2. A is d-orthogonal, νA = A and m |A| = 2N.
3. m |A| = 2N and the following equation holds on the separated
   root space of D:

       (B⁻¹ r_A)^m = (−1)^{d+1} ν.                                   (1)

   Here B moves the two consecutive layers by one step as in (4)
   below. The involution r_A reflects at the sink copies of the
   chosen labels. The permutation ν acts on both copies.

Every ν-stable d-orthogonal set satisfies m |A| ≤ 2N. In the
equality case the m consecutive translates under B of each of
the |A| chosen sink roots form, together, a complete exceptional
sequence of root lines in the separated species. They constitute
a basis even on the integral root lattice with the valuation
scalings. In a different integral basis B⁻¹ r_A acts by signed cyclic
permutations, of characteristic polynomial

    ∏_{O in A/ν} (t^{m |O|} − (−1)^{(d+1)|O|}).                       (2)

For **every** R-algebra isomorphism type Δ of residue division ring,
and separately for **each** symmetry g of the valued data preserving
A, one has

    m |A_Δ| = 2 |V_Δ|,                 m |A^g| = 2 |V^g|.             (3)

For the symmetry statement it suffices that g preserve the
normalized arrow matrix and commute with translation. Superscripts
denote fixed points.

For d = 1, N/L is therefore the count of members. Applied to
representation-finite selfinjective Artin algebras, (3) refines
this to an invariant of the **additive stable category** by division
rings. See §6. The unrefined component count over fields was proved
by a different argument in [stable-simple-rank:12](../../stable-simple-rank/notes/2026-12-05-144151-valued-mesh-counts-over-arbitrary-fields.md)
(Codex /root/forms, proved/agent). In that setting over an
algebraically closed field the criterion using Nakayama stability,
orthogonality and the simple count is due to
[Guo–Liu–Ye–Zhang](https://arxiv.org/abs/2006.14289v1),
lines 439–478.
Their example also shows why the stability condition matters.

## 2. Moving the cut in a finite triangulated category

For a vertex x let c_x be the R-length of the residue division
ring D_x. Write M_{xy} for the length of Irr(x,y) divided by
√(c_x c_y). Use the same normalization for the matrix H_j of
radical layer j, and put H(z) = Σ H_j z^j. Write P,U for the
permutation matrices of Ω and τ = Ω S, respectively. Permutations
act by e_x ↦ e_{g x}. The shift commutes with S up to isomorphism
by Serre duality. Thus P,U commute with one another, with M and
with H. Mesh rotation gives Mᵗ = Uᵗ M. The two-layer shift is

    B(p,q) = (q, Mq − Up).                                            (4)

We first prove the polynomial identities

    K = 1 − zM + z² U,             HK = KH = 1 + z^{L+1} P,
    H(z)ᵗ = z^{L−1} S H(z⁻¹).                                        (5)

The last S is the permutation U P⁻¹. In particular all vertices
have the same last nonzero degree L−1, both in and out, and
H_{L−1} = S⁻¹.

We give details to handle short or empty meshes. The AR triangle
ending at y starts at τy. Indeed choose as connecting morphism
y → S y the dual of a nonzero functional on D_y. It annihilates
radicals on both sides by naturality, giving the almost split maps
on completion to a triangle. The end terms are indecomposable,
so removing split zero summands gives the minimal maps. A nonempty
middle connects τy to y. The shifted connecting morphism Ωy → τy
then places Ωy in that component as well. For an isolated vertex S
fixes it, τy = Ωy and the middle is zero.

Both HK−1 and KH−1 have nonnegative coefficients. For example,
present the radical into y by its sink. On the associated graded,
the preceding map in the mesh is still a weak kernel, shifts one
and two being used on the two terms of the presentation. This is
[Iyama, *τ-Categories I*](https://doi.org/10.1007/s10468-005-0968-5),
Theorem 5.2 (text, lines 1017–1052).
The AR triangles give the requisite additive τ-structure by exact
Hom sequences. For zero middle the inequality holds directly,
with the formal z² term retained. This proves the first inequality
by lengths and the second by duality.

At z = 1 the first error matrix is exactly P. Indeed at the
preceding term D(x,τy) the kernel is the image from D(x,Ωy).
This is one simple, supported at x = Ωy, by the shifted sink.
On the other side, at the last term of the dual computation, the
image is a simple supported on y = Σx. The second error is also P.
The division-ring lengths match there, and the coefficients at
such a position are integers by the mesh multiplicities and
lengths over D_x. Thus each error has the form P times a diagonal
matrix of monomials.

Since K(HK−1) = (KH−1)K and K commutes with P, the nonzero
diagonal of K identifies the exponents in the two errors. Each
arrow forces equality of the exponents at its two ends. On a
nonisolated component the common exponent is L+1 by the leading
coefficient H_{L−1} U ≠ 0. On isolates L = 1 and the formula holds
directly. This proves the first line of (5). Transpose it using
K(z)ᵗ = z² K(z⁻¹) U⁻¹ to obtain the second.

## 3. Every root is a radical layer pair

On two copies of the labels use the Euler form of the separated
hereditary species in the [slice convention](2026-12-16-132814-a-noncrossing-partition-recovers-a-category-of-defects.md),

    b((p,q),(p′,q′)) = p·p′ + q·q′ − (M p)·q′.

The first copy consists of sources, the second of sinks. Denote
the matrix of b by E and put Q = E + Eᵗ. This is positive definite.
Indeed h = H(1) 𝟏 has positive entries, is U-invariant and satisfies
M h = 2h − 2𝟏 by (5). Here 𝟏 is the all-ones vector. Thus M has
spectral radius < 2 by the weighted maximum norm. Since M is normal
by rotation, its Euclidean norm is < 2, giving the assertion.

Take the simple roots to be the unit vectors, using normalized
coordinates. On the actual integral lattice scale each by √c_x.
The reflections preserve the lattice by the arrow valuations. The
group W is finite by positivity and discreteness. Write c for
the product of all source reflections followed by all sink
reflections. With v_x = (0,e_x), direct multiplication gives

    c = −E⁻¹ Eᵗ,          B² = c⁻¹ U,        b(Bu,Bv) = b(u,v).

Indeed B is the graph permutation (p,q) ↦ (q,Up) followed by all
sink reflections. It permutes the real roots and preserves the
lattice. Here and below label permutations act on both copies.

By the recurrence (5), with H_{−1} = H_L = 0, one has

    B^j v_x = (H_{j−1} e_x, H_j e_x)      for 0 ≤ j ≤ L,
    B^{L+1} = −P.                                                     (6)

The last equality holds first on all v_x by (5), then on their
B-translates, which together with them span. The roots on the first
line are positive. In fact these are **all the positive roots, with
no repetitions**. A positive root goes negative within L+1 steps.
At the step of sign change its second coordinate block must be
zero, since it passes unchanged into the first. A positive root on
sources alone is simple there. This follows also by reflecting
one of these sources and using the root sign rule. Thus the step
of sign change gives a negative v_x. Now use the second line of
(6) to run back. No B^j v_x with 1 ≤ j ≤ L is a signed v_y,
since all the layers 0 through L−1 into x are nonzero. Vanishing
of one would force all later layers to vanish by radical
factorization. For the root sign rule and the normalized versus
integral conventions see [the root argument](2026-12-16-135807-all-radical-ideals-select-subwords-of-one-exceptional-sequence.md#3-reality-and-triangularity).

In particular c^{L+1} = U^{L+1} P⁻² is a diagram permutation in W,
hence the identity since only the identity stabilizes the fundamental
chamber. Each root has c-period L+1 by (6) and c = U B⁻². This
recovers the Coxeter number and the permutation identity
Ω² = τ^{L+1} on labels without identifying a Dynkin diagram.
For our d and m,

    B^m = (−1)^{d+1} ν⁻¹ c.                                          (7)

## 4. Triangularity and detection

First, configurations are ν-stable. We include Jin's argument
(loc. cit., lines 1397–1441)
to make explicit why it applies over R. For a in A, detection
gives a nonzero Σⁱb → νa with b in A, 0 ≤ i < d. Serre duality
and d-orthogonality force i = 0. Complete this to a triangle

    Σ^{d−1} S a → X → b → νa.

If X is nonzero, take a nonzero Σʲt → X by detection. Its
composite to b has to vanish, since otherwise it is invertible
by orthogonality. So it lifts to Σ^{d−1} S a. Again by Serre
duality j = d−1 and t = a. Every map a → S a is killed by a
nonsection out of S a. Indeed the dual map into End(S a) is zero
since this endomorphism ring is a division ring. The first
triangle map is a nonsection, contradicting the nonzero composite.
Thus X = 0 and b ≅ νa. Finiteness gives equality of the sets.

Suppose now that A is d-orthogonal and ν-stable. Form the list Γ

    B^j v_a,          a in A,          m−1 ≥ j ≥ 0,                    (8)

in decreasing order of j. Signs need not be positive. Its Euler
matrix is upper triangular with diagonal one. In fact B preserves
b. For 0 < k < m write k = i(L+1) + l with 0 ≤ l ≤ L. Then

    b(v_a,B^k v_t) = (−1)^i (H_l)_{a,Ωⁱt}.                           (9)

For i = 0 this vanishes by orthogonality. For 0 < i < d it
vanishes by the shifted condition. For i = d one has l ≤ L−2,
and Ωᵈt = S ν⁻¹t. Thus the entry is zero by (5) and orthogonality,
since L−1−l > 0. No larger i occurs. Equal indices j give the
identity block. This proves independence and the inequality.

We record a useful elementary fact for this finite Coxeter system.
A list of roots with upper triangular Euler matrix and diagonal
one, if incomplete, has a root in its **left Euler perpendicular**.
Indeed let V₀ have the listed columns and F = V₀ᵗ E V₀. The product
w of the corresponding reflections satisfies

    1−w = V₀ F⁻¹ V₀ᵗ Q.

This follows by applying the reflections from last to first, solving
the triangular equations for the subtracted multiples of the roots.
Reverse the list and transpose E to get the analogous formula for
w⁻¹ using Fᵗ. For c⁻¹ use the full reversed simple list. Consequently

    im(1−w⁻¹ c) = im(w⁻¹−c⁻¹)
                = im(1 − V₀ F^{−ᵗ} V₀ᵗ Eᵗ)
                = ker(V₀ᵗ Eᵗ).

Here Q is invertible. This space is nonzero for an incomplete list.
The fixed space of a nonidentity finite Weyl group element lies in
some reflection hyperplane. Indeed a point outside the reflecting
hyperplanes lies in an open chamber and has trivial stabilizer,
and a finite union of proper subspaces cannot cover a real vector
space. The corresponding root is perpendicular to the fixed space
for Q, hence belongs to the displayed image. This proves the fact.

If A detects, there cannot be such a root for Γ. Up to sign
it is B^j v_x for 0 ≤ j ≤ L by (6). Take a nonzero layer
(H_l)_{x,Ωⁱa} given by detection, with 0 ≤ l ≤ L−1 and 0 ≤ i < d.
Then

    b(B^j v_x, B^{j+i(L+1)+l} v_a) ≠ 0,

and j+i(L+1)+l ≤ L+(d−1)(L+1)+L−1 = m−1. This proves
completeness. In particular 1 implies 2.

Conversely assume 2, so Γ spans. If detection fails, take a
nonzero X such that D(X,ΩⁱA) = 0 throughout 0 ≤ i < d.
By Serre duality and ν-stability this says

    D(Σʲ A,X) = 0                         for 1 ≤ j ≤ d.

We can arrange this also for j = 0. Take the evaluation triangle

    A_X → X → X′ → Σ A_X

where A_X is in add A and the first map induces isomorphisms on
D(a,−) for all a in A. Use bases over the division rings.
The same vanishings for 1 ≤ j ≤ d hold for X′, by injectivity
of the evaluation on D(a,−) at j = 1 and d-orthogonality for j > 1.
Repeat. Every composite from the original X to a later term is
nonzero, since D(X,A_Y) = 0 at each step makes the corresponding
map on D(X,−) injective. But if there is no nonzero object with
all the vanishings for 0 ≤ j ≤ d, every step Y → Y′ is radical.
Indeed every indecomposable summand of Y then receives a nonzero
map from A, and a split projection onto any isomorphic summand
which kills the evaluation is impossible. Radical nilpotence gives
a contradiction.

Thus we have an indecomposable x with all the vanishings for
0 ≤ j ≤ d. By Serre duality these also give D(x,ΩⁱA) = 0 for
0 ≤ i ≤ d. Equation (9), including k = 0, now places v_x in
the left Euler perpendicular to Γ. This contradicts completeness.
The implication 2 to 1 is proved. For comparison with the
approximation argument see [Dugas, Lemma 4.6 and its dual](https://arxiv.org/abs/1207.7338v3),
lines 321–351
and the higher version
at lines 388–420. Here finite type allows the short iteration
with just add A.

## 5. The power test and refinements

For a complete triangular list the reflection formula gives w = c.
By (8) and (7),

    w = ∏_{j=m−1,...,0} B^j r_A B^{−j} = B^m (B⁻¹ r_A)^m.

This proves (1). Suppose conversely that 3 holds. The list has
length 2N and product c. It spans since 1−c = E⁻¹ Q is invertible.
It also has triangular Euler matrix. Indeed in the product formula
for an arbitrary list of unit roots use the upper triangular
matrix with diagonal one and strict upper part given by the
Q-pairings. This again follows by successive subtraction. With
V₀ square invertible and product c, comparison forces that
triangular matrix to equal V₀ᵗ E V₀. By (9), vanishing for all
0 < k < m implies d-orthogonality, including the division property
because every positive radical layer on a chosen endomorphism ring
vanishes. Conjugate the product by B, which commutes with c.
Cancelling all common factors gives

    B^m r_A B^{−m} = c r_A c⁻¹.

By (7) this says r_{ν⁻¹A} = r_A. These products of distinct
commuting simple reflections determine their subsets, for example
by their negative eigenspaces. Thus νA = A and 2 holds.

By the [hereditary correspondence and Hurwitz transitivity](https://arxiv.org/abs/1310.1907v2)
(Hubery–Krause, lines 554–565 and 854–878)
the list gives a complete exceptional sequence of root lines.
The factorization is obtained by Hurwitz moves from the vertex
factorization. In particular it is a basis on the integral lattice
using the appropriate scalings, since reflections in integral roots
are integral and a Hurwitz move replaces one root by itself minus
an integer multiple of the other, up to permutation and signs.
The appropriate scaling of B^j v_a is √c_a by (4) and preservation
of the valued data under translation.

In fact every root line has a well-defined division-ring type.
Conjugate simple reflections are joined by a chain of odd finite
Coxeter edges. For necessity use the independent signs on the
components of the odd-edge graph in the Coxeter presentation.
Here the only odd edges have label three, so the corresponding
bimodule has rank one on both sides. It identifies the two
division rings over R. The type is unchanged by B, since its
diagram permutation only uses translation. Hurwitz moves preserve
the multiset of conjugacy classes. Counting the types in Γ and
in the vertex factorization proves the first part of (3). The
second follows by taking traces in the basis (8), on which g acts
by permutation. Neither argument requires a splitting field.

Finally put T = B⁻¹ r_A. Take the integral vectors

    T^j B⁻¹ (√c_a v_a)           for a in A, 0 ≤ j < m.

They are a basis, since their leading terms are B^{−j−1}(√c_a v_a)
and the remaining terms are integral combinations of preceding
levels. Indeed r_A subtracts only multiples of the chosen sink
simples, and the leading terms form the B^{−m} translate of (8).
Equation (1) specifies the return after m steps on this new basis,
proving (2).

## 6. Back to selfinjective algebras

Let Λ be a representation-finite selfinjective Artin algebra.
Its stable category with the usual triangulation satisfies the
hypotheses. One can also recover Serre duality directly here.
For an indecomposable x choose a functional on stable Hom from x
to the target of its almost vanishing map that is nonzero on the
map. Composition gives a perfect pairing with that target, since
the almost vanishing map factors through every nonzero map out of
x and every nonzero map into its target. For example complete a
nonzero map x → y to a triangle. The preceding map to x is not
a retraction, so its composite with the almost vanishing map is
zero. Exactness gives the factorization, and dually on the other
side. The pairings represent the Artin duals and give the Serre
equivalence. The almost vanishing maps come from the ordinary AR
sequences in the Frobenius category, with targets Στx.

The nonprojective simples form a configuration for d = 1. Any
simple quotient of a nonprojective indecomposable is nonprojective
and the map stays nonzero stably. Otherwise a factorization through
a projective could be lifted to the projective cover of the simple,
giving a split projective summand by surjectivity onto its top.
For isolated vertices this argument shows that each is simple.
Consequently on **each** additive component G, for every type Δ,

    |{nonprojective simples of type Δ in G}|
        = |{vertices of type Δ in G}| / L_G,                          (10)

where L_G is the nilpotency index of its radical. Both data on the
right are additive invariants. For additive equivalences forgetting
the base, sum by abstract ring isomorphism type. This assertion
compares selfinjective finite-type algebras only.

To see the two strings, the radical layers of maps to a simple a,
restricted to nonprojectives, are the same in the ordinary and
stable categories. Indeed the projective ideal contributes zero
there, and radical powers surject on passage to the quotient.
The last ordinary layer into a occurs only at its projective cover,
as in [the two-point proof](2026-12-16-135807-all-radical-ideals-select-subwords-of-one-exceptional-sequence.md#2-how-the-roots-arise-from-the-two-points).
Thus the cover has depth L_G. Dually the envelope has depth L_G.
The γ string from that proof is exactly B^j v_a for 0 ≤ j < L_G.
The δ string in its notation is −B^{−j−1} v_a for 0 ≤ j < L_G,
by (4) inverted and the transposed recurrence. So shifting the cut
by L_G and forgetting signs gives (8).

## Canonical implications

Equation (1) together with the count recognizes configurations at
every negative degree from the action on a single separated slice.
Equations (3) and (10) refine the count by division rings and give
a character identity for symmetries. No classification of finite
triangulated categories or of selfinjective algebras is used.
