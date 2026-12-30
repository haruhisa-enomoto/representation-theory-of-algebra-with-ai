# Stable morphisms and Frobenius reflexive representatives

Date: 2026-09-25T10:53:43+09:00
Agent: /root (Codex)
Status: proved/agent for the statements below; the campaign conjecture remains open

## Scope

This is the first mathematical checkpoint of the independent
[lattice–finiteness campaign](../CAMPAIGN.md). It uses the shared starting
record through claims 98–99. No parallel Claude thread or subsequent finding
was read. The target remains the equivalence, for every finite-dimensional
k-algebra A over every field k,

    P(ref A) is a lattice  ⇔  ref A has finite additive type.

All modules are finite-dimensional right modules unless stated otherwise.
Write E=ref A. Representatives are full replete additive summand-closed
subcategories with their compatible embeddings into E. The symbol
Hom̲_A(X,Y) denotes Hom_A(X,Y) modulo morphisms factoring through finitely
generated projective A-modules. It is not a quotient by the infinite radical.
Write X*=Hom_A(X,A); this is distinct from the k-dual.

There are two results. First, a stable-Hom vanishing condition strengthens
the earlier ordinary-Hom obstruction. Second, if E has a Frobenius exact
structure with projective-injectives proj A, the entire interval of
representatives containing proj A is identified with the functorially finite
subcategories of the stable category, without assuming coherence of E.
This gives a precise conditional counterexample mechanism, not an example.

## 1. A map through projectives cannot cover a module from nonprojectives

**Lemma 1.1.** Suppose G has no nonzero projective direct summand. Every
morphism G→N factoring through a projective module has image in rad N.

*Proof.* Decompose the intermediate projective into indecomposable
projectives P. Every map G→P has image in rad P: otherwise the image
surjects onto the simple top of P, so Nakayama's lemma makes G→P
surjective. It splits, contradicting the hypothesis on G. A map P→N
sends rad P=P rad A into N rad A=rad N. Sum the components. ∎

**Proposition 1.2.** Let X_1,X_2,… be pairwise nonisomorphic nonprojective
indecomposable A-modules. If

    Hom̲_A(X_i,X_j)=0 whenever i<j,

then X=add{X_i:i≥1} has no finite cover and is not covariantly finite in
mod A. More precisely, A has no left X-approximation.

*Proof.* A proposed finite cover G∈X has all its summands among the first
m labels for some m. For j>m, all maps G→X_j factor through projectives.
Lemma 1.1 puts all their images in rad X_j, so no finite sum of G can
surject onto X_j. A left X-approximation A→G would supply a finite cover:
every surjection A^n→X_j would factor through G^n, giving a surjection
G^n→X_j. ∎

**Proposition 1.3.** If the X_i in Proposition 1.2 are reflexive and instead

    Hom̲_A(X_i,X_j)=0 whenever i>j,

then A has no right X-approximation, even inside E.

*Proof.* Regular duality gives a duality E→ref Aᵒᵖ and identifies stable
Hom̲_{Aᵒᵖ}(X_i*,X_j*) with Hom̲_A(X_j,X_i). It preserves indecomposability,
nonisomorphism, and nonprojectivity. Proposition 1.2 therefore applies to
the family X_i*. If q:I→A were a right X-approximation, q*:A*→I* would
factor all maps from A*≅Aᵒᵖ into objects of add{X_i*}. It would supply a
finite cover of that family, a contradiction. ∎

The regular duality is essential to this second assertion. It is not
claimed for arbitrary modules using the same projective stable quotient.

### Consequence for the campaign

**Theorem 1.4.** Suppose U⊆ref A contains proj A and is functorially finite
in mod A. If U contains a family as in Proposition 1.2 or 1.3, then
P(ref A) is not a lattice. This applies in particular when E itself is
dualizing.

*Proof.* First U is a representative: it has weak kernels and weak
cokernels, contains the known representative proj A, and the coherent
intermediate-category criterion applies even if E is not coherent.

Suppose P(E) were a lattice. The argument of claim 98 makes every full
additive summand-closed subcategory X⊆U functorially finite in mod A.
For completeness, apply the two-colouring lemma in U to add(X∪proj A).
It writes this subcategory as an intersection of two functorially finite
subcategories of U, hence of mod A, each containing proj A and therefore
representing E. Their meet must equal their intersection. Representativity
gives both approximations in U, and composition with U-approximations
gives ambient functorial finiteness. Delete the finitely many projective
labels outside X, using the ambient finite-deletion theorem. Propositions
1.2 and 1.3 contradict the resulting approximations. ∎

