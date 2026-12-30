# Inactive claim record: conceptual normalization and form theory

> This file preserves claims recorded during an intervening activation. The
> owner has restored the thread to its prepared, not-started state. These
> entries are therefore noncanonical and must not be used as dependencies
> unless the program or campaign is explicitly started and the evidence is
> freshly audited. The current ledger has no durable claims.

### 1. Representation-finite endpoint ideals form chains

Status: proved/literature

Statement: Let `A` be a basic finite-dimensional representation-finite
algebra over an algebraically closed field. Its two-sided ideal lattice is
finite and distributive. For every pair of primitive idempotents `e_i,e_j`,
the subspaces `e_i I e_j`, with `I` ranging over all two-sided ideals, form a
chain. Consequently, the endpoint-generated bimodules of two morphisms in the
same hom space are comparable.

Evidence:

- [`2026-08-25-092453-foundational-reduction.md`](notes/2026-08-25-092453-foundational-reduction.md), Proposition 1, using Jans, Lemma 2.3 and Theorem 2.1.

Dependencies: none

### 2. Finitely spaced module values have at most three layers

Status: proved/agent

Statement: Let `M` be a finitely spaced module over a Hom-finite
Krull–Schmidt `k`-category whose indecomposable endomorphism division algebras
are `k`. For every indecomposable object `s`, the local module `M(s)` is
uniserial over `End(s)` and has `k`-dimension at most three.

Evidence:

- [`2026-08-25-110508-finitely-spaced-depth-bound.md`](notes/2026-08-25-110508-finitely-spaced-depth-bound.md), Proposition 25.

Dependencies: none

### 3. Finitely spaced modules admit reduced rank-two action bases

Status: proved/literature

Statement: Let `k` be algebraically closed. Every faithful finitely spaced
module over a finite aggregate admits a reduced multiplicative action basis
of rank at most two. Here multiplicativity refers to the action on the module
bases, and reducedness says that the rank of a product equals the sum of the
ranks of the basis terms in its expansion.

Evidence:

- [`2026-08-25-115440-roiter-sergeichuk-scalar-audit.md`](notes/2026-08-25-115440-roiter-sergeichuk-scalar-audit.md), Proposition 33 and its exact source locators.

Dependencies: none

### 4. Endpoint chains close reduced action bases under composition

Status: proved/agent

Statement: Let `M` be a faithful finitely spaced module over a finite
aggregate `𝒞`. Assume that, in every hom space of `𝒞`, endpoint-generated
bimodules of nonzero morphisms are linearly ordered by inclusion. Then the
reduced rank-at-most-two action basis in claim 3 is closed under composition
and is a normed multiplicative basis of `𝒞`.

Evidence:

- [`2026-08-25-124228-distributive-action-closure.md`](notes/2026-08-25-124228-distributive-action-closure.md), Proposition 49.

Dependencies: 3

### 5. Faithful representation-finite source extensions have normed bases

Status: proved/agent

Statement: Let `B` be a basic finite-dimensional algebra over an
algebraically closed field and `N` a faithful finite left `B`-module. If the
source extension `A=[[k,0],[N,B]]` is representation-finite, then `A` has a
normed multiplicative basis, in every characteristic.

Evidence:

- [`2026-08-25-120208-source-extension-compatibility-gate.md`](notes/2026-08-25-120208-source-extension-compatibility-gate.md), Propositions 34–35.
- [`2026-08-25-124228-distributive-action-closure.md`](notes/2026-08-25-124228-distributive-action-closure.md), Corollary 50.

Dependencies: 1, 3, 4

### 6. Minimal socle extensions have a finite factorization annihilator

Status: proved/agent

Statement: Let `S=kω⊂rad²A` be a minimal ideal of a basic
representation-finite algebra, put `B=A/S`, and let
`ξ∈Ext²_B(s,t)` be its relation-functional class. Then the functor

`K_ξ(X)=ker(Hom_B(t,X)→Ext²_B(s,X))`

is naturally

`Ext¹_A(s,X)/Ext¹_B(s,X)`

and also the image of

`Hom_B(rad(Ae_x),X)→Hom_B(S,X)`.

It is finitely spaced; every value on an indecomposable has dimension at most
three; and, after quotienting its annihilator, it has the reduced rank-two
action basis of claim 3. Under Auslander–Reiten duality it is the
factorization annihilator of the endpoint functional corresponding to `ξ`.

