# Integrality of the stable E-pairing and descent of tameness

Date: 2026-12-22T00:10:14+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

## Result

Let A be **any** finite-dimensional algebra over an algebraically
closed field, in arbitrary characteristic. For integral projective
classes g,h write E(g,h) for the minimum of

    e(d,u) = dim Hom_{Kᵇ(proj A)}(d,u[1])

on pairs of two-term presentations of classes g,h. The two maps
are independent, even when g=h. Call g tame if E(g,g)=0.
Rigidity requires e(d,d)=0 for a *single* d. Use the convention
of [Asai–Iyama](https://arxiv.org/abs/2112.14908v3), source
arxiv-source.tex lines 1001–1018 and 2165–2191.

**Theorem.** There is a continuous, separately sublinear, nonnegative
function E∞ on pairs of real projective classes such that for all
integral g,h

    E∞(g,h) = inf_{m,n≥1} E(mg,nh)/(mn)
            = E(mg,nh)/(mn)                 for all m,n≫0.      (1)

Every ratio on the first line is an integer, even before stabilization.
If g,h are both tame then E∞(g,h)=E(g,h). Furthermore

    E∞(g,g)=0   ⇔   some positive multiple of g is tame
                ⇔   g is tame.                                  (2)

Consequently if g is wild in the sense E(g,g)>0, then

    E(mg,ng) ≥ mn                      for every m,n≥1.          (3)

In particular every integral point in the closure of the two-term
silting support is tame. **Every g-tame algebra is E-tame.**
This proves the implication from density to E-tameness marked
with a question mark in the diagram of Asai–Iyama, section 6.1
(source lines 2228–2234). It does not prove the reverse implication
or the implication from E-finiteness to brick-finiteness.

The proof also gives a persistence statement for the question of
[Derksen–Fei](https://arxiv.org/abs/0911.4913v3), source
05-30-10.tex lines 523–529. The positive E-invariant persists
under multiplication. Indecomposability of multiples is a
different matter and can fail, as in the example of Asai–Iyama,
source lines 2133–2142. The direct-sum argument below is the
presentation-space method of Derksen–Fei (lines 507–515).
For the rank step compare the
[earlier two-variable divisibility argument](2026-11-18-084402-rank-approximation-and-top-socle-specialization.md#a-finite-test-for-polynomial-families).
Here cyclic Galois actions remove all restrictions on characteristic.

## 1. Two independent substitutions

Let k be a field. Consider a rectangular block matrix with coefficient
blocks of size mn. Each block is a polynomial over k in variables
of the two forms

    X_i ⊗ I_n,        I_m ⊗ Y_j,

where the m-by-m and n-by-n matrices are independently generic.
The rank over the rational function field of their entries is
divisible by mn.

For a proof choose a field K over k with commuting automorphisms
σ,τ generating a faithful C_m×C_n action. Permute two disjoint sets
of independent indeterminates cyclically and take the rational
function field. Let k₀ be the fixed field, so K/k₀ is Galois of
degree mn, also when the characteristic divides the group order.
Form the iterated skew Laurent series division ring

    Δ = K((s;σ))((t;τ)),      sa=σ(a)s,   ta=τ(a)t,   τ(s)=s.

Each Laurent series step is division by inverting the leading term
and using the geometric series for the remainder. Its central field

    L = k₀((s^m))((t^n))

gives [Δ:L]=(mn)², by grouping exponents modulo m,n and expanding
coefficients in a k₀-basis. Commutation with K forces central
exponents to be multiples of m,n, and commutation with s,t forces
the coefficients into k₀. The subalgebras Δ₁,Δ₂ generated over L
by (K^{⟨τ⟩},s) and (K^{⟨σ⟩},t) commute. They have dimensions m²
and n² and center L by the same basis and commutation calculation.
The two fixed fields generate K. Hence multiplication identifies
Δ₁⊗_L Δ₂ with Δ, by surjectivity and dimension.

Extend to a common splitting field of these central simple
algebras. The two factors become M_m and M_n in the indicated
tensor positions. A generic tuple in each factor in an L-basis
is an ordinary generic matrix tuple after splitting, up to
an invertible linear change of variables. Before splitting the
whole block matrix is over a division ring, since adjoining
independent central variables to Δ and passing to L-rational
functions leaves it division. Indeed the localized polynomial
ring is a domain of finite dimension over that field. Row and
column operations over this division ring give diagonal units
and zeros. Each unit contributes rank mn after splitting.
This proves the divisibility. Transposed generic matrices in
either family are harmless, being a permutation of the variables.

## 2. From rectangles to the pairing

Use any projective terms P⁻,P⁰ of difference g and Q⁻,Q⁰ of
difference h. The relevant dimension is the corank in the target
of the linear map

    Hom(P⁻,Q⁻) ⊕ Hom(P⁰,Q⁰) → Hom(P⁻,Q⁰),
                 (a,b) ↦ b d − u a.                              (4)

The minimum is generic by the minors. It is independent of
common projectives in either pair of terms. On the nonempty
open set with an invertible block on the common projective,
one removes a contractible summand by elimination. The remaining
map varies generally, since on fixing the other blocks the
Schur complement is a translate of the remaining arbitrary
block. This proves the assertion and allows use of any multiples
of the original terms.

Write the general d on m copies of the first terms as Σ d_i⊗X_i
using a basis of Hom(P⁻,P⁰), and u on n copies as Σ u_j⊗Y_j.
In (4) the multiplicity spaces are rectangular matrices of size
n by m. Right and left multiplication give X_i transposed on
one tensor factor and Y_j on the other. After taking fixed
bases of the remaining Hom spaces (4) has the exact form in
section 1. Its target dimension is also a multiple of mn.
This proves divisibility of E(mg,nh).

The function E is subadditive in each argument, by using a
direct sum in that argument. The other argument can attain
the two required minima simultaneously by openness on the
product of the three affine spaces. There is also the bound

    0 ≤ E(g,h) ≤ C ‖g‖₁ ‖h‖₁,

where C is the maximum of 1 and the dimensions of Hom between
indecomposable projectives, by taking disjoint terms and
bounding the target of (4).

For fixed g,h write a_{m,n}=E(mg,nh). Separate subadditivity
gives convergence of a_{m,n}/(mn) to its infimum as both
indices grow independently. Indeed divide m and n with
remainders by any fixed p,q. The full rectangles contribute
at most a_{p,q}/(pq) after normalization and the remainder
strips contribute O_{p,q,g,h}(1/m+1/n) by the displayed bound.
Integrality makes the infimum an integer and forces eventual
equality throughout a quadrant. This proves (1).

The limits are separately homogeneous under positive integral
scaling by taking subsequences and separately subadditive by
passing to the limit. Extend by rescaling to rational classes.
For example

    |E∞(x,y)−E∞(x',y)| ≤ C ‖x−x'‖₁ ‖y‖₁

by subadditivity in the two directions. The analogous bound
in the other argument gives the unique continuous extension
with the stated properties. In E-finite type we will recover
[the earlier real pairing](2026-12-21-233710-a-continuous-e-pairing-on-real-weights.md)
on the nose.

## 3. Repetition and cancellation

If g is tame, for every m≥1 a general differential on m copies
of its terms is a direct sum of m general differentials on one
copy, up to changes of bases. More precisely the direct-sum
map with both term automorphism groups acting is dominant, and
remains so on any dense open set of the m inputs. Choose a
tuple for which every ordered off-diagonal degree-one space
vanishes, possible by intersecting finitely many dense opens
in the product. At this tuple the derivative of the map fills
each off-diagonal block by (4). The input variations fill all
diagonal blocks. This proves dominance, since the source and
target are smooth and irreducible. In particular every positive
multiple of g is tame. For tame g and h the same argument in
both variables gives

    E(mg,nh) = mn E(g,h)

since all mn cross pairs of general summands attain their
respective minimum at once. This identifies the pairing on
tame classes and on all integral classes of an E-finite algebra.

Now suppose E∞(g,g)=0. By (1), both mg and (m+1)g are tame for
some m≥1. Let α,β be the generic multisets of **term pairs** of
the indecomposable summands of maps on those two sets of terms.
These multisets exist without any finiteness assumption on
isomorphism types. There are finitely many possible lists of
term pairs. Decomposability is constructible by images of block
sum maps with base changes. Applying this also to the summands
makes each exact list constructible. Krull–Schmidt holds for
finite projective maps as a Hom-finite idempotent-complete
category. Hence one list holds on a dense open set in each
irreducible affine space.

Apply the repetition result to the common multiple m(m+1)g,
using the **same** terms on both sides. Both descriptions hold
on dense constructible sets, which intersect. Krull–Schmidt
gives equality of multiset counts

    (m+1) α = m β.

Every count in α is divisible by m. Take two independent general
differentials on the terms for mg with multiset α and with (4)
surjective between them. In each select one m-th of the summands
of each term type. This gives exactly the original projective
terms for g by cancellation of projective multiplicities.
The degree-one space between the selected summands is a direct
summand of zero. Thus g itself is tame. No assumption that the
original weight has an indecomposable generic presentation is
needed. This proves (2), and (3) follows from the integral gap.

## 4. Density

On any presilting cone E∞ vanishes on all pairs by using direct
sums and passing from rational to real coefficients. Thus its
diagonal vanishes on the closure of the support. Equation (2)
gives the theorem on integral classes. Quantitatively, if g
is wild then

    1 ≤ C ‖g−y‖₁ (‖g‖₁+‖y‖₁)

for every y in that closure, by the two Lipschitz estimates.
This gives an explicit open ball missing the fan.

Over an arbitrary infinite ground field the same conclusions
hold with the given projective lattice and minima over that
field. The generic ranks are unchanged over an algebraic
closure by density. In section 3 one may do all decompositions
after scalar extension on exactly the given terms. Counting
term pairs then recovers the original **extended** terms for g,
even if individual projectives split. The final surjectivity
condition on that original space of pairs is open and descends
by infinitude. Over a finite field this argument gives geometric
minima, computed after scalar extension on the specified terms.
It does not replace geometric minima by rational-point minima.

## Source scope

The [Jacobian algebra results of Haerizadeh–Yurikusa](https://arxiv.org/abs/2507.04570v3)
(source Jac-Fin-Tame__Final_.tex lines 217–244 and 262) concern a
particular class of algebras. The proof above uses no Jacobian
assumption. The forward-citation check on 2026-12-22 JST used
the published DOI 10.1112/plms.12639 without catalog enrichment,
confirming the provider target as arXiv:2112.14908. The local DOI
extraction had associated this DOI with a paper citing it.
Both providers completed pagination, with 31 merged records.
This check and the comparison with local sources do not certify
priority.
