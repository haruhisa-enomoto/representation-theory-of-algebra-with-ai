# What the identities among relations have to prove

Date: 2026-12-16T19:49:33+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be split basic finite-dimensional directed over any field.
Let F=C⊗_A− be an exact fully faithful self-embedding preserving
Ext¹ on A-mod with strictly positive multiplicity matrix T of
size at least two. Write

    𝓗=colim_F A-mod,        E=colim_s End_{right A}(C^{⊗s}),
    Q=Hom_{right A}(C,A),   Γ X=Q⊗ᴸ_A X⊗ᴸ_A C.

Use Γ₀ for the ordinary right exact functor on bimodules.
All projectives below are finite bimodule projectives. Use
homological indices. Call a complex P of projectives in degrees
0,1,2 with H₀=A and H₁=0 a beginning of the diagonal.

**Theorem.** The following conditions are equivalent.

1. Ext² in 𝓗 is finite dimensional on all pairs.
2. Tor₂^A(E,E)=0.
3. There are a beginning P, a comparison a:ΓP→P inducing an
   isomorphism on H₀ and a submodule I⊂V=ker(P₂→P₁) such that,
   for V′=ker(ΓP₂→ΓP₁) and m=H₂(a):V′→V,

       m is onto,            im(Γ₀ I→V′)=m⁻¹(I).                        (1)

   One can use minimal terms through the relations plus an
   extra projective mapping to zero in degree two.

