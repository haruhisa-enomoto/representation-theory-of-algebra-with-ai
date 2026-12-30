# Reductions and growth obstructions in the dualizing core

Date: 2026-09-25T12:06:36+09:00
Agent: claude
Status: proved/agent for Sections 1–5; Section 6 records helper reports
audited only at sketch level

## Setting

A is finite-dimensional over any field k, E=ref A, D the basic reflexive
minimum, so E=ref D. Modules are finite-dimensional right modules and
(−)*=Hom_D(−,D). J=rad D. "HFF(E)" means: every additive summand-closed
subcategory of E is functorially finite in mod D. By
[baseline claim 96](../baseline/CLAIMS.md), if E is dualizing then P(E) is a
lattice iff HFF(E). All of Sections 1–5 assume E dualizing and HFF(E) unless
stated. Finite deletion (baseline claim 94, Auslander–Reiten 1992,
Prop. 2.7) lets us add or remove finitely many indecomposables freely, so a
subfamily 𝒳⊆ind E without projectives or injectives is still functorially
finite in mod D.

## 1. Transpose reduction

Auslander–Bridger give, for M∈mod D, an exact sequence
0→Ext¹(Tr M,D)→M→M**→Ext²(Tr M,D)→0. Hence a non-projective indecomposable
M is reflexive iff Tr M lies in

    𝒯 = {N ∈ mod D^op : Ext¹(N,D)=Ext²(N,D)=0}.

𝒯 contains proj D^op and is extension-closed (long exact Ext sequence).
Tr is a duality between the stable categories, so it matches ind E∖proj and
ind 𝒯∖proj. For a subcategory containing all projectives, contravariant
(covariant) finiteness is equivalent to the stable version: add a projective
cover, respectively a left add D-approximation. Tr exchanges the two sides.
Therefore E is dualizing iff 𝒯 is functorially finite, and HFF(E) iff
HFF(𝒯). A functorially finite extension-closed 𝒯 has relative almost split
sequences that are exact in mod D^op (Auslander–Smalø 1981).

A covariant form uses 𝒯'={N∈mod D : Ext¹(N,D)=Ext²(N,D)=0}: every X∈E is
X=(X*)*=Ω²(Tr X*) up to projectives, and Ω²N=(Tr N)* is reflexive for
N∈𝒯'. So Ω² is a stable equivalence 𝒯'→E.

## 2. Almost split maps in E and Gabriel–Roiter paths

Every X∈E embeds in a projective and is a quotient of a projective.

**Lemma 2.1.** If X∈ind E is not projective, its source map X→M in E is a
monomorphism and its sink map M'→X is an epimorphism.

*Proof.* An embedding X→Dᵐ is not split mono, so it factors through the
source map. A projective cover P→X is not split epi, so it factors through
the sink map. ∎

HFF gives every subfamily 𝒮⊆ind E a finite cocover F⊆𝒮 (from a right
add 𝒮-approximation of D(D) or of D itself) and a finite cover (from a left
approximation of D). Gabriel's main property (Krause, math/0604202, for any
length function) then shows that the Gabriel–Roiter measure μ and comeasure
μ*(X)=μ(DX) are conversely well-founded on ind E.

**Lemma 2.2 (increasing paths).** From every non-projective X∈ind E there
is a finite path of irreducible maps in E, with strictly increasing μ,
ending at a projective. Dually, every non-projective X is the end of a
finite path from a projective along which μ* strictly increases backwards.
Every set of indecomposables closed under irreducible successors
(predecessors) contains a projective. Hence E has finitely many AR
components, each containing a projective.

*Proof.* By Lemma 2.1 and the main property, μ(X)<max μ(M_i) over the
summands of the source map. Iterate. A strictly increasing sequence of
measures is impossible, so the path stops, and it can stop only at a
projective. The maximum of μ on a successor-closed set exists by the finite
cocover and is projective by the same inequality. ∎

## 3. A radical criterion for infinite type

