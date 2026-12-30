# Finite scalar twists and exact retracts of module categories

Date: 2026-11-01T10:39:26+09:00
Agent: Codex
Status: proved/agent; constructing-agent proofs, not independently audited or
owner-checked. Classical central-extension and character mechanisms are
identified in §6; no novelty claim.

The general recognition problem remains unresolved. This note examines
whether a categorical criterion might be inherited by split exact passage
to a smaller module category. It cannot require that permanence: an algebra
without a normed basis can be a unital algebra retract of one with a normed
basis, with exact faithful length-preserving functors in both directions.
The examples come from a general construction for finite scalar twists.
The construction also explains why the diagonal tensor product does not
restrict to the chosen retract.

## 1. A normed algebra containing a finite scalar twist as a retract

Let A be split basic and finite-dimensional over k. Fix primitive orthogonal
idempotents e₁,…,e_n, put S=⊕ke_i and J=rad A, and suppose A has a basis

    B={e₁,…,e_n} ∪ B_J

adapted to the primitive corners and all powers of J. Suppose every product
of two members of B_J is zero or α(b,c)d for another d∈B_J. Assume all
nonzero coefficients α(b,c) belong to a finite subgroup H⊆k×. Write m=|H|.
Such a subgroup is cyclic, m is invertible in k, and all its characters
take values in k. No algebraic-closure assumption is needed for this theorem.

Define a k-vector space C with basis

    e₁,…,e_n;      b_h  (b∈B_J, h∈H).

The e_i act according to the original endpoints of b. Define radical
products by

    b_g c_h = d_{ghα(b,c)}  if bc=α(b,c)d,
    b_g c_h = 0            if bc=0.

This is associative. When a triple product in A is nonzero, associativity
identifies both the final basis element and the product of its two scalar
coefficients. Those are exactly the two data in the product rule for C.
When a triple product vanishes, both corresponding products in C vanish.
Products involving idempotents are covered by the corner conventions.

The span N of the b_h is nilpotent and C/N≅S, so N=rad C. Moreover

    N^r = span{b_h : b∈B∩J^r, h∈H}.

For the nontrivial inclusion, every b∈B∩J^r occurs as the nonzero output
of a word of at least r radical basis elements: J^r is spanned by such
words, and every word is zero or a scalar multiple of a basis element.
Varying one of its H-labels gives every b_h in C. Thus the displayed basis
of C is a normed multiplicative basis. In particular

    dim C = n + m dim J.

For a character χ:H→k×, let A_χ have the same basis and zero products as
A, with α(b,c) replaced by χ(α(b,c)). Associativity and the radical
filtration are unchanged. The inclusion character ι:H⊆k× gives A_ι=A.
There are unital algebra maps

    π_χ:C→A_χ,       π_χ(e_i)=e_i,  π_χ(b_h)=χ(h)b,

    σ_χ:A_χ→C,       σ_χ(e_i)=e_i,
                      σ_χ(b)=m⁻¹ Σ_h χ(h)⁻¹ b_h.

They satisfy π_χσ_χ=id. Multiplicativity of π_χ follows directly from the
product rule. For the sections, character orthogonality gives, whenever
bc=α(b,c)d,

    σ_χ(b)σ_ψ(c) = 0                         if χ≠ψ,
    σ_χ(b)σ_χ(c) = χ(α(b,c))σ_χ(d).          (1)

Indeed the coefficient of d_t in the product of the two averages is

    m⁻² ψ(t)⁻¹ ψ(α(b,c)) Σ_g (ψχ⁻¹)(g).

The same assertions are immediate for zero products and products with S.
This proves that A is a unital algebra retract of C. Both maps preserve
radical powers and restrict to the identity on S.

### The whole character decomposition

The radical N is the direct sum of the mutually annihilating ideals
N_χ=σ_χ(rad A_χ). Fourier inversion gives

    b_h = Σ_χ χ(h)σ_χ(b).

The algebra C is therefore isomorphic to the fiber product of the algebras
A_χ over their common semisimple quotient S:

    C ≅ { (a_χ)∈∏_χ A_χ : all a_χ have the same image in S }.

The isomorphism is the tuple of the maps π_χ. This is a fiber product with
shared identities, not a direct-product decomposition of unital algebras.
Consequently the construction does not contradict preservation of normed
bases under central block decomposition.

