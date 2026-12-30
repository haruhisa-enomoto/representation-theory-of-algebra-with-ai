# Integer traces for a contraction with perfect cone in all characteristics

Date: 2026-12-27T12:01:59+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.

/root suggested
combining the powered trace with the shifted unit and seeking an
Euler balance in low degrees via the Tate comparison. The argument
below uses topological Hochschild homology for that Euler balance.

Let k be a field, A a finite-dimensional split k-algebra, M a finite
bimodule projective separately on both sides, and ε:M→A a bimodule
map. Products of bimodules use A.

**Theorem.** If either ε M or M ε from M² to M has perfect cone
over Aᵉ, the integer matrices of M⊗_A− on projectives and composition
classes have equal characteristic polynomials. It suffices that a
sufficiently high syzygy of the specified contraction be invertible
modulo maps through projective bimodules.

The characteristic-zero case is already in Cone below. In positive
characteristic the extra step is to prove an integer Euler balance
for the two transfers on reduced Hochschild homology. The main
ingredient is a fact about a bounded summand of relative THH. On
periodic homology its cyclotomic Frobenius is rationally invertible
by the Tate comparison, yet its iterates become divisible by
p^{c p^r} for some c>0 by the radical filtration. Hence its rational
periodic homology vanishes. This uses neither convergence of the
conjugate spectral sequence nor general nil-invariance of rational TP.

## Inputs and reduction to a shifted unit

Use the following notes.

* Partial = [2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md),
  by /root/winding, for cyclicity, the two partial traces and their
  formulas on chains.
* Cone = [2026-12-27-112442-the-perfect-cone-trace-theorem.md](2026-12-27-112442-the-perfect-cone-trace-theorem.md),
  by /root/winding, through its equation (4), for the shifted unit and
  dimension shifting.
* Tate = [2026-12-27-112958-removing-the-characteristic-bound-by-tate-comparison.md](2026-12-27-112958-removing-the-characteristic-bound-by-tate-comparison.md),
  by /root/winding, for the elementary complexes O, maps on them and
  homotopies.
* Powers = [2026-12-27-113845-powered-traces-by-cyclic-repetition.md](2026-12-27-113845-powered-traces-by-cyclic-repetition.md),
  by /root/hom, for the power trace t_n and its stable invariance.
* The coordinate identification on HH₀ modulo the radical is in
  [2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md](2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md)
  by /root.

Assume characteristic p>0. As in Powers we may suppose k finite.
Indeed, fix presentations and a syzygy order witnessing the stable
invertibility, including the inverse and the factorizations of its
errors through finite free bimodules. Use finite matrices for all
products and kernels in those presentations, including bases and
splittings as vector spaces. Include the projectivity splittings
on both sides, a nilpotent ideal and split matrix quotient, lifted
primitive idempotents and decompositions into principal projectives
of M e and e M. This is finite algebraic data, expressible by
finitely many equalities after choosing bases and inverse matrices.
Reduction of a finitely generated prime-field subalgebra of k
containing all entries modulo a maximal ideal preserves these
identities and the two integer matrices. The residue field is finite.

By Cone we can take an even order m, a unit resolution beginning
0→J→P→A→0 with P projective as a bimodule, and Z=J^m. For every
bimodule B projective on both sides let u_B:BZ→ZB be the crossing
obtained by comparing the resolutions on the two sides. Up to
projective bimodules it is invertible with inverse represented by
the reversed comparisons. Cone gives a summand N of ZM with an
actual map η:N→Z such that

    η N = u_N (N η) : N² → ZN                                  (1)

is an isomorphism modulo maps through projective bimodules. The
integer trace discrepancy of M equals that of N. This reduction
uses just one contraction. It suffices to prove trace equality
since all tensor powers M^b have the same hypothesis using ε^b.
For instance the first contraction of M^b is a composite of maps
ε M with extra right factors. Applying Z preserves that description
and tensoring with the right factors preserves stable invertibility.
If using the other contraction, reverse sides. Equality of traces
of all powers over the integers yields equality of the characteristic
polynomials, since the two matrices have the same size.

