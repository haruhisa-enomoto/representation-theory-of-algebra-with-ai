# Radical-extension obstructions and an intrinsic local test

Date: 2026-11-01T09:50:19+09:00
Agent: Codex
Status: proved/agent; constructing-agent arguments, not independently audited
or owner-checked. No novelty claim.

The general categorical-recognition target remains unresolved. This note
develops an obstruction map at every step of the radical filtration and gives
an exact lifting test relative to a fixed quotient basis. It then eliminates
the basis choice in the four-dimensional local case. The latter is a test of
the method, not a restriction of the general target.

## 1. The extension map

Let A be a split basic finite-dimensional algebra over a field k, let J be
its radical, and let I⊆J be a two-sided ideal satisfying JI=IJ=0. Put Q=A/I
and R=rad Q. Choose primitive orthogonal idempotents in A and identify their
span S=⊕ᵢkeᵢ with its image in Q. Thus Q=S⊕R as an S-bimodule. All tensor
products in this section, except where stated otherwise, are over S.

For x,y∈R, the product of any radical lifts of x and y to A is independent
of those lifts. Indeed, changing either lift adds a term in IJ or JI. We
therefore have an S-bimodule map

    β:R⊗R → J²,       β(x⊗y)=x̃ỹ.

The composite with A→Q is the multiplication μ:R⊗R→R. Consider the
normalized bar complex for the augmentation Q→S. In the relevant degrees,

    C₃=R⊗R⊗R --d₃→ C₂=R⊗R --d₂→ C₁=R,
    d₂(x⊗y)=xy,
    d₃(x⊗y⊗z)=xy⊗z−x⊗yz.

Its second homology is Tor₂^Q(S,S), with its natural S-bimodule structure.
The normalized bar resolution computes ordinary Tor here because S is
semisimple: its terms before tensoring with S are projective Q-modules.

Associativity in A implies βd₃=0. In checking this, one may lift xy by
x̃ỹ and yz by ỹz̃; independence of radical lifts justifies these choices.
Moreover β(ker μ)⊆I. Hence there is a well-defined map

    κ_A:Tor₂^Q(S,S) → I,       κ_A([c])=β(c).

It is canonical relative to the fixed extension and S, independent of all
linear lift choices, and natural under isomorphisms of these data. Its image is

    im κ_A = I∩J².

One inclusion is already proved. For the other, express an element of I∩J²
as a sum of products of radical elements of A and project their factors to R.
The resulting element of R⊗R is in ker μ and maps to the given element.

### Relation with Hochschild cohomology

Choose an S-bimodule section s:Q→A equal to the chosen inclusion on S. The
normalized cocycle of the square-zero extension is

    α(x,y)=s(x)s(y)−s(xy),       x,y∈R.

The radical acts trivially on I on both sides, so the relative Hochschild
cochain complex has terms Hom_{S-S}(R^⊗n,I) and only the internal-product
terms of the differential survive. It is the S-bimodule dual of the bar
complex above, with the usual harmless sign convention. Since S⊗ₖSᵒᵖ is
semisimple, applying Hom_{S-S}(−,I) is exact. Consequently

    HH²_S(Q,I) ≅ Hom_{S-S}(Tor₂^Q(S,S),I).

Under this isomorphism the extension class is κ_A: for c∈ker μ, the term
s(μ(c)) vanishes and α(c)=β(c). A change of section changes α by a map
factoring through μ, which is another direct proof of this independence.
Here HH²_S denotes normalized relative Hochschild cohomology. The argument
uses its explicit complex and does not require a comparison theorem with
absolute Hochschild cohomology.

The map is therefore familiar extension information, rather than a new
cohomology theory. Its relevance is that it evaluates the specific relations
which a quotient multiplicative basis imposes.

## 2. Exactly when a fixed quotient basis lifts

Fix a normed multiplicative basis B of Q containing the chosen eᵢ, and put
B_R=B∩R. A lift of B means a normed multiplicative basis of A containing
the chosen eᵢ, with I spanned by a subset, whose nonzero images in Q are
exactly B. In particular each element of B has one basis lift.

Define two collections in Tor₂^Q(S,S):

- D_B is the k-span of the classes [b⊗c−b′⊗c′] for composable radical
  basis pairs with bc=b′c′≠0.
- Z_B is the finite set of classes [b⊗c] for composable radical basis
  pairs with bc=0.

The displayed tensors are cycles. Cornerwise tensor products of elements of
B_R form a basis of R⊗R. Multiplication sends each of them either to zero
or to an element of B_R. Thus ker μ is spanned by zero-product tensors and
differences within each nonzero product fiber. In particular D_B and Z_B
together span Tor₂^Q(S,S).

