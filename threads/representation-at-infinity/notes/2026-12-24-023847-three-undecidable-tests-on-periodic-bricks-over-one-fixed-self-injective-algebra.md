# Three undecidable tests on periodic bricks over one fixed self-injective algebra

Date: 2026-12-24T02:38:47+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix k=ℚ or any finite field. All the constructions use finite
matrices over the prime field. They also work as decision problems
on prime-field inputs interpreted over an arbitrary fixed extension
field. Use left modules, |−| for dimension and C for the stable
category of finite modules over a self-injective algebra A.

## 1. The decisions and the promises

There is **one fixed** connected split basic self-injective
finite-dimensional A with 48 simples, Loewy length at most six,
and a **fixed** thick subcategory W generated stably by seven
periodic bricks, for which the following holds. One can input
a computable list of bricks X of least syzygy period four.
Consider three questions about X.

* **Failure.** Does X lack a left W-approximation?
* **Limit.** Do some indecomposable U in W, escaping every finite
  list, have a limiting normalized ordinary Hom profile h with
  s_h(W')=0 for all W'∈W but s_h(X)>0? Here s uses stable Hom
  from the indicated source into U, divided by |U|.
* **Finite.** Does some finite Y∈W^{⊥₁} have Hom_C(X,Y)≠0?

**Theorem.** Each question is undecidable **even with the answers
to both other questions prescribed** as follows.

| List | Failure | Limit | Finite |
| --- | --- | --- | --- |
| I | undecidable | no | no |
| II | yes | undecidable | no |
| III | yes | yes | undecidable |

On all three lists failure on the right is equivalent to failure
on the left. In the failure cases each direction needs ℵ₀ maps.
In the other cases X belongs to W. In particular even membership
in this W is undecidable on the indicated periodic bricks.

There is also **one fixed** ordinary algebra with 49 simples where
the same statements about the three tests hold on bricks for
W=thick(projectives,injectives), using maps modulo injectives
and injective-free approximants. The finite question then uses
finite Gorenstein-injectives. In this version both finitistic
dimensions are at most one on both sides, and the bricks have
period dividing four in the singularity category.

For comparison a [previous fixed-algebra construction](../../auslander-reiten-counterexample/notes/2026-12-08-020906-undecidable-tate-orthogonality-and-gorenstein-projectivity.md)
uses all Tate groups over a symmetric algebra and obtains
undecidability of whether a specified module is Gorenstein-projective
over an ordinary algebra. We use different inputs, and the stable
tests defining the subcategory here have finite period.

## 2. The two group inputs

Use two fixed finitely presented groups G and F with the following
properties.

1. G is torsion-free sofic and the word problem in G is undecidable.
   We use the theorem stated by Kühne and Yashfe,
   [arXiv:2206.03465v3](https://arxiv.org/abs/2206.03465v3),
   Entropic_content.tex lines 430–448, using the finitely presented
   solvable group of Baumslag, Gildenhuys and Strebel. We use also
   their route from permutation approximations to matrix ranks.
2. It is undecidable whether a given word in F has nontrivial image
   in some finite quotient. This is Slobodskoi's theorem in the
   fixed-presentation form proved from his construction by
   Bridson and Wilton, [arXiv:1401.2273v3](https://arxiv.org/abs/1401.2273v3),
   BridWiltInvent3.tex lines 213–266.

The truth of the word problems is independent of k. Here is what
we need about representations over k.

For each w≠1 in G a homomorphism of k[G] into a normalized matrix
rank ultraproduct exists in which w−1 is **invertible**. Take
permutation approximations on increasing finite subsets containing
all the required products, with Hamming errors tending to zero.
In the rank quotient they give a group homomorphism by permutation
matrices, since differences on a fraction ε of columns have
relative rank at most ε. Every fixed positive power of the
permutation for w has a negligible fixed-point fraction, by the
product rule, separation from the identity and torsion-freeness.
For fixed m the union of cycles of lengths ≤m thus has negligible
size. The longer cycles number at most the dimension divided by m.
Consequently the number of cycles divided by dimension tends to
zero. This is the normalized nullity of w−1 over every field.
Taking partial inverses proves the assertion.

For F, a word w has nontrivial image on a finite-dimensional
k-representation iff it has nontrivial image in a finite group.
One direction uses the regular permutation matrices of a finite
quotient. In the other direction take the commutative ring generated
over the prime ring by all matrix entries of the generators and
inverses, and by the inverse of a nonzero entry of w−1. Reduction
at a maximal ideal gives the required finite group image. Indeed
a field finitely generated as a ring is finite. In positive
characteristic this is Zariski's lemma. In characteristic zero
the same lemma over ℚ would give a number field, and finitely
many algebraic numbers lie in the integers of that field with
only finitely many primes inverted, which cannot contain ℚ.

## 3. Three components of the coefficient algebra

Use the following two unital algebras over k.

* L is the [Leavitt algebra](2026-12-24-005218-a-failure-of-approximation-invisible-to-all-normalized-hom-profiles.md) with a specified
  isomorphism of the rank-one free module with its double. It is
  nonzero but cannot act unitally on any nonzero finite-size
  space in the matrix rank quotient.
* B is the [Baumslag–Solitar coefficient of serre_proof](../../gorenstein-symmetry-proof/notes/2026-12-04-215638-partial-injective-tests-without-finite-matrix-representations.md)
  (proved/agent), using units a,b and the relations

      b a² b⁻¹=a³,            [a,bab⁻¹]−1 invertible,

  with commutator xyx⁻¹y⁻¹ and inverse symbols included in the
  presentation. The antecedent for the finite-matrix obstruction
  is also in Kühne, Pendavingh and Yashfe,
  [arXiv:2012.07361v1](https://arxiv.org/abs/2012.07361v1),
  Weyl_content.tex lines 866–906. Indeed in a finite group the
  order N of a satisfies gcd(N,2)=gcd(N,3), so both are one.
  Thus b normalizes ⟨a⟩ and the commutator is trivial. By the
  finite reduction of Section 2 this rules out finite nonzero
  representations in **every** characteristic.

For B the cited repository note works over finite fields and
its permutation witnesses work unchanged over every k. We give
the detail of this extension. On six copies of ℤ/m for odd primes
m use coordinates (r,e,i) with r=0,1,2 and e=0,1. Let U increment
r cyclically, adding one to i when r wraps. Let V switch e,
adding r to i on the step from e=0 and 1−r on the step from e=1.
Then U³=V² is translation by one. U has two cycles, V has three,
and their commutator translates on each of the six copies by
±1 or ±2. Join the cycles of U and separately those of V into
one cycle each by changing at most two and three values. Use these
conjugate cycles as a and bab⁻¹. The relation has bounded rank
error. The commutator minus identity has bounded nullity, since
the original permutation had six cycles and only boundedly many
values changed. A partial inverse works for its inverse symbol.
These counts are independent of characteristic. Thus M_k(B)≠∅.

Put

    R₀ = (k[G]⊗B) × k[F] × (k[G]⊗L).

This is finitely presented. For tensor products impose commutation
between the two lists of generators. For products use orthogonal
idempotents summing to one and the given presentations with the
corresponding idempotent as identity. The first component admits
rank actions and no nonzero finite-dimensional representation, the
third admits neither. For the first one can tensor the finite matrix
families of two rank actions, using a product ultrafilter. Relative
ranks of pure tensors multiply and the two actions commute. This
also allows w−1 to be invertible in the first component for any
chosen w≠1 in G, in the sense of Section 2.

Use three finite lists of extra generator names for elements in
R₀ so that products of those names give respectively

    I     ω=(1,1,w)     for a word w in G,
    II    ω=(w,1,0)     for a word w in G,
    III   ω=(0,w,1)     for a word w in F.                             (1)

Include names for inverse **letters** of the words, with the indicated
other coordinates. Use nonempty words, padding by a cancelling pair
if necessary. These extra generators are defined by equations in a
fixed presentation. Put a_ω=ω−1. The following properties have the
truth table in Section 1.

* a_ω≠0 in R₀.
* a_ω has positive rank in some member of M_k(R₀).
* a_ω acts nontrivially in some finite-dimensional representation
  of R₀.

Indeed in a matrix rank action the third idempotent vanishes since
otherwise its positive-size image admits an L-action. In finite
dimension only the second idempotent can survive. For I the first
property is the word test in G. For II the first always holds and
the second is the word test in G by Section 2 and the tensor
construction. For III the first two hold by projecting to the first
component and the last is the finite-quotient test in F.

## 4. Turning a word into a brick

Apply the [seven-map construction](2026-12-24-021805-approximation-failures-and-arbitrary-systems-of-matrix-relations.md) to

    R=R₀ *_k k⟨t⟩,

adjoining one free letter. This fixes the algebra A and W. Keep
the generator t distinct and include all the letter names from (1)
before reducing the presentation to relations of degree at most
two. Recall the notation of that construction. Write P=P_{(0,u)},
Q=P_{(1,u)} for the stalks at two successive vertices in the first
Kronecker column. The arrow z=z₀:Q→P becomes invertible in C/W
and similarly every generator x has an arrow Q→P. These arrows
and z are linearly independent even when relations in R identify
the corresponding elements. Indeed the quiver relations were
all imposed in length two.

Let ω=g_n⋯g₁ be the ordered product of n≥1 letter names. Define
X_ω as the cone of a map Q^{n+1}→P^{n+1}. Specify that map by
the following linear equations after applying Hom into a diagram,
with input variables v₀,…,v_n at P and equations at Q.

    z v₁ − t v₀ = 0,
    z v_{i+1} − g_i v_i = 0                    (1≤i<n),
    z(v₀+v₁) − g_n v_n = 0.                                             (2)

In (2) the letters mean arrows. Thus the actual terms are
concentrated in degrees 1 and 0 of a four-periodic complex. The
map is radical and the resulting module has no projective summand.
Over A it is a brick. To see this take the two scalar matrices of
an endomorphism on the two terms (or their transposes on the input
and equation spaces). The coefficient Z of z in (2) is invertible,
so identifies those spaces. After multiplying by Z⁻¹, the coefficient
of t and the sum of the coefficients of all group letters, with
minus signs removed, are the maps on the basis e₀,…,e_n given by

    T e₀=e₁−e₀,          T e_i=0 for i>0,
    U e_i=e_{i+1} for 1≤i<n,       U e_n=e₀,        U e₀=0.

Any commuting endomorphism preserves ker U=k e₀ and hence acts
on e₁=e₀+T e₀ by the same scalar. The successive U-images give
all the basis vectors. This proves the brick assertion for **ordinary**
endomorphisms, in arbitrary characteristic. The least syzygy period
is four since the shift rotates terms and changes the sign of the
differential. The complex is minimal and its two consecutive nonzero
degrees return first after four shifts.

After z becomes invertible the first n equations perform successive
eliminations. In the opposite additive category, using the marks
to identify terms, the matrix is equivalent to an identity block
and

    b_ω=1−a_ω t.                                                        (3)

Indeed v₁=t v₀, v_i=g_{i−1}⋯g₁ t v₀, and substitution into the
last row gives (3). These are triangular changes using the units
on the diagonal, so work over any ring.

## 5. Reading the three answers

If a_ω=0 then qX_ω=0 by (3), and X_ω belongs to W. If a_ω≠0,
the element b_ω has no left or right inverse in R. Grade R by
the number of t's. Its degree-j component is R₀^{⊗(j+1)} as a
vector space, by the tensor algebra over R₀ on the free bimodule
generated by t. The j-th power of a_ω t is the nonzero tensor
a_ω^{⊗j}⊗1. Comparing homogeneous terms of either inverse equation
would force the geometric series in all degrees, impossible in R.

By Section 3 of the seven-map construction, End(qP) has R[y]ᵒᵖ
as a ring retract, with y central in that subring. In the
cokernels of either left or right multiplication by b_ω the powers
of y give infinitely many independent classes. Indeed project to
the retract and compare coefficients in y, using the absence of
one-sided inverses. Apply the two Hom sequences of the cone in
C/W, after the row and column changes giving (3). It follows that

    Hom(qP,qX_ω) and Hom(qX_ω,qP[1])

are infinite-dimensional. The [counting theorem](2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md)
now gives precisely the failure assertion, in both directions,
including the cardinal by finite generation.

For the limit question, a profile vanishing stably on W gives
a contravariant cohomological functor on C/W with values in the
category of families modulo negligible rank, as in Section 4 of
the seven-map construction. The same holds on shifts. At every
shift of P we obtain an R-action. If a_ω has zero rank in every
matrix rank action of R₀, it acts by zero in each of these actions,
since nonzero objects can be normalized. The matrix in (2) then
acts invertibly at every shift by (3), so X_ω has stable size zero.
Conversely if a_ω has positive rank in one action, take t to be
a partial inverse there. Then a_ω t is a projection of positive
rank and b_ω has kernel of positive size. Use the realization in
Section 6 of the seven-map construction. The stable map induced
by (2) has kernel of positive size which is an image from the
stable test of X_ω by the triangle. Thus s_h(X_ω)>0. Passage to
escaping indecomposables follows as in that construction.

For the finite question use Hom_C(−,Y) with Y∈W^{⊥₁}. It kills
W in every shift by thickness, so a positive value at X_ω again
forces nonzero action of a_ω at some shift of P, now in finite
dimension. Conversely choose such a finite R₀-representation and
a partial inverse t as above. Let y act by zero. The diagram with
the seven marks inverted is then a finite H-module in the notation
of the construction. Resolve it by H-projectives, fold modulo
four and induce as in that construction to give a finite module Y.
The stable maps from the stalks and their shifts read its diagram
homology. Thus the cones of the marks and their shifts have zero
stable Hom into Y, hence Y∈W^{⊥₁}. The same kernel of (2) gives
nonzero stable Hom from X_ω. This proves the table.

Finally apply the [one-sink theorem](2026-12-24-022416-making-a-specified-approximation-problem-intrinsic-by-adjoining-one-sink.md) to the sum of
the seven generating bricks over A. Inflation preserves the bricks
and all three decisions. For the finite test use Section 3 there
and GInj=thick(projectives,injectives)^{⊥₁}. The singularity
equivalence preserves the period and the finitistic bound follows
from self-injectivity of the old algebra. This proves the intrinsic
version as well.
