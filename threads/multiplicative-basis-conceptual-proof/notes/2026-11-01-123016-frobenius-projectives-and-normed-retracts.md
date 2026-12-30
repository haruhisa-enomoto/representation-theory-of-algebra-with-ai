# Frobenius, projective objects, and normed algebra retracts

Date: 2026-11-01T12:30:16+09:00
Agent: Codex
Status: proved/agent; constructing-agent arguments, not independently audited
or owner-checked. No novelty claim.

## 1. Scope and the categorical statement

Let k be algebraically closed and C=mod A for a finite-dimensional k-algebra.
Write S_i for representatives of the simples and P_i for their projective
covers. All products below are k-bilinear and exact in each variable, with
coherent associativity and symmetry, and need not have a unit. Consider the
following conditions on such a product ⊙:

    S_i⊙S_j ≅ 0 if i≠j,       S_i⊙S_i ≅ S_i;                 (1.1)
    S_i⊙M is semisimple for every i and M.                    (1.2)

We call these the simple-object conditions, only as shorthand in this note.
No structure on projective evaluation functors is included in the data.

Suppose char k=p>0. Let τ be the cyclic permutation on M^{⊙p}, and put

    N=1+τ+⋯+τ^{p−1},
    Fr(M)=ker(1−τ)/im N.                                    (1.3)

The quotient is defined since (1−τ)N=0. A morphism f induces Fr(f) through
f^{⊙p}. This is degree-zero cyclic Tate cohomology of the p-fold product.
The operation is Frobenius-semilinear, not k-linear.

**Theorem 1.1.** In positive characteristic, A has a normed multiplicative
basis if and only if C admits a product satisfying (1.1)–(1.2) such that
Fr sends projective objects to projective objects. It is enough to require

    Ext¹_C(Fr(P),S_i)=0 for every i,     P=⊕_i P_i.           (1.4)

For a fixed product satisfying (1.1)–(1.2), Fr is automatically additive,
exact, faithful, and fixes the simple objects up to isomorphism. The extra
projectivity condition is equivalent to Fr being an equivalence, or just
being essentially surjective. These equivalences are proved below, including
the missing coherence of the evaluation functors.

The theorem covers arbitrary dimension, representation type, and radical
length in characteristic p>0. It replaces explicit reducedness of coefficient
algebras by an operation and an Ext¹ test on C, and removes the additional
evaluation-coherence data. Nevertheless it still asks for an auxiliary
product, and its proof uses tensor reconstruction. It does not complete the
full intrinsic-recognition goal, in particular in characteristic zero.

## 2. Simple objects supply the strong evaluation functors

**Lemma 2.1.** In every characteristic, (1.1)–(1.2) imply that the exact
functors U_i=Hom_C(P_i,−) admit coherent isomorphisms

    U_i(M⊙N) ≅ U_i(M)⊗_k U_i(N)

respecting associativity and the ordinary vector-space symmetry.

**Proof.** Fix S=S_i. Exactness and a composition series show that S⊙M
belongs to add S: all of its composition factors are S by (1.1), and it is
semisimple by (1.2). The product restricts to add S, and End(S)=k.

Choose an isomorphism m:S⊙S→S. Identify add S with finite-dimensional vector
spaces by Hom(S,−). Bilinearity and m identify the restricted product with
the usual tensor product. A natural associator on that product is a scalar
a∈k×, determined on (k,k,k). The pentagon says a²=a³, so a=1. The symmetry
is likewise a scalar s, and the hexagon now gives s=s², so s=1. Consequently
m is associative and commutative in the original category. It makes add S
a symmetric monoidal category with unit S, equivalent to vector spaces.
This argument uses the restricted product only; it does not assert that C
has a unit.

The functor L_i(M)=S⊙M takes values in add S. The shuffle of the two middle
factors, followed by m on the two copies of S, gives natural isomorphisms

    (S⊙M)⊙(S⊙N) → S⊙(M⊙N).

Their associativity and symmetry follow from those of m and the coherence
of ⊙. Thus L_i is strong symmetric semigroupal. Composing with the monoidal
equivalence Hom(S,−):add S→Vect_k gives such a structure on

    F_i(M)=Hom_C(S_i,S_i⊙M).