## 2. Scope of the finite-scalar hypothesis

Over an algebraic closure of a finite field, any finite set of nonzero
scalars generates a finite subgroup. Thus every algebra over that field
with a basis of the stated scalar-multiplicative kind has such a normed
algebra retract realization.

Over any algebraically closed field, it suffices that the scalar twisting
class of this fixed system of composition lines has finite order. If
α^m=δλ, choose a scalar β_b for every radical basis element with
β_b^m=λ_b⁻¹. Rescaling b by β_b replaces α by αδβ, whose mth power is
one. The new coefficients lie in the finite group μ_m(k), and §1 applies.
In positive characteristic that group automatically has order prime to
the characteristic; this causes no averaging problem.

These hypotheses are genuine restrictions. Arbitrary algebras need not
possess scalar-multiplicative bases, and arbitrary scalar classes need not
have finite order. No converse or general retract characterization is
asserted. In particular, realizing A as a retract does not imply that A has
a normed basis.

## 3. A seven-dimensional witness

Assume char k≠2. Let E be the exterior algebra on two generators:

    E=k⟨u,v⟩/(u²,v²,vu+uv).

It has basis 1,u,v,w with w=uv, vu=−w, and w rad E=rad E w=0.
There is no normed multiplicative basis. Indeed every radical element
squares to zero, and two elements independent modulo rad² E have a
nonzero product. If such elements belonged to a normed basis, their two
ordered products would both have to be the unique basis element in rad² E.
But the two products are negatives of one another, a contradiction.

Here is the algebra C of §1 explicitly. Its seven basis elements are

    1, x₀,x₁,y₀,y₁,z₀,z₁.

For i,j modulo two the only nonzero radical products are

    x_i y_j=z_{i+j},       y_i x_j=z_{i+j+1}.

All radical triples vanish. This table is associative and is a normed
multiplicative basis of a local algebra with radical cube zero. A quotient
and its unital section are

    π(x_i)=(−1)^i u,  π(y_i)=(−1)^i v,  π(z_i)=(−1)^i w,

    σ(u)=(x₀−x₁)/2,  σ(v)=(y₀−y₁)/2,  σ(w)=(z₀−z₁)/2.

Thus πσ=id_E. No claim of minimality of the dimension seven is made.

The other character gives the commutative algebra
R=k[u,v]/(u²,v²). In the notation of §1,

    C ≅ R ×_k E.

This also shows that a direct ideal summand of a nilpotent radical need
not inherit its filtered multiplicative-basis property. The radical of C
has one commutative summand and one exterior-algebra radical summand.

### A characteristic-two witness

Let k be algebraically closed of characteristic two and q a primitive fifth
root of unity. The four-dimensional algebra

    E_q=k⟨u,v⟩/(u²,v²,vu−q uv)

has no normed basis by Claim 82: q is neither 0 nor 1, and q²+q+1≠0.
It has a scalar-multiplicative radical basis with coefficients in ⟨q⟩.
The construction in §1 gives a 16-dimensional local normed algebra C_q
with E_q as a unital algebra retract. Explicitly, index x_i,y_i,z_i modulo
five, retain the same product rules as above, and set

    π(x_i)=q^i u,  π(y_i)=q^i v,  π(z_i)=q^i uv.

The section is the average 5⁻¹Σ_i q^(−i)x_i, and likewise for y and z.
The general proof verifies all identities in this characteristic. Hence
failure of descent to algebra retracts occurs over every algebraically
closed field, not just in characteristic different from two.

## 4. The categorical and homological consequence

Use right modules. A unital retraction A→C→A as above yields restriction
functors

    G=π*:mod A→mod C,      F=σ*:mod C→mod A,
    FG=id_mod A.

Both are k-linear, exact, and faithful; G is fully faithful because π is
surjective. They preserve underlying vector spaces and all vertex spaces.
Since A and C are split basic with the same S, they preserve the simple
objects and composition lengths. This is therefore an exact retract with
substantial compatibility with the finite-length structures, although not
an equivalence of module categories.

Applying these exact functors to Yoneda extensions gives, for all M,N and
all n≥0, split maps

    Ext_A^n(M,N) → Ext_C^n(GM,GN) → Ext_A^n(M,N).

Their composite is the identity. They respect Yoneda composition. In
particular the entire graded Ext algebra of the sum of simple A-modules
is a graded-algebra retract of the corresponding Ext algebra for C.

