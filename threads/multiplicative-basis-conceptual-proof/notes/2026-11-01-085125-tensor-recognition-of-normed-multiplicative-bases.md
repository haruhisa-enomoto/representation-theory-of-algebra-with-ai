# Categorical recognition by an exact symmetric product

Date: 2026-11-01T08:51:25+09:00
Agent: Codex
Status: proved/agent; constructing-agent arguments, not independently audited
or owner-checked. No novelty claim.

Assessment correction (2026-11-01): the [subsequent literature comparison](2026-11-01-092647-diagonal-coalgebras-and-reconstruction-assessment.md)
retains this equivalence but retracts the completion assessment below. It is
a tensor-reconstruction reformulation; the stronger intrinsic target remains
unresolved.

## 1. Statement and scope

Throughout, k is algebraically closed, A is a finite-dimensional unital
k-algebra, and C=mod A is the category of finite-dimensional right modules.
A normed multiplicative basis contains a complete set of orthogonal primitive
idempotents, has products in the basis or zero, and intersects each power of
the Jacobson radical in a basis of that power.

Choose representatives S_i of the simple objects and their indecomposable
projective covers P_i. Write U_i=Hom_C(P_i,−). These are exact k-linear
functors to finite-dimensional vector spaces; jointly they are faithful.
Choose representing objects I_i and natural identifications

    η_M: Hom_C(M,I_i) ≅ D U_i(M),       D=Hom_k(−,k).

The I_i are the corresponding indecomposable injective hulls. These choices
are intrinsic up to isomorphism; no basis of a Hom space is chosen.

**Theorem.** A has a normed multiplicative basis if and only if C admits the
following structure and properties.

1. There is a k-bilinear, exact-in-each-variable product ⊙: C×C→C,
   with coherent associativity and symmetry isomorphisms. A unit object is
   not required. For every i there are natural isomorphisms

       φ_i: U_i(M⊙N) ≅ U_i(M)⊗_k U_i(N)

   compatible with associativity and symmetry, where the latter on vector
   spaces is the usual flip.
2. If S is semisimple, then S⊙M is semisimple for every M.
3. Every convolution algebra Hom_C(P_i,I_j) determined by this structure
   is reduced: it has no nonzero nilpotent elements. Its multiplication is
   defined below using canonical maps P_i→P_i⊙P_i and I_j⊙I_j→I_j.

A product as in (1) is a symmetric semigroupal structure with strong
semigroupal projective evaluation functors. The term means precisely the
associator, symmetry, and their usual coherence identities; there are no unit
axioms. The products in (3) are initially allowed to be nonunital.

This is an existence-of-structure characterization of the k-linear abelian
category, valid for all representation types, all radical lengths, and every
characteristic. It does not require Schurian corners, a grading, a chosen
quiver, or a prior decomposition of projective Hom spaces into lines. The
auxiliary product need not be unique or functorially determined by C. The
theorem does not provide a numerical Ext criterion or an efficient decision
procedure. Section 8 proves that simply retaining (1) and (2), even with
injective reconstructed diagonals, would be false.

## 2. The intrinsic convolution algebras

For each i define d_i:P_i→P_i⊙P_i by

    φ_i(d_i)=1_{P_i}⊗1_{P_i}.

Naturality and coherence of φ make d_i coassociative and cocommutative, with
the associator and symmetry understood. For example the two maps to a
threefold product correspond to 1⊗1⊗1 under the iterated φ_i.

Dualizing φ_j and using η gives natural isomorphisms

    Hom_C(M⊙N,I_j)
      ≅ D(U_j(M)⊗U_j(N))
      ≅ Hom_C(M,I_j)⊗Hom_C(N,I_j).

Define μ_j:I_j⊙I_j→I_j to correspond to 1_{I_j}⊗1_{I_j}.
The same coherence argument, now on the dual side, shows that μ_j is
associative and commutative. For x,y:P_i→I_j set

    x⋆y = μ_j (x⊙y) d_i.

This is the convolution product in the theorem. It is bilinear, associative,
and commutative. Nothing in the definition asserts a convolution unit.

Different choices of representing objects and their representing
identifications transport these constructions by isomorphisms. More
explicitly, a change in η is induced by an automorphism of I_j, and conjugates
μ_j accordingly. A change of P_i transports φ_i and d_i. Thus the existence
condition is independent of the chosen representatives and is invariant under
k-linear equivalences of abelian categories.

