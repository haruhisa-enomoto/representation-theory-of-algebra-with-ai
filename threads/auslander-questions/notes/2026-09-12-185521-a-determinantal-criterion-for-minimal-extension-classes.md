# A determinantal criterion for minimal extension classes

Date: 2026-09-12T18:55:21+09:00
Agent: /root

Status: proved/agent, using classical Auslander–Reiten duality.

For a finite-dimensional algebra over an algebraically closed field,
the pairs of indecomposable modules admitting a minimal extension can
be recognized by a finite determinantal criterion. It also computes
the dimension of the entire space of such classes, with zero included.
This is an effective answer to the general question preceding AUS-071,
now separately recorded as AUS-078. It is not a classification of the
algebras or their indecomposable modules up to isomorphism.

## The original question

Auslander and Reiten ask when, for indecomposable modules A and V,
Ext¹_Λ(V,A) has a minimal element. A minimal element is a nonzero
extension whose pullback to every proper submodule of V is zero.
Equivalently, 0→A→E→V→0 is nonsplit but splits over every proper
submodule of V. The zero class together with these elements is a
vector subspace, denoted here by MinExt(V,A).

The source is Maurice Auslander and Idun Reiten, *Representation
theory of Artin algebras IV. Invariants given by almost split
sequences*, Communications in Algebra 5(5) (1977), 443–518,
[DOI](https://doi.org/10.1080/00927877708822180), the last paragraph
of §1, printed p. 452. The retyped copy has the definition on PDF
p. 3 and the question on p. 5. The paragraph then asks the more
specific proper-quotient question already refuted in AUS-071.
The [earlier proof](2026-09-12-104036-a-dynkin-counterexample-to-the-minimal-extension-question.md)
explicitly left the general characterization separate.

The source is not asking for the socle of the whole Ext functor:
proper monomorphisms are tested, whereas arbitrary nonretractions
are not. This distinction is essential below.

## The criterion

Let k be algebraically closed, Λ a finite-dimensional k-algebra,
and A,V nonzero indecomposable finite left Λ-modules. If A is
injective, MinExt(V,A)=0. Otherwise put

    B=τ⁻A=Tr DA,       H=Hom_Λ(B,V),       h=dim_k H.

Here D is k-linear duality and Tr is the transpose from a minimal
projective presentation. B is indecomposable and nonprojective.
Choose a basis f₁,…,f_h of H and bases of the underlying vector
spaces. Regard the f_i as n-by-m matrices, where m=dim_k B and
n=dim_k V, acting on columns. Define

    F(x)=x₁f₁+⋯+x_h f_h,
    I=the ideal of all n-by-n minors of F(x) in k[x₁,…,x_h].

When n>m there are no such minors and I=(0). A subscript 1 on a
homogeneous ideal means its space of homogeneous linear polynomials.

**Theorem.** Under the Auslander–Reiten pairing, identifying linear
polynomials in x with linear functionals on H, there is an isomorphism

    MinExt(V,A) ≅ (√I)₁.                                      (1)

In particular a minimal element exists exactly when (√I)₁≠0,
and its dimension is dim_k(√I)₁. If H=0, both spaces are zero.

Thus the answer uses one translate, one finite Hom space, maximal
minors and an ideal radical. It has no remaining quantifier over
modules or submodules of unboundedly varying presentations. Over
an effectively presented algebraically closed field supporting
polynomial ideal operations, radical and Gröbner-basis algorithms
give a terminating decision procedure. The identity (1) holds over
every algebraically closed field, without an effectiveness assumption.

## Proof

Write P(B,W) for the maps B→W factoring through a finite
projective module, and underline Hom for the quotient by these maps.
Auslander–Reiten duality gives, naturally in W,

    Ext¹_Λ(W,A) ≅ D underline Hom_Λ(B,W).                       (2)

One checked source is Auslander, *Applications of morphisms
determined by modules*, Proposition 2.7, retyped PDF p. 9. Take
X=B, Γ=End(Tr B), and the injective left Γ-module E=D(Γ_Γ).
The two Hom_Γ expressions in that proposition become D Tr B=A
and D underline Hom(B,W), respectively. The absence of injective
summands in A ensures the indicated identification with D Tr B.

Let N⊂H be the k-linear span of the nonsurjective maps B→V.
For every proper inclusion i:U→V, naturality in (2) identifies
restriction Ext¹(V,A)→Ext¹(U,A) with the dual of composition

    underline Hom(B,U) → underline Hom(B,V).

Every map in the image has proper image in V. Conversely, every
nonsurjective map factors through its proper image submodule.
It follows that MinExt(V,A) is the annihilator of the image of N
in underline Hom(B,V).

We now show that P(B,V)⊂N, so that this is simply N⊥⊂H*.
In fact, a map B→V factoring through a projective cannot be
surjective. Suppose it factors as B→P→V and is surjective.
Let π:P(V)→V be a projective cover. Projectivity of P lifts P→V
to P→P(V). The composite b:B→P(V) then satisfies πb surjective.
Since ker π is superfluous, im b+ker π=P(V) forces b surjective.
This splits because P(V) is projective. The nonzero projective
P(V) would therefore be a summand of the indecomposable
nonprojective B, a contradiction. Consequently

    MinExt(V,A) ≅ N⊥.                                         (3)

The nonsurjective maps in H are exactly the k-points of the
affine variety V(I). A linear functional annihilates their span
if and only if its polynomial vanishes on V(I). By Hilbert's
Nullstellensatz this is equivalent to membership in √I.
Restricting to homogeneous degree one proves (1).

I is homogeneous, hence so is √I. A reduced Gröbner basis of
√I can be chosen homogeneous. Its linear members form a basis
of (√I)₁: higher-degree members cannot contribute in degree one,
and the distinct linear leading monomials give independence.
This proves the asserted terminating procedure whenever the
coefficient field is supplied with effective ideal operations.
The algorithm computes the whole space, not merely one necessary
condition. Via (2), its nonzero vectors give precisely the requested
extension classes. The construction of (2) can be implemented with
finite presentations if explicit sequences are also wanted. ∎

## A smaller calculation on the tops

The rank calculation can be reduced to semisimple tops. Write

    top B=⊕_i S_i^{m_i},       top V=⊕_i S_i^{n_i}.

Since k is algebraically closed, End(S_i)=k. A map B→V is
surjective precisely when its map on tops is surjective, by
Nakayama's lemma. For each i with n_i>0, let F_i(x) be the
n_i-by-m_i matrix induced on the S_i-multiplicity spaces and
I_i its ideal of maximal minors. Formula (1) is equivalently

    MinExt(V,A) ≅ ⋂_{i:n_i>0} (√I_i)₁.                        (4)

Indeed, failure of surjectivity is the union of the rank-deficient
loci for the F_i. One may use the product of the I_i to define
this union; their sum would define an intersection and is wrong.
If m_i<n_i, I_i=0 and the answer is immediately zero.

If top V is multiplicity-free, every n_i is one. The I_i are
already generated by linear forms. For the induced linear map

    L_i:H→Hom_k(k^{m_i},k),

formula (4) becomes the ordinary linear-algebra calculation

    MinExt(V,A) ≅ ⋂_{i:n_i=1} im L_i*.                        (5)

In particular, if V has simple top, minimal elements exist if
and only if V is a quotient of B, and their space has dimension
rank L_i. Thus the proper-quotient assertion of AUS-071 is true
for every endpoint with simple top. The D₄ counterexample has
two different simple summands in its top, and (5) explains the
failure: its two relevant lines in H* are distinct.

If top B≅top V, all F_i are square. Formula (4) says more
explicitly that a minimal element exists if and only if there
is one nonzero linear form ℓ such that, for every i with n_i>0,

    det F_i(x)=c_i ℓ(x)^{n_i}       with c_i∈k×.               (6)

The minimal space then has dimension one. To see this, a
nonzero linear form in √(det F_i) forces every irreducible
factor of det F_i to be associated to that linear form; the
converse is immediate. Any identically zero determinant makes
the answer zero. This supplies a direct factorization criterion
in this common case.

## Boundary examples and exact checks

The following examples have elementary descriptions over every field.
The general theorem is used only over algebraic closures.

1. For Λ=k[t]/(t³) and A=V=Λ/(t²), B=V. In the basis of
   multiplication by t and by 1, F(x) has determinant x₂².
   Thus I=(x₂²), √I=(x₂), and dim MinExt(V,A)=1. Taking I₁
   instead of (√I)₁ would incorrectly give zero.
2. For the same algebra, A=k and V=Λ/(t²), B=k. Every map
   B→V is nonsurjective, so MinExt(V,A)=0 even though
   dim Ext¹(V,A)=1. The matrix has too few columns for a
   surjection, and I=0.
3. For the Kronecker quiver 1⇉2, let B have dimension (2,1)
   and arrow maps (1,0) and (0,1), let A=τB and V=S₁.
   End(B)=k and B is nonprojective. Every nonzero map B→S₁
   is surjective. Hence I=(x₁,x₂), and MinExt(S₁,A) is
   two-dimensional. Since S₁ is simple, all its extensions
   are minimal or zero, in agreement with dim Ext¹(S₁,A)=2.
4. For the D₄ pair in the [AUS-071 proof](2026-09-12-104036-a-dynkin-counterexample-to-the-minimal-extension-question.md),
   write B=C and V as there. H has coordinates x,y. The maps
   at vertices 1 and 2 are x,y and at vertex 3 are (x,y).
   The full-matrix maximal-minor ideal is (x²y,xy²), whose
   radical is (xy). It has no linear part. This recovers the
   negative answer without enumerating V's submodules.

The [verification program](../../../experiments/auslander-questions/minimal_extension_determinants.py)
uses QPA for translates and Hom spaces, and Singular for minors,
radicals and reduced Gröbner bases. Six pairs, including the
four above and the injective-coefficient and zero-Hom boundaries,
were checked over Q and F₂. All twelve checks passed. The
[computation record](../../../results/auslander-questions/minimal-extension-determinants.md)
gives the exact command and conventions. These base fields are
perfect, so radicals and their linear-part dimensions commute
with extension to their algebraic closures. This is a geometric
calculation, not enumeration of rational or finite-field points.
The proof above, rather than these twelve examples, establishes
the unrestricted theorem.

## Sources and literature boundary

The original question and duality input were visually checked:

- `references/derived/text/benson-auslander-reiten-representation-theory-of-artin-algebras-iv-retyped.txt`,
  lines 100–118 and 269–273, with
  `references/derived/pages/representation-theory-of-Artin-algebras-IV-retyped_p5.png`;
- `references/derived/text/auslander-applications-morphisms-determined-modules.txt`,
  Proposition 2.7 at lines 685–705, and
  `references/derived/pages/applications-of-morphisms-determined-by-modules-retyped_p9.png`.

The complete source DOI citation query already made on September 12
is reused: 222 Semantic Scholar records, 216 OpenAlex records and
238 deduplicated entries, in
`data/auslander-questions/minimal-extension-counterexample-citations.json`.
The titles were screened again for minimal elements, extensions,
functors and determined morphisms. Focused public searches did not
identify this exact determinantal answer. Zhu's 2026 survey,
*Morphisms Determined by Objects and Minimal Determiners*,
[publisher abstract](https://doi.org/10.1007/978-3-032-09460-5_13),
was identified; only its abstract and references were accessible
and checked, not the chapter's full text. Its title uses a
different notion of minimality and is not evidence for either
settlement or nonsettlement of the present question.

This is an agent deduction from classical duality and the
Nullstellensatz. No claim of publication priority or owner checking
is made. Over general Artin rings, (3) has an appropriate duality
formulation, but the algebraically closed determinantal criterion
is the scope established here.

## Canonical implications

AUS-078 records the distinct general characterization request in
the paragraph preceding AUS-071. Claim 62 gives an exact finite
criterion and an effective decision procedure in the stated field
setting, together with the linear criterion for multiplicity-free
tops. This answers the pairwise existence question in effective
form throughout the owner's algebraically closed scope. It does
not assert a structural classification of all indecomposable
modules. AUS-071 remains the separate universal assertion already
refuted; it is not counted as a new resolution.