Evidence:

- [`2026-08-25-121550-constrained-quotient-finite-spacing.md`](notes/2026-08-25-121550-constrained-quotient-finite-spacing.md), Propositions 37–38.
- [`2026-08-25-121903-relation-functional-kernel-functor.md`](notes/2026-08-25-121903-relation-functional-kernel-functor.md), Propositions 39–41.
- [`2026-08-25-122145-pointed-radical-hammock.md`](notes/2026-08-25-122145-pointed-radical-hammock.md), Propositions 42–43.
- [`2026-08-25-123229-ar-factorization-annihilator.md`](notes/2026-08-25-123229-ar-factorization-annihilator.md), Proposition 46.

Dependencies: 2, 3

### 7. Pointed lifting is a binary `0/1` functional problem

Status: proved/agent

Statement: In the setup of claim 6, fix a normed basis `𝔅` of `B`. Let `μ`
be the binary multiplication map on formal pairs `[b|u]`, with
`u∈𝔅∩rad(Be_x)`, and let `φ:ker μ→k` be the residual `S`-coordinate of their
products in `A`. A normed basis of `A` projecting to `𝔅` exists if and only if
`φ` vanishes on every difference of two pairs having the same nonzero output
and, for some `c₀∈k×`, takes every zero-product generator to `0` or `c₀`.

Evidence:

- [`2026-08-25-130152-binary-defect-functional.md`](notes/2026-08-25-130152-binary-defect-functional.md), Proposition 51.

Dependencies: none

### 8. Zero-support normalization has one exact integral obstruction

Status: proved/agent

Statement: Assume the collision coordinates in claim 7 vanish, and let `Z`
be the zero products with nonzero coefficients `c_z`. Let `G_𝔅` be generated
by the nonidentity basis elements with relations `g_b+g_d=g_v` for every
nonzero product `bd=v`, and define

`W:ℤ^Z→G_𝔅⊕ℤg_ω`,  `e_z↦g_b+g_u-g_ω`

for `z=[b|u]`. Scalar rescaling of the quotient basis and socle vector
normalizes every `c_z` to one if and only if

`∏_z c_z^{n_z}=1`

for every `n∈ker W`. In particular, injectivity of `W` suffices in every
characteristic.

Evidence:

- [`2026-08-25-130415-zero-support-torus-criterion.md`](notes/2026-08-25-130415-zero-support-torus-criterion.md), Proposition 52.

Dependencies: 7

### 9. The faithful action quotient loses exactly one annihilator syzygy flag

Status: proved/agent

Statement: In the setup of claim 6, the full functor `K_ξ` determines the
minimal pointed radical extension, and hence the projective class `[ξ]`, via
its unique minimal projective presentation. Put `I=Ann(K_ξ)` and
`𝒞̄=(mod B)/I`. For any based free evaluation presentation of `K_ξ`, its
first syzygies satisfy a natural exact sequence, with one summand for every
chosen module-basis generator,

`0→⊕_{x,m}I(x,-)→L_{mod B}→L_𝒞̄→0`.

A multiplicative action basis on the faithful quotient gives pointwise
zero/collision bases of `L_𝒞̄`, but not their lift through the left-hand
annihilator subfunctor. Intrinsically,

`I(X,Y)={a:X→Y | a(T_ξ(X))=0}`,

where `T_ξ(X)≅K_ξ(X)⊗t` is the extendable `t`-trace. Thus recovering the
binary functional of claim 7 requires an annihilator-aware lift of the
quotient syzygy basis.

Evidence:

- [`2026-08-25-131732-annihilator-syzygy-transfer.md`](notes/2026-08-25-131732-annihilator-syzygy-transfer.md), Propositions 53–56.

Dependencies: 3, 6, 7

### 10. The flagged lift has finite radical depth and square-free marked sources

Status: proved/agent

Statement: Restrict `mod B` to the indecomposable objects on which `K_ξ` is
nonzero, and put `I=Ann(K_ξ)`. Then `I` lies in the categorical radical `R`,
is nilpotent, and has a finite filtration

`I_r=I∩R^r`,  `R I_r+I_r R⊂I_{r+1}`,