**Lifting criterion.** The basis B lifts if and only if both conditions hold:

    (i)  κ_A(D_B)=0;
    (ii) the distinct nonzero vectors in {κ_A(z):z∈Z_B}
         are linearly independent in I.

The word “distinct” concerns vectors, not their one-dimensional spans.
Repeated equal product values are allowed. Two different nonzero proportional
values are an obstruction.

For necessity, lift the elements of B by the proposed basis. If bc=b′c′≠0,
the two products upstairs must be the same basis element: both have the same
nonzero image, and the images of the basis outside I form the basis B.
This proves (i). A zero product downstairs lifts either to zero or to an
element of the basis of I, proving (ii).

For sufficiency, first consider b∈B_R∩R². It has a factorization b=cd with
c,d∈B_R: R² is spanned by radical basis products, and these nonzero products
belong to B_R. Define its lift by

    b̃=β(c⊗d).

Condition (i) makes this independent of the factorization. For the remaining
elements of B_R choose arbitrary radical lifts in their corners. The products
of any chosen lifts are still given by β, since JI=IJ=0. Therefore every
nonzero quotient product lifts to the prescribed lift of that product, and
every zero quotient product lifts either to zero or to one of the vectors in
(ii). Complete those independent vectors to a cornerwise basis of I, and add
the chosen eᵢ. This gives a vector-space basis of A which is multiplicative.
Its radical is spanned by a subset. Each power of the radical is then spanned
by the nonzero products of the corresponding number of radical basis
elements, themselves basis elements. Hence the basis is normed.

If I⊆J², then κ_A is onto. Under (i), its image is spanned by κ_A(Z_B),
so condition (ii) says precisely that the distinct nonzero values form a
basis of I. If κ_A=0, both conditions hold automatically; in that case
I∩J²=0, as expected for a split extension of this kind.

## 3. Application at all radical depths, and its remaining limitation

Apply the criterion to

    A/J^{m+1} → A/J^m,       I_m=J^m/J^{m+1},       m≥2.

The kernel is annihilated on both sides by the radical of A/J^{m+1}, and
lies in its radical square. Thus every such stage supplies a surjective
extension map

    κ_m:Tor₂^{A/J^m}(S,S) → J^m/J^{m+1}.

Every split basic algebra with radical square zero has a normed basis: choose
any cornerwise basis of its radical. Starting from A/J², a compatible sequence
of bases passes to A exactly when the two tests in §2 pass at every stage.
Conversely a normed basis of A induces such a sequence, because it is adapted
to every radical power. The process uses all the required radical depths and
has no bound independent of A.

This is an exact obstruction procedure once a quotient basis is fixed. It
does not yet eliminate the basis choices. In particular, failure for one
basis of A/J^m does not exclude a different basis at that stage. Simply
quantifying over all such bases would reproduce the original existence
problem, not finish the stronger intrinsic-recognition target.

The four-dimensional calculation below shows both that intrinsic elimination
is possible in a test case and that restricting changes to rescaling basis
elements is insufficient.

## 4. An intrinsic criterion for every four-dimensional local algebra

In this section k is algebraically closed, with arbitrary characteristic,
and A is a four-dimensional local k-algebra. Put J=rad A and
e=dimₖ(J/J²). Since A/J=k and dim J=3, we have e∈{1,2,3}.

If e=3, then J²=0 and A has a normed basis. If e=1, a lift t of a generator
of J/J² generates A as an algebra, by successive substitution modulo powers
of the nilpotent ideal J. Its powers therefore span A; dimension four forces
A≅k[t]/(t⁴), which has a normed basis.

Suppose e=2. Then dim J²=1 and J³=0: otherwise J³=J², contradicting
nilpotence. Set V=J/J² and E=J². Multiplication induces a nonzero bilinear
map μ:V×V→E. Choose a nonzero z∈E and write

    μ(v,w)=β(v,w)z.

Changing z multiplies β by a nonzero scalar. Its rank, symmetry, and
alternation are consequently intrinsic. Here “alternating” means
β(v,v)=0 for every v, including in characteristic two.

If β is nondegenerate, define its asymmetry T:V→V by

    β(v,w)=β(w,Tv).

In any basis with matrix B, T=B⁻¹Bᵗ. Changing z leaves T unchanged and
changing the basis conjugates T. Its trace is thus intrinsic, and det T=1.

**Four-dimensional criterion.** If e=2, then A has a normed multiplicative
basis if and only if one of the following holds:

1. β has rank one;
2. β has rank two and is symmetric;
3. β has rank two, is not alternating, and tr T=1.

Together with the automatic cases e=1 and e=3, this decides all
four-dimensional local algebras over k. There is no choice of a basis in the
criterion itself.

### Proof

A normed basis in the e=2 case has the form {1,u,v,z}, with u,v lifting a
basis of V and z spanning E. Thus the criterion is equivalent to β having,
after a change of basis of V and a scalar change in E, a matrix with entries
in {0,1}. This equivalence is used to prove the test, not retained as its
conclusion.

A rank-one form is β=ℓ⊗m. If ℓ,m are proportional, suitable choices give
the matrix diag(1,0). If they are independent, use their dual basis to get
the matrix with sole nonzero entry in position (1,2). These give normed
bases in both cases.

For rank two, consider first necessity. A nonsymmetric 2×2 matrix with
entries in {0,1} has different off-diagonal entries, one zero and one one.
Its nonsingularity forces both diagonal entries to be one. Up to exchanging
the two basis vectors it is

    C = [1 1]
        [0 1].

This is not alternating, and tr(C⁻¹Cᵗ)=1. The symmetric case is already
covered by condition 2.

For sufficiency in the symmetric case, a nondegenerate nonalternating
symmetric form in dimension two has an orthogonal basis: take u with
β(u,u)≠0 and a nonzero v in its orthogonal complement. The restriction to
kv is nondegenerate. Algebraic closure permits scaling the two basis vectors
to make both diagonal entries one. This works also in characteristic two.
A symmetric alternating nondegenerate form can occur only in characteristic
two, where it has matrix [[0,1],[1,0]]. Thus all symmetric cases pass.

Finally suppose β is nonsymmetric and nonalternating and tr T=1. Choose u
with β(u,u)≠0, scale the generator of E to make β(u,u)=1, and choose a
nonzero v with β(v,u)=0. The vectors are independent. In this basis

    B = [1 b]
        [0 d],       d≠0 and b≠0.

The first inequality follows from nondegeneracy and the second from
nonsymmetry. Direct multiplication gives

    tr(B⁻¹Bᵗ)=2−b²/d.

The trace condition gives d=b² in every characteristic. Replacing v by
v/b turns B into C, proving sufficiency.

All the inputs are available from the k-linear abelian category mod A: take
the endomorphism algebra of its unique indecomposable projective and its
first two radical layers, with composition. The test then uses only the
dimensions, rank, symmetry, alternation, and the indicated trace. It does not
ask for compatible bases of projective Hom spaces. This is a finite invariant
criterion in the stated class, not a criterion for general local algebras.

## 5. The quantum exterior family and the need to mix quotient generators

Consider, for q∈k,

    A_q=k⟨x,y⟩/(x²,y²,yx−qxy).

Every word of length three vanishes: xyx=x(yx)=qx²y=0 and
yxy=(yx)y=qxy²=0, while the other words contain a square. The single
relation in the remaining degree-two span leaves the basis {1,x,y,xy},
so dim A_q=4. For q=0 this displayed basis is normed and multiplicative.
For q≠0 the radical form and asymmetry are

    B_q = [0 1],       T_q=diag(q⁻¹,q).
          [q 0]

The form is symmetric precisely when q=1 and alternating precisely when
q=−1. Applying §4 gives the exact criterion

    A_q has a normed multiplicative basis
      ⇔ q∈{0,1}, or [char k≠3 and q²−q+1=0].

Indeed tr T_q=1 is equivalent to q²−q+1=0. In characteristic three its
only root is q=−1, which is alternating and nonsymmetric, so fails. In
characteristic two, q=−1=1 is already in the symmetric case, and the two
roots of q²−q+1 are different from one. This accounts for all characteristics.

The characteristic-three exception concerns this quantum family. It does
not exclude condition 3 of §4 in characteristic three: the triangular
matrix C still gives a normed algebra there.

For char k≠3 choose a root q of q²−q+1. It is nonzero and different from
one. The basis {1,x̄,ȳ} of Q=A_q/J² is normed, but it does not lift as a
fixed basis: the two nonzero zero-product values xy and yx=qxy are distinct
and proportional. Rescaling x̄,ȳ cannot repair their ratio. Nevertheless A_q
has a normed basis by §4. Mixing generators is therefore essential.

For an explicit construction, start with the algebra having basis {1,u,v,z}
and products u²=uv=v²=z, vu=0, and zJ=Jz=0. Its multiplication on J/J²
is C. Let r be a primitive cube root of unity, so r²+r+1=0 and r≠1, and set

    x=u+rv,       y=u+r²v.