Now assume also the vertex multiplicities, scalar units and
two path prescriptions of [Part 1, the paths needed in Part 3](2026-12-12-gorenstein-symmetry-simplified-proof.md#the-paths-needed-in-part-3).
These are conditions on the matrices of paths under F.
No particular presentation of the relations of A, lift of the
relations or list of their identities is assumed. Then 1–3
are further equivalent to **each** of the following.

4. 𝓗 is a bounded heart of a triangulated category with
   finite-dimensional maps in degree two between heart objects.
   No enhancement or symmetry of this category is required.
5. F itself has an enhanced fully faithful lift with bounded
   heart A-mod, proper category and heart maps zero above degree
   three, equivalently a dg matrix lift as in [the partial
   diagonal theorem](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md).
6. For some l>0, F^l has such a lift, even allowing any fixed
   finite bound in place of three.

In fact for each integral χ with TᵗχT=χ, in 5 one can take
Euler matrix χ+BJ for all sufficiently large B divisible by
the two exchange sizes. Here J(X,Y)=b(X)p(Y)−p(X)b(Y) as in
[the area calculation](2026-12-16-194543-harder-narasimhan-polygons-from-the-elimination-in-the-counterexample.md). Allowing heart maps in degree
four realizes χ itself.

If the ordinary image admits the [finite recognition tests](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md#5-applying-the-criterion-at-an-arbitrary-period),
any of 1–6 therefore gives an ordinary counterexample to
Gorenstein symmetry over the given field. The path multiplicities
have determinant one, and the image is proper by positivity.
In the absence of the path assumptions only 1 ⇔ 2 ⇔ 3 and
the necessary implications 6 ⇒ 4 ⇒ 1 are claimed in general.

## 1. From finite second extensions to the exact input of the elimination

The equivalence 1 ⇔ 2 is [the partial resolution criterion](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md).
Use the [finite truncation lemma](2026-12-16-173631-the-first-infinite-yoneda-degree-and-the-first-novikov-homology.md#1-a-finite-truncation-and-a-uniform-bound)
at r=2. It gives a finite perfect X in homological degrees
0 through 2 **on homology**, with H₀=A, H₁=0 and a map

    ΓX→X

inducing isomorphisms through degree two. Indeed the inverse
system of the Γ^j A already has these first two homologies
A,0, by the counit through degree one. Take a minimal projective
representative of X and retain the first three terms P. Use
a chain representative of the map and restrict to the beginning.
Write I for the image of the differential in degree three.
Then the given isomorphism in degree two is precisely

    V′ / im(Γ₀ I→V′)  ≃  V/I.                                         (2)

Here Γ₀ preserves the surjection onto I but need not preserve
its inclusion. Thus the inverse image condition is automatic.
Surjectivity of m alone could still be missing.

Take a projective Z having N copies of every projective
symbol. For large N there is a surjection

    ΓZ ↠ I⊕Z.

Indeed every multiplicity in ΓZ is at least N times the square
of the number of vertices, by the formula Tᵗ counts(Z) T.
Add Z to the second term P₂ with zero outgoing differential,
enlarge I to I⊕Z and extend the comparison on ΓZ by the
displayed surjection followed by the inclusion. This is a
chain map. It leaves (2) unchanged and makes m onto, since
before the change m(V′)+I=V. This proves 3.

The cone of a is now exact except in degree three, where it
has U=ker m. Split successively from degree zero up. It
follows that U is projective and splits off ΓP₂. Thus
V′=U⊕V with m the projection, and

    im(Γ₀ I→V′)=U⊕I,
    counts(U)=Tᵗ α T − α,          α=counts(P₀−P₁+P₂).                (3)

This is precisely the input that the long identity calculation
in the example is designed to produce.

## 2. Necessity without any path assumptions

For 3 ⇒ 1 truncate the beginning by dividing its second term
by I to get a complex X. Computing Γ with a projective
representative continuing P by a cover of I and its successive
syzygies gives ΓX→X invertible through degree two, by (1).
For the map use a on the first three terms followed by the
quotient and zero above them, which respects the boundaries
by (1).

For any M=[Y,Z]=Homₖ(Y,Z) with Y,Z in A-mod the quotient
X→A induces an injection

    Ext²_A(Y,Z) ↪ Hom_{D(Aᵉ)}(X,M[2]).

Indeed its fibre is in homological degrees ≥2, and the source
identifies with Ext²_{Aᵉ}(A,M). Replacing Y,Z by their images
under F does not change the dimension on the right, by
adjunction and the isomorphism on the truncation of ΓX.
The direct limit of the left sides therefore has bounded
dimension. Yoneda extensions are computed by this limit,
giving 1.

For 4 ⇒ 1 the canonical realization of two-extensions by
triangles is injective in every heart. Concretely write an
extension as the splice with 0→K→B→Y→0. If its class from
Y to Z[2] vanishes, the class from K to Z[1] comes from
B by exactness. Such maps are all realized by extensions
in the heart, so the splice is Yoneda zero. For 6 ⇒ 4 take
the triangulated union along the lift. The embeddings are
t-exact by boundedness. The union has the stated bounded
heart by cofinality, and maps are unchanged after passing
to a common stage.

## 3. Sufficiency with the path data

Apply the [two-term elimination of Part 3](2026-12-12-gorenstein-symmetry-simplified-proof.md#part-3-removing-the-discrepancy-by-two-extra-degrees)
to (3), using I in place of its submodule of identities.
For clarity the new input consists solely of finite projective
lists, the projection U⊕V→V, and generators of I with image
U⊕I under substitution. Choose W₀,H₀ with count difference
α−χ. The complement counts match since

    Tᵗ(α−χ)T − (α−χ) = counts(U).

The scalar-unit injection from ΓW₀ and the surjection onto
ΓH₀⊕U⊕I use only the indicated generators and (3). The
latter permits lifting maps from projectives. The path
factorization and block inverse there therefore give sums
W,H, enlarged by B copies of the two [pure lists](2026-12-16-194543-harder-narasimhan-polygons-from-the-elimination-in-the-counterexample.md#1-the-area-formula-at-one-stage),
a differential D:W→H⊕I and a comparison

    [ΓW → ΓH⊕U⊕V] → [W → H⊕V]

invertible on homology. The right component is the projection
m on U⊕V, with zero H component there. All its other values
are maps from ΓH to H⊕V. Consequently this comparison extends
to the full four-term complex with second term P₂⊕H, third
term W and lower maps from P, using a on ΓP and the indicated
maps from ΓH into cycles. The displayed comparison on cycles
computes exactly degrees three and two. This proves Γ-invariance
of the partial diagonal. Its counts are χ+BJ.

The [realization by triangular generators](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md#2-building-an-action-from-an-isomorphism-of-ordinary-complexes)
now yields 5. In particular no pre-existing substitution on
a free presentation is needed. For the assertion with degree
four use the pure two-term complex on B copies shifted up by
one more homological degree, and the [linear extension of the
substitution](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md#1-any-invariant-pairing)
which cancels BJ. Finally 5 implies 6.