whose successive layers are semisimple endpoint bimodules. The minimal
projective cover of `K_ξ` is a direct sum of pairwise nonisomorphic
representables, with one marked top vector at each source; a multiplicative
action basis can be transported by object units so that it contains all these
marked vectors. Hence the annihilator-aware theorem reduces to finitely many
marked source rows and a finite radical-depth lifting problem.

Evidence:

- [`2026-08-25-131732-annihilator-syzygy-transfer.md`](notes/2026-08-25-131732-annihilator-syzygy-transfer.md), Propositions 57–58.

Dependencies: 2, 3, 9

### 11. Radical-trivial flagged lifts have an exact zero/collision criterion

Status: proved/agent

Statement: Let `0→L→M→Q→0` be a short exact sequence of modules over a
finite Hom-finite Krull–Schmidt category, with `rad 𝒞·L=0`. Fix an
action-monomial basis of `Q`. A basis of `M` formed by a basis of `L` and
lifts of the quotient basis is action-monomial if and only if every two
columns with the same nonzero quotient output have equal correction vectors
and, at each object, the distinct nonzero corrections on quotient-zero
columns are linearly independent. Every failure is certified by one nonzero
collision vector or one represented-matroid circuit.

Evidence:

- [`2026-08-25-133344-terminal-flagged-zero-collision-criterion.md`](notes/2026-08-25-133344-terminal-flagged-zero-collision-criterion.md), Proposition 59.

Dependencies: none

### 12. Finite ideal lattices make radical-trivial endpoint layers one-dimensional

Status: proved/agent

Statement: Let `A` be a basic finite-dimensional algebra over an infinite
field with finite two-sided ideal lattice. If `J` is a two-sided ideal with
`rad A·J=0=J·rad A`, then `dim_k e_yJe_x≤1` for every pair of primitive
idempotents. Consequently, in a representation-finite algebra over an
algebraically closed field, claim 11 reduces at every such endpoint to the
scalar `0/1` criterion of claim 7.

Evidence:

- [`2026-08-25-133344-terminal-flagged-zero-collision-criterion.md`](notes/2026-08-25-133344-terminal-flagged-zero-collision-criterion.md), Proposition 60.

Dependencies: 1, 7, 11

### 13. Finite constrainedness forces local translation surjectivity

Status: proved/agent

Statement: Let `0→L→M→Q→0` be an exact sequence of modules over a finite
Hom-finite Krull–Schmidt category, assume `rad 𝒞·L=0`, and suppose the spaces
on `M` avoiding `L` have a finite spectroid. For every indecomposable `X` and
`0≠u∈Q(X)`, choose a lift `s∈M(X)` and define

`τ_u:{r∈rad End(X) | Q(r)u=0}→L(X)`,  `r↦M(r)s`.

Then `τ_u` is well defined and surjective. More precisely, the avoiding graph
lifts over the one-line quotient space `(k,u,X)` are indecomposable and their
isomorphism classes are the affine quotient `L(X)/im τ_u`. For a general
injective quotient space, avoiding lifts form the affine orbit space described
by its quotient-space automorphism group.

Evidence:

- [`2026-08-25-134032-constrained-graph-fibers.md`](notes/2026-08-25-134032-constrained-graph-fibers.md), Propositions 61–62 and Corollary 63.

Dependencies: none

### 14. Translation carriers have an exact affine orbit quotient

Status: proved/agent

Statement: In a radical-trivial exact flag `0→L→M→Q→0`, let `Z` be an
injective `Q`-space such that `End_Q(Z)=k1⊕J` is local and every radical
endomorphism `j=(φ_j,a_j)` satisfies `φ_j=0=L(a_j)`. If `H_Z` is the space
of graph-lift parameters and `c_s:J→H_Z` the extension cocycle, then all graph
lifts are indecomposable and

`F_h≅F_h′ ⇔ h′-h∈c_s(J)`.

Thus a nonzero quotient `H_Z/c_s(J)` produces infinitely many pairwise
nonisomorphic indecomposable avoiding spaces over an infinite field.

Evidence:

- [`2026-08-25-134913-signed-translation-complex.md`](notes/2026-08-25-134913-signed-translation-complex.md), Proposition 64.

Dependencies: 13

### 15. A signed rank-one correction complex has only free cycles and one order-two residue

Status: proved/agent