**Lemma 3.1.** Let E⊆mod D be Krull–Schmidt, contain proj D, lie in the
torsionless modules, and have source maps for all indecomposables. If there
is N with rad_E^N(P,Q)=0 for all indecomposable projectives P,Q, then ind E
is finite. Equivalently, if E is infinite then rad_E^∞(P,Q)≠0 for some such
P,Q.

*Proof.* Let X∈ind E and 0≠x∈soc X with x=xe for a primitive idempotent e.
Put f:P=eD→X, e↦x. An embedding X→Dᵐ has a component g:X→Q with g(x)≠0, so
gf≠0. If f∈rad^a and g∈rad^b with a+b≥N then gf=0. So f∉rad^N. If
f∈rad^a∖rad^{a+1} with a<N, the source-map filtration gives a path of
irreducible maps of length a from P to X. Each vertex has finitely many
irreducible successors, so only finitely many X occur. Each Hom space is
finite-dimensional, so rad^∞(P,Q)=rad^N(P,Q) for large N. ∎

This lemma needs no HFF. It shows that an infinite E always carries nonzero
maps between projectives that factor through arbitrarily long chains.

## 4. Linear stable-Hom growth

Write \underline{Hom} for Hom modulo maps factoring through projective
modules, and \overline{Hom} for Hom modulo maps factoring through injective
modules of mod D. Let c be a constant with dim_k M ≤ c·dim_k(M/MJ) and
dim_k M ≤ c·dim_k soc M for every M∈mod D.

**Lemma 4.1 (top bound).** Let 𝒳⊆ind E consist of non-projective modules
and suppose add 𝒳 is covariantly finite in mod D. Let a:D→Y be a minimal
left add 𝒳-approximation of D_D. Then for every X∈𝒳

    dim_k(X/XJ) ≤ dim_k \underline{Hom}(Y,X),   hence dim_k X ≤ c·dim_k \underline{Hom}(Y,X).

*Proof.* Put y=a(1). For x∈X the map D→X, 1↦x factors as g∘a, so x=g(y).
Suppose g=v∘u with u:Y→P, v:P→X, P projective. If u(y)∉PJ then some
component e_iD→P→e_jD of u∘a has image outside e_jJ, so it is onto and
hence an isomorphism. Then e_iD→Y is split mono, which is impossible
because Y has no projective summand. So u(y)∈PJ and g(y)∈XJ. The map
\underline{Hom}(Y,X)→X/XJ, [g]↦g(y)+XJ, is thus well defined, and it is onto. ∎

