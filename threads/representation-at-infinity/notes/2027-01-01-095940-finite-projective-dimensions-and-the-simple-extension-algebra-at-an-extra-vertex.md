# The finite projective dimensions and the simple extension algebra at an extra vertex

Date: 2027-01-01T09:59:40+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Let S be a finite-dimensional symmetric algebra over a field k.
Let M be a nonprojective indecomposable left S-module with
**stable** endomorphism ring k. Use

    V = S ⊕ M,               A = End_S(V)ᵒᵖ,
    t = inf { i>0 | Ext_S^i(M,M) ≠ 0 },           d = t+1

with infinity allowed. Denote by e the old idempotent for S,
by f the new idempotent for M and by L the new simple. Thus
A/AeA=k. We use left modules and denote k-duality by D.

**Theorem 1.** On both sides of A,

    domdim A = findim A = Findim A = d,
    inf { i>0 | Ext_A^i(DA,A) ≠ 0 } = t.                                (1)

Here findim and Findim use finite modules and arbitrary modules,
respectively. The algebra is never self-injective. There is
the following full list of the indecomposable modules of
finite projective dimension.

* All old indecomposable projectives.
* Exactly one for each finite step-two interval

      [a,a+2,…,b],             0 ≤ a ≤ b ≤ d.                           (2)

  For that module N the dimensions dim Ext_A^i(N,L) are one
  on the interval and zero elsewhere. Its projective dimension
  is b.

Even among arbitrary modules every module of finite projective
dimension is a direct sum of finite ones on the list, necessarily
with b bounded. The number of new indecomposables through
projective dimension n≤d is floor((n+2)²/4). The finite modules
of finite projective dimension are contravariantly finite in
the category of finite modules if and only if d is finite.

For the next calculation let G be any finite-dimensional algebra,
take S to be its symmetric trivial extension G⋉DG, and let M be
an ordinary G-module with

    End_G(M)=k,                 RHom_G(M,G)=0.                          (3)

Use inflation to S. There is a symmetric algebra E with old
corner S, one new scalar simple L, and

    E/soc(Ef) = A.

**Theorem 2.** Write W for the graded vector space with component
Ext_G^i(M,M) in degree i+2 for each i>0, and zero in every
other degree. Then as ordinary graded associative algebras

    Ext_E^*(L,L) ≅ T_k(W),             Ext_A^*(L,L) ≅ T_k(k₂ ⊕ W),     (4)

where k₂ is one generator of degree two. Thus adding the
vertex and then killing the new projective socle has the
particularly simple effect of adding a free degree-two
generator.

The calculations are intended for the decision problems on
one fixed symmetric algebra and its enlargements. Here is the
provenance of earlier ingredients and comparisons.