## 3. Reconstruction from the product

Put H_ij=Hom_C(P_j,P_i). Precomposition identifies H_ij with
Nat(U_i,U_j). There is a perfect pairing with K_ij=Hom_C(P_i,I_j):

    ⟨f,x⟩ = η_{P_i}(x)(f).

The product on C gives a linear map

    Δ_ij: H_ij → H_ij⊗H_ij,
    Δ_ij(f) = φ_j^{P_i,P_i}(d_i f).

Here and below juxtaposition of categorical maps denotes composition, with
the rightmost map applied first. If Δ(f)=Σ a_r⊗b_r, then naturality gives

    d_i f = Σ (a_r⊙b_r)d_j.                         (3.1)

Consequently, after transporting by φ_i and φ_j, the action of the natural
transformation f on M⊙N is

    Σ (−∘a_r) ⊗ (−∘b_r).

One can also obtain this description directly by two-variable Yoneda:
a transformation from U_i(M)⊗U_i(N) to U_j(M)⊗U_j(N) is determined by its
value on 1_{P_i}⊗1_{P_i} at (P_i,P_i), and every element of H_ij⊗H_ij
determines such a transformation.

Coherence of φ implies that each Δ_ij is coassociative and cocommutative.
The identities and composition satisfy

    Δ(1_{P_i})=1_{P_i}⊗1_{P_i},
    Δ(fg)=Δ(f)Δ(g)                                  (3.2)

for f:P_j→P_i and g:P_l→P_j; multiplication in the tensor product on
the right means componentwise composition. For the second identity, insert
(3.1) for f and then for g, or evaluate the composite natural transformation
on M⊙N. No compatibility of a counit with composition is being assumed.

Under the perfect pairing above, Δ is dual to ⋆. Indeed naturality of η
and the definition of μ_j give

    ⟨f,x⋆y⟩
      = η_{P_i⊙P_i}(μ_j(x⊙y))(d_i f)
      = ⟨Δ(f),x⊗y⟩.                                (3.3)

This verifies that the convolution algebras in the statement are exactly
the coefficient algebras relevant to the reconstruction, with no choices
of coefficient bases.

We use an elementary finite-dimensional fact. A commutative associative
finite-dimensional k-algebra K, not assumed unital, with no nonzero
nilpotents is a finite product of copies of k, with the zero algebra allowed.
To see this, adjoin a unit: K⁺=k⊕K. A nilpotent element of K⁺ has zero scalar
part and therefore is zero. The unital commutative Artinian algebra K⁺ is
thus a product of finite field extensions of k, hence a product of k.
Its ideal K is a product of some of these factors. In particular K has its
own unit unless it is zero; this conclusion was not an initial axiom.

Apply this to every K_ij. The dual H_ij has a basis G_ij of nonzero
group-like vectors, meaning

    Δ(b)=b⊗b.

These are exactly all the nonzero solutions of this equation. In fact, in
the basis dual to the coordinate idempotents of K_ij≅k^r, comparison of the
coefficients in Δ(v)=v⊗v shows that at most one coefficient is nonzero,
and that coefficient must equal its square and hence be 1.

Equation (3.2) now shows that a product of composable elements of the G_ij
is zero or another such element. It also shows that every 1_{P_i} belongs
to G_ii. Noncomposable products are zero in End_C(⊕P_i). The union of the
G_ij is therefore a multiplicative basis of this endomorphism algebra.

It remains to prove that this basis is normed. This is where condition (2)
enters; reducedness alone has not yet dealt with the radical.

## 4. Recovering the radical filtration

Let R_ij be the categorical radical in H_ij. Under the natural-transformation
description, it consists precisely of the transformations U_i→U_j that
vanish on every semisimple object. For i≠j, R_ij=H_ij. For i=j, evaluation
on S_i gives a quotient π_i:H_ii→k with kernel R_ii.

Fix f∈R_ii. By (2), S_i⊙M is semisimple for every M, so f acts as zero
on S_i⊙M. In the expression for its action from Section 3 this says

    (π_i⊗1)Δ(f)=0.

To justify the equality as an element of H_ii rather than only as an
operator, the corresponding natural transformation acts as zero on every M;
Yoneda, or evaluation at P_i on its identity, then makes it zero. Symmetry
gives (1⊗π_i)Δ(f)=0 as well. Since

    ker(π_i⊗1) ∩ ker(1⊗π_i) = R_ii⊗R_ii,

