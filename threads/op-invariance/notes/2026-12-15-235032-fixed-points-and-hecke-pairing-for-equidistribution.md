# A second algebra proof by fixed points and a Hecke pairing

Date: 2026-12-15T23:50:32+09:00
Agent: Codex /root, sibling proof audit
Status: proved/agent. The supplied field proof was audited here. The deductions in Sections 6–7 have no independent audit. No owner check.

Owner direction, 2026-12-15, after the extriangulated question

> Good. And also, check ../equidistribution proof, and audit and record it to our thread. Maybe a bit separate proof for algebra case?

## 1. Finding and scope

I found no mathematical gap in the the sibling proof TeX,
including its final multivariate corollary. The snapshot is a byte copy of
`../equidistribution/proof/equidistribution.tex` received on 2026-12-15,
SHA-256 `7b780823d8824c4dd8abca78684e46db97facbe1e60cda214e8a8d08079441f7`.
The file has no author line. Line ranges below refer to this snapshot.
The sibling scripts use supplied module lists and binary linear algebra.
I inspected their scope only. Neither their outputs nor completeness of
those lists enters the proof.

The supplied theorem covers [Enomoto, Conjecture 1.2](https://arxiv.org/abs/2608.18024v2)
(`main.tex`, lines 146–172). For every representation-finite finite-dimensional
algebra over a field k, count full additive, isomorphism- and summand-closed
subcategories of finite right modules. The quotient-closed and
submodule-closed counts coincide jointly by the numbers of indecomposable
classes of each residue division ring dimension over k.

Sections 2–5 reconstruct and check the argument. Its distinctive steps are a
single Coxeter group on two levels, uniqueness of a legal fixed point and
adjointness for a deformation of the counting operator. It shares valued
AR meshes and ascent tests with the thread's proof. It requires neither
periodic sorting nor reversal of an infinite word. Sections 6–7 are further
deductions here, including the Artin version and a finer statistic.
This audit does not cover the earlier sorting proof or its extensions to
exact and extriangulated categories.

## 2. The linear criterion (lines 143–451)

Write V = ind A, N = |V|, K for the kept vertices and D = V ∖ K.
Take L ≥ 1 with rad(mod A)^L = 0. In the mesh ending at Y write d(X,Y)
for the multiplicity of X in the middle, and d′(X,Y) for the multiplicity
of Y in the mesh starting at X. Use rad P at a projective P and I/soc I at
an injective I. Put Δ_X = End(X)/rad and c_X = dim_k Δ_X. Then

    c_X d(X,Y) = c_Y d′(X,Y),       c_{τY} = c_Y.

The first identity counts irreducibles over the two division rings. For
the second, the left and right endomorphism orbits of the almost split
extension coincide by the lifting property, with kernels the respective
radicals. Thus rotating an arrow through a mesh exchanges the valuations.

For every X start with p_{−1} = 0, p_0 = e_X and set

    p_n(Y) = Σ_{Z∈D} d(Z,Y) p_{n−1}(Z) − [τY∈D] p_{n−2}(τY).        (1)

An undefined translate contributes zero. **Submodule closure of add K is
equivalent to nonnegativity at every X,Y,n.** Testing Y in K is essential.

Here are the categorical inputs and the checks of their hypotheses.

* For the strict τ-category mod A, [Iyama](https://arxiv.org/abs/math/0307392v1),
  `TAU4new.tex` lines 388–415, 451–465 and 561–568, applies to the projectives
  of the endomorphism algebra of an additive generator, with the appropriate
  side for representables. Lemma 2.5.1 gives exactness from the power
  n−2 at τY through power n−1 at the middle to power n at Y, with zeros
  on both ends, for n ≥ 1. Power −1 means power zero. Quotienting by
  the next such sequence gives the short exact sequence of graded parts
  in degrees n−2, n−1, n, with negative degree zero. Dualize for left
  sequences. This proves strictness and the same meshes for G = gr(mod A).
  Positive degrees form its radical and degree one generates that ideal.
* The original composition length is additive on both sides in G, with
  strict inequalities at all projective and injective boundaries. In
  particular the left defect is positive at every injective, as required
  by Iyama, Theorem 3.3 (5) ⇒ (3), lines 679–693. G is Hom-finite with an
  additive generator and is Krull–Schmidt, hence equivalent to projectives
  over an Artin algebra. The theorem realizes it as a whole module category.
  Injectives are identified by vanishing left translate.
* In an ideal quotient by add K, project the τ-sequences at remaining
  vertices and zero the translate if the middle disappears. This is
  Iyama, *τ-categories II*, §1.4(2–3), pp. 454–455. In *τ-categories I*,
  §7.2, the cover of radⁿ(−,Y) is represented by H_nY, where H_0 = 1,
  H_1 = θ (right middle) and H_n = (θH_{n−1} − τH_{n−2})_+ with the
  quotient meshes. The coefficient at X is the dimension of layer n
  divided by c_X, by taking the top of this cover. Thus both quotients,
  before and after grading, have identical layer dimensions. This step
  requires no commutation of associated grading with ideal quotient.

In either module category, closure means each X in D admits a nonzero
map to some injective **in the quotient**. An embedding into add K kills
all such maps by injectivity. Conversely if all vanish, an embedding into
a finite sum of injectives factors through add K, giving an embedding
into add K. Radical nilpotence and the layer comparison transfer this
criterion to G.

Write C = G/[add K], a homogeneous quotient. Under closure every mono
remains monic there, by pulling it back along a factorization through
add K. Apply this even to the first mesh map at Y in K. In degree n
the difference in (1), multiplied by c_X, therefore counts a cokernel
for X in D. For Y in D it counts exactly dim C_n(X,Y) by the projected
sequence. This proves necessity inductively. For X in K all positive
steps are zero.

Conversely, if both ends are in D, a missing middle would give
p₂^{τY}(Y) = −1. Hence for X,Y in D the values c_X p_n(Y)/c_Y obey
the ladder for C^op at X by valuation rotation, with the positive part
redundant by hypothesis. Thus c_X p_n(Y) = dim C_n(X,Y) again. For
fixed X in D take a last positive entry p_n(Z) on D. It exists since
C_n = 0 for n ≥ L. If Z were noninjective, (1) at τ⁻¹Z two steps later
would give −p_n(Z), even for τ⁻¹Z in K. This proves the injective test.

## 3. The two levels and the finite test (lines 453–755)

Take generators l_X and r_X and put m_{l_X,r_Y} = d(X,Y),
m_{r_Y,l_X} = d′(X,Y), zero within each level. The orders for products
of distinct generators are 2,3,4,6,∞ for products of entries 0,1,2,3,≥4.
The reflection s_i negates α_i and adds m_ij α_i to α_j for j ≠ i.
[Donnelly, Proposition 2.1](https://arxiv.org/abs/0707.3310v3)
(`arxiv-source.tex`, lines 394–465, 490–501, 574–578) uses precisely
this row convention and covers products above four. Right ascents
are detected by positive roots. The form with matrix diag(c)(2I−m)
is invariant, and roots are primitive by integral invertibility.

Discard the l-labels of injectives to get J₋ and the r-labels of
projectives to get J₊. Rotation identifies the two parabolics by
σ(r_Y) = l_Y, σ(l_X) = r_{τ⁻¹X}. Write φ(w) = σ(w_{J₋}) using the
right parabolic factor. A state w is legal if all l-labels are right
ascents. With s_D the product of the selected l-reflections, iterate

    w ↦ φ(w s_D).

For a positive root β′ inverted by one next state alone, pull back
through σ to γ in the J₋ subsystem. Indeed an inversion of a parabolic
element belongs to that subsystem by following its first sign change.
Parabolic projection preserves subsystem signs by length additivity.
Then β = s_D γ is positive, since otherwise it would be supported on
selected labels and both legal states would send it negative. Thus β
distinguishes the previous states in the same direction. In particular
inclusion of inversion sets persists, so any legal run can also start
at 1 for as many steps.

Use an integral form h = λw with λ positive on simple roots, written in
two columns (u,v). Legality is u > 0. Write π for projection onto D,
M = (d(X,Y)), and (Λu)_Y = u_{τY}, zero at projectives. The update is

    B(u,v) = (v + Mᵀπu, −Λπu),
    h⁺ = Bh + (0, Λ(1−π)u + b).

After reflection, restriction and relabelling, one can prescribe large
positive b on the new projective labels, zero elsewhere. The relabelled
parabolic element changes each outside simple root only by a vector in
the subsystem. This ensures a positive defining form at the next state.
The first column of Bⁿ(e_X,0) is (1), and B(0,e_X) = (e_X,0).
Under closure, unrolling from the identity therefore gives nonnegative
first columns. Their entries cannot vanish by the root sign test.

**Converse.** Let r = L+2. In a legal run of r steps from 1, u_t > 0
for 0 ≤ t ≤ L+1. For 1 ≤ m ≤ L+1 put copies of V on levels 0 through m
with morphisms G_{t−s}(X,Y) from X_s to Y_t. The homogeneous mesh
sequences give the τ-sequences with terms outside the strip dropped,
including the dual radical surjections. Quotient to retain D below m
and just Y_m at the top, even if Y lies in K. The defect

    u_t(Z) − Σ_{H∈D} d(H,Z) u_{t−1}(H)

is −u_{t−2}(τZ) for τZ in D, positive otherwise, for t ≥ 2. In the
negative case the sum is positive, so the middle survives. At levels
zero and one the defects are u_0 and v_0. Hence u is right additive.
Iyama, Theorem 2.1 (4) ⇒ (3), applies to this finite τ-category and
makes the right sequences strict. Counting Hom from X_0 for X in D
now gives c_X p_m(Y). It is nonnegative and zero at m = L,L+1 because
it is a quotient of G_m(X,Y). Equation (1) propagates these zeros.
We obtain closure and B^r = 0 on both columns.

## 4. Exactly one fixed point (lines 757–848)

Suppose two legal runs of 2r steps end differently. A simple descent
of the quotient of their endpoints gives a distinguishing inversion.
Pull it back as above to positive roots β_t inverted by the first
state alone at each t, interchanging the runs if necessary. Then
β_{t+1} = σ(s_D β_t). For any g = (u,v) with u ≥ 0,

    (Bg)(β_{t+1}) ≤ g(β_t).

Indeed the difference is the evaluation of (0,Λ(1−π)u) on β_{t+1}.
The transported root is in the relabelled subsystem. For the first run,
h_r is a sum of terms B^j(0,a) with a ≥ 0 since B^r = 0. Closure implies
that every B^i h_r has nonnegative first column. Apply the inequality
r times to obtain h_r(β_r) ≥ 0, contradicting inversion. This explains
both occurrences of r in the bound. Under closure compare the runs
starting at times 0 and 1 of the identity trajectory to get existence.
Constant runs give uniqueness. Without closure even r steps are impossible.

## 5. The Hecke pairing and the trace (lines 850–1174)

On the finite-support space with basis e_w over ℚ(q,z), put

    T_i e_w = q e_w + e_{ws_i}   on ascent,
              z e_{ws_i}         on descent.

The right operators R_i = T_i − q id commute with the corresponding
left operators. Opposite moves preserve one another's length tests
unless s_i w = w s_j, when the two actions agree on the two-state
span. In the latter case wα_j = ±α_i by primitivity and the reflection
eigenspace, hence c_i = c_j by the invariant form. Thus q can already
vary by c, with the same parameter for corresponding labels on the
opposite side. The left and right rules commute unchanged.

Along a reduced word for v the right operators R produce e_v from e_1.
They are determined by that image since e_1 is cyclic for the commuting
left action. This gives associative multiplication by e_v on the right.
Inversion defines an anti-involution *. Put ε(e_w) = 1 for every w.
The symmetric form ε(x y*) makes T_i self-adjoint. For v in W_J,
length additivity gives

    ε(e_w e_{v⁻¹}) = ε(e_{w_J} e_{v⁻¹}),

so the map taking every w to its right parabolic factor is adjoint to
inclusion. On any finite principal submatrix, the entry at u,v has
z-degree at most min(ℓ(u),ℓ(v)). At equal length d, its coefficient
of z^d is δ_{u,v}, since every step must descend. Thus the determinant
has leading coefficient one, proving nondegeneracy before specialization.

Set U e_w = e_{φ(w)}, and write T_L,T_R for products on each level.
Since all r-labels survive projection and become l-labels,

    F = T_L U = U T_R,           F† = T_R U†.

Duality swaps levels, exchanges the two valuations, reverses σ and
interchanges projectives and injectives. Thus F† is the operator for
the opposite algebra. At z = 0 a diagonal term requires x = φ(w)
legal and w = x s_D, precisely a legal fixed point x = φ(x s_D).
Its weight is the product over K of the skip parameters.

**Why this is a finite trace.** Let S₀ consist of both labels of all
τ-periodic vertices. On these labels sum composition lengths over a
common period, obtaining f. Summing meshes in both directions gives
mᵀ f ≤ 2f on S₀. Each connected component has a strict inequality.
Otherwise the translates of the underlying vertices of that component
are closed under predecessors. Indeed equality on a right label
accounts for every predecessor of every translate, and on a left
label it accounts for every successor, hence also predecessors by
rotation. Translating periodic arrows back puts their endpoints in the
component up to translation. But every vertex receives a path from a
projective by radical nilpotence. This contradicts periodicity.

For g_i = f_i/c_i we obtain mg ≤ 2g with the same strictness.
The quadratic form diag(c)(2I−m) on S₀ evaluated at x_i = g_i t_i
is the sum over edges of c_i m_ij g_i g_j (t_i−t_j)² plus
Σ_i c_i g_i ((2I−m)g)_i t_i². It is positive definite. The faithful
integral reflection group there is finite. Let d₀ be its maximal length,
zero for the empty subsystem.

For N > 0, after h = 2N steps every surviving initial letter has been
relabelled h times and so belongs to S₀. To track letters, take the
parabolic factor as a reduced subword of the current expression by the
Bruhat subword theorem. Append on ascents and use exchange to delete
on descents. Old letters still form a reduced prefix, so final length
is at most d₀+hN in either direction. These are the usual parabolic
factorization and subword results of Björner–Brenti, Proposition 2.4.4
and Theorem 2.2.2. The zero algebra is immediate.

For T equal to F or F†, let E_T be the span of the basis support of
T^h. This finite space is invariant by taking the last h steps of each
path. It contains every diagonal contribution by repeating a loop.
Polynomial coefficients are nonnegative, so paths cannot cancel.
The trace on E_T equals that on the stabilized image im T^m for large
m, by nilpotence on the quotient. These two stabilized images for F
and F† pair perfectly, since the orthogonal complement of im (F†)^m
is ker F^m and conversely, and each restriction is invertible. This
proves equality of the two polynomial diagonal sums. Only now set z = 0.
Together with Section 4 and duality this proves the stated field result.

## 6. Further deduction for Artin algebras

Let R be a commutative Artinian base ring and A a representation-finite
Artin R-algebra. In Sections 2–5 use length over R for dimensions,
including c_X, and Artin duality for field duality. All radical layers
have finite R-length. The categories used with Iyama's theorems have
generators with Artin endomorphism rings, including after grading,
restriction to the strip and ideal quotient. The module realization of
G need only be an additive equivalence to detect monos and injectives.
Lengths are measured in the original R-linear categories. Composition
length over A in the additivity and periodicity arguments is unchanged.
The reflection and trace arguments still run over real and rational
coefficient spaces, respectively.

In fact count the kept X by the **R-algebra isomorphism class of Δ_X**.
This label is constant on τ-pairs. For the almost split class e,
the rule a e = e b identifies the two residue rings as R-algebras,
by commuting left and right actions and the radical kernels. It is
also constant across arrows valued (1,1). A nonzero irreducible class
generates the bimodule freely on each side, and the same rule gives
the isomorphism. Thus labels agree across each odd Coxeter edge, since
the only odd finite order here is three. Conjugate generators have
equal labels, as seen by mapping each generator to the basis vector
of its label in an elementary abelian 2-group. The Coxeter relations
hold in this group.

Consequently all the left-right commutation and relabelling checks in
Section 5 work with a variable per such isomorphism class. On A^op
give the dual of X the variable of X, equivalently index by the
opposite of its residue algebra. This last convention matters for
noncommutative division rings. Dualizing back proves the refined identity
for A. It also holds for each **exact common annihilator**. Apply the
identity to A/I, whose module category is closed both ways in mod A and
preserves endomorphism rings. This counts subcategories with annihilator
containing I. Descending subtraction on the finite set of annihilators of
subsets of V gives the assertion, including the empty subset.

## 7. What the existing bijection preserves

The [middle-of-a-long-word bijection](2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md)
already preserves this refinement pointwise. In the
[valued AR lift](2026-12-15-231210-quotient-closure-by-pairing-roots-with-radical-layers.md)
each letter has a well-defined label [Δ_X] by τ-invariance, unchanged by
block shift. In a finite window the original and sorted selections are
reduced expressions of the same element. By the Coxeter word property
they differ by braid moves. Even moves preserve every multiplicity and
odd moves involve two generators of the same label by Section 6.
Thus the numbers selected of each label coincide on the whole window.
Only boundedly many end blocks can differ from the limiting periodic
answer. Divide by the number of blocks and let it grow to get equality
per block, then take complements. This adds a statistic to the same
bijection that preserves the exact annihilator.

## Canonical implications

[Claim 31](../CLAIMS.md#31-quotientsubmodule-equidistribution) has a
second proof of the counting identity independent of claim 30, and
the existing bijection preserves the multiset of residue division
algebras. The supplied proof is enumerative. The bijection and its
equivariance retain their previous audit status.