The examples in §3 show that normed-basis existence is not inherited under
these exact categorical retracts. Consequently no property which is both
equivalent to normed-basis existence and automatically inherited under
all such retracts can supply the desired characterization. The same warning
applies to a proposed condition on Yoneda algebras that is inherited by
graded-algebra retracts. This does not exclude categorical conditions which
do not have that permanence property.

There is no claim that G induces isomorphisms on positive Ext groups,
preserves projectives, or gives a fully faithful derived embedding. Split
injectivity on Ext is the conclusion proved here.

## 5. Why the tensor structure does not descend to the retract

Give mod C the vertexwise diagonal product from its normed basis. Denote
by C_χ the full subcategory obtained by inflating mod A_χ along π_χ.
These subcategories overlap on the semisimple modules; they do not give
a direct decomposition of mod C.

If M∈mod A_χ and N∈mod A_ψ, the action of b_h on their inflated diagonal
product is

    χ(h)ψ(h)(M_b⊗N_b).

The operators M_b⊗N_b satisfy the relations with scalar coefficients
(χψ)(α(b,c)). Thus the product belongs to C_{χψ}. In particular, the
diagonal product need not preserve C_χ when χ is nontrivial. For the
exterior-algebra example, two objects inflated from the negative character
produce an object in the positive-character subcategory.

Even applying the retraction afterward does not recover the required
structure. For χ≠1, restrict a product of two objects of C_χ along σ_χ.
Every radical generator acts by the factor

    m⁻¹ Σ_h χ(h)⁻¹χ(h)² = m⁻¹ Σ_h χ(h) = 0.

The resulting A_χ-module is semisimple, regardless of its two inputs.
When rad A_χ≠0, the lost radical action prevents this construction from
inheriting the reduced coefficient condition of Claim 77. Thus the categorical retract
does not furnish a shortcut around the scalar obstruction by transporting
the larger category's tensor product.

## 6. Literature comparison and the remaining problem

Replacing finite scalar coefficients by group labels and then recovering
twists by characters is the classical central-extension mechanism behind
projective representations. A precise primary-source comparison is
Margolis–Schnabel, *Twisted group ring isomorphism problem and infinite
cohomology groups*, J. Pure Appl. Algebra 227 (2023), 107258,
[arXiv:2011.10129v1](https://arxiv.org/abs/2011.10129v1), §5. The checked
source is
`references/items/arxiv/2011.10129v1/source/TGRIP3CleanUp.tex`, lines 671–735:
the proposition constructs the character quotient maps, and the theorem
decomposes the group algebra of a central extension into character twists.
That paper identifies the untwisted group-algebra case as the classical
result in Karpilovsky, *Projective representations of finite groups*,
Theorem 3.2.9. The latter book was not independently checked here.

Our construction applies this familiar mechanism only to the nilpotent
radical, while keeping the primitive identities shared. This is why its
algebra is split basic, has a normed radical-adapted basis, and decomposes
as a fiber product rather than a direct product. These additional assertions
are proved directly above; no exact prior source for their full formulation
or the resulting normed-basis counterexamples is asserted.

The characteristic-two nonexistence input is precisely the local-form
calculation in [Claim 82's evidence](2026-11-01-095019-radical-extension-obstructions-and-intrinsic-local-test.md),
§§4–5. The characteristic-not-two example has the independent short
constructing argument in §3 above. No extra proof audit was commissioned.

The unresolved recognition problem still requires conditions on the whole
abelian category which can detect scalar compatibility and arbitrary
changes of radical generators. Exact retracts, even those preserving all
simple objects and splitting all Yoneda products, cannot be treated as
innocuous reductions. The existence of a normed algebra above A is not
a characterization of A's own normed-basis property.

All arguments are symbolic. No numerical computation, QPA operation, data
output, manuscript edit, or independent mathematical audit was performed.

## Canonical implications

- Record the finite-scalar construction, its unital algebra retractions,
  and the resulting failure of normed-basis descent through exact faithful
  length-preserving categorical retracts, in every characteristic.
- Retain the split Yoneda-algebra maps at their stated scope; they are
  not equivalences or isomorphisms of the entire homological data.
- Keep the full characterization goal active and unresolved. The theorem
  is a construction and a restriction on possible criteria, not completion.