This functor is exact, and dim F_i(S_j)=δ_ij. To identify it with U_i,
choose v∈F_i(P_i) mapping to a nonzero vector of F_i(S_i) under the
projective cover. The natural map

    Hom_C(P_i,M) → F_i(M),       f ↦ F_i(f)(v)

is an isomorphism on simples. Both sides are exact, so induction on length
makes it an isomorphism on every object. Transport the coherent product
isomorphisms along this natural isomorphism. This proves the lemma. □

Conversely the strong evaluations and semisimple-factor axiom of Claim 77
give (1.1)–(1.2), by evaluating on simples. Thus the extra evaluation
structures in that claim can be obtained rather than assumed.

## 3. Tate cohomology and the coefficient Frobenius

Use Lemma 2.1 and the reconstruction in
[the tensor note](2026-11-01-085125-tensor-recognition-of-normed-multiplicative-bases.md),
§§2–4. Replace A by its basic Morita representative End_C(⊕P_i). Set

    H_ij=Hom_C(P_j,P_i),       K_ij=Hom_C(P_i,I_j)=D H_ij.

The H_ij have coassociative cocommutative diagonals Δ, composition respects
Δ, and Δ(e_i)=e_i⊗e_i. The K_ij are finite-dimensional commutative
associative algebras, possibly nonunital, with multiplication dual to Δ.
No reducedness is assumed. The radical J satisfies Δ(J)⊆J⊗J cornerwise.

For a finite-dimensional vector space V in characteristic p, the map

    v ↦ [v^{⊗p}]

identifies its Frobenius twist with ker(1−τ)/im N in V^{⊗p}. Here the twist
is the vector space generated by symbols [v] with
[v+w]=[v]+[w] and [cv]=c^p[v]. To prove the assertion, choose a basis of V.
The cyclic orbits of basis p-tuples have length one or p. The length-one
orbits are exactly the constant tuples. On each length-p orbit, the invariant
sum is the image of N, so it contributes nothing to the quotient. Constant
tuples survive and give a basis. The mixed terms in (v+w)^{⊗p} are sums of
length-p orbits, proving additivity of the displayed map. Its construction
is independent of the temporary basis and natural in V.

Since U_i is exact and strong symmetric semigroupal, this proves

    U_i(Fr M) ≅ U_i(M)^(1).                                (3.1)

Joint faithfulness of the U_i shows that Fr is additive, exact and faithful,
with Fr(cf)=c^p Fr(f). It also shows Fr(S_i)≅S_i.

Let σ(c)=c^p. Perfectness of k defines a σ⁻¹-semilinear map V on each H_ij
by the identity

    ⟨V(h),x⟩^p = ⟨h,x^p⟩       (h∈H_ij, x∈K_ij).         (3.2)

Indeed the right side is additive and σ-semilinear in x, so its unique
p-th root is a linear functional of x. The map V is additive and
σ⁻¹-semilinear in h. This is the dual Verschiebung; this note uses only
formula (3.2), without Witt-vector structures.

Composition H_ij⊗H_jl→H_il is a coalgebra map, so its dual is an algebra
map K_il→K_ij⊗K_jl. Taking p-th powers commutes with this dual map, and
Frobenius on a tensor product is the tensor product of Frobenius maps.
Dualizing gives

    V(fg)=V(f)V(g),       V(e_i)=e_i.                       (3.3)

Thus V is a unital σ⁻¹-semilinear algebra endomorphism of the basic algebra.
It preserves J and every J^r: these are subcoalgebras cornerwise, so the
dual restriction maps commute with Frobenius.

The action on Fr(M), using (3.1), is

    [m^{⊗p}] a = [(m V(a))^{⊗p}].                         (3.4)

Here the formula is first read in matching vertex components and then
extended over their direct sum. For verification, expand the iterated
diagonal of a in any basis of its H corner. Cocommutativity makes the
coefficients constant on cyclic orbits. Terms on nonconstant p-tuples
are norms and vanish in Tate cohomology. The coefficient of h^{⊗p} is
the pairing with the p-th power of the dual coordinate of h. Taking its
p-th root gives exactly (3.2), proving (3.4).

