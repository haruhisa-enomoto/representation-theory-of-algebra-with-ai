# First extensions detect the coefficient obstruction

Date: 2026-11-01T14:24:15+09:00
Agent: Codex
Status: proved/agent; constructing-agent proofs, not independently audited
or owner-checked. No novelty claim.

## 1. The reduction

Let k be algebraically closed, A finite-dimensional, and C=mod A. Suppose
C has a k-bilinear biexact symmetric semigroupal product ⊙ satisfying

    S_i⊙S_j≅δ_ij S_i,       S_i⊙M is semisimple.             (1.1)

There is no unit assumption. Fix representatives of simples and coherent
identifications S_i⊙S_i≅S_i as in the strong-evaluation lemma of the
[Frobenius note](2026-11-01-123016-frobenius-projectives-and-normed-retracts.md),
§2. Tensoring short extensions gives a commutative associative bilinear
multiplication ⋆ on each vector space

    E_ij=Ext¹_C(S_i,S_j).

This multiplication has degree one again; it is not Yoneda multiplication.
It need not have a unit. Section 2 defines it, including self-extensions.
Define its trace pairing by

    T_ij(α,β)=Tr(γ↦(α⋆β)⋆γ) on E_ij.                      (1.2)

The zero vector space is allowed and has nondegenerate zero pairing.

**Theorem 1.1.** In every characteristic, A has a normed multiplicative
basis if and only if C admits a product satisfying (1.1) for which every
T_ij is nondegenerate. For a fixed such product, the following are equivalent:

- every T_ij is nondegenerate;
- every algebra (E_ij,⋆) is reduced;
- every projective-to-injective coefficient algebra of the reconstruction
  criterion is reduced.

In positive characteristic, these conditions are also equivalent to cyclic
Tate Frobenius reflecting splitting of short extensions of simple objects.
Thus the projective-generator test from Claim 77 can be replaced by an
Ext¹ test entirely inside C: if Fr sends an extension of simples to a
split extension, the original extension must split.

The theorem reduces the test for a chosen auxiliary product to its action
on first extensions. It does not recognize the product's existence from the
ordinary Yoneda algebra. The multiplication ⋆ is additional information,
and its reducedness still detects group-like generators dually. This is a
sharper full-scope reconstruction test, not completion of the stronger
intrinsic-characterization goal.

## 2. Multiplying extension classes

Take extensions representing α,β∈E_ij,

    0→S_j→X→S_i→0,       0→S_j→Y→S_i→0.

If i≠j, X⊙Y has one copy of S_j as subobject and quotient S_i,
since the two mixed simple products vanish. Its extension class defines
α⋆β, using the fixed identifications of equal simple factors.

For i=j the product has length four. Set S=S_i and form the subobjects

    B=S⊙S ⊆ F=(S⊙Y)+(X⊙S) ⊆ X⊙Y.

B≅S, the intersection of the two summands is B, F is semisimple of
length three, and (X⊙Y)/F≅S. These assertions follow from biexactness,
the simple-factor condition, and vertexwise strong evaluation. Moreover
(X⊙Y)/B is semisimple. For the last assertion, reconstruction gives
Δ(J)⊆J⊗J, and JX⊆S, JY⊆S, so J(X⊙Y)⊆B.

Consequently the extension class of

    0→F→X⊙Y→S→0

lies in the image of Ext¹(S,B)→Ext¹(S,F). That map is injective because
B→F is a split monomorphism between semisimple objects. There is therefore
a unique preimage; under B≅S it defines α⋆β. No choice of a complement
of B in F is made in this definition.

Here is a coordinate-free identification which verifies all algebra laws
and independence of representatives. Pass to the basic representative B_A
of A, write J=rad B_A, and use the reconstructed corner diagonals Δ.
Multiplicativity and radical compatibility imply

    Δ(J²)⊆J²⊗J²,       Δ(J)⊆J⊗J.

Thus each H_ij=e_i(J/J²)e_j has an induced coassociative cocommutative
map Δ̄:H_ij→H_ij⊗H_ij, not assumed counital. The canonical extension
identification is E_ij≅D H_ij. For α,β∈D H_ij the above construction gives

    (α⋆β)(h)=(α⊗β)(Δ̄(h)).                              (2.1)

Indeed, in an extension the radical acts from its top to its bottom by the
functional α. On the tensor of two extensions the top-to-bottom action is
obtained by applying α and β to the two diagonal factors. For self-extensions
all other layers are semisimple, so the unique-preimage definition extracts
exactly the same functional. Formula (2.1) proves bilinearity, associativity,
and commutativity. Changes of the strong evaluations or representing objects
transport these algebras by isomorphisms, as in the reconstruction note.
Their reducedness and the trace condition are intrinsic to the given product.

## 3. Group-like elements lift through cocommutative quotients

**Lemma 3.1.** Let q:C→D be a surjective morphism of finite-dimensional
coassociative cocommutative coalgebras over algebraically closed k; counits
are not required. Every nonzero group-like element of D lifts to a
nonzero group-like element of C.

**Proof.** Dualizing gives an inclusion L=D*⊆K=C* of finite-dimensional
commutative associative algebras, possibly nonunital. A nonzero group-like
element of D is a nonzero multiplicative functional χ:L→k. Adjoin units,
so L⁺=k⊕L embeds in K⁺=k⊕K, and extend χ unitally to L⁺.

Decompose the commutative Artinian algebra L⁺ into local factors, and let
e be the idempotent for the factor selected by χ. The algebra eK⁺ is
nonzero because the inclusion is injective. Choose a maximal ideal in it;
its residue field is k. The resulting character on eK⁺ restricts to χ
on eL⁺: the latter is local with residue field k, and its nilpotent
radical must map to zero. Extend the character to K⁺ by multiplying by e.
Its restriction to K extends χ and is nonzero. Dualizing gives the required
group-like lift. □