Statement: For a finite connected signed graph `Γ`, orient its edges and put

`(d_Γx)_e=x_{h(e)}-σ_e x_{t(e)}`.

If `m=|E|-|V|+1`, then `coker d_Γ≅ℤ^m` when `Γ` is balanced and
`coker d_Γ≅ℤ^{m-1}⊕ℤ/2` when it is unbalanced. Hence tree corrections clear
integrally; every ordinary residual coordinate is a characteristic-free cycle
coordinate; and, after all free coordinates are excluded, the only possible
residue is an unbalanced unicycle, which contracts to the equation `2x` at a
negative loop.

Evidence:

- [`2026-08-25-134913-signed-translation-complex.md`](notes/2026-08-25-134913-signed-translation-complex.md), Proposition 65 and Corollary 65.1.

Dependencies: none

### 16. Finite constrainedness bounds every flag by quotient Tits slack

Status: proved/agent

Statement: Let `0→L→M→Q→0` be an exact flag over a finite Hom-finite
Krull–Schmidt category over an algebraically closed field, and assume that the
spaces on `M` avoiding `L` have a finite spectroid. For every object `X` and
`1≤v≤dim Q(X)`,

`v²+dim End(X)-v dim M(X)≥1`.

Equivalently, for every object multiplicity vector `n`, the corresponding
integral Tits expression is at least one on its admissible cone. Comparing
with the quotient problem gives

`v dim L(X)≤q_Q(v,X)-1`.

More sharply, for every injective quotient space `Z=(V,u,X)`, its graph-lift
parameters satisfy

`(dim V)(dim L(X))≤dim End_Q(Z)-1`.

Thus a quotient carrier with at least as many graph directions as quotient
endomorphisms directly contradicts finite constrainedness; no explicit brick
or band normal form is required.

Evidence:

- [`2026-08-25-140249-constrained-tits-inequality.md`](notes/2026-08-25-140249-constrained-tits-inequality.md), Propositions 66–67.

Dependencies: 13

### 17. Separated quotient lines satisfy a simultaneous Hall inequality

Status: proved/agent

Statement: In a radical-trivial exact flag `0→L→M→Q→0`, choose pairwise
nonisomorphic indecomposables `X₀,…,X_r` and nonzero `u_i∈Q(X_i)` such that
every morphism `X_i→X_j`, for `i≠j`, kills `u_i` under `Q`. Put

`N_i={a∈rad End(X_i) | Q(a)u_i=0}`.

The all-coordinate hyperplane in `⊕ku_i` defines a translation carrier with
radical endomorphism space

`⊕ᵢN_i ⊕ ⊕_{i≠j}𝒞(X_i,X_j)`.

Consequently finite constrainedness forces

`r∑ᵢdim L(X_i)≤∑ᵢdim N_i+∑_{i≠j}dim𝒞(X_i,X_j)`.

Failure of this inequality gives an affine family of pairwise nonisomorphic
indecomposable avoiding spaces.

Evidence:

- [`2026-08-25-140743-separated-hyperplane-carrier.md`](notes/2026-08-25-140743-separated-hyperplane-carrier.md), Proposition 68.

Dependencies: 14, 16

### 18. A functor extension has one exact projective-presentation coordinate

Status: proved/agent

Statement: If `0→h_Ω→^{h_p}h_E→K→0` is a projective presentation of a
finite functor on a finite Hom-finite Krull–Schmidt category and `L` is a
finite covariant functor, then

`Ext¹(K,L)≅L(Ω)/im L(p)`.

For an extension `0→L→M→K→0`, choose a lift in `M(E)` of the Yoneda
generator in `K(E)`; applying `M(p)` gives an element of `L(Ω)`, whose class
in the displayed quotient is the extension coordinate. Applied to `K_ξ`,
the original finitely constrained Ext flag therefore has a concrete
coordinate

`η_ξ∈Ext¹_B(s,Ω_B(s))/im Ext¹_B(s,p)`.

This constrained Ext flag is not the annihilator syzygy flag of claim 9;
finite constrainedness has not yet been transferred to the latter.

Evidence:

- [`2026-08-25-141236-two-flags-and-extension-coordinate.md`](notes/2026-08-25-141236-two-flags-and-extension-coordinate.md), Proposition 69 and the correction preceding it.

Dependencies: 9