In particular,

    ker V annihilates Fr(M) for every M,
    ann_A Fr(A)=ker V.                                    (3.5)

The second equality follows by taking m=1 in (3.4). The same statement
uses the basic projective generator under Morita equivalence.

## 4. Proof of the projectivity criterion

For a finite-dimensional commutative algebra K, including a nonunital one,
Frobenius is injective exactly when K is reduced. If a nonzero nilpotent x
exists, a suitable nonzero power of x has p-th power zero. The converse is
immediate. Over perfect k, finite-dimensional semilinear injectivity and
surjectivity are equivalent. Duality in (3.2) therefore gives

    V is bijective ⇔ every K_ij is reduced.                 (4.1)

If V is bijective, (3.4) realizes Fr as restriction along a semilinear
algebra automorphism together with scalar twisting. It is consequently
an equivalence of additive categories, σ-semilinear on morphisms.

Conversely suppose Fr(P) is projective for the basic projective generator
P. Exactness and Fr(S_i)≅S_i give epimorphisms Fr(P)→S_i for all i.
A projective module surjecting onto S_i contains P_i as a summand, so
Fr(P) is a projective generator and is faithful. By (3.5), ker V=0.
Equation (4.1) proves reducedness. If instead Fr is essentially surjective,
a faithful projective generator is isomorphic to some Fr(M); (3.5) again
gives ker V=0. Thus all the equivalences asserted in §1 hold.

For any finite module X, projectivity is equivalent to Ext¹(X,S_i)=0 for
all simple S_i. For example, take a minimal projective cover Q→X with
kernel Ω⊆rad Q. If Ω≠0, choose a nonzero quotient Ω→S_i. Every Q→S_i
vanishes on Ω, so this quotient gives a nonzero class in Ext¹(X,S_i).
This proves the equivalence with (1.4).

Finally the diagonal product furnished by a normed basis has reduced K_ij,
so it satisfies the projectivity condition. Conversely (4.1) supplies the
remaining hypothesis of the tensor-reconstruction theorem, which recovers
a normed basis. The Morita invariance proved there handles nonbasic A.
This completes the proof of Theorem 1.1. □

## 5. A normed retract from an arbitrary such product

This section works in every characteristic. Fix a product satisfying
(1.1)–(1.2), and fix the coherent evaluations obtained in §2. The resulting
retraction is canonical relative to these reconstructed coefficient
coalgebras; independence from all reconstruction choices is not asserted.

**Theorem 5.1.** There is a unital algebra retraction π:A→B⊆A, where B has
a normed multiplicative basis, ker π⊆J, and

    π(J^r)=(rad B)^r=B∩J^r       for every r≥1.             (5.1)

Here A denotes the basic representative used in reconstruction. If all
corner diagonals Δ are injective, then for every i,j,r≥0,

    e_i J^r e_j≠0 ⇔ e_i (rad B)^r e_j≠0,                 (5.2)

where the zeroth powers mean A and B. In particular A and B have equal
Loewy length in this case. Equality of dimensions of these spaces is not
asserted.

**Proof.** For any finite-dimensional commutative, possibly nonunital,
algebra K, let E(K) be the linear span of its idempotents. Unitization and
the local-factor decomposition of a commutative Artinian algebra show that
the quotient K→K_red=K/Nil(K) restricts to an algebra isomorphism

    E(K) ≅ K_red.

More explicitly, in each local factor idempotents are 0 and 1. An ideal
of that factor either contains 1, and is the entire factor, or consists
of nilpotents. Apply this to the ideal K in its unitization. The primitive
idempotents of K_red lift uniquely in K, and their linear span is E(K).
This gives a canonical algebra section K_red→K.

Every algebra homomorphism sends idempotents to idempotents and nilpotents
to nilpotents, including homomorphisms that do not preserve units. Hence
the splitting is natural. Over algebraically closed k it also respects
tensor products:

    E(K⊗L)=E(K)⊗E(L).

Indeed K=E(K)⊕Nil(K) and similarly for L; the summands of K⊗L with at
least one nilpotent factor form a nilpotent ideal, and the remaining
subalgebra E(K)⊗E(L) is a product of copies of k.

