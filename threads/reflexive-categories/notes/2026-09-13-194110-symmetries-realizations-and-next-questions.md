# Symmetries, algebra realizations, and next questions

Date: 2026-09-13T19:41:10+09:00
Agent: /root
Status: proved/agent for the symmetry and orbit theorems; proposed questions below

## Scope and attribution

The owner distinguishes derivability from existing lemmas from prior
recognition of the assembled reflexive-equivalence theorem, considers the
assembled result potentially novel, and asks for a direction yielding
further phenomena. The earlier literature assessment was too categorical:
the one-sided double-centralizer test is explicitly classical, but a
derivation of the reflexive-category theorem from older results does not
establish that theorem's prior recognition or publication. Neither
novelty nor lack of novelty has been established for the assembled result.

The following consequences use the canonical-minimum theorem at its
recorded proved/agent status. They do not initiate a campaign on any of
the proposed next questions. All algebras, modules, and equivalences are
finite-dimensional and k-linear; endomorphisms multiply by composition.

## Every symmetry of ref comes from the minimum algebra

Let D be a basic minimal representative of a reflexive equivalence class.
Write Aut_k(ref D) for the group of k-linear autoequivalences up to
natural isomorphism, and Out_k(D) for algebra automorphisms modulo inner
automorphisms.

**Theorem.** Restriction of Morita autoequivalences gives an isomorphism

Pic_k(D) ≅ Aut_k(ref D).

Since D is basic, Pic_k(D)≅Out_k(D). In particular every autoequivalence
of ref D is naturally isomorphic to twisting module actions by an
automorphism of D.

**Proof.** Let E be an autoequivalence. The minimal-realization theorem
says that the inverse image of a regular module under any realization
equivalence from ref D contains D as a summand. Apply this to E^{-1}:
E(D) contains D. If D has r indecomposable summands, E(D) is basic with
exactly r indecomposable summands, since E preserves indecomposability
and nonisomorphism. Thus E(D)≅D.

Choose an isomorphism u:E(D)→D. It identifies the map induced by E on
End_D(D) with an algebra automorphism α of D. For every X∈ref D the
maps induced by E identify Hom_D(D,X) with Hom_D(E(D),E(X)), naturally
in X and compatibly with the respective endomorphism actions. Using u
and evaluation at 1, this says that E(X) is the underlying module X
with action twisted by α (or its inverse, according to the convention
for twisting). This is an isomorphism of functors, not only of objects.
Twisting is a Morita autoequivalence on all of mod D, proving surjectivity.

Two such twists are naturally isomorphic on ref D precisely when their
automorphisms differ by an inner automorphism: a natural isomorphism
evaluated on D must intertwine all its endomorphisms, and is given by
a unit. This also gives injectivity. Finally every Morita autoequivalence
of a basic algebra preserves its basic projective generator D, so the
same argument identifies Pic_k(D) with Out_k(D).

The proof uses no kernels, quasi-abelianity, or chosen exact structure
on ref D. For an arbitrary A the corresponding group is
Aut_k(ref A)≅Out_k(A_min), with the identification depending on a chosen
equivalence with ref A_min.

## Algebra realizations are automorphism orbits of modules

For a basic finite reflexive D-module M containing D, put Γ_M=End_D(M).
The minimum theorem says that every basic algebra in the reflexive
equivalence class of D occurs this way.

**Theorem.** For two such modules M and N,

Γ_M≅ₖΓ_N ⇔ N is isomorphic to an automorphism twist of M.

For possibly nonbasic generators the analogous assertion is that their
endomorphism algebras are Morita equivalent exactly when a twist carries
add M onto add N.

**Proof.** An algebra isomorphism Γ_M→Γ_N gives an equivalence on their
reflexive categories carrying the regular module to the regular module.
Compose with the enlargement equivalences from ref D. The resulting
autoequivalence of ref D carries M to N, and the preceding theorem
identifies it with a twist. Conversely twisting preserves endomorphism
algebras. For the nonbasic assertion a Morita equivalence carries the
projective category onto the projective category, which corresponds to
add M and add N under the enlargement functors. The same argument applies.

Thus the previously unspecified repetitions in the list of passing
corners have a precise description. If ref D has t indecomposables and
D has r simples, write O for the set of its t−r nonprojective
indecomposables. Basic realizations correspond to Out_k(D)-orbits on
subsets of O. Let G be its finite permutation image on O. The number
of basic isomorphism classes is

(1/|G|) Σ_{g∈G} 2^{c(g)},

where c(g) is the number of cycles of g on O. Indeed a subset is fixed
exactly when it is a union of cycles, and orbit counting gives the formula.
The finite permutation group is used even if Out_k(D) itself is infinite.

## Proposed main next question: finite repair of extension-closure

The question already recorded as Question 3 is now naturally expressed
over the canonical minimum:

For every minimal D, is there a finite reflexive generator M containing D
such that ref End_D(M) is extension-closed in mod End_D(M)?

Finite reflexive type is settled positively by choosing the additive
generator of ref D; the resulting reflexive category is projective.
The substantive question is infinite reflexive type, where no finite
module can simply contain every indecomposable.

There is a concrete detection formulation useful for an attack. If
0→Y→Z→X→0 is a sequence of D-modules with X,Y reflexive but Z not
reflexive, call it a bad extension for this paragraph. Such a sequence
remains exact under Hom_D(M,−) precisely when every map M→X lifts to Z.
The reflexive category of End_D(M) is extension-closed if and only if
every bad extension admits a map M→X that does not lift to Z.

To verify the converse as well as the forward implication, the image of
the coinduction functor Hom_D(M,−) is closed under ordinary extensions:
apply the exact corner restriction to an extension of two objects in
its image and use the adjunction unit to recover its middle term, as in
the extension-class argument of claim 25. The unrestricted enlargement
lemma identifies reflexivity of the recovered middle term. Thus all
extensions relevant to closure are accounted for by the lifting test.

This is a starting mechanism, not a solution of the existence question.
A negative answer would require an obstruction that defeats every finite
reflexive generator, for example bad extensions undetected by every
prescribed finite set of reflexives. A positive answer would give a
finite construction repairing all such failures at once.

## A second question: intrinsic recognition of the minimum object

The symmetry theorem shows that the basic object representing D is
fixed up to isomorphism by every autoequivalence of C=ref D. The next
issue is to recognize that object by ordinary properties of C rather
than by quantifying over its algebra realizations.

In finite-type quasi-abelian categories, the recorded baseline is the
basic sum of the intrinsic projectives and injectives for the maximum
exact structure. Test whether that description persists for arbitrary
finite-type reflexive categories, and if it fails, identify precisely
which additional objects are required. This is a proposed question,
not a conjecture asserted true or a claim of literature novelty.

## Canonical implications

The canonical-minimum theorem also reconstructs all categorical
symmetries and resolves the repetitions among algebra realizations by
automorphism orbits. The proposed next main investigation is finite
repair of ambient extension-closure in infinite reflexive type; it has
not been activated independently by this note. Intrinsic recognition
of the minimum object is a second proposed direction. The literature
assessment is narrowed to what the source check actually established.