* The dominant dimension formula is Müller's. The little
  finitistic equality with a unique noninjective projective
  is due in broader generality to Gélinas,
  [Finitistic Dimensions of Artin Algebras with Two Simples and a Conjecture of Marczinzik](https://doi.org/10.1007/s10468-021-10046-w),
  as recorded in the [paper conjecture ledger](../../paper-conjecture-resolutions/LEDGER.md).
  For the comparison of regular extensions use also
  [the finite Tachikawa transfer, §3](../../homological-implications/notes/2026-09-18-214115-finite-tachikawa-transfer-and-doubled-first-obstruction.md),
  proved/agent. We give the arguments here.
* The [one-socle interval theorem](../../auslander-reiten-counterexample/notes/2026-12-08-165907-intervals-classify-the-finite-projective-dimension-modules-in-a-one-socle-quotient-of-a-symmetric-algebra.md)
  and [its exact range](../../auslander-reiten-counterexample/notes/2026-12-08-171037-the-first-self-extension-determines-every-perfect-module-in-a-one-socle-quotient.md)
  give the finite module classification for one-socle
  quotients of split basic symmetric algebras. Compare
  [finite resolutions in the self-orthogonal case](../../auslander-reiten-counterexample/notes/2026-12-08-171037-relative-resolutions-over-the-endomorphism-algebra-of-a-self-orthogonal-symmetric-module.md)
  and the [enlargement by formal projective factorizations](../../stable-simple-rank/notes/2026-12-12-205018-adding-simple-modules-by-formal-projective-factorizations.md),
  all proved/agent. Our direct argument uses the truncation
  of the derived quotient killing the projective-injectives.
  It treats arbitrary modules and does not require S split
  or basic.
* We use no assumption that a prescribed self-extension
  pattern occurs. Formula (4) will apply to a family where
  the degrees and multiplicities in W have a separate
  description by scalar polynomial evaluations.

## 2. Dominant and finitistic dimensions

Write H=Hom_S(V,−), so H(V) is the left regular module,
H(S)=Ae and H(M)=Q=Af. The ideal of maps M→M through
projectives is the kernel of the scalar stable quotient.
It equals the radical of End_S(M) since this ring is local.
By symmetry

    Ae ≅ D(eA)

as left modules, compatibly with the S-action. In particular
the old projectives are injective and Hom_A(L,Ae)=0. The
projective Q is not injective. Indeed an embedding of M in
an S-injective would give under H a split embedding of Q
if Q were injective. It would split before applying H by
full faithfulness on add V, making M projective.

Apply H to an injective resolution of M. The terms are all
in add(Ae), and in positive degree i the cohomology is the
module Ext_S^i(M,M) supported at f. The augmented complex
is exact before t. If t is finite the quotient of the term
in degree t by the preceding image contains that cohomology.
It follows that

    Ext_A^i(L,Q)=0       (0≤i≤t),        Ext_A^{t+1}(L,Q)≠0             (5)

for finite t, by dimension shifting, since the nonzero
cohomology module has L in its socle. For infinite t there
is vanishing in every degree. The only indecomposable
injective missing from add(Ae) is the injective envelope
of L, by duality with the right projectives. It is
nonprojective by the preceding description of projectives.
The multiplicities in a minimal injective resolution are
detected by Ext out of simples because the differentials kill
the socles. This proves the dominant dimension formula.

The minimal injective resolution of Q through its first
d projective-injective terms, or any finite initial part
in the infinite case, gives modules of all projective
dimensions up to d by taking the successive cokernels.
These are minimal projective resolutions by essentiality
in the injective resolution. In particular Q occurs just
at the final index in each. For the upper bound let t be
finite and take a minimal projective resolution of length
n>0 of a possibly infinite module. Here minimal resolutions
exist since the radical of A is nilpotent and the top has
a projective cover obtained by taking sums of the covers
of simples. Its final term has only copies of Q, since
a projective-injective summand there would split off. A
radical map from one Q into any projective induces zero
on Ext_A^d(L,−). Indeed its components to Q factor through
old projectives and the remaining targets are injective.
This also works for sums since Q is finite and Ext from L
commutes with direct sums. The first short exact sequence
starting in the final projective therefore gives nonzero
Ext_A^{d−1}(L,−) on the next cokernel, by (5). Further
dimension shifts use vanishing on projectives below d.
If n>d we obtain a submodule of a projective receiving a
nonzero map from L, impossible by (5). This proves both
finitistic equalities.

For the regular extensions take

    C = RHom_S(V,V),           A → C → C₊ → A[1]

as a triangle of left A-complexes, where the first map
identifies A with the degree-zero cohomology as a left
module. The positive cohomology is supported at f and
starts at t, or is absent. Adjunction gives

    RHom_A(DA,C) ≅ RHom_S(e DA,V) ≅ RHom_S(V,V).

Indeed H is right adjoint to e(−), and e DA=D(Ae)≅V over
S by symmetry. If t is finite, RHom_A(DA,C₊) vanishes
through t, since below t there are no terms after good
truncation and Hom_A(DA,H^t C₊)=0. For the latter use the
right-side dominant dimension formula, proved identically
by replacing S,M with Sᵒᵖ,DM and using duality. In degree
zero of a projective resolution of the left DA only old
projectives occur. This proves the last assertion in (1)
by the triangle, also when C₊=0. Duality interchanges
the two regular extension calculations.


## 3. Removing the old projectives

Here is a comparison useful for listing finite projective
dimensions. Write B for the dg algebra obtained from A by
adjoining h=ehe of degree −1, with differential ∂h=e and
no other relations on h. Put R=fBf with unit f. The words
with n+1 copies of h form the term in degree −n−1,

    Ae ⊗ S^{⊗n} ⊗ eA,                      n≥0,

with S=eAe and tensor products over k. The differential
is the two-sided bar differential ending with multiplication
into A. Thus there is a triangle of A-bimodules

    Ae ⊗ᴸ_S eA → A → B → .                                               (6)

On taking the f,f corner we get

    H⁰ R = k,        dim H⁻¹ R = 1,
    H^{−i−1} R ≅ D Ext_S^i(M,M)      (i>0).                            (7)

In fact fAe=Hom_S(M,S)≅DM and eAf=M. The source in
degree zero of the first map of (6) at that corner has
dimension dim End_S(M), and the map has cokernel the
stable endomorphisms. This gives the kernel dimension.
The other negative terms follow by Tor duality.

Let F be the functor

    F(N) = fB ⊗ᴸ_A N

to the derived category of left R-modules. On the derived
category of B the restriction to f is fully faithful. One
can see this by the counit Bf⊗ᴸ_R fX→X, an isomorphism
after applying f, with the e-component contractible on
both sides by h. Consequently for modules N,N′ of finite
projective dimension,

    Hom_R(FN,FN′[j]) ≅ Ext_A^j(N,N′)                (j>0),
    Hom_R(FN,FN′) ≅ Hom_A(N,N′) / [Add(Ae)].                           (8)

Here Hom over R means derived Hom in the indicated degree,
and Add allows arbitrary direct sums and summands. To
see (8) use adjunction to compute the left sides as maps
from N to B⊗ᴸ_A N′ over A. Tensor (6) with N′. The first
object becomes Ae⊗ᴸ_S eN′, represented in nonpositive
degrees by a complex of projective-injectives in Add(Ae).
Direct sums of the injectives are injective by the
Noetherian hypothesis. Maps from N to this complex may
be computed by ordinary Hom, since N has a bounded
projective resolution and termwise Hom into an injective
is exact. In particular they vanish in positive degrees,
and in degree zero their composites into N′ factor through
an object of Add(Ae). Every such factorization is killed
by F because Be is contractible. This proves (8).

Let R′ denote the good quotient truncation of R retaining
degrees −1,0. Explicitly, kill all terms below −1 and their
boundaries. The quotient is a dg algebra. There is a
quasi-isomorphism of dg algebras

    Λ=k[u]/(u²) → R′,                 |u|=−1,

by taking a representative for the line in (7). Write
F′ for extension of F along R→R′, identified with a
functor to the derived category of Λ by this equivalence.
On our finite filtrations by sums of free shifts one may
also see the equivalence directly. It identifies all maps
on such free sums by the quasi-isomorphism, commutation of
cohomology with sums and exactness of products over k.
Pass to finite filtrations by triangles.

We claim that (8) still holds for positive j with F′
in place of F, and in degree zero the comparison from
the quotient in (8) is full with square-zero kernel.
For this let J be the kernel of R→R′. By (7) it has
cohomology only in degrees ≤−d, or is acyclic if d=∞.
Every FN is built by a finite filtration from sums of
R[i], with 0≤i≤pd N, by applying F to a resolution and
using F(Q)=R and F(Ae)=0. For d finite, J⊗ᴸ_R FN′ has
cohomology only in degrees ≤−d. Thus maps from FN to it
in positive degrees are zero by (1). This proves the
claim except for the square-zero assertion by the triangle
for J and adjunction. In degree zero a killed map lifts
to J⊗ᴸ_R FN′. By functoriality a composite of two killed
maps lifts through J⊗ᴸ_R J⊗ᴸ_R FN″, with cohomology only
in degrees ≤−2d, so is zero. The latter bound uses
nonpositivity of R. For example resolve the factors by
successive free cells starting at the upper cohomological
bound and then in successively lower degrees. When d=∞
all the comparisons are isomorphisms.

Finally, with k the augmentation module of Λ, naturally

    H^{−i}(k ⊗ᴸ_Λ F′N) ≅ Tor_i^A(DL,N) ≅ D Ext_A^i(N,L)               (9)

for finite N. For arbitrary N the first isomorphism holds
and the dual of the Tor space computes Ext. Indeed the
right A-module complex k⊗ᴸ_R fB maps to DL by augmentation.
This is an isomorphism on cohomology at f since fBf=R,
and at e by contractibility. This proves (9).

## 4. The interval diagrams and all their realizations

A finite projective resolution of length n, allowing
arbitrary sums in each term, gives F′N as a finite sequence
of cones of sums of the shifts Λ[i] with 0≤i≤n. More
precisely, filter by the resolution terms, beginning with
the projectives in degree zero. At step i attach a sum
of Λ[i] by a degree-one map to the preceding part.
The resulting model is graded free with triangular
differential. Such maps can be represented by actual
maps on the generators because their source is free.
For a minimal resolution the resulting model is minimal,
i.e. after tensoring with k all its differentials vanish.
Indeed a scalar differential could only join consecutive
indices, in which case it is the projection of the
attaching map to the preceding term, hence the original
radical matrix on Q copies modulo the stable quotient.
All its entries are zero. This argument avoids comparing
infinite cardinalities.

Therefore the only entries are multiples of u from
index i to i−2. The ordinary linear maps of coefficients
make up two disjoint oriented chains. They are unconstrained
since u²=0. Changes of bases at their vertices give a
direct sum of intervals (2), including in arbitrary
dimensions. For example at the lowest index take bases
adapted to the finite flag of images of all composites
to it. For each basis element lift once from the highest
possible index, retaining the successive images along
that path. At each index the subspace so obtained maps
isomorphically onto its image at the lowest index, and
the kernels of mapping to that index form a complementary
subdiagram. Repeat on those kernels. Each interval is
indecomposable in the derived category. Indeed a degree-zero
chain map reduces on generators to a map of diagrams by
comparison of the u-coefficients. Boundaries reduce to
zero, endomorphisms of one interval diagram are scalar,
and the kernel of reduction has square zero.

For finite modules (8) with its degree-zero comparison
shows that F′ sends an indecomposable either to zero or
to an indecomposable, by locality of the endomorphism
ring. It reflects isomorphisms of two surviving
indecomposables. Lift an isomorphism and its inverse by
fullness and use locality again on the two composites.
A vanishing image means that the minimal resolution
has no copies of Q, so the module is in add(Ae) since
no projective-injective can occur at the end of a
positive length resolution. Formula (9) identifies each
remaining interval, with b equal to the projective
dimension.

The cokernels in §2 realize the singleton diagrams [i].
For a longer interval take an extension of the singleton
[b] by an already realized interval ending at b−2. In
the Λ-model specify the extension by attaching Λ[b]
to that last generator by u. This gives a closed
degree-one map since u²=0, with the new interval as
the middle object. The comparison in degree one in §3
realizes this by an ordinary extension of A-modules.
Its middle term has finite projective dimension.
After removing old summands there is just one surviving
indecomposable. This proves existence. Counting the
possible start and end indices gives the stated floor.

For arbitrary N of projective dimension n let X be the
sum of the finite realizations according to the diagram
of N. Then F′X≅F′N. By fullness and the square-zero
assertion this lifts to an isomorphism modulo Add(Ae).
In particular N is a summand of X plus an object of
Add(Ae), by factoring the error in the identity through
such an object. All these sums use finitely many finite
indecomposable types since n is finite. Any summand
of such a sum decomposes into the same types. Indeed
apply Hom from the finite sum of the types, identifying
its additive closure under sums and summands with the
projectives over a finite-dimensional ring. Those are
sums of the indecomposable projectives, as seen by
lifting their tops.

If d is finite, the finite-pd subcategory of finite
modules is of finite type and hence contravariantly
finite. If d is infinite there is no right approximation
to L. For any proposed one with source of projective
dimension at most n take an interval [0,2,…,b] with
b>n. Any map of this interval to the proposed source
induces zero on degree-zero generators of the diagrams,
by propagating from index b where the target is zero.
By (9) every map to L through that source is zero, but
there is a nonzero map to L by the same formula. All
arguments apply on the other side by dualizing S and M
as in §2. This proves Theorem 1.


## 5. The induced module and the symmetric enlargement

Assume (3). Then DG⊗ᴸ_G M=0 by duality. Consequently

    S ⊗ᴸ_G M ≅ M,                    Ext_S^*(M,M) ≅ Ext_G^*(M,M)

by induction and adjunction. Here the first map is the
natural action on the inflation, and the inverse on Ext
is induced by restriction, so the product is preserved.
Every map M→S has image in DG, by composition with the
projection to G and (3). Since DG acts by zero on M,
all maps M→M through projectives vanish. Thus M has the
stable endomorphisms required in Theorem 1 and is
nonprojective.

Write θ for the symmetrizing trace of S given by evaluation
on the identity of G. In the block expression

    A = ( S     M )
        ( DM    k )

identify an element φ of DM with the S-map φ̃:M→S
characterized by θφ̃=φ. Products M·DM→S are mφ=φ̃(m),
and DM·M→k is zero, since the latter represents a
factorization through the regular module. In particular

    M·DM ⊆ DG.

To obtain E replace k in the last corner by k[δ]/(δ²),
let δ kill the off-diagonal entries, and use the new
product φ m=φ(m)δ. This is the single ordinary brick
case of enlargement by formal projective factorizations.
Associativity follows from balanced evaluation and the
fact that M·DM kills both off-diagonal blocks. The trace
given by θ and taking the δ-coefficient is symmetric
and nondegenerate by the pairings on the two diagonal
corners and the ordinary evaluation between M and DM.
Thus E is symmetric. The line kδ is the socle of the
indecomposable injective Ef, and quotienting by it
gives A. This construction uses integral formulas if
G and M come from finite free integral data. Indeed
φ̃(m) in DG is the functional g↦φ(gm). This expression
also gives the multiplication table directly.

## 6. The two simple extension algebras

For either algebra take the ordinary bar resolution of
the new left simple L relative to the separable unital
subalgebra ke⊕kf. Normalize by this subalgebra, and
tensor on the left with the corresponding right simple
DL. The terms are words starting and ending at f. In
the old block the letters are S/k·1, and in the new
block the only possible normalized letter is δ for E.
In particular there is a unique decomposition of every
word into consecutive parts between successive visits
to f. Each such part is one of

    DM ⊗ (S/k·1)^{⊗i} ⊗ M         in homological degree i+2,    i≥0,
    kδ                             in degree one for E only.            (10)

The empty word is in degree zero. Products within a
part give the usual two-sided bar differential, with
the extra map DM⊗M→kδ for E. At a junction of two
parts containing no δ the only other possible
contribution is the product M·DM, which joins two
parts into one. Junctions with δ contribute zero.
This is the ordinary normalized relative bar calculation.
For clarity, before tensoring with DL the resolution
has a free left-algebra factor over ke⊕kf at the front.
Its terms are projective by semisimplicity, and exactness
follows by inserting the unit at the front in the
underlying augmented bar. Deconcatenation at the visits
to f computes the coproduct dual to Yoneda composition.
Indeed a bar cocycle ending at f lifts on longer words
by applying it to the final letters and keeping the
remaining prefix. The cocycle equation handles the terms
of the differential meeting that cut, giving the usual
comparison map to the shifted resolution.

Project every old letter S/k·1 onto G/k·1. This gives
a surjective map of dg coalgebras to the tensor coalgebra
on (10) with S replaced by G and with only the internal
differential of each part. The joining contributions
disappear because M·DM lies in DG. Filter by the number
of parts, with words of at most p parts making up step
p. On the associated graded we have tensor powers of the
single-part comparison. For the first type in (10) that
comparison is the map

    DM ⊗ᴸ_S M → DM ⊗ᴸ_G M

shifted in homological degree by two. It is an isomorphism
by the induction formula of §5. Explicitly the reverse
bar map from the inclusion G→S gives this isomorphism by
resolving M over G and inducing, and the projection is
its left inverse. The extra evaluation to kδ commutes
with the comparison, so it remains a quasi-isomorphism
with that term included. The tensor powers are over a
field and the filtration is finite in each total degree.
This proves the dg coalgebra comparison.

For A the homology of one part in degree i+2 is
D Ext_G^i(M,M), i≥0. For E the map on i=0 to kδ is
an isomorphism since its dual takes 1 to the identity
of the brick. Thus only i>0 remains there. Tensoring
and taking homology gives the tensor coalgebra on the
indicated graded spaces. All degrees are finite and the
generators have positive degree. Graded duality therefore
gives exactly the tensor algebras in (4). Reversing
the convention for deconcatenation or multiplication
gives the same free graded algebra by word reversal.