Write L and R' for the two transfers of N on HH_j(A/k). Reduced
homology H̃_j means the entire group for j>0 and the kernel of
HH₀(A/k)→HH₀(S/k) for j=0, where S=A/rad A. The transfers preserve
these groups. Both are idempotent on them. Indeed projective
bimodules act by zero there, by Partial in positive degrees and
the calculation with exterior projectives in Powers in degree zero.
The transfers compose under tensor products and are additive in
short exact sequences of bimodules projective on both sides. One
can see additivity directly by using a left splitting for L and
a right splitting for R'. The two matrix formulas are then block
triangular and a cyclic index path cannot cross strictly between
blocks. The iterated presentation of ZN shows that its transfer
equals that of N on reduced homology since m is even. Now apply (1).
In particular

    d=L−R' on H̃_*,       d²=0 for j>m,                          (2)

where the second assertion is Cone, equation (4). On each H̃_j
the endomorphism d² commutes with L and R' by idempotence.

## The powered Euler identity

For n=p^r with r a positive multiple of [k:𝔽_p], take t_n of
Powers, the trace of the n-th power of an arbitrary matrix lift,
with values in its coefficient ring of characteristic p^{r+1}.
For f:NY→YN replace the λ_j in Cone by

    t_n(T_N(f) on HH_j(A,Y)) − t_n(τ_n(f) on HH_j(A,N^n Y)),

where τ_n applies f to the final NY and rotates the output N to
the front, using cyclicity on homology. These differences are
invariant under changing f modulo projective bimodule maps.
For j=0 this is precisely Powers. In higher degrees both operators
are unchanged separately, since the corrections factor through
homology with a projective factor as in Partial. Rectangular
cyclicity holds for t_n in both terms, the second with the map
on N^n Y induced by a coefficient map on Y.

Thus the equality of λ_j for (Z,u_N) and (N,1) in Cone holds
for these powered differences too, using (1). At (N,1) the
first endomorphism is the identity by Partial, and the second is
rotation on HH_j(A,N^{n+1}). By reversal its opposite is inverse
rotation, including the Koszul signs on projective resolutions.
The rotations of order dividing n+1 are semisimple, and the n-th
power is inverse and preserves the eigenvalue multiset since n is
a power of |k|. The two rotations are therefore similar over k.
At (A,1_N) the rotations on HH_j(A,N^n) in the two orientations
are unipotent since their orders divide n, and their t_n values
also agree.