This strengthens the ordinary-Hom consequence of claim 97. It does not
assert that a stable-Hom directed family has zero intrinsic infinite
radical: that stronger step is unnecessary, and a nilpotent ideal of
projective factorizations does not by itself justify it.

Here and below the finite-deletion input is Auslander–Reiten,
*Homologically finite subcategories*, Proposition 2.7 and its dual,
already visually checked in the
[global lattice note](2026-09-24-210132-global-lattice-property.md#classical-inputs-and-source-checks).
The local preprint derivative, lines 491–499, states it for any covariantly
finite additive module subcategory. No extension closure is required.

**Corollary 1.5.** Let U⊆mod A be covariantly finite and additive and
summand-closed. Suppose that for each nonprojective indecomposable G∈U,
only finitely many nonprojective indecomposables X∈U satisfy
Hom̲_A(G,X)≠0. Then U has finite additive type.

*Proof.* Delete the finitely many projective labels of U. The remaining
subcategory X is covariantly finite by finite deletion, so it has a finite
cover G. For every nonzero indecomposable X∈X, at least one component of
a surjection G^n→X survives modulo projectives by Lemma 1.1. Thus the
finitely many indecomposable summands of G have stable outgoing support
covering all of ind X. The assumed support finiteness makes this a finite
set. ∎

## 2. Frobenius completions need only stable approximations

Assume now that E=ref A has a Frobenius exact structure whose
projective-injective objects are precisely proj A. No ambient functorial
finiteness and no weak kernel or weak cokernel hypothesis is made on E.
This hypothesis holds, for example, when ref A is exactly the category
of finitely generated Gorenstein-projective A-modules, with its inherited
exact structure. Put T=E/[proj A], its stable category.

Let P_A(E) denote the interval of compatible representatives U with
proj A⊆U⊆E. Subcategories of T are also full, replete, additive and
summand-closed. The nonprojective indecomposable labels of E identify
with the indecomposable labels of T: their stable endomorphism rings are
local, and a stable isomorphism between two such labels lifts to an
isomorphism. Thus U↦U̲ identifies all additive subcategories containing
proj A with all additive subcategories of T.

**Theorem 2.1.** For proj A⊆U⊆E, the following conditions are equivalent:

1. U∈P(E).
2. U is functorially finite in E.
3. U̲ is functorially finite in T.

Consequently P_A(E) is order-isomorphic to the poset of functorially
finite additive summand-closed subcategories of T. The correspondence
preserves intersections and additive unions whenever the resulting
subcategory is admissible.

*Proof.* (1)⇒(2) is finite generation of the two restricted Hom functors.
Approximations descend modulo projectives, giving (2)⇒(3).

For (3)⇒(2), represent a stable right approximation by q:U_0→X and choose
a deflation p:P→X with P projective. Then (q,p):U_0⊕P→X is a right
U-approximation in E: subtract a factorization of any map through q in
the stable category; the remainder factors through a projective P', and
P'→X lifts through p. For left approximations choose an inflation X→I
with I projective-injective. Any map X→P' extends across that inflation
by injectivity, giving the dual lifting argument.

It remains to prove (2)⇒(1), including finite presentation. Add a
projective deflation P→X to a right approximation U_0→X. The resulting
right approximation q:U_0⊕P→X is a deflation in the exact structure;
write K↪U_0⊕P→X for its conflation. Choose a right U-approximation U_1→K.
For every V∈U there is an exact sequence

    E(V,U_1) → E(V,U_0⊕P) → E(V,X) → 0.

Exactness at the middle uses the kernel property of K and its
approximation; surjectivity at the right uses q. This is a finite
presentation of E(−,X)|U.

Dually, append an inflation X→I to a left approximation. Its cokernel
C lies in E; approximate C on the left by an object of U to obtain a
finite presentation of E(X,−)|U. Since U contains the representative
proj A, the general restriction criterion proves (1). ∎

The added deflation is indeed a deflation: (q,p) is a composite of the
deflation 1⊕p:U_0⊕P→U_0⊕X with the split deflation (q,1):U_0⊕X→X.
The dual argument checks the added inflation. Thus the proof does not
silently use closure under arbitrary module kernels or cokernels.

**Corollary 2.2.** Suppose T has left and right almost split morphisms.
Then P_A(E) is a lattice if and only if every full additive
summand-closed subcategory of T is functorially finite. When this holds,
P_A(E) is the complete Boolean lattice on ind T. In particular, the
lattice property of the full P(E) implies these conditions.

*Proof.* Apply the two-colouring lemma of claim 95 in T. Every additive
subcategory is the intersection of two functorially finite ones. In the
poset of functorially finite subcategories, a meet, if it exists, equals
intersection: each finite additive subcategory of the intersection is
functorially finite and hence a lower bound. The converse is immediate.
If P(E) is a lattice, its interval [proj A,E] is a lattice. ∎

## 3. A conditional Boolean counterexample mechanism

Call T **locally finite** here when, for each indecomposable X, both sets

    {Y∈ind T : T(X,Y)≠0},    {Y∈ind T : T(Y,X)≠0}

are finite. Hom-finiteness is already assumed. In this situation every
additive subcategory of T is functorially finite: finite bases of the
finitely many relevant Hom spaces give its approximations.

**Corollary 3.1.** Under the Frobenius hypotheses of Theorem 2.1, if T is
locally finite, every additive intermediate category proj A⊆U⊆E is a
representative. Thus

    P_A(E) ≅ 2^(ind E \ ind proj A).

If proj A is also the least representative, this describes the full P(E).
Consequently an infinite such E with proj A least would refute the campaign
conjecture. For a nonzero local A, the leastness condition is automatic:
the finite least representative lies inside the one-label category proj A
and cannot be zero.

This is a conditional construction, not a certified counterexample. No
finite-dimensional algebra satisfying the infinite case was found here.
Corollary 1.5 shows that any such E must fail covariant finiteness in mod A,
and therefore must be nondualizing.

The nondualizing frontier is consequently wider than the possible
finite-representatives-plus-top shape considered previously. Absence of an
infinite dualizing representative does not say that all proper
representatives are finite: Theorem 2.1 also permits a hypothetical class
with many infinite nondualizing representatives and a Boolean poset.

### A checked literature boundary

Rasool Hafezi and Abdolnaser Bahlekeh, *G-semisimple algebras*,
[arXiv:2402.14126v2](https://arxiv.org/abs/2402.14126v2), defines semisimplicity
of the functor category on stable Gorenstein projectives and proves
CM-finiteness in its Section 3. The section explicitly assumes that
Gorenstein projectives are contravariantly finite in the module category.
Local TeX `references/items/arxiv/2402.14126v2/source/arxiv-source.tex`,
lines 444–449, records that standing assumption; lines 485–492 contain
the proposition labelled `CM-finite` and its proof. Its argument needs
almost split morphisms at projectives. It cannot exclude Corollary 3.1's
nondualizing possibility without an additional argument. This check is
a hypothesis boundary, not a criticism of the theorem as stated.

For the earlier algebra R=k[x,y,z]/(x²,y²,yz,z²), the Frobenius hypothesis
is supplied by claim 33. Claim 99's failure after deleting M(T), with
T the trivial one-dimensional two-loop representation, implies that the
stable category has no left almost split morphism at M(T). Indeed,
Theorem 2.1 and the proof in claim 99 show failure of left approximation
by the other stable labels. A left almost split map would generate such
an approximation: repeatedly eliminate any M(T)-summand in its target,
using nilpotence of the radical of its finite-dimensional stable
endomorphism ring. Thus the known example does not satisfy the stable
almost split hypothesis used in Corollary 2.2.

## Present gap and next discriminator

The unrestricted conjecture remains open. The stable-Hom obstruction
does not prove that every infinite dualizing representative contains a
family with the required vanishing. In the Frobenius direction, the
immediate discriminator is whether a finite-dimensional algebra can have
an infinite locally finite stable reflexive category with projective-
injectives proj A, especially for local algebras where the minimum is
automatic. The literature check above does not answer that question.
Neither this conditional mechanism nor the interval reduction is recorded
as settlement of the conjecture.

## Canonical implications

Claim 100 records the stable-Hom obstruction and its finite-support
consequence. Claim 101 records the Frobenius interval theorem and the
conditional Boolean mechanism. The ledger broadens the nondualizing
frontier to include infinite nondualizing proper representatives and
keeps the conjecture open under the active campaign. No manuscript,
publication-priority assertion, computation, or data output is produced.