### 19. The finitely constrained Ext-flag coordinate is exactly the relation class

Status: proved/agent

Statement: For a minimal socle extension `A→B=A/S`, let

`0→t→E_ξ→^pΩ_B(s)→0`

be its pointed radical sequence and let `ζ_B∈Ext¹_B(s,Ω_B(s))` be the
projective-cover class. Under claim 18, the original constrained flag

`0→Ext¹_B(s,-)→Ext¹_A(s,-)→K_ξ→0`

has coordinate `[ζ_B]` modulo `im Ext¹_B(s,p)`. The connecting map for the
pointed sequence injects this quotient into `Ext²_B(s,t)` and sends `[ζ_B]`
to `ξ`. Hence the finitely constrained functor extension and the algebra's
minimal-relation functional are the same class under canonical dimension
shift.

Evidence:

- [`2026-08-25-141549-ext-flag-coordinate-is-relation-class.md`](notes/2026-08-25-141549-ext-flag-coordinate-is-relation-class.md), Proposition 70.

Dependencies: 6, 18

### 20. Hammock zero/collision corrections are projective-syzygy pushouts

Status: proved/agent

Statement: In the setup of claim 19, choose for every `f∈K_ξ(X)` an
extension `g_f:E_ξ→X` and lift it to
`m_f=(g_f)_*α_A∈Ext¹_A(s,X)`, where `α_A` is the projective-cover class.
If `a:X→Y` satisfies `K_ξ(a)f=f′`, define `h(a,f):Ω_B(s)→Y` by

`h(a,f)p=ag_f-g_{f′}`.

Then the correction in the original constrained Ext flag is exactly

`a_*m_f-m_{f′}=h(a,f)_*ζ_B∈Ext¹_B(s,Y)`.

Collision corrections are obtained by subtracting the corresponding factor
maps. Moreover, `h_*ζ_B=0` exactly when `h` extends across the projective
cover `P_B(s)`. Thus the kernel of the extension–presentation comparison is
precisely projective homotopy.

Evidence:

- [`2026-08-25-141922-action-corrections-are-syzygy-pushouts.md`](notes/2026-08-25-141922-action-corrections-are-syzygy-pushouts.md), Proposition 71 and equation (71.10).

Dependencies: 19

### 21. The direct constrained coordinate is the identity in a syzygy quotient

Status: proved/agent

Statement: For the projective-cover sequence `0→Ω→^jP_B(s)→s→0`, the
quotient functor

`𝓢_s(Y)=Hom_B(Ω,Y)/j*Hom_B(P_B(s),Y)`

is naturally isomorphic to `Ext¹_B(s,Y)` by `[h]↦h_*ζ_B`. Under this
isomorphism, the original constrained Ext-flag class is represented by
`[1_Ω]` in `𝓢_s(Ω)/im 𝓢_s(p)`, and every hammock zero/collision correction
is the class `[h(a,f)]`. Thus projective-cover homotopies vanish before the
direct carrier analysis and require no separate simultaneous clearing.

Evidence:

- [`2026-08-25-142435-syzygy-quotient-coordinate.md`](notes/2026-08-25-142435-syzygy-quotient-coordinate.md), Proposition 72.

Dependencies: 19, 20

### 22. Every coefficient-radical layer inherits constrained orbit tests

Status: proved/agent

Statement: Let `0→L→M→K→0` be a finitely constrained flag over a finite
Hom-finite Krull–Schmidt category and put `L^r=rad(𝒞)^rL`. For every `r`,
the quotient pair `(M/L^r,L/L^r)` is finitely constrained. Each layer
`T_r=L^r/L^{r+1}` is radical-trivial. If an `M/L^r`-space `Z=(V,u,X)`
already avoids `L/L^r`, then its graph lifts through

`0→T_r→M/L^{r+1}→M/L^r→0`

all remain constrained, have the affine orbit description of claim 13, and
satisfy

`(dim V)(dim T_r(X))≤dim End_{M/L^r}(Z)-1`.

For every indecomposable `X` and every one-line admissible `u`, the associated
radical translation map onto `T_r(X)` is surjective. Hence the original Ext
flag has a rigorous finite tower of radical-trivial relative normalization
problems from `K_ξ` back to `Ext¹_A(s,-)`.

Evidence:

- [`2026-08-25-142736-relative-radical-layer-constraints.md`](notes/2026-08-25-142736-relative-radical-layer-constraints.md), Propositions 73–75.

Dependencies: 13, 16, 21

### 23. Every off-diagonal terminal correction quotient is at most a line

Status: proved/agent

Statement: At a radical-trivial relative layer `0→T→N→Q→0` of claim 22,
let `X,Y` be nonisomorphic indecomposables and let `u∈Q(X)` have nonzero
image in the ultimate quotient `K(X)`. For a lift `s∈N(X)`, define

`D_{u,Y}={c:X→Y | Q(c)u=0}`

and

`τ_{u,Y}:D_{u,Y}→T(Y)`,  `c↦N(c)s`.

Then `τ_{u,Y}` is independent of the lift, and

`dim T(Y)/im τ_{u,Y}≤1`.

More exactly, the graph lifts on `X⊕Y` with the admissible source line on
`X` and terminal parameter `h∈T(Y)` have isomorphism set

`{0} ⊔ ℙ(T(Y)/im τ_{u,Y})`.

For `Y=X`, claim 22 gives zero cokernel. Thus every terminal correction is
locally zero or rank one; only simultaneous compatibility among coupled
columns remains.

Evidence:

- [`2026-08-25-143617-off-diagonal-correction-lines.md`](notes/2026-08-25-143617-off-diagonal-correction-lines.md), Proposition 76.

Dependencies: 22

### 24. Scalarized terminal gauges reduce exactly to gain graphs

Status: proved/agent

Statement: Let one-dimensional correction coordinates receive independent
gauge blocks, each supported on at most two coordinates. After quotienting
all independently clearable coordinates, every surviving gauge block is a
one-dimensional tie with two nonzero incidences. Thus the gauge map is the
boundary matrix of a graph with nonzero edge gains.

For a connected gain graph, the boundary cokernel has dimension one when all
cycle gains are balanced and dimension zero otherwise; the transpose
cokernel has dimension equal to the cycle rank in the balanced case and one
less in the unbalanced case. With integral gains `±1`, the unbalanced
boundary cokernel is `ℤ/2`, while the transpose has the same `ℤ/2` summand as
claim 15.

For the reduced action basis of `K_ξ`, every nonzero radical basis morphism
has at most two nonzero action columns and at most two zero action columns,
since its rank is between one and two and each source value has dimension at
most three. Hence, once the occurrence-wise correction lines of claim 23 are
assembled simultaneously, both terminal correction tables have gain-graph
rather than higher-hypergraph compatibility.

Evidence:

- [`2026-08-25-144955-binary-gauges-are-gain-graphs.md`](notes/2026-08-25-144955-binary-gauges-are-gain-graphs.md), Propositions 77–78.

Dependencies: 2, 3, 15, 23

### 25. The complete separated correction matrix problem has finite type

Status: proved/agent

Statement: At a relative radical-trivial layer, choose pairwise
nonisomorphic marked source spaces `Z_i=(U_i,i_i,X_i)` whose maps into the
ultimate quotient are injective, and pairwise nonisomorphic target objects
`Y_j`, with no `Y_j` isomorphic to any `X_i`. On their additive closures
define the correction bimodule

`C(Z,Y)=Hom_k(U_Z,T(Y))/{N(c)s_Z | Q(c)i_Z=0}`.

Its complete category of elements, with arbitrary source and target
multiplicities, has a finite spectroid. Every correction matrix is realized
by an admissible graph lift, and the projection from graph lifts to the
element category has nilpotent endomorphism kernel and therefore reflects
indecomposability.

Consequently every fixed-target correction module is finitely spaced; each
local value is uniserial of dimension at most three; separated multisource
quotients have finite distributive submodule lattices with square-free
semisimple subquotients; and every translation-rigid scalarized balanced gain
cycle in the separated problem is forbidden by finite type. Possible
nontrivial scaling on a one-dimensional residue remains to be classified.

Evidence:

- [`2026-08-25-152947-separated-correction-matrix-problem.md`](notes/2026-08-25-152947-separated-correction-matrix-problem.md), Proposition 84.
- [`2026-08-25-151850-separated-correction-module-is-finitely-spaced.md`](notes/2026-08-25-151850-separated-correction-module-is-finitely-spaced.md), Proposition 83.
- [`2026-08-25-145618-source-block-correction-quotients.md`](notes/2026-08-25-145618-source-block-correction-quotients.md), Proposition 79 (local corollary).
- [`2026-08-25-150047-multisource-correction-module.md`](notes/2026-08-25-150047-multisource-correction-module.md), Proposition 80 (distributive corollary).

