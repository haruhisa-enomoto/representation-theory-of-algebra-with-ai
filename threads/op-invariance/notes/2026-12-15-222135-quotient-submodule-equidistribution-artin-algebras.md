# Quotient–submodule equidistribution for representation-finite Artin algebras

Date: 2026-12-15T22:21:35+09:00
Agent: Codex /root, session codex-periodic-20261215
Status: proved/agent. No independent audit or owner check.

## 1. Result and scope

**Theorem.** Let A be a representation-finite Artin algebra. Take finitely
generated right modules, and full additive subcategories closed under
isomorphism. For every i, the number of quotient-closed subcategories
with i indecomposable isomorphism classes equals the number of
submodule-closed ones of that size. In fact the counts agree separately
for each common annihilator.

This proves the equality in [Enomoto, Conjecture 1.2](https://arxiv.org/abs/2608.18024v2)
over every field, including imperfect fields. See also the versioned
source,
lines 135–173 and page 2 of the PDF. Closure includes quotients or
submodules of **finite direct sums**. Either closure entails summand closure. The zero algebra is immediate.

Write R_Q(A;q) and R_S(A;q) for the generating polynomials for the two
counts, with exponent the size i above. The proof repeats the valued
Auslander–Reiten (AR) quiver by integer heights.
The positions in one height are exactly the indecomposable labels of A.
The letters of the word are the translation orbits in the resulting
infinite quiver. The letters that recur indefinitely generate a finite
Coxeter group, although the entire group can have infinite rank.
Complements of closed sets are the periodic masks of the two scans in the
[periodic sorting theorem](2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md). That theorem compares their counts
without cutting a finite sorting bijection out of the infinite word.

## 2. Quiver and ladder inputs

Let Γ be the AR quiver, with vertex set V = ind A. Put τX = 0 on projectives, and let
θX denote the middle term in the almost split sequence ending in X,
or rad X when X is projective. Write d(Y,X) for the multiplicity of
Y in θX, and d'(Y,X) for the multiplicity of X in the dual middle
starting in Y. An arrow Y → X means d(Y,X)>0. We retain **both**
valuations. Write c_X for the length over the commutative Artinian base
of the residue division ring of X. Then

    c_Y d(Y,X) = d'(Y,X) c_X,          c_{τX} = c_X  (X nonprojective).

The first equality computes the length of the bimodule of irreducible
maps from either side. The second follows from the base-linear stable-to-costable
equivalence on taking residue division rings. Indeed the ideals of maps
factoring through projectives at X and through injectives at τX are
contained in the respective endomorphism radicals. Mesh rotation Y → X to
τX → Y interchanges the two valuations. Indeed one multiplicity equality
comes from the common middle of the almost split sequence, and the
other follows from the two length equalities.

For E ⊆ V put D = V ∖ E. Saying that E is quotient-closed or
submodule-closed means that add E has the corresponding property. Call
E the kept set and D the omitted set. On the free group
of integral vectors on D let θ_D retain only D-summands in θ, and
τ_D retain τX just when τX ∈ D and θ_D X ≠ 0, and be zero otherwise.
With e_X denoting the basis vector at X, the factor ladder from X ∈ D is

    v_0 = e_X,     v_1 = θ_D e_X,
    v_n = (θ_D v_{n−1} − τ_D v_{n−2})_+       (n ≥ 2),                 (2.1)

where the positive part acts coordinatewise. We use the following facts.

1. The support E is quotient-closed exactly when the ladder of every
   X ∈ D reaches an original projective in D. For submodule closure
   reverse the quiver, interchange valuations, and use τ^{-1} and the
   injective boundary. This is the [valued factor-ladder theorem](2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md),
   with the [Artin-scope proof](2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md).
   Indeed, in C = (mod A)/[add E], with categorical radical J, the
   projective cover of J^n(−,X) is C(−,v_n), with vectors interpreted
   as direct sums.
   Its top gives J^n(−,X)/J^{n+1}(−,X). Each simple functor is nonzero
   at exactly its own indecomposable label. Since J is nilpotent and
   the retained objects vanish, C(A,X) is nonzero exactly when an
   omitted projective occurs in a layer. Evaluation at 1 identifies
   C(A,X) with X modulo the sum of all images from add E. The latter
   sum equals X precisely when X is a quotient of a finite sum of
   retained modules, by finite length. Testing omitted indecomposables
   suffices, by composing an epimorphism with any summand projection.
2. For a finite admissible valued translation quiver, termination of
   the full ladders at a common level characterizes being artinian.
   Here artinian and strict have Iyama's meanings of admitting an
   artinian and a strict τ-category realization, respectively.
   For an artinian quiver, strictness is equivalent to the full ladder
   recursion holding without taking the positive part. A positive
   integral right additive function implies strictness. Here right
   additivity means that λ(X)−λ(θX)+λ(τX) vanishes at nonprojectives
   and is nonnegative at projectives. If the function is also left
   additive and its left defect is positive at all injectives, the
   quiver occurs as the valued AR quiver of the full module category
   of an Artin algebra. A finite such quiver thus has
   a representation-finite realization.

For item 2 see Iyama, [The relationship between homological properties
and representation theoretic realization of Artin algebras](https://arxiv.org/abs/math/0307392v1),
*Trans. Amer. Math. Soc.* 357 (2005), 709–734, pp. 724–727,
Definition 4.1, Proposition 4.2 and Theorem 4.4, specifically
(4-1) ⇒ (2-1) and (4-3) ⇒ (1-3). The
versioned TeX
has the additive-function conventions at lines 403–409, the quiver and
strictness tests at 817–840 and the realization implications at 898–955.
Admissibility means the positive symmetrizer condition on d,d' above.
The full Γ is artinian and strict, since it is the AR quiver of a
representation-finite module category (also Iyama, Example 1.3.2(1)). Its
composition-length function has both boundary defects one. Item 1 uses Iyama, *τ-Categories I*,
7.2(2) and 7.3, and *τ-Categories II*, 1.3(5) and 1.4(2)–(3).
[Valuation conventions and source checks](2026-07-13-0436-codex-valued-corank4-scope-and-b2-obstruction.md),
Section 1. Compare also [Enomoto](https://arxiv.org/abs/2608.18024v2),
Section 5, for the field-case argument under the standing hypotheses
there. We only use the valued form of the ladder theorem, with no
multiplicity-one assumption.

## 3. Repeating the quiver and detecting quotient closure

Use vertices (X,h) for X ∈ V and h ∈ ℤ. Lift arrows and translation by

    (Y,h−1) → (X,h),        τ(X,h) = (τX,h−2)

with the original valuations and boundary marks. Increase of h is
the reading order, with one fixed linear order of V within each height.
The extension of a subset to all heights will have the same letter
E or D as the subset. For a positive integer m we can also take
heights modulo m. Translation pairing and admissibility persist.

Each ladder from (X,h) at step n lies entirely at h−n, and there it is
exactly the original ladder, on either height set. This follows
inductively from the height changes in (2.1), including the middle
term guard. In particular all the full cyclic quivers are artinian.
Composition length lifted from Γ is additive on both sides, with
defect one on the respective boundaries. By item 2 each cyclic
quiver is the AR quiver of some representation-finite Artin algebra.
By item 1 the constant lift of E is quotient-closed there exactly when
E is quotient-closed for A. We only need existence of a realization,
with no functor between these module categories.

On the integer quiver put

    K e_x = e_x − θ e_x + τ e_x,
    M e_x = K e_x for x ∈ D,        M e_x = e_x for x ∈ E,
    H = K^{-1},                     N = M^{-1}.                         (3.1)

The expressions θ e_x and τ e_x denote the vectors on lifted vertices.
Use the locally finite reading order and upper unitriangular matrices.
Products and inverses use finite intervals, so there are no convergence
assumptions. In particular changing to a finite contiguous interval
commutes with taking an inverse on that interval.

Fix L ≥ 0 such that all full ladders vanish above level L. The column
H e_x is the sum of the full ladder vectors from x at their respective
heights. Indeed the recursion without truncation gives K H = 1.
Thus H ≥ 0, with entries only at height differences 0 through L.
After taking residues modulo m we obtain inverse matrices K_m,H_m by
the same finite-column identity. In any cyclic realization, identifying labels by the
valued translation-quiver isomorphism,

    H_m(u,v) = length_{End(u)} Hom(u,v),                                (3.2)

using precomposition. Applying Hom(u,−) to the almost split sequences
and projective radical inclusions gives the identity
(Hom length matrix) K_m = 1. Indeed the cokernel is the evaluation of
the simple functor at the column label, of length one when the labels
agree and zero otherwise.

**Mixed matrix criterion.** E is quotient-closed if and only if N ≥ 0.

For necessity choose m > L+2 and a cyclic realization. For a vertex y
let T be the trace in y of the retained objects. Finite length gives a
finite sum of images, so quotient closure puts T in add E. Let w_e be
the multiplicities in T for e in the retained set. For d in the omitted
set let w_d be the length over End(d) of Hom(d,y)/Hom(d,T).
The inclusion T ↪ y identifies the Hom spaces from retained objects.
Thus by (3.2), with M_m defined by the same column choices as M,

    H_m e_y = Σ_{e∈E} w_e H_m e_e + Σ_{d∈D} w_d e_d = H_m M_m w.

In particular M_m w = e_y and 0 ≤ w ≤ H_m e_y, using diagonal entries
at least one. Fix an integer lift of y at height h. Lift w uniquely
into heights [h−L,h], using the support bound on H_m e_y. Applying M
now has support in [h−L−2,h], with all these heights distinct modulo m.
The congruence of vertex labels therefore gives the *actual* equality
M w = e_y upstairs. Hence N e_y = w ≥ 0.

Conversely suppose N ≥ 0 and take y ∈ D at height h. The identity

    H e_y = Σ_{e∈E} N(e,y) H e_e + Σ_{d∈D} N(d,y) e_d                 (3.3)

holds entrywise by H M N = H. Thus 0 ≤ N(−,y) ≤ H(−,y), in particular
this column has finite support. Among omitted d with N(d,y)>0 choose
one of least height. There is at least one since N(y,y)=1. It must
be projective. Otherwise in M N e_y the row τd two heights earlier
gets a positive contribution from d. The only possible negative terms
there come from omitted columns one height earlier than d, excluded
by minimality. This contradicts M N e_y = e_y.

On omitted rows the equation for N e_y is just inversion of K_{D,D}.
Consequently the entries at heights h−n satisfy (2.1) without the
positive part and with the raw restriction of τ to D. If τx ∈ D for
x ∈ D but θ_D x = 0, the column at x would have entry −1 at τx
in height difference two, contrary to N ≥ 0. Thus the guard does
not change this recursion. Since all entries are nonnegative, the
positive part does not change it either. The projective found above
therefore occurs in the actual ladder of y, proving sufficiency by
item 1.

This argument uses a single large finite cyclic quiver for necessity.
No equality of the counting polynomials of those cyclic quivers is
assumed.

## 4. The word and the finite parabolic subgroup

The simple generators are labelled by the full τ-orbits of the integer
quiver. Each such orbit occupies an interval in a single parity of
heights, once at each height of that parity in the interval. A path
component of the partial permutation τ on V lifts to finite chains.
A cycle lifts to doubly infinite chains. The shift σ by +1 on heights
permutes the orbit labels. The finite σ-orbits of labels are exactly
the ones arising from cycles downstairs. We call these labels stable.
Read the orbit label of every vertex in the order of Section 3.
The block R of height zero has |V| letters, and the block at height h
is σ^h(R).

Two labels are adjacent if an arrow joins their orbits. They have opposite
parities. For adjacent labels, **every** pair of occurrences one height
apart has an arrow from the earlier to the later. In fact each label
has consecutive heights of its parity, so the possible adjacent pairs
form a single interval of consecutive steps. Starting at any arrow,
left and right mesh rotation traverse all these steps. Valuations
alternate by transposition. This argument also applies to doubly
infinite orbits.

For an edge i–j let m_ij be the first valuation for arrows from i to j,
and m_ji the second. If only the other orientation occurs, read these
from the transposed pair. Write c_i for the common c_X along i. Set

    b_ij = √(m_ij m_ji) = √(c_i/c_j) m_ij,

and b_ij = 0 off the edges. The Coxeter orders on distinct labels are
2,3,4,6,∞ for b_ij² equal to 0,1,2,3,≥4, respectively. The reflection
on root coordinates at j replaces

    z_j  by  −z_j + Σ_i b_ij z_i.                                     (4.1)

This includes weights larger than two, as allowed in Section 2 of
the [periodic sorting proof](2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md). For C diagonal with entries √c_i
replace each of K, M, H and N by its conjugate C (−) C^{-1}. This preserves
all signs and changes the arrow coefficients in K from −m_ij to −b_ij.
The translation coefficients stay 1. We use these symmetric weights
in the root calculations.

**Finiteness on the stable labels.** For a stable label j let l_j be the
mean composition length of its occurrences over a common height period
of the finitely many stable labels. Such a period exists by cycling τ
downstairs. Average the almost split equalities at these occurrences.
Every stable neighbor contributes at every occurrence, so

    2 l_j ≥ Σ_{i stable} m_ij l_i,

strictly if j has a neighbor on a finite chain. Each component of the
stable graph has such a neighbor. Indeed a nonzero map from a projective
to a vertex in a cycle gives a path of irreducible maps downstairs,
since the radical is nilpotent. Lift the path backwards from the chosen
occurrence and take its last entry into the stable part. Projective
vertices are on finite chains.

Let B be the symmetric matrix of b_ij on stable labels. Put
u_j = l_j/√c_j. Then (2I−B)u ≥ 0 with a strict entry per component.
The symmetric form 2I−B is positive definite. For example on a vector
with coordinates u_i v_i its quadratic form is

    Σ_{i<j} b_ij u_i u_j (v_i−v_j)²
        + Σ_i u_i [(2I−B)u]_i v_i².

In the basis √c_i α_i the reflections have integral matrices, by
b_ij √(c_i/c_j) = m_ji for the coefficient at j when reflecting
√c_i α_i at j. They preserve a positive definite form, so there are
only finitely many possible matrices. Faithfulness yields the required
finite parabolic subgroup. If there are no stable labels it is trivial.

## 5. Reduced finite selections give nonnegative principal inverses

Here and in Section 6 we give the valued version of the finite-word
argument of [Enomoto](https://arxiv.org/abs/2608.18024v2), Section 7 and
Appendix A, and the [local sorting extension](2026-07-25-182310-full-cover-local-sorting-and-faithful-one-wall-theorem.md).
In particular the segment construction, root telescoping and
first-cancellation comparison are inherited methods. We include the
arguments because the field, the word and the valuation conventions
matter here.

Let U be any finite selection of positions whose subword in the
original labels is reduced. We claim

    (K_{U,U})^{-1} ≥ 0.                                                (5.1)

Split each label into its maximal runs of consecutive selected occurrences
along its τ-orbit. These runs are called segments. Give two segments an
edge with the original weight if an arrow joins their occurrences.
The word on U with the segment labels is still reduced. To see this,
first give an edge to every pair of segments with adjacent original
labels. Sending a segment reflection to its original label respects
the Coxeter relations, so the word cannot shorten. In deleting the
extra edges one at a time, the occurrences of the two segments on
each such edge are separated in time. Otherwise some pair would be
one height apart, and rotation would give a selected arrow.

Here is why deleting a separated edge preserves reducedness. Write
the word as u v, with the earlier label i absent from v and the later
one j absent from u. Inversion roots of u are unchanged. For a position
in v first take its inversion root using the prefix inside v. This is
unchanged and positive, with zero i-coordinate. Its j-coordinate stays
constant under u. If zero, deleting the edge has no effect on this
root. If positive, the new root is positive by sign coherence. This
proves reducedness after the deletion, for all the weights in (4.1).

In the segment word let β_x be the prefix before x acting on the
simple root at x. Put f_x equal to the coordinate sum of β_x, which
is positive. If p,x are consecutive occurrences of the same segment j,
the difference of their heights is two. Telescoping the prefix action
on α_j gives

    β_x + β_p = Σ_{p<r<x} b_{i(r),j} β_r,                             (5.2)

where i(r) is the segment of r. In (5.2) the coefficients refer to
segment edges. This follows because appending a neighbor adds its
inversion root times the edge weight, and appending j reverses the
sign of the image of α_j. The nonzero terms are exactly the selected
arrows into x, by parity and rotation. At a first occurrence x the
same telescoping gives

    β_x = α_j + Σ_{r<x} b_{i(r),j} β_r.

The sum contains all the selected arrows into x, possibly with other
nonnegative terms. Consequently f has zero right mesh defect at each
repeat and strictly positive defect at each first occurrence, for the
symmetric weights. In particular (5.2) rules out an empty selected
middle at a repeat.

On U use the induced arrows and valuations, with translation to a
predecessor exactly at a segment repeat. This is an admissible
translation quiver. Indeed the translation pairs are the surviving
original ones, rotation pairs the surviving arrows across each mesh,
and the preceding paragraph supplies the nonempty middle. Its right
mesh matrix before symmetrizing is exactly K_{U,U}. For the original
valuations a positive right additive function is √c_{i(x)} f_x, with
c on segments inherited from the unsplit labels. To get a positive
integral function, approximate this vector by a rational point in the
rational linear subspace defined by the equalities. All the remaining
inequalities are strict, so this works after clearing denominators.

The quiver on U is artinian since its ladders descend one height per
step and U is finite. By Section 2, item 2, it is strict, and its
ladders have no truncation. Their sums give the inverse of K_{U,U},
which proves (5.1).

## 6. The two local tests

Take a position a and a position x ≥ a. For each column in E, the
column of N is the corresponding unit vector. For x ∈ D, the row
recursion from N M = 1 in symmetric weights is

    N(a,x) = [a=x] + Σ_{r→x} b_{i(r),i(x)} N(a,r) − N(a,τx),         (6.1)

with a missing translation term read as zero. Here i denotes the
original orbit label again. Thus the entry N(a,x) for x ∈ D, a ≤ x
is the first-to-last entry of the inverse principal mesh on

    U = {a} ∪ (D ∩ (a,x]).

Indeed the initial value is one and all other skipped positions give
zero. It follows from (5.1) that the backward test on every finite
interval implies N ≥ 0. That test is exactly reducedness of these
subwords, with the starting position tested whether or not selected.

Conversely suppose N ≥ 0 and some backward test fails. In a finite
interval witnessing failure take the rightmost failing start a.
The selected tail after a in the interval is reduced, but prepending
the letter of a makes it nonreduced. Start the root α_{i(a)} just
after a and apply successive reflections in the selected positions
of that tail in reading order. This applies the inverse of the
selected tail product. There is a first sign change at a selected x.
Just before that reflection the root is α_{i(x)}, just after it
−α_{i(x)}.

Compare with a second linear evolution. Start the same way. At each
later position p overwrite coordinate i(p) by zero if skipped.
If selected, use (4.1) but include only neighbors with an actual
arrow into p. The previous value of the updated coordinate is its
value at τp or zero if there is no previous occurrence. The neighbor
coordinates used are those at the immediately preceding height.
Thus a unit inserted just after any position e in that label's
coordinate contributes N(e,x) to the output coordinate at x by (6.1).

Up to and including x, the modified selected update acts on the honest
root just as the full reflection does. In fact a neighboring coordinate
which is absent from the sum and is nonzero would have had an occurrence
since initialization. Since it has none at height h(p)−1, its chain
has ended, by the interval of heights and the rotation property. Its
nonzero value could never change again. This contradicts the root
being α_{i(x)} immediately before x, since the ended label cannot itself
occur at x. This argument also covers p=x.

The only errors on the honest trajectory therefore come from skipped
positions e between a and x. At e the modified update removes
g_e α_{i(e)}, where g_e ≥ 0 is the current honest coordinate. Propagate
each removal by the subsequent modified linear updates. Taking coordinate
i(x) after x gives

    N(a,x) = −1 − Σ_{a<e<x, e∈E} g_e N(e,x) < 0,

a contradiction. This proves the equivalence with the backward test.

Apply the same argument to the opposite algebra, using the Artin
duality. Reverse height and reverse the within-height order. Arrows
reverse, the valuations interchange, and the predecessors become
successors. The symmetric weights and orbit labels give the same
Coxeter system. Thus the forward test is exactly submodule closure
of the complementary support.

## 7. Conclusion and consequences

One position in R corresponds to each vertex of V. A subset of V
specifies one periodic mask and conversely. By Sections 3–6 the
omitted positions for quotient closure are precisely the backward
masks, and those for submodule closure are the forward masks. Section 4
verifies the finite-parabolic hypothesis of the [periodic sorting
theorem](2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md). It gives equality at each omitted size. Replacing
an omitted size j by the kept size |V|−j proves

    R_Q(A;q) = R_S(A;q).

**A common formula.** For a subset V' of the n = |V| positions in R
take the least return state x and the prefix a of equation (6) in the
[periodic sorting proof](2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md) for the Demazure subword V'.
Retain V' if the partial injection (7) on the left descents of x
has no cycle. Then by (8) there,

    R_Q(A;q) = R_S(A;q) = Σ_{retained V'} (−1)^{|V'|−ℓ(a)} q^{n−ℓ(a)}.

This is finite, and ℓ(a) ≤ |V'| by the ascent count. The retained V'
in this signed formula are summation indices in the Demazure expansion,
distinct in role from the masks in the closure tests.

For example take A = k[t]/(t²) with simple S and projective P. The
only almost split sequence is S → P → S, with both end terms S.
Write s_0,s_1 for the two parity orbits of S and p_h for (P,h).
Then R_h = s_{h mod 2} p_h. The s's commute and p_h has one neighbor,
s_{(h−1) mod 2}, with edge weight one. The cut before R_0 has only
s_0,s_1 in its overlap. The four choices of V' give the following data.

| V' | x | a | contribution |
|---|---|---|---|
| empty | 1 | 1 | q² |
| s_0 | s_0 s_1 | 1 | 0 |
| p_0 | 1 | p_0 | q |
| s_0 p_0 | s_1 | s_1 p_0 | 1 |

For s_0 alone, successive returns from 1 give s_1, then s_0 s_1, and
relabelling interchanges both descents forever. For the full block
the first return is s_1 and s_1 s_0 p_0 = (s_1 p_0) s_0, so the single
descent s_1 is erased by projection. Thus even this example needs
the cycle rule to give 1+q+q².

**Annihilator refinement.** For a two-sided ideal I, subcategories
annihilated by I are precisely the ones in mod(A/I). Their closure tests agree with the ambient tests
since submodules and quotients of objects annihilated by I are also
annihilated by I. Each A/I is representation-finite. There are only
finitely many ideals. Indeed I is the common annihilator of the
indecomposables killed by I, by considering the regular A/I-module. Subtracting
the contributions of strictly larger ideals in descending order proves
the asserted equality for each **exact** annihilator. In particular
the entire faithful profiles agree. Evaluation at q=1 gives the
ungraded equality.

**Transfer matrices.** The theorem applies to every representation-finite cyclic grading
cover used in the [finite transfer construction](2026-11-12-011917-graded-companions-and-cyclic-transfer-reduction.md).
Consequently the two transfer matrices there have equal traces of all
positive powers and equal determinants det(1−zT), by the formal identity

    −log det(1−zT) = Σ_{m≥1} tr(T^m) z^m/m.

No spanning assertion for specific boundary vectors is required.

## Scope and provenance

Owner direction, 2026-12-15, initial request:

> Settle equidistribution conjecture over rep-fin algebra.

Owner direction, 2026-12-15, field clarification:

> Addition: if it helps, you can assume any field assumption like counterexample for F_2 or proof for C or proof for char 0 case etc.

Interpretation (agent): a proof in one field regime or a certified
counterexample would have sufficed. The argument uses the published
conjecture's original field scope and also works over a commutative
Artinian base. It continues the [universal campaign](2026-11-12-011917-graded-companions-and-cyclic-transfer-reduction.md).
The use of cyclic quivers in Section 3 is an existence argument from
valued AR data. It requires neither standardness nor a change-of-field
argument. The arbitrary abstract translation-quiver problem in
[the earlier handoff](../OPEN-PROBLEMS-EXACT.md) allows quivers without
module-category realizations and lies outside this claim. No independent audit, formalization
or manuscript revision is part of this result.

## Canonical implications

This proves [op-invariance:31](../CLAIMS.md#31-quotientsubmodule-equidistribution)
using the periodic reversal theorem and the valued factor-ladder
criterion. It settles graded and ungraded OP in particular for gentle
and incidence algebras in their representation-finite scopes. The
faithful specialization settles the first faithful coefficient FL1
and every other faithful coefficient. Together with claim 34 this yields the full
finite-period transfer identity in the earlier companion setting.