Dualize this splitting for K=H*. It gives a natural coalgebra projection
π_H:H→B_H⊆H, where B_H=(K_red)* is the span of all nonzero group-like
elements of H. Naturality and tensor compatibility show that every
coalgebra map H⊗L→G respects these projections. Applying this to
composition assembles the corner projections into an algebra retraction
π:A→B. The e_i are group-like and fixed, so the retraction is unital.

The radical corners are subcoalgebras. Naturality therefore gives π(J)⊆J,
and π acts identically on A/J, whose diagonal corners are the one-dimensional
coalgebras generated by the e_i. Thus ker π⊆J and rad B=B∩J=π(J).
Multiplicativity and surjectivity give π(J^r)=(rad B)^r. Since π fixes B,
this also gives B∩J^r=(rad B)^r.

The group-like bases in the B corners multiply into those bases or zero.
Any subcoalgebra of a diagonal group-like coalgebra is spanned by the
group-likes it contains, by applying coordinate functionals to Δ(w).
Apply this to B∩J^r. It proves radical compatibility and hence normedness
of the basis of B.

Finally, injectivity of Δ on H is equivalent to K²=K. A finite-dimensional
commutative algebra with K²=K has a unit: in the unitization decomposition
above, the remaining nilpotent ideal factor would satisfy N²=N and must
be zero. Thus H is counital. A nonzero subcoalgebra W of H inherits that
counit, and W* is a nonzero unital commutative Artinian algebra. It has a
character over k, so W contains a nonzero group-like. Taking
W=e_iJ^r e_j and using (5.1) proves (5.2). □

The retraction is not a converse test for normedness of A. Every basic A
admits the product given by Δ(e_i)=e_i⊗e_i and Δ(J)=0; its retract B is
just the primitive-idempotent subalgebra. The exact-retract counterexamples
of Claim 87 also prohibit such an inference in the other direction.

## 6. The eventual Frobenius image

Return to characteristic p>0. Choose h with

    p^h ≥ 1+max_ij dim K_ij.

This exponent kills Nil(K_ij) in every corner. On E(K_ij), raising to the
p^h-th power is a semilinear automorphism. Thus (3.2) gives

    im V^h=B,       ker V^h=ker π=:I,
    π=(V^h|_B)⁻¹ V^h.                                    (6.1)

This also proves that the last expression is k-linear, despite its two
semilinear factors. Formula (3.4), iterated h times, implies that every
Fr^h(M) is annihilated by I. Conversely, on the full subcategory of modules
annihilated by I, Fr is an equivalence: identify A/I with B, and use that
V|_B is a semilinear automorphism. Consequently

    essential image of Fr^h = {M∈mod A:MI=0} ≅ mod B.      (6.2)

In particular this essential image and the ideal I=ann_A Fr^h(A) are
determined by the product, independently of the choices used to describe
its coefficient coalgebras. The embedded subalgebra B is not claimed to
be independent of those choices. The subcategory in (6.2) is full and
abelian with exact inclusion, and is closed under subobjects and quotients.
It is not generally closed under extensions in mod A: it contains all
simples, so extension closure would make it all of mod A.

The loss of information has a precise meaning: Fr is always exact and
faithful, but it can make every module factor through a proper normed
retract. Preservation of projectivity rules out this loss.

## 7. A proper retract and a non-normed example in every characteristic

The 16-dimensional example in §8 of the tensor note extends verbatim to
an algebraic closure of F(t), where F is the prime field of any characteristic
and λ=t. Its vertices are 0,1,2, with corner bases x_0,…,x_4 from 0 to 1,
y_0,…,y_4 from 1 to 2, and z_0,z_1,z_2 from 0 to 2. The only nonzero
radical products are

    x_0y_0=z_0,  x_1y_1=z_1,  x_2y_2=z_2,
    x_3y_3=z_1−z_2,  x_4y_4=z_1−λz_2.

Take each subscript-zero element to be group-like; every other x_r,y_r,z_r
is primitive relative to its corresponding subscript-zero element, for
example Δ(x_r)=x_0⊗x_r+x_r⊗x_0. These diagonals are injective and preserve
products in every characteristic. They give the required product on mod A.