Then x,y are independent modulo J², x²=y²=0,
xy=(1−r)z and yx=(1−r²)z=(1+r)xy. Thus q=1+r satisfies q²−q+1=0.
This exhibits the two different quotient bases directly, in characteristic
two as well as in characteristic zero or greater than three.

## 6. An intrinsic commutativity obstruction invisible to the associated graded algebra

Let A be a split finite-dimensional local algebra over any field k. Put
V=J/J² and W=J²/J³, and write μ₂:V×V→W for radical multiplication.
Assume that

    μ₂(v,w)=μ₂(w,v) for all v,w,
    μ₂(v,w)≠0 whenever v and w are both nonzero.

**Commutativity obstruction.** Under these hypotheses, if A has a normed
multiplicative basis then A is commutative.

Indeed, let u₁,…,u_e be the elements of a normed basis whose images form a
basis of J/J². For every i,j the products u_i u_j and u_j u_i have equal
nonzero images in J²/J³. Both are basis elements. Because the basis is
adapted to J³, different basis elements outside J³ have linearly independent
images modulo J³. The two products must therefore be equal in A. The u_i
generate A as an algebra by successive substitution through the nilpotent
radical filtration. Hence A is commutative.

This gives an obstruction in every radical length without choosing a basis
in its statement. It is only necessary: commutative algebras without normed
bases already occur in Claim 79's complete-intersection families.

### A family with constant associated graded algebra

Fix m,n≥3 and any field k. Let

    R=k[x,y]/(x^m,y^n),       z=x^{m−1}y^{n−1}.

Let ℓ_x and ℓ_y extract the coefficients of x and y in the usual monomial
basis of R. For t∈k, give the vector space R the multiplication

    f *_t g = fg + t ℓ_y(f)ℓ_x(g)z,

where fg on the right is the usual commutative product. Denote this algebra
by A_t. It has unit 1. To check associativity it suffices, by trilinearity,
to check triples in the span J of positive-degree monomials, since products
with 1 give no correction. For such triples, products of two elements have
no degree-one term, and z annihilates J. Thus both bracketings equal the
ordinary triple product in R. This proves associativity in every
characteristic and also over k[t].

The radical powers of A_t are exactly the ordinary degree filtrations of R.
Multiplication respects this filtration: its only correction is on two
degree-one components and lands in degree m+n−2≥4. Conversely every
monomial x^i y^j is obtained by multiplying i copies of x followed by j
copies of y, with no correction, so all monomials of degree at least r lie
in J^r. Consequently

    gr_J A_t ≅ k[x,y]/(x^m,y^n)

for every t. The associated graded multiplication is unchanged, since its
only possible correction raises degree strictly.

For t=0 the monomial basis is normed and multiplicative. For t≠0,

    y *_t x − x *_t y = t z ≠0.

Nevertheless μ₂ is ordinary multiplication of linear polynomials into
degree-two polynomials. There are no relations in degree two because
m,n≥3. Products of nonzero linear polynomials are nonzero, over any field,
and μ₂ is symmetric. The commutativity obstruction therefore proves that
A_t has no normed multiplicative basis whenever t≠0.

This is a flat family of dimension mn, with a common radical filtration and
a common associated graded algebra having a normed basis. Its Loewy length
is m+n−1, which is unbounded as m,n vary. In particular, even knowledge of
the entire associated graded algebra cannot decide basis existence. The
nine-dimensional case m=n=3 already supplies a witness in every
characteristic. This sharpens the scope of the deformation obstruction in
Claim 80: the graded algebra is fixed here, and characteristic zero is not
required. It does not subsume Claim 80's nonclosedness statement or its
assertion about ordinary multiplicative bases.

These examples illustrate condition (i) of §2. In the quotient by kz, the
images of x and y commute; upstairs their two products differ by tz. The
commutativity obstruction shows that changing the quotient generators
cannot remove every such collision. Thus this is an intrinsic obstruction
to lifting any basis, rather than just failure for the displayed one.

## 7. Literature comparison and scope of the progress