Cocommutativity is used through commutativity of the dual algebras. The
lemma asserts existence of lifts; it does not assert a canonical section.

## 4. Why the first radical layer suffices

Assume every (E_ij,⋆) is reduced. Its dual H_ij has a basis of nonzero
group-like elements. Apply Lemma 3.1 to the quotient coalgebra

    e_i J e_j → e_i(J/J²)e_j.

Choose group-like lifts of those basis elements in e_iJe_j. Together
with all primitive identities, these elements generate B_A as an algebra.
To see this, let V be their linear span in J. Then J=V+J².
Successively replacing radical factors modulo higher powers shows that
B_A is spanned by identities and words in V; the process terminates
because J is nilpotent.

Each nonzero word in the chosen elements is group-like, since Δ respects
composition. Distinct nonzero group-like elements are linearly independent:
a minimal linear dependence, after applying Δ, would give nonzero mixed
tensor coefficients, or would identify two distinct elements. Hence these
words, with repetitions removed, are a basis. Their products are zero or
basis elements. The primitive identities are present, and J is spanned by
the nonidentity words. Each power of J is spanned by the corresponding
products, so the basis is normed.

This also proves that all reconstructed coefficient algebras are reduced.
Conversely, if those algebras are reduced, each corner has its group-like
basis. Radical compatibility and multiplicativity make both J and J²
spanned by subsets of that basis. Therefore the quotient J/J² also has
a group-like basis, proving reducedness of every E_ij.

Finally a finite-dimensional commutative algebra K, possibly nonunital,
is reduced exactly when the trace form (x,y)↦Tr(L_(xy)) is nondegenerate.
If x is a nonzero nilpotent, then xy and its multiplication operator are
nilpotent for every y, so x is in the radical of that form. Conversely,
over algebraically closed k a reduced K is k^r, where the form is
Σ x_r y_r and is nondegenerate in every characteristic. This proves
Theorem 1.1, using the established diagonal construction for necessity and
Morita invariance for nonbasic A. □

## 5. An exact endofunctor is detected on extensions of simples

The following auxiliary fact does not require a tensor product.

**Lemma 5.1.** Let F be an exact k-linear endofunctor of mod A which sends
each simple S_i to an isomorphic copy of itself. Then F is an equivalence
if and only if it reflects splitting of extensions of simples. Equivalently,
all induced maps on Ext¹(S_i,S_j) are injective. The same statement holds
for a semilinear functor whose scalar automorphism is an automorphism of k.

**Proof.** Work with the basic representative B. Finite-dimensional
Eilenberg–Watts, proved by presentations by finite sums of B, identifies
F with −⊗_B X for a B-bimodule X. Exactness makes the left B-module X
projective. Write it as ⊕_i(Be_i)^(n_i). Since F(S_i) has dimension one,
n_i=1 for each i. Thus X≅B as a left module, and its right action is
given by a unital endomorphism φ:B→B. The functor is restriction along φ.

The simple-object condition makes φ induce the identity on B/J and
preserve J. Conjugating its lifted primitive idempotents, arrange φ(e_i)=e_i.
The map on Ext¹ is dual to the induced map on e_i(J/J²)e_j. If all
extension maps are injective, finite dimensionality makes φ bijective on
J/J². Nilpotence of J then implies that its image generates B, hence φ
is surjective and therefore an automorphism. This proves the assertion.
The converse is immediate. Twisting scalars removes a semilinear scalar
automorphism and reduces to the linear case. □

In characteristic p>0 the cyclic Tate Frobenius from the earlier note is
exact, Frobenius-semilinear, and fixes the simples. Its map on E_ij is

    α↦α^(⋆p).                                           (5.1)

One can read this from (2.1): the constant-tensor terms in the iterated
diagonal survive cyclic Tate cohomology, and all mixed cyclic orbits vanish.
This is exactly the pth-power operation in the dual algebra. Equivalently
it follows by applying the earlier coefficient-Frobenius formula to the
quotient J/J². Its injectivity is equivalent to reducedness of E_ij.
Lemma 5.1 therefore identifies the simple-extension splitting test with
Frobenius equivalence, and hence with the earlier projectivity criterion.

## 6. Scope, precedents, and what remains

The finite-dimensional Eilenberg–Watts argument, radical-generation argument,
commutative Artinian decomposition, and regular trace form are standard
mechanisms; their needed versions have been proved here. The additional
operation on Ext¹ is induced by the auxiliary product and is not ordinary
Yoneda multiplication. The characteristic-p Tate construction and its
precise literature comparison are retained from §8 of the earlier
Frobenius note. No exact prior reference for this combined criterion is
asserted, and no novelty claim is made.

The all-characteristic trace criterion has full algebraic scope, but still
quantifies over products on C and tests reducedness on their first-extension
algebras. Its converse recovers group-like radical generators. Thus the
stronger goal beyond reconstruction remains active: this is a reduction of
the obstruction to first extensions, not a claim that the ordinary Ext
algebra or data of bounded-length modules alone recognizes normed bases.

The useful next distinction is between rigidity of a whole auxiliary product
and rigidity only of the underlying algebra. The [rigid counterexample](2026-11-01-142651-faithful-products-on-hochschild-rigid-nonnormed-algebras.md)
shows that the latter can coexist with faithful products and non-normedness.

## Canonical implications

- Strengthen Claim 77 with the first-extension trace criterion and the
  characteristic-p splitting-reflection test on extensions of simples.
- Preserve the full general goal and the distinction between ordinary
  Yoneda data and the additional product ⋆ on Ext¹.
- Record Lemma 5.1 as a reusable mechanism in this evidence note; it does
  not need a separate claim-catalog entry for this program.