The contraction determinant remains

    a b c(b−c)(b−λc).

It has four distinct concurrent lines whose unordered cross-ratio is the
six-element orbit of λ (with possible repeated values in special cases),
and one line outside their common point. Every member of that orbit is
transcendental over F. A normed basis would give a form of this radical
multiplication tensor over F, since its structure constants are 0 and 1.
The five lines would then be defined over the algebraic closure of F, and
their cross-ratio would be algebraic over F. This contradicts λ=t. The
argument is valid also in characteristic two: the four lines remain
distinct and the cross-ratio remains transcendental.

The retract B is spanned by e_0,e_1,e_2,x_0,y_0,z_0, and is the path algebra
of 0→1→2. Its dimension is 6, whereas dim A=16. It retains the supports
of every radical power, as (5.2) predicts. In characteristic p the other
coefficient directions are square-zero, so one Frobenius step already has
essential image mod B. Fr is exact and faithful but fails to preserve
projectives. This is a symbolic example; no numerical computation is used.

The failure has a small explicit Ext witness. For the right projective
P_1=e_1A, put M=P_1/span{y_1,…,y_4}. Formula (3.4) gives

    Fr(P_1) ≅ M ⊕ S_2^4.

The projective cover P_1→M has kernel S_2^4⊆rad P_1. Since P_2=S_2 is
projective, the minimal-cover calculation gives

    dim Ext¹_A(Fr(P_1),S_2)=4.

All modules over A have projective dimension at most two. Indeed rad P_1
is a sum of S_2, and rad P_0 is supported on vertices 1 and 2, whose
full subalgebra is hereditary and whose projectives remain projective over A.
The simple resolutions then give global dimension at most two. Thus
replacing projectivity in Theorem 1.1 by finite projective dimension would
fail, even with injective diagonals.

## 8. Literature comparison and the remaining boundary

Pavel Etingof and Victor Ostrik, *On the Frobenius functor for symmetric
tensor categories in positive characteristic*,
[arXiv:1912.12947v1](https://arxiv.org/abs/1912.12947v1), develop precisely
the cyclic-power operations underlying (1.3). In the locally stored source
`references/items/arxiv/1912.12947v1/source/arxiv-source.tex`, lines 478–485
define E_i=ker D^i/im D^{p−i}; lines 541–560 apply them to the cyclic action
on X^{⊗p} and prove additivity. Our operation is their G_1 because
(1−τ)^{p−1}=N in characteristic p. The source has a Vec-valued notation
at this definition, but the subsequent long exact sequence and discussion
use these as objects of the original category; no reliance on that notation
is needed for our direct construction.

Their Frobenius-bijective discussion, source lines 1339–1380, relates
invertibility of Frobenius to an étale group scheme. Their main framework
has the unit and rigidity requirements of symmetric tensor categories;
our module products generally have neither. Their full Verlinde-valued
Frobenius functor is not being identified with G_1 in arbitrary tensor
categories. Here the exact strong evaluations make the direct cyclic
calculation possible. We credit the operation and Frobenius/reducedness
mechanism to their classical setting, not as a new construction.

Theorem 1.1 and the retraction statements are proved directly above. No
matching prior source for their exact nonunitful, simple-object formulation
was established by this focused comparison, and no priority is claimed.

There are two distinct remaining issues. First, no search-free intrinsic
criterion for the existence of the product has been obtained. Second,
in characteristic zero, Tate cohomology of a finite cyclic group is zero
by averaging, so (1.3) cannot supply the missing test there. Replacing the
coefficient reducedness by projectivity of this operation is genuine
additional categorical information in positive characteristic, but not
a resolution of the full goal.

## Canonical implications

- Strengthen Claim 77 by deriving evaluation coherence from the simple-object
  conditions and adding the positive-characteristic projectivity/Ext¹ test.
  Retain its reconstruction assessment and the full unresolved target.
- Strengthen Claim 78 to the algebraic closure of F(t) for every prime field F.
- Record the normed retract and eventual Frobenius image as an independently
  reusable result; neither gives an unconditional recognition criterion.