**Lemma 4.2 (socle bound).** Let 𝒳⊆ind E consist of non-injective modules
and suppose add 𝒳 is contravariantly finite in mod D. Let b:Y'→D(D) be a
right add 𝒳-approximation of the injective cogenerator. Then
dim_k soc X ≤ dim_k \overline{Hom}(X,Y') for every X∈𝒳.

*Proof.* Every functional on soc X extends to X, and every map X→D(D) is b∘g
with g:X→Y'. If g=v∘u through an injective I, then u(soc X)⊆soc I. The map
b∘v:I→D(D) has no split-mono component, since Y' has no injective summand,
so it kills soc I. Hence b∘g kills soc X, and \overline{Hom}(X,Y')→D(soc X) is
well defined and onto. ∎

In the dualizing case E'=ref D^op is also dualizing with HFF, and (−)* is a
duality E→E'^op that preserves projectives and dim_k X* ≥ dim_k X/dim_k D
for reflexive X. Applying Lemma 4.1 in E' gives a finite Y''∈add 𝒳 with
dim_k X ≤ c'·dim_k \underline{Hom}(X,Y'') for all X∈𝒳.

**Proposition 4.3 (growth criterion).** Suppose (X_n)_{n≥1} are pairwise
non-isomorphic non-projective indecomposables in E, M_{n−1}=Σ_{i<n}dim_k X_i,
and for all j<n

    dim_k \underline{Hom}(X_j,X_n) < dim_k X_n /(c·M_{n−1}).

Then add{X_n} is not covariantly finite in mod D, so HFF(E) fails and P(E)
is not a lattice (E dualizing). The same holds with \underline{Hom}(X_n,X_j)
in place of \underline{Hom}(X_j,X_n), using E'.

*Proof.* A minimal left approximation D→Y has Y=⊕_{i≤N}X_i^{m_i} with
m_i≤dim_k Hom(D,X_i)=dim_k X_i. For n>N Lemma 4.1 gives
dim_k X_n ≤ c·Σ_i m_i dim\underline{Hom}(X_i,X_n) < c·M_N·dim_k X_n/(c·M_{n−1}) ≤ dim_k X_n. ∎

**Corollary 4.4.** If an infinite family 𝒳⊆ind E has, for every fixed
Z∈𝒳, dim\underline{Hom}(Z,X)=o(dim_k X) along 𝒳 (for example bounded stable
Hom, as along a standard tube), then HFF(E) fails. So in the dualizing
core, every infinite subfamily must contain a finite part from which stable
Hom grows at least linearly with dimension, in both directions.

## 5. Frobenius and Gorenstein case: only periodic components survive

Assume E is Frobenius with projective-injectives proj D and dualizing (for
example D Iwanaga–Gorenstein with ref D=Gproj D). Then E has exact almost
split sequences, T=E/[proj D] is triangulated with AR triangles, and only
finitely many meshes contain projectives. Let 𝒵 (𝒲) be the finite set of
non-projective indecomposables with an irreducible map to (from) a
projective.

**Proposition 5.1.** Under HFF(E), every vertex of the stable AR quiver of
T lies on a path from 𝒲 to 𝒵. Consequently T has finitely many components,
and no infinite component of the form ZΔ/G in which G preserves the height
function φ (φ increases by 1 along every arrow of ZΔ, Δ a tree). Every
infinite stable component is periodic: G contains an element shifting φ
(tubes ZA_∞/⟨τ^r⟩, or periodic quotients of ZA_∞^∞ and ZD_∞).

*Proof.* The AR sequence 0→Y→M→τ⁻Y→0 is a non-split mono Y→M, so
μ(Y)<max μ(M_i). Lemma 2.2's argument inside E gives a finite increasing
path from Y, which must leave the stable part through a vertex of 𝒵. The
dual argument with μ* gives a path from 𝒲. In ZΔ/G with φ well defined,
all paths from w to z have length φ(z)−φ(w), so each interval is finite, and
there are finitely many pairs (w,z). ∎

This uses Riedtmann's structure theorem for stable translation quivers
(cited, not source-checked here). Tubes are not excluded by this argument.
Corollary 4.4 excludes a tube whose stable Hom from fixed tube objects is
o(dim), such as a standard tube stable under the Serre functor. What remains
open in the Gorenstein case is periodic components with linearly growing
stable Hom inside the component, together with non-monomorphic ray maps (a
monomorphic ray gives an increasing μ-sequence).

## 6. Helper reports (sketch-level audit only)

- Frobenius reduction (helper agent): if E is Frobenius with
  projective-injectives 𝒫⊆L, then U∈P(E) iff its image is functorially
  finite in T=E/[𝒫]. With 𝒫=L, the lattice property holds iff FF(T) is
  closed under ∩, and with AR triangles it is equivalent to HFF(T).
  Locally finite T is impossible in the dualizing Gorenstein case (uses
  Xiao–Zhu, unchecked).
- R=S[x]/(x²) (helper agent): add(R⊕M(𝒱)) is a representative iff 𝒱 is
  functorially finite in mod B, for every finite-dimensional quotient B of
  the quadratic dual. So P(ref R) is not a lattice whenever such a B is
  representation-infinite. This covers split local S≠k and S=kQ/J² unless
  Q has Dynkin separated components.
- Rad²=0 differential-module classes (lead): only Γ≈k[t] avoids
  representation-infinite quotients, and it forces S=k[y]/y², which is
  self-injective and dualizing.

## Status of the target

Still open: the dualizing core in general (non-Frobenius E, and periodic
components in the Frobenius case), and nondualizing E whose infinite
representatives are closed under intersection.
