# Endolengths occurring in infinitely many Auslander–Reiten components

Date: 2026-12-23T12:15:33+09:00
Agent: Codex
Status: proved/agent, using the first-family theorem in this repository

## Results and provenance

Let A be a representation-infinite Artin algebra. Components refer to the
ordinary Auslander–Reiten quiver, with directions forgotten for connectivity.
Write e(X) for the composition length of X over its endomorphism ring.

**Theorem.** There is a constant h such that for every n≥1 some endolength
in [n,hn] occurs among indecomposables in infinitely many different
components. In particular infinitely many endolengths do so. Over an
Artinian local base with separably closed residue field, one can find
infinitely many sequences X(j,n), n≥1, of indecomposables with one common
nonzero composition vector d at n=1 and vector nd at n. No component
meets two different sequences.

Thus [ARS C3](../QUESTIONS.md#c3-infinite-type-gives-infinitely-many-ar-quiver-components)
and C2 hold, as do [Atlas 14.29 and 14.28](../../fd-atlas-problem-resolution/QUESTIONS.md#fda23-060-infinite-type-gives-infinitely-many-ar-components).
For [AUS-049](../../auslander-questions/status/AUS-049.md), paths from
projectives put every component in contact with one of finitely many
projectives, so the algebra is representation-finite. The composites of
the paths need not be nonzero.

The component theorem itself has a prior full-scope proof claim in
[Qiyue Tang, Components of Auslander–Reiten quivers, hexagon:2612.00281v2](https://hexagonmath.org/2612.00281v2).
The record declares no human author and partial human understanding.
The version comment flags use of Can Cabrera–De-Vicente Moo–Pérez Terrazas,
Corollary 4.2. Here we use the repository's
[Artin first-family theorem](../../brauer-thrall-ii-simpler-proof/CLAIMS.md#12-brauerthrall-ii-for-artin-algebras)
with its [replacement for that step](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md#1-the-subspace-input-with-its-exact-field-hypothesis).
This input has status proved/agent. We do not use the global subspace
theorem in the component preprint.

The arithmetic argument is due to [Wen Chang and Quanyu Tang,
arXiv:2607.24466v2](https://arxiv.org/abs/2607.24466v2)
(source,
§§3–5) in the perfect-field case. The passage through small Cohen
coefficients, and following components by direct summands on restriction,
are from the Hexagon source,
especially lines 217–417, 418–955, 1199–1318 and 1320–1578. Below a
single factorization with the two almost split maps handles the edges.
An elementary high-power expansion captures the coefficients. We use a
transverse pencil of projective presentations throughout, retaining its
Jordan substitutions and keeping whole sequences apart. No priority
claim is intended. The 2026-12-23 forward lookup for the Hexagon work
was incomplete on Semantic Scholar.

## 1. Components after extending coefficients

A coefficient ring will be a field or an Artinian local ring of
characteristic pʳ with maximal ideal (p), r≥2. It is a chain ring with
ann(pᵃ)=(pʳ⁻ᵃ), and is a self-injective cogenerator by the ideal
extension criterion. For an inclusion C⊆D of coefficient rings of the
same characteristic, D is free over C. Lift a residue field basis,
span by successive correction modulo powers of p, and for independence
divide the coefficients of a finite relation by their least common
power of p and reduce modulo p. The annihilator identity justifies
this division. The field case is immediate.

Write B=D⊗_C A for A finite over C, F for induction and R for restriction.
Let Δ be an A-component containing no projective or injective. We claim
that the property

    RY has a finite indecomposable direct summand in Δ                  (1)

is constant on B-components. RY may have infinite length.

**Translation.** For a nonprojective finite indecomposable Y over B,
(1) holds for Y iff it holds for τ_B Y. To see this, take a minimal
projective presentation d:P₁→P₀ of Y. Then τ_B Y is the kernel of
ν_B d, where ν_B is tensor with Hom_D(B,D) over B. We have

    R(ν_B d) ≅ ν_A(Rd)

since Hom_D(B,D)≅D⊗_C Hom_C(A,C) by finite presentation and flatness.
Restriction preserves projectives. The Nakayama equivalence ν_A extends
to arbitrary sums of projectives and injectives. Indeed every projective
is a sum of finite indecomposable projectives, by lifting the decomposition
of its top and using nilpotence of the radical. Every injective is a sum
of finite indecomposable injectives by its essential socle and injectivity
of sums over a Noetherian ring. Maps are column-finite matrices.

If W in Δ splits off coker Rd, a minimal projective presentation of W
splits off the arrow Rd. In detail, split off the projective cover of
the cokernel in degree zero. The redundant projective in degree zero
lifts to a split summand in degree one giving an identity arrow. Split
off the projective cover of the remaining kernel in degree one. These
covers exist also for infinite modules by the top construction, and
covers respect the decomposition with W. The ν-kernel therefore contains
τ_A W as a summand. Conversely, if W in Δ splits off ker R(ν_B d), split
off its minimal injective copresentation by the dual argument with
injective envelopes. Applying the inverse Nakayama equivalence and
taking cokernels gives τ_A⁻ W as a summand of RY. Both translates stay
in Δ. This proves the equivalence.

**One edge.** Take Z→Y irreducible over B and assume W∈Δ splits off RZ.
Let q:E→Y be minimal right almost split, using rad Y→Y for projective Y.
Then Z splits off E. Fix a section i:W→RE with retraction l.
If Rq i is a section we are done. Otherwise it factors as

    Rq i = a u,       u:W→U minimal left almost split over A.

Here the target RY may be infinite. A nonsection from W remains a
nonsection in some finite submodule containing its image. Otherwise
the inclusion is pure, since every finite stage splits. It then splits
because W is finite and pure-injective. Explicitly, tensor with the
finite right dual Hom_C(W,C) and use injectivity of C and biduality
to extend the identity of W. This proves the required factorization.

If the adjoint FU→Y of a is a retraction, RY is a nonzero summand of
a sum of copies of U. It therefore has a summand in Δ. Indeed Add U
is equivalent by Hom(U,−) to projectives over the Artinian endomorphism
ring, and all indecomposable summands of U are neighbors of W.
Otherwise the adjoint factors through q, hence a=Rq b for some b.
Now i−bu factors through R ker q and

    l(i−bu) = 1 − lbu

is invertible by left almost splitness and locality of End W.
Thus W splits off R ker q. This excludes projective Y, and for the
other Y the kernel is τ_B Y. Translation gives (1) for Y.

In reverse, a projective Y cannot have (1). For Y nonprojective use the
edge τ_B Y→Z and translation. This proves the claim. In particular
different old components avoiding projectives and injectives stay
separate after induction. The restriction of any nonzero summand of
FX for indecomposable X is a sum of copies of X, by the same Add argument.

## 2. Capturing finitely many coefficients

We first work over an Artinian local base O with separably closed
residue field K. By [Cohen structure](https://stacks.math.columbia.edu/tag/032A)
there is a coefficient subring D of O of the same characteristic with
residue K. In mixed characteristic the map from the complete Cohen
discrete valuation ring has kernel (pʳ) by the characteristic.
The algebra A is finite over D by the maximal-ideal filtration of O.

Every finite subset of D lies in a coefficient subring C₀ with finitely
generated residue field E. For fields this is immediate. In characteristic
pʳ choose a p-basis of K and lifts of its elements. The monomials of
exponents <pʳ in that basis form a basis over K^{pʳ}, by iteration.
Consequently each prescribed element is a finite sum of terms

    pᵃ c^{pʳ} m,      0 ≤ a < r,

where m is a monomial in the chosen lifts and c∈D. First express the
residue this way, then correct successively modulo p² through pʳ.
Let E be generated over the prime field by the finitely many residues of
the used basis elements and coefficients c. The used basis elements
remain p-independent over Eᵖ and extend to a p-basis γ of E.
It is a separating transcendence basis. Indeed p-independence implies
algebraic independence by grouping a polynomial of minimal degree by
exponents modulo p. Also [E:Eᵖ]=p^{trdeg E} by comparison with a
rational function subfield of finite index and its Frobenius image.
Thus E is finite over the field generated by γ. Since E=Eᵖ(γ),
iteration gives separability by taking a sufficiently high power.

Lift γ, retaining the specified lifts. The subring obtained by adjoining
these to ℤ/pʳ and localizing at (p) embeds in D by algebraic independence
of residues and the p-power annihilator formula. Lift the remaining
finite separable residue extension to D by a monic polynomial and Hensel's
lemma at the selected primitive element. The resulting ring C₀ is again
a coefficient ring, embedded since a nonzero ideal would contain pʳ⁻¹.
It contains all the required terms. Indeed a lift in C₀ of the residue
of c has the same pʳ-th power as c, by the binomial theorem iterated
from congruence modulo p.

Embed C=C₀^{sh} in D along a choice of separable closure Eˢ inside K.
Finite local étale extensions lift the prescribed finite separable
residue embeddings uniquely by Hensel's lemma. Their union is the
stated coefficient ring. The same reasoning lifts residue automorphisms
over E to automorphisms of C over C₀.

## 3. A family in infinitely many distinct components

Use the first family and the transverse-pencil construction of
[BT2 Claims 5 and 12](../../brauer-thrall-ii-simpler-proof/CLAIMS.md).
We recall exactly the information used from
[the pencil proof, §§1–2](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-042355-every-multiple-of-one-endolength.md#2-a-direction-transverse-to-the-orbit).
There are fixed finite projectives and a pencil b+t w. Substituting
a lift of λ∈K plus a nilpotent Jordan block of size n gives cokernels
Y_n(λ). Outside a finite set of residues, at every lift and every n≥1
these are indecomposable, with a commuting shift of index n and
successive layers Y₁(λ). There is a nonzero polynomial g(s,t) over K
such that g(λ,μ)≠0 excludes isomorphism between fibers at those distinct
parameters, for all n. In that proof g is a full column minor of the
two-parameter square equation. Discard also the finitely many λ where
g(λ,t) vanishes identically. Thus each isomorphism class involves at
most 1+deg_t g residues for a fixed n. Only the fixed-length family over
the strict henselization is required as input to that construction, and
O here is already strictly henselian.

Apply §2 to a finite table of coefficients for A, its unit and the pencil
over D. Indeed A is a sum of cyclic D-modules. Its multiplication table,
the two idempotent matrices specifying projective summands of free modules
and the entries of the two maps involve finitely many such coefficients.
All relations descend, since tensoring up is faithfully flat. Denote the
resulting smaller algebras by A₀ over C₀ and A_s over C. For parameters
lifted in C, the presentations make sense over A_s. Their cokernels
are indecomposable there by faithful flatness, and the same collision
bound holds since isomorphisms extend to A.

The ordinary quiver over A_s has uniformly bounded degree. To recall
the estimate of Chang–Tang, use C-length. A projective cover has length
at most a fixed multiple of the length of its target, by counting top
summands. Thus both terms in a minimal projective presentation have such
a bound, and ν changes length on projectives by at most a fixed factor.
This bounds the length of τ and dually τ⁻ by fixed multiples of the
original length. Hence the sum of lengths of distinct neighbors of X
is at most c times its length, using the two almost split middle terms,
or rad X and X/soc X at the respective boundaries. Each neighbor has
length at least length(X)/c by the same estimate in reverse. Degree
is therefore at most c². An automorphism fixing a vertex gives every
vertex in its component a finite orbit with all prime divisors ≤c².
Along a path, raising the automorphism to the orbit length at one
vertex permutes its neighbors, proving the assertion inductively.

Choose one anchor in every component of A_s containing a projective
or injective. There are finitely many. Include also any finitely many
parameters already chosen below. All the anchors and parameters descend
to a finite local étale stage C₁ over C₀. For the anchors use finite
presentations. Every earlier sequence, in **all** sizes, is defined
over that stage. Write L for its residue field.

Choose a prime ℓ larger than c² and the collision bound. There are
arbitrarily large such primes for which Eˢ contains elements of degree
ℓ over L. Indeed L is finite of degree d₀ over a rational function field
over its prime field. For ℓ>d₀ take a constant of degree ℓ over that
prime field, using finite fields or the Eisenstein polynomial t^ℓ−2
over ℚ. Its degree stays ℓ by the tower formula and coprimality.
The ℓ conjugates avoid the fixed finite exceptional set for sufficiently
large ℓ, since each exceptional residue algebraic over L has fixed
degree. The finite permutation group on these conjugates is transitive
and hence contains an ℓ-cycle. Lift an element inducing that cycle to
the separable Galois group and then to C fixing C₁. Lift the parameter
itself in the degree-ℓ étale extension of C₁, so its orbit has length
exactly ℓ.

Twisting modules by this automorphism fixes the anchors and all earlier
sequences. The orbit of **each** new cokernel has size ℓ, since its size
divides ℓ and cannot be one by the collision bound. Thus none of its
components contains an anchor or any member of any earlier sequence.
Repeat the construction. Section 1 keeps the sequences disjoint in
components over A. There are only finitely many possible composition
vectors at size one since the presentation target is fixed. Retain an
infinite subsequence with one vector d, and use the shift filtration.
This proves the separably closed assertion.

## 4. Back down to arbitrary Artin algebras

Choose an infinite-type block over an Artinian local O with residue k.
Let O′ be its strict henselization and B=O′⊗_O A. The ring O′ is the
filtered union of finite local étale extensions and is Artinian by the
base-changed maximal-ideal filtration, with residue kˢ. Every finite
B-module is a summand of FX for some finite A-module X. Descend its
presentation to a finite étale stage, restrict from that stage and use
the separability splitting before extending again. Every finite
indecomposable over B therefore lies above an indecomposable X over A
as a summand of FX. This X is unique by restriction, since O′ is free
over O by lifting a residue basis and using flatness and the nilpotent
maximal ideal. In particular B still has infinite type.

Only finitely many upstairs components can meet the modules above one
fixed downstairs component. Here are the path-lifting details. Hom
between induced finite modules commutes with flat extension. The radical
does also, since after reduction by the old radical the semisimple
endomorphism algebra stays semisimple under separable residue extension.
Apply this to endomorphisms of the sum of any finite pair. The square
of the radical commutes too, since every intermediate B-module is a
summand of an induced one. Thus for an arrow X→X′,

    Irr_B(FX,FX′) ≅ kˢ ⊗_k Irr_A(X,X′).

Every indecomposable summand of FX has a neighbor over X′. The nonzero
right vector space over End(X)/rad on the right before extension is
free, so after extension each primitive diagonal idempotent on the
source acts nontrivially. The same argument on the left lifts edges in
reverse. Fixing one vertex downstairs, paths from anywhere in its
component lift back to one of its finitely many upstairs summand types,
as asserted.

Use §3 over B. For every n infinitely many components upstairs have
vertices Y=Y_n(λ) of O′-length hn for a fixed h with a radical
endomorphism of index n (zero for n=1). Their X downstairs meet
infinitely many components. Since End_B(FX) has radical obtained by
base change, the corner End_B(Y) gives radical nilpotence index at
least n for End_A(X), so e(X)≥n by faithfulness.

For the other inequality let D_X=End_A(X)/rad. The finite semisimple
algebra kˢ⊗D_X has a matrix factor of size m and residue division ring
D_Y corresponding to Y. All factors are transitively permuted by
Gal(kˢ/k), since an invariant sum of primitive central idempotents
descends to an idempotent of D_X. Thus with t factors, FX has t types
with common multiplicity m, all of O′-length hn by twisting. Consequently

    length_O X = tm hn,           dim_k D_X = tm² dim_{kˢ} D_Y.

Dividing gives e(X)=e(Y)/m ≤ hn. Pigeonholing the finitely many integers
in [n,hn] finishes the proof. In particular one may take successive n
beyond the preceding upper bounds.