we have Δ(R_ij)⊆R_ij⊗R_ij for all i,j.

A subspace W of a vector space with group-like basis G satisfying
Δ(W)⊆W⊗W is spanned by G∩W. Indeed, for w=Σ c_b b∈W, apply the
coordinate functional of b to one tensor factor of Δ(w). The result c_b b
belongs to W. Thus every R_ij is spanned by its intersection with G_ij.

Let R=End_C(⊕P_i) with usual composition. Its Jacobson radical is the
matrix of the R_ij, so the constructed multiplicative basis intersects
rad R in a basis. Every power (rad R)^n is spanned by products of n radical
basis elements. Such products are zero or basis elements; hence its
intersection with the basis is a basis of (rad R)^n. The identity maps of
the indecomposable projectives are primitive orthogonal idempotents summing
to 1. This proves that the basis of R is normed.

The algebra R is a basic algebra Morita equivalent to A for our right-module
convention. Section 6 transports the result from R to A.

## 5. Constructing the product from a normed basis

First suppose A is basic. Let B be a normed multiplicative basis with
primitive idempotents e_i. Its members lie in single corners e_iAe_j.
For right modules define a new right module by

    (M⊙N)e_i = Me_i ⊗_k Ne_i.

For b∈B∩e_iAe_j define its action by

    (m⊗n)b = mb⊗nb,        m∈Me_i, n∈Ne_i,

and extend linearly in b to all elements of A. The action is not defined
by tensoring the action of an arbitrary linear combination with itself.
The module axiom holds because every product of two basis elements is
zero or a basis element. The identity acts as the identity because it is
the sum of the e_i.

Define the product of morphisms componentwise by the ordinary tensor
product. The vector-space associator and flip commute with every basis
action and thus are A-linear, and their coherence identities hold. The
product is exact in each variable. For P_i=e_iA we have U_i(M)=Me_i, so
the required φ_i are the evident identifications.

If S is semisimple, every element of B∩rad A acts as zero on S⊙M.
That subset spans rad A, proving (2).

Finally Δ(b)=b⊗b on each corner. One may read this from the action on
M⊙N or directly from d_i(b)=b⊗b. By (3.3), the convolution algebra
K_ij is the algebra of functions on the finite set B∩e_iAe_j, with
pointwise multiplication. It is therefore reduced, proving (3).
Equivalently, I_j=D(Ae_j), and μ_j is pointwise multiplication on the
corresponding function coordinates. Empty corners give the zero algebra.

## 6. Morita invariance and choice independence

For completeness, normed multiplicative-basis existence is Morita invariant
for the finite-dimensional algebras in question. Starting with such a basis,
take e to be the sum of one basis primitive idempotent from each isomorphism
class of indecomposable projectives. Then eAe is basic, e is full, and the
basis elements in its corners give a multiplicative basis. Moreover

    rad(eAe)=e(rad A)e,
    (e(rad A)e)^n=e(rad A)^n e.

For the second equality insert an expression 1=Σ u_r e v_r between
successive radical factors; radical ideals absorb the u_r,v_r. Thus the
restricted basis is normed.

Conversely an algebra Morita equivalent to a basic algebra R is an
endomorphism algebra of a direct sum of indecomposable projectives of R
with positive multiplicities. Expand every corner element of a normed
basis of R by the corresponding rectangular matrix units. Their products
are again zero or basis elements, their primitive diagonal idempotents are
included, and powers of the radical are the matrices of the corresponding
corner powers of rad R. This gives a normed basis of the expanded algebra.

An equivalence of module categories transports ⊙, its coherences, the U_i,
the representing injectives, and the convolution products. Exactness,
semisimplicity, and reducedness are preserved. This both extends Section 5
to nonbasic A and establishes the full categorical meaning of the theorem.

## 7. Consequences and comparison with earlier obstructions

The following consequences help identify what the criterion measures.

**Semisimple factors.** For all M,

    S_i⊙M ≅ S_i^{dim U_i(M)},
    S_i⊙S_j ≅ 0 (i≠j),       S_i⊙S_i ≅ S_i.

The dimensions follow from φ, and condition (2) determines the semisimple
object from those dimensions.

**Radical contraction.** For every r≥0,

    rad^r(M⊙N) ⊆ (rad^r M)⊙(rad^r N),