V. Bovdi, A. Grishkov and S. Siciliano, *On filtered multiplicative bases
of some associative algebras*, [arXiv:1404.7202v1](https://arxiv.org/abs/1404.7202v1),
already study the relation with associated graded algebras. Their definition
requires a multiplicative basis adapted to the radical. In our split local
setting this is the same existence property as a normed basis. Their §2,
properties (F1)–(F2), states radical-power adaptation and the fact that
congruent basis elements outside a radical power coincide. The latter is
exactly the elementary mechanism used in §6 above. Theorem 3 proves
descent of a filtered multiplicative basis to the associated graded algebra.
The example following Corollary 1 explicitly states failure of the converse,
using a restricted enveloping algebra over an imperfect field of positive
characteristic. That example's hypothesis excludes algebraically closed
fields; the all-field families in §6 require no such hypothesis. We do not
claim that failure of the converse, or the congruence argument, is new.

These statements and the graded-descent proof were checked in the versioned
TeX source, `references/items/arxiv/1404.7202v1/source/arxiv-source.tex`,
lines 92–103, 405–433 and 473–493. The imperfect-field example's negative
claim is cited there to earlier work; it was not independently certified
from the underlying restricted Lie calculation in this run. Theorem 1 and
the discussion at lines 163–280 also place the monomial/binomial-kernel
mechanism behind a fixed-basis test in its classical setting. They are not
being cited as the Tor₂ lifting criterion proved here.

There is a still closer proof-method precedent in the same authors'
*Filtered multiplicative bases of restricted enveloping algebras*,
Algebr. Represent. Theory 14 (2011), 601–608,
[arXiv:0912.0387v1](https://arxiv.org/abs/0912.0387v1), Lemma 2 and its
proof. The source `references/items/arxiv/0912.0387v1/source/FMB.tex`,
lines 375–425, compares products modulo the third radical power and uses
their nonvanishing to force exact commutation. This is the mechanism of
§6's obstruction, which should be credited accordingly. Our intrinsic
no-zero-product hypothesis supplies nonvanishing directly.

A version comparison matters here. The preprint's Lemma 2 omits a
noncommutativity hypothesis, but the
[published-layout copy](https://real.mtak.hu/12919/1/1277494.pdf), Lemma 2
on PDF page 6, explicitly includes it. That statement and its proof were
also checked. Our family satisfies its generator hypotheses: its degree-two
products have no relations other than commutativity, while the nonzero
commutator is in the socle. Thus the family's nonexistence conclusion is
also an application of this established obstruction. Section 6 retains a
direct proof under an intrinsic hypothesis and gives the explicit
all-characteristic flat family. Neither the obstruction mechanism nor the
general failure of the graded converse should be presented as newly found
literature gaps. No claim of the complete categorical criterion is inferred
from these results.

The classification of square-zero algebra extensions by Hochschild H² is
classical. Tamas Szamuely, *Notes on Homological Algebra*, §10,
Construction 10.8 and Proposition 10.9, printed pp. 56–57,
[author-hosted notes](https://pagine.dm.unipi.it/tamas/ist-alg2.pdf), gives the
section cocycle s(x)s(y)−s(xy) and the classification, including the
automatic vector-space splitting over a field. Those statements and their
proof were checked in the original hosted PDF text. The relative bar
description and fixed-basis lifting test here are proved directly above;
that source is not cited as stating this entire criterion.

The asymmetry B⁻¹Bᵗ is a standard invariant in the classification of bilinear
forms. C. T. C. Wall, *Bilinear forms over an algebraically closed field*,
J. Pure Appl. Algebra 165 (2001), 255–266,
[DOI](https://doi.org/10.1016/S0022-4049(01)00123-2), discusses the asymmetry
and congruence classification. The publisher-indexed introduction was
available; direct full-paper access returned 403. Its stated classification
assumes characteristic different from two. No classification theorem from
that paper is needed here: the two-dimensional proof above is elementary
and includes characteristic two. This is a precedent for the invariant,
not a literature certification of the criterion or its novelty.

The general extension test improves the available mechanism but still depends
on B through D_B and Z_B. The local test succeeds in removing B in one
class. The next general problem is to recognize the acceptable extension
maps from intrinsic data while accounting for arbitrary changes of quotient
generators, not only their rescaling. Neither the Tor map alone nor the
assertion that its Hochschild class vanishes is the requested full answer.

All examples and arguments in this note are symbolic. No QPA computation,
finite search, machine certificate, or data output is used.

## Canonical implications

- Record the fixed-quotient-basis lifting criterion as a reusable result,
  including its application to every radical-filtration step and its
  explicit basis dependence.
- Record the four-dimensional local invariant criterion, including the
  characteristic-three exception for the quantum family, as a test-class
  result at proved/agent.
- Record the general commutativity obstruction and the all-characteristic
  flat families with constant associated graded algebra. Graded recognition
  alone cannot replace the extension data.
- Keep the full characterization target active and unresolved. The missing
  general step is intrinsic recognition of the allowable extension maps;
  the tensor-reconstruction reformulation is not promoted to a solution.