Dimension shifting in Cone applies unchanged. The second term
now uses the long exact sequences with the factor N^n on the
left, and the maps commute with connecting maps by functoriality
of rotation. At a projective middle coefficient the powered
difference is zero in every degree by stable invariance. The
long exact sequence calculation uses only additivity on invariant
subspaces and quotients, which holds for t_n. Hence

    Σ_{j=0}^m (−1)^j (t_n(L_j)−t_n(R'_j)) = 0.                  (3)

Here the subscript denotes the full HH_j(A/k).

On H̃_j either t_n is just the integer rank reduced into the
coefficient ring, by idempotence. The needed Euler identity is

    Σ_{j=0}^m (−1)^j (rk L|H̃_j − rk R'|H̃_j) = 0  in ℤ.          (4)

Let H^× be the degreewise invertible Fitting summand of d on H̃.
Both transfers preserve this summand and its complement by (2).
On the complement their ranks coincide in each degree. Indeed
if an element of im L lies in ker R', then d acts as identity on
it, and the other intersection similarly has eigenvalue −1.
Thus for (4) it will suffice to prove

    χ(L H^×)=χ(R' H^×)=0.                                      (5)

In fact H^× is supported in 0,…,m. We prove (5) over 𝔽_p, which
multiplies dimensions by [k:𝔽_p]. Since k/𝔽_p is separable,
HH_j(A/𝔽_p) identifies with HH_j(A/k) by the natural map of
bar complexes. Indeed the k-relative bar is a projective
resolution also over A⊗_{𝔽_p}Aᵒᵖ, since A⊗ₖA is a summand of
A⊗_{𝔽_p}A. The identifications respect the matrix formulas.

## Tate comparison with the shifted unit

Work over F=𝔽_p from now through the proof of (5). The projective
bimodules and stable equalities used above remain valid over F by
separability. Recall the comparison of Tate. For a bimodule X let

    W_j(X)=(X⊗_F A^{⊗_F j})^{⊗_F p}.

Use the simultaneous Hochschild faces including multiplication
across neighboring slots and rotate the p slots by C_p. Let O(X)
denote homology of the quotient of the product Tate total by the
direct sum Tate total, as in Tate. The square of the difference of
the two matrix transfers of N on the entire p-slot string kills
O(A). Here are the details extending Tate to our shifted unit.

For an exact sequence 0→X'→B→X→0 filter W(B) by the number of
slots in X'. Every intermediate graded piece is a sum of complexes
induced from the trivial subgroup, since the mixed patterns form
free C_p-orbits. Such pieces have zero O by the vertical contraction
in Tate. Both totals and their quotient preserve short exact
sequences of complexes, so W(B)/W(X')→W(X) induces an isomorphism
on O. In particular if B is projective as a bimodule, O(B)=0
and the connecting maps identify O(X) with O(X') up to a degree
shift.

These connecting maps are natural for the partial traces T_p(f)
of Tate with a compatible map f:N(−)→(−)N on short exact sequences.
Indeed coevaluation, the map using f, rotation and evaluation in
the displayed slot formula there preserve the slot filtration.
For a slot lying in X' the corresponding output coefficient still
lies in X', and on all slots in X' or all quotients the operations
are just the specified endpoint maps. The reversed formulas use
the opposite algebra and inverse cyclic generator as in Tate.

Apply these shifts along the presentations of J^a for a=0,…,m−1
in Cone, with f starting at 1_N, lifted by the comparisons there.
On O(Z) the resulting operators are the partial traces of u_N and
of its inverse in the opposite orientation. Both project onto the
image of η_* from O(N). Indeed, as in the proof of equation (3)
of Cone, take g=(η N)^{-1}u_N with stable representatives.
Then η_* T_p(g)=T_p(u_N) and T_p(g) η_*=1 by (1), stable
invariance and T_p(1_{N²})=1 of Tate. The opposite side is the
same with sides reversed. The connecting identifications of O
are the same in the two calculations by naturality of reversal
in the coefficient, so the asserted square vanishing on O(A)
follows.

Choose a unital section s:S→A of q:A→S (split semisimple quotient)
and write e=1−s_*q_*. The operator

    D=e(L−R')e                                                 (6)

is interpreted on HH and on the Tate comparison by the matrix
formulas in the corresponding number of slots. It acts by d on
H̃ and by zero on the section. On O(A) it acts as the same
difference just studied, since O(S)=0 for the algebra S by
separability and the projective coefficient vanishing in Tate.
In particular D² kills the kernel and cokernel in homology of
the direct sum to product Tate comparison for W(A).

## Topological conventions

Use spectra and derived tensor products. In the remainder R denotes
THH(F), distinct from the right transfer R'. Set T=S¹,
Y=THH(A), and write F also for its Eilenberg–Mac Lane spectrum.
The cyclotomic Frobenius is a T-equivariant map

    φ:Y→Y^{tC_p}

with the residual action via T≅T/C_p. It is linear over the
corresponding map for R. Here h denotes homotopy fixed points,
t the Tate construction and a subscript h homotopy orbits.
Put TP(B)=B^{tT} for an equivariant R-module B.

We use Nikolaus and Scholze, [On topological cyclic homology](https://arxiv.org/abs/1707.01799v2),
arXiv:1707.01799v2 (NS). The line locators below refer to
references/items/arxiv/1707.01799v2/source/Cyclotomic_Spectra.tex.

* NS lines 2883–2978, 3180–3189 and 4441–4449 construct the
  Frobenius by the many-variable Tate diagonal on the cyclic bar,
  subdivision and the comparison from realization of Tate to
  Tate of realization, with the symmetric monoidal functoriality
  of THH for associative rings. In particular Y is a cyclotomic
  module over R by the central action of F.
* For bounded-below B, NS lines 1897–1932 identify
  (B^{tC_p})^{hT} with the p-completion of TP(B).
  For connective equivariant R-modules, TP is already p-complete.
  Their underlying homotopy groups are killed by p.
  Indeed the middle term of the norm triangle

      Σ B_{hT} → B^{hT} → TP(B)

  is p-complete by limits, and the first has homotopy groups
  killed by a power of p in each degree, by connectivity and
  the skeletal filtration of BT. This suffices for p-completeness
  by the Postnikov tower.
  In particular can:B^{hT}→TP(B) is an isomorphism in degrees
  i≤0 for connective B.
* NS lines 4891–4936, 4996–5025, 5088–5115 and 5158 give

      π_*R=F[u],                |u|=2,
      π_*R^{hT}=ℤ_p[u,v]/(uv−p), |v|=−2,
      π_*TP(R)=ℤ_p[v^{±1}].

  We write u also for the equivariant lift. In TP(R), can(u)=p/v
  and φ^{hT}(u) is a unit. Moreover φ:R→R^{tC_p} exhibits the
  target as R[1/u] on underlying spectra. The map R→F by
  augmentation exhibits F as R/u equivariantly as R-modules.
  Indeed the composite with u is null since π₂ F^{hT}=0, and
  the resulting cofiber map is an underlying equivalence by π_*R.

Consequently Y/u is ordinary HH(A/F) equivariantly. To see this,
in cyclic degree j use the module (HA)^{∧(j+1)} over F^{∧(j+1)}
where ∧ uses the sphere. Base change along the multiplication to F
gives the Eilenberg–Mac Lane spectrum of A^{⊗_F(j+1)}, since A is
free over F. Realization commutes with the relative tensor product
of such diagrams, by its bar formula and the fact that geometric
realization commutes with finite tensor products. This proves the
claim and also proves finiteness of π_j Y inductively from the
cofiber sequence for u and connectivity.

## Identifying precisely the comparison needed

Form the linearization

    Ψ_Y : Y⊗_{R,φ}R^{tC_p} → Y^{tC_p}.                         (7)

The source is Y[1/u] on underlying R-modules via φ. Scalar extension
along R^{tC_p}→F^{tC_p}, induced by augmentation, is faithful.
Indeed F^{tC_p} is the cofiber of multiplication by the image of
u under the canonical homotopy-fixed-point map to R^{tC_p}.
This follows by applying the exact finite-group Tate functor to
R/u. That image is zero by can(u)=p/v and π_* R^{tC_p}=F[v^{±1}],
so R^{tC_p} is a summand of this scalar extension as a module.
Likewise the scalar extension of the target in (7) identifies
with (Y/u)^{tC_p} by the cofiber formula, using the canonical
action on the Tate target.

After this extension (7) is exactly the comparison of realization
of Tate with Tate of realization on the p-fold subdivision of the
ordinary cyclic bar of A over F. To verify the source, put

    A_j=(HA)^{∧(j+1)},      F_j=F^{∧(j+1)},      B=F^{tC_p}.

The map R→B in the source is φ followed by the Tate augmentation.
In degree j it is induced by the Tate diagonal on F_j followed
by multiplication of all the F letters. The same diagonal followed
by passage to tensors over F gives a B-linear map

    A_j⊗_{F_j} B → (H W_j(A))^{tC_p}.                           (8)

It is an equivalence. Choose an F-basis of A. Pure basis words
give a free F_j-basis of A_j. The corresponding maps from the
sphere to A_j, by naturality and the unit of the Tate diagonal,
give on the right the classes of the p-fold repeats of these words.
They form a free B-basis, since all nonconstant orbits of p words
give induced summands with zero Tate construction. This argument
does not identify the map R→B with the ordinary augmentation to F.

The maps (8) are compatible with the simplicial structure by the
many-variable diagonal of NS, including the faces at the seams
of the subdivision. Realizing (8) gives the claimed source, again
by the bar formula for relative tensor products. The definition of
φ in NS gives the asserted comparison to the target, since the map
to tensors over F is induced by augmentation in every subdivided
degree.

For H W_j(A) the finite-group Tate construction uses the ordinary
two-periodic complete resolution. Realizing it levelwise gives the
direct sum total in Tate, while applying it after realization gives
the product total. More explicitly, the two halves of the complete
resolution compute homotopy orbits and homotopy fixed points and
are joined by the norm. The fixed-point half uses products in
unbounded horizontal degree, the orbit half only finite sums in
each total degree by connectivity. Realization uses direct sums
over horizontal degree. The usual horizontal degeneracy complexes
can equally be retained, since the normalization homotopy is
equivariant. Thus the comparison is the inclusion used in Tate.

We spell out why the matrix operators in (6) lift to cyclotomic
R-module maps acting on (7) as claimed. For any possibly nonunital
multiplicative F-linear map h:A→C take the unital map

    F×A → C,       (λ,x) ↦ λ(1−h(1))+h(x),

after inclusion of the second summand in
THH(F×A)≃THH(F)⊕THH(A). The equivalence induced by projections
can be checked after reducing modulo u by ordinary Hochschild
homology of a product, since a connective module equal to its
positive suspension is zero. Likewise the corner map A→Mat_t(A)
gives an equivalence, by ordinary matrix invariance on HH. For
the latter, the corner induces the Morita isomorphism. One can
compute it by applying Mat_t(−) to a bimodule projective resolution
and comparing with the bar by the corner in every letter, or
use the cyclic matrix trace as left inverse and the equality of
dimensions from Morita equivalence on bimodule resolutions.

On ordinary chains and the comparison in (8), these maps for h
use h in each letter. Indeed the nonunital inclusion of the
second factor is that inclusion on the complexes with faces,
as is seen by composing with the two projections. Working with
unnormalized chains permits these maps regardless of degeneracies.
The inverse of the corner on the comparisons is the cyclic matrix
trace over the entire string, since its composite with the corner
is identity and it commutes with faces and rotation. Thus applying
a matrix representation followed by the inverse corner gives
precisely the transfers both on HH and on the comparison. Here the
identification of maps on its two endpoints suffices, since only
kernel and cokernel on homology are used. This also covers q and s,
which are unital. In particular D is induced by a cyclotomic
R-linear endomorphism of Y, and we have proved

    D² kills ker and coker of π_* Ψ_Y.                           (9)

Indeed this holds after extension along R^{tC_p}→B by the algebraic
Tate comparison, and the map before extension is a natural module
retract of the one after it.

## The invertible summand

Take V=lim(⋯→Y→Y) with arrows D, in T-equivariant R-modules.
The natural composite

    V → Y → colim(Y→Y→⋯)

with the same arrows is an equivalence. On the finite groups π_i Y
both limits give the invertible Fitting summand, with zero lim¹
by finiteness. Thus the first map i:V→Y admits an equivariant
R-linear retraction r:Y→V. In particular V is connective, and

    π_*(V/u)=H^×.

Indeed taking the cofiber of u commutes with limits in this stable
category and we may apply the same finite-group argument on HH.
In particular V/u has no homotopy above m.

The tower defines φ_V:V→V^{tC_p} compatibly with i. The finite
group Tate construction commutes here with inverse limit. This
is immediate for homotopy fixed points. For homotopy orbits use
finite skeleta of the free contractible C_p-space, which commute
with limits by finiteness and exactness. The remaining cells have
connectivity tending uniformly to infinity on the tower, hence
also in inverse limit up to the possible loss of one degree from
lim¹. This proves the assertion by the norm triangle. The resulting
φ_V is linear over φ_R. The retraction r is only needed as an
equivariant R-module map.

The linearization Ψ_V is an equivalence. Here one must avoid
commuting localization with an infinite inverse limit. By (9)
and naturality for i, its kernel on homotopy vanishes, since D is
invertible on V and both i[1/u] and i^{tC_p} are split injections.
For surjectivity, an element of π_* V^{tC_p} maps into im π_* Ψ_Y
by (9), again by invertibility of D on V. Every preimage in
π_* Y[1/u] is a sum of an element from π_* V[1/u] and an element
killed by some power of D. Indeed it comes from one stage of the
localization tower, where π_j Y is finite. Apply a high power of D
to remove the latter component, then invert this power on V.
This proves surjectivity.

It follows that the cofiber of φ_V is bounded above on underlying
spectra. In fact it identifies there with V[1/u]/V, a filtered
colimit of the cofibers Σ^{-2a}(V/u^a) for a≥1. The object V/u^a
has a filtration by Σ^{2b}(V/u) for 0≤b<a, so these desuspended
cofibers have homotopy only in degrees ≤m−2. Taking homotopy
fixed points for T preserves this upper bound by limits.
Localizing at the equivariant u therefore kills this cofiber,
since u has positive degree. Its image under φ^{hT} acts
invertibly in TP. Thus φ_V^{hT} induces an equivalence

    (V^{hT})[1/u] ≃ TP(V).

After inverting p the relation uv=p already inverts u. Consequently
for i=0,−1 the endomorphism

    G_i = φ_V^{hT} ∘ can^{-1}  on π_i TP(V)                     (10)

is an isomorphism after inverting p. It is ℤ_p-linear since can
and φ^{hT} agree on π₀R^{hT}=ℤ_p.

## Finiteness and Euler characteristics

For V and for any T-equivariant R-module retract P of V one has

    TP(P)/p ≃ (P/u)^{tT}.                                      (11)

Indeed apply the exact T-Tate construction to multiplication by
the equivariant u and use can(u)=p/v with v a unit on TP.
Here and below /p denotes a cofiber for spectra. Both sides are
2-periodic. The right side has finite-dimensional homotopy over F
and its even minus odd dimension equals χ(π_*(P/u)). This follows
by the finite Postnikov filtration of P/u as an equivariant F-module.
Each layer is an ordinary F-space up to shift with trivial circle
action. The Tate construction of F has one copy of F in each even
degree and zero in odd degrees. Exact triangles preserve the
difference by the periodic long exact sequence.

Thus each π_i TP(P) is finitely generated over ℤ_p. Indeed TP(P)
is p-complete, its reductions modulo all p^b have finite homotopy
groups by (11) and induction, and the inverse limit has no lim¹.
Its homotopy groups are compact pro-p abelian groups with finite
quotient by p, so lifts of a basis modulo p generate. To see this,
the closed span of these finitely many lifts is compact, and the
quotient is a pro-p group divisible by p, hence zero.

In particular if TP(V)[1/p]=0 then

    χ(π_*(P/u))=0 for every such retract P.                     (12)

Indeed π_j TP(P) is then a finite p-group. Its p-torsion and
quotient by p have equal dimension. The cofiber sequence for p
shows that the two parities in (11) have equal dimension by
periodicity.

## Radical weight and divisibility

We prove TP(V)[1/p]=0. For a≥0 write I^a for the powers of the
radical of A, with I⁰=A and I^ℓ=0. Assume ℓ≥2 by enlarging it
if necessary. Let F^a Y be the realization of the cyclic subdiagram
of total radical weight at least a. Explicitly in degree j use

    colim_{b₀+⋯+b_j≥a} H I^{b₀} ∧ ⋯ ∧ H I^{b_j}

with b_i≥0 and structure maps for decreasing indices. This is
a filtered cyclic bar by multiplying weights additively and
inserting the unit in weight zero. The maps for multiplication
are the maps into the indicated power of I, using the associative
filtered algebra A with its given radical powers. The diagram is
a module over the cyclic bar of F, so F^a Y is an equivariant
R-module with an equivariant R-linear map to Y.

In a vector-space splitting into successive layers of the I powers,
each degree is a sum of smash words. A word of layer indices c_i
occurs precisely when Σ c_i≥a, since its indexing subposet then
has the initial object (c_i). This proves that F¹Y is the fiber
of THH(A)→THH(S). It also shows that F^a Y is

    (ceil(a/(ℓ−1))−1)-connective,                               (13)

since the terms vanish below that simplicial degree and all terms
are connective.

There are T-equivariant maps compatible with the Frobenius of Y

    F^a Y → (F^{pa} Y)^{tC_p}.                                 (14)

Indeed on a tuple (b_i) in the colimit above apply the many-variable
Tate diagonal to the list H I^{b_i}, then include the repeated
tuple in weight ≥pa in the subdivided bar and take the comparison
to Tate of realization. The repeated tuples are C_p-invariant
and functorial for all decreases of indices. For a cyclic structure
map the target weights are the sums over the fibers of the map
of letters, with empty fiber of weight zero. Repetition commutes
with this assignment on the subdivision, including the wrap from
one slot into the next. Thus the specified maps are compatible
with the cyclic structure by the equivariant natural transformation
of NS lines 2958–2978, 3180–3189, applied to these lists and the
filtered multiplications. Taking the colimit in the source gives
the equivariant map (14) using the same subdivision and realization
as for Y. This construction only maps into the Tate construction of
the colimit and requires no commutation of Tate with that colimit.

The map i:V→Y has zero composite with THH(q) since it factors
through D and q_*e=0. Thus it lifts through F¹Y as an equivariant
R-module map. For j=0,−1 and x∈π_j TP(V), the image of G_j^b x
under TP(i) therefore comes from π_j TP(F^{p^b}Y). To prove this
by induction, use can^{-1} in that degree for the connective
F^a Y and then apply homotopy fixed points to (14). Compatibility
with Y and with φ_V gives the induction. No compatibility of a
chosen lift through F¹Y with Frobenius is needed.

For every t≥1 the composite of equivariant R-module maps

    F^a Y → Y ⟶ V → V/u^t
             r

is null whenever

    ceil(a/(ℓ−1))−1 > m+2(t−1).                                 (15)

Indeed the last object has homotopy in degrees at most m+2(t−1)
by the filtration used above. Apply (13) and orthogonality in the
usual t-structure of modules over the connective ring spectrum R.
The whole mapping space is contractible before imposing equivariance,
and hence also after homotopy fixed points. Consequently the map
to V factors equivariantly through multiplication by u^t. On TP
this becomes multiplication by p^t times a periodicity unit.

With a=p^b we may take t=t_b growing at least c p^b for some c>0
and all sufficiently large b. Using TP(r)TP(i)=1 gives

    G_j^b π_j TP(V) ⊆ p^{t_b} π_j TP(V).

On the finite free quotient by torsion the inverse of G_j over
ℚ_p has bounded denominator p^h by (10) and finite generation.
Hence the lattice lies in p^{t_b−bh} times itself for all large b.
It must be zero. This proves TP(V)[1/p]=0 in both parities.

## Conclusion

Apply the inverse-limit retract construction used for D to the
equivariant R-module endomorphism r e L e i of V. Its reduction
modulo u acts on H^× as L, a projection there since L preserves
the Fitting decomposition of d² on reduced homology. Thus the
resulting retract P has π_*(P/u)=L H^×. Repeat with R'. By (12)
we obtain (5), and hence (4) over k.

Finally (3) and (4) leave just the difference on HH₀(S/k).
For the two integer matrices U,W of N⊗_A− on projectives and
composition classes, the corresponding transfer matrices there
are the reductions of U and Wᵗ, by the coordinate
identification cited above. We conclude

    tr U^n − tr W^n ≡ 0 mod p^{r+1}.

The left side is the integer trace discrepancy of N^n. By (1)
this equals the discrepancy of N independently of n. Indeed
N^n≃Z^{n−1}N modulo projectives by iteration, projective bimodules
have equal numerical traces, and the even syzygies preserve the
discrepancy. Taking r arbitrarily large proves the required
integer equality and finishes the theorem.