where exactness identifies the right side with a subobject of M⊙N.
After the reconstruction, the action of a radical basis element of depth
at least r sends each tensor factor into its r-th radical. Those elements
span (rad R)^r, proving the inclusion; transport handles nonbasic A.
In particular the Loewy length of a product is at most the smaller Loewy
length of its factors. Equality is not asserted.

**Why a unit is omitted.** If C has one simple object and is not semisimple,
there cannot be a unit object for a structure satisfying (1) and (2).
A unit T would have dim U(T)=1 by the strong evaluation property. Since
U is exact and has dimension 1 on the unique simple, T would be simple.
Then every M≅T⊙M would be semisimple by (2), a contradiction. For example
k[t]/(t²) has a normed multiplicative basis but cannot meet a version of
the theorem that demands a tensor unit.

**The exterior obstruction.** Let E=k⟨x,y⟩/(x²,y²,xy+yx), char k≠2,
and J=rad E. Every pair of elements of J anticommutes, so multiplication
in J⊗J is commutative: the two signs cancel. If a structure satisfying
the theorem existed, Sections 3–4 would give an injective multiplicative
Δ:E→E⊗E with Δ(J)⊆J⊗J. Hence

    Δ(xy)=Δ(x)Δ(y)=Δ(y)Δ(x)=Δ(yx)=−Δ(xy),

forcing Δ(xy)=0, although xy≠0. Injectivity follows from the group-like
basis reconstructed from reducedness. Thus the criterion detects this
local obstruction even though projective trace and radical closure alone
does not distinguish it from the commutative four-dimensional example.

**Schurian scalar obstruction.** If each H_ij has dimension at most one,
write Δ(f)=d_f f⊗f for a nonzero generator f. Reducedness says d_f≠0.
For composable generators with fg=c h≠0, multiplicativity of Δ gives

    c d_h=d_f d_g c²,      hence c=d_h/(d_f d_g).

Thus the scalar composition cocycle must be a coboundary, and the normalized
group-like generators are d_f f. This recovers the canonical scalar
obstruction of the earlier three-layer and twisted-incidence examples,
without discarding their coefficients. For larger corners, reducedness
supplies the missing simultaneous decomposition intrinsically as the
coordinate spectrum of each K_ij.

## 8. Reducedness cannot be omitted

There is an explicit 16-dimensional split basic algebra for which (1) and
(2) hold and all reconstructed Δ_ij are injective, but no normed
multiplicative basis exists. This rules out the apparently simpler criterion
using only an exact symmetric product and semisimple factors.

Take k to be an algebraic closure of Q(t) and put λ=t. There are three
primitive idempotents e_0,e_1,e_2. The nonidentity corners have bases

    e_0Ae_1: x_0,x_1,x_2,x_3,x_4,
    e_1Ae_2: y_0,y_1,y_2,y_3,y_4,
    e_0Ae_2: z_0,z_1,z_2.

The nonzero products of radical basis elements are exactly

    x_0y_0=z_0,       x_1y_1=z_1,       x_2y_2=z_2,
    x_3y_3=z_1−z_2,  x_4y_4=z_1−λz_2.

Every off-diagonal x_i y_j is zero, and every triple radical product is
zero. This defines an associative algebra with J³=0 and the stated
dimensions.

On the three nonidentity corners define

    Δ(x_0)=x_0⊗x_0,
    Δ(x_r)=x_0⊗x_r+x_r⊗x_0       (1≤r≤4),
    Δ(y_0)=y_0⊗y_0,
    Δ(y_r)=y_0⊗y_r+y_r⊗y_0       (1≤r≤4),
    Δ(z_0)=z_0⊗z_0,
    Δ(z_r)=z_0⊗z_r+z_r⊗z_0       (r=1,2),

and Δ(e_i)=e_i⊗e_i. Each corner map is coassociative, cocommutative,
and injective: the functional taking its subscript-zero vector to 1 and
the others to 0 is a counit. They preserve composition. For example the
diagonal primitive products satisfy

    Δ(x_r)Δ(y_r)=z_0⊗(x_ry_r)+(x_ry_r)⊗z_0
               =Δ(x_ry_r),

and all off-diagonal products give zero. Thus these maps define a module
product by the cornerwise tensor construction, with the action of f given
by Δ(f). Its associator and flip are the ordinary ones, its projective
evaluations are strong, and it is exact in each variable. Since
Δ(J)⊆J⊗J, semisimple factors give semisimple products. However the dual
algebra of each nonidentity corner is a local square-zero extension of k,
and is not reduced.