Dependencies: 2, 3, 22, 24

### 26. A diagonal one-line correction has no residual orbit

Status: proved/agent

Statement: At a relative radical-trivial layer, let `X` be indecomposable,
let `u∈Q(X)` be admissible, and choose a lift `s`. The graph lifts

`F_h=(k,(s,h),X⊕X)`,  `h∈T(X)`,

are all isomorphic. A radical endomorphism `r` fixing `u` in the quotient
acts through the lower-triangular automorphism

`[[1,0],[r,1]]`

and translates `h` by `N(r)s`; claim 22 makes these translations
surjective. Hence repeated source and target objects do not by themselves
produce a fold. Any order-two residue must involve at least two coupled
columns and a loop-square return.

Evidence:

- [`2026-08-25-150617-diagonal-one-line-transitivity.md`](notes/2026-08-25-150617-diagonal-one-line-transitivity.md), Proposition 81.

Dependencies: 22

### 27. A loop-square cubic correction has exactly the standard/marked dichotomy

Status: proved/agent

Statement: Let `ρ` satisfy `ρ³≠0` and `ρ⁴=0`, and let a competing return be

`w=Aρ²+Bρ³`,  `A≠0`.

Under changes `ρ′=aρ+cρ²+dρ³`, `a≠0`, and nonzero rescaling of `w`, all
such pairs are equivalent to `w′=(ρ′)²` when `char(k)≠2`. In characteristic
two there are exactly two local forms:

`w′=(ρ′)²` and `w′=(ρ′)²+(ρ′)³`,

distinguished by `B=0` or `B≠0`. The additive correction changes by the
gauge map `c↦2c`, so this is exactly the negative-loop `ℤ/2` residue of claims
15 and 24.

This is a conditional local fold theorem: the global campaign must still
prove that every exceptional return has this loop-square shape and that the
marked product relocation is compatible.

Evidence:

- [`2026-08-25-150955-loop-square-fold-calculus.md`](notes/2026-08-25-150955-loop-square-fold-calculus.md), Proposition 82.

Dependencies: 15, 24, 26

### 28. Every top-scalarized separated correction support is a forest

Status: proved/agent

Statement: In the finite-type separated correction matrix problem of claim
25, consider a compatible top-scalarized block whose one-dimensional source
and target coordinates belong to pairwise nonisomorphic indecomposable
objects and on which radical maps act trivially. Its nonzero scalar entries
form a bipartite multigraph. That support graph is a forest.

Indeed, after normalizing a spanning tree by endpoint scalars, the coefficient
on a chord is the invariant cycle holonomy. Radical morphisms do not change
top coefficients, so varying the chord gives infinitely many fixed-size
isomorphism classes, contradicting finite type. Thus separated tree
corrections clear and separated cycles are forbidden once the actual
correction table has been compatibly scalarized.

Evidence:

- [`2026-08-25-153429-separated-supports-are-forests.md`](notes/2026-08-25-153429-separated-supports-are-forests.md), Proposition 85.

Dependencies: 24, 25

### 29. Every graded endpoint of the separated correction bimodule is a line

Status: proved/agent

Statement: Filter the finite-type separated correction bimodule `C` by

`F⁰C=C`,  `F^{n+1}C=(rad 𝒴)FⁿC+FⁿC(rad 𝒜)`.

Every quotient bimodule problem `El(C/D)` has finite type. For every
indecomposable source `X`, target `Y`, and depth `n`,

`dim (FⁿC/F^{n+1}C)(X,Y)≤1`.

Hence the associated graded correction bimodule has a
scalar-multiplicative basis compatible with arbitrary homogeneous radical
bases of the source and target aggregates. All remaining separated lifting
defects are filtered scalars; no vector-valued collision or matroid circuit
remains.

Evidence:

- [`2026-08-25-154231-thin-graded-correction-bimodule.md`](notes/2026-08-25-154231-thin-graded-correction-bimodule.md), Propositions 86–87.

Dependencies: 25