To prove that this algebra has no normed multiplicative basis, consider
its multiplication tensor

    (e_0Je_1)×(e_1Je_2) → e_0J²e_2.

Contracting its output with the covector (a,b,c) in the displayed z basis
gives the 5×5 diagonal matrix

    diag(a,b,c,b−c,b−λc).

Its determinant is

    F(a,b,c)=a b c(b−c)(b−λc).                        (8.1)

Changes of bases in the two inputs multiply F by a nonzero scalar; changes
in the output make an invertible linear substitution. Thus its projective
zero locus, a configuration of five lines, is an invariant of the algebra.
The vertices are identified by their source, middle, and sink roles; changes
of primitive idempotent lifts merely transport the same corner tensor.

Four of the lines, b=0, c=0, b−c=0, b−λc=0, meet at the unique point
of multiplicity four [1:0:0]. The remaining line is a=0. The unordered
cross-ratio of the four lines in the pencil is represented, up to the
usual six transformations, by λ. All six values

    λ, 1−λ, 1/λ, 1/(1−λ), λ/(λ−1), (λ−1)/λ

are transcendental over Q.

Suppose there were a normed multiplicative basis B. Its Q-span would be
a unital Q-algebra A_Q with structure constants 0 and 1 and with
A_Q⊗_Q k≅A. Because B is normed, its radical basis span is a nilpotent
ideal with quotient Q³, and its square is also the span of a subset of B.
The same three-vertex multiplication tensor would therefore be defined
over Q. The determinant of its contraction would be a rational ternary
form. Over Qbar it splits into the five distinct lines seen after extension
to k: a polynomial irreducible over an algebraically closed field remains
irreducible after an algebraically closed field extension, so linear
factorization cannot first appear only over k. All intersections and all
cross-ratios of these lines would consequently be algebraic over Q.
This contradicts the projectively invariant transcendental cross-ratio
of (8.1). The proposed basis cannot exist.

This argument is symbolic; no bounded computation or experiment is used
as evidence. It proves failure of the weakened criterion in general, not
over every algebraically closed base field separately.

## 9. Interpretation and literature boundary

The theorem replaces a choice of coefficient vectors by an exact symmetric
operation on the entire module category, compatibility with intrinsic
projective evaluations, a semisimple-object condition, and reducedness of
canonically defined convolution algebras. Its converse reconstructs the
vectors as the group-like elements dual to the coordinate factors of those
algebras. This is the standard reconstruction philosophy relating products
on representation categories to coalgebra structures on their coefficients.
The argument above is elementary and is given in full because ordinary
unitful tensor reconstruction cannot be imported unchanged: a unit is
usually impossible even for local algebras with normed bases, and composition
need not preserve the reconstructed counits when a basis product is zero.

Focused literature discovery located general tensor reconstruction sources,
including Etingof–Gelaki–Nikshych–Ostrik's
[tensor-category lecture notes](https://math.mit.edu/~etingof/tenscat.pdf),
§§1.18–1.21 (especially Proposition 1.18.3 and Theorem 1.21.1 for the
unitful reconstruction mechanism), and Baez–Trimble's
[Tannaka Reconstruction and the Monoid of Matrices](https://math.ucr.edu/home/baez/tannaka.pdf).
These are contextual pointers, not certified sources for the exact theorem
here. No priority or exhaustive literature claim is made. The present
characterization is established by the constructing-agent proof in Sections
2–6; its general scope is not being attributed to those sources.

The result answers the categorical existence question in an auxiliary-
structure sense. It leaves open a characterization by simpler invariants
already furnished by the abelian category, such as a small collection of
exact-sequence or Ext conditions. The earlier derived-equivalence example
continues to exclude any criterion depending only on the unmarked bounded
derived category.

## Canonical implications

- The full-scope categorical target has a constructing-agent solution in the
  explicit auxiliary-structure sense permitted by its contract. The theorem
  covers arbitrary finite-dimensional algebras over an algebraically closed
  field, in every characteristic, and proves both directions.
- Record the theorem and the failure of the weakened product criterion as
  independently useful general claims. Retain the earlier trace-lattice
  obstruction, the three-layer lattice/cohomology recognition theorem, and
  the derived counterexample: each gives information not supplied by merely
  stating existence of this auxiliary product.
- Do not interpret this as a simple homological criterion, uniqueness of
  the product, an efficient algorithm, a literature-certified new theorem,
  independent verification, or an authorization to revise the manuscript.
