# The defect subbundle on the projective line

Date: 2026-12-16T13:56:14+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A realization of all the crossings

Use any stage A of the [extriangulated recursion](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md), with
original labels V, original nonprojectives N and embedded category
E of contravariant defects. Use Z for the union of the current
labels and all earlier boundary deletions, D = V ∖ Z for the earlier
omissions at restrictions. Write Y,X for the current nonprojectives
and noninjectives. Use the normalized matrix K(z) = 1 − zM + z²U
of [the subspace calculation](2026-12-16-134923-the-subspace-test-and-the-nilpotent-shift-of-a-mesh.md) and the same coordinates
for the two-layer space V₀. In §§1–2 we work over the reals.
The integral version for ordinary module categories follows in §3.

On the projective line with coordinates [s:t] put z = t/s.
Homogenize K as Kʰ = s²1 − stM + t²U. Impose the omitted equations
and the vanishing on Z ∖ Y. This gives the following subsheaf of
𝒪(−2)^N with Ω = (D ∩ N) ∪ Y:

    𝒱_E = ker( Kʰ_{D,Ω} : 𝒪(−2)^Ω → 𝒪^D ).                          (1)

Here and below labels outside the displayed set of coordinates have
value zero. The power on a sheaf denotes copies indexed by the set.
The coefficient field of this projective line is auxiliary. C itself
can be linear over an arbitrary commutative Artinian ring as in the
original theorem.

**Theorem.** This is a subbundle of 𝒪(−2)^N with splitting

    𝒱_E ≅ ⨁_{y∈Y} 𝒪(−n_y),

where n_y is the inherited degree of the pair ending at y. It
depends only on E. Its fibres at 0 and ∞ are the coordinate spaces
on Y and σ_C X respectively, after trivializing the ambient twist.
At 1 it is the ordinary span of composition vectors in E.
Moreover

    H¹(𝒱_E(−1)) → H¹(𝒪(−3)^N) = V₀                                 (2)

is injective, with image exactly the crossing subspace S(E). For
two arbitrary stages,

    E ⊆ E′    ⇔    𝒱_E ⊆ 𝒱_{E′}    ⇔    S(E) ⊆ S(E′).               (3)

Thus a noncrossing partition is obtained by taking cohomology
of the *same* kernel whose endpoint fibres give the AR labels.
The two consecutive layers in each reflection come from the two
surviving Laurent coefficients of a Čech class.

## 2. Proof and a polynomial membership test

Take an embedded simple F_y. Its normalized radical polynomial
h_y(z) has coordinates the base lengths of its layers divided by
√(c_v c_y) at v, with c_v the base length of the residue division
ring at v. Its degree is n_y−2. On Y it is constantly e_y, and
on σ_C X it is z^{n_y−2} e_{σ_C τ_A y}, by the two restriction
statements of [the flag theorem](2026-12-16-113956-the-entire-recursion-inside-one-filtered-category-of-defects.md#4-the-simple-objects-and-the-arrows).
Indeed the dual defect on Z is simple at τ_A y and translation
transports simple labels under duality, so there is just one such
composition factor. Its degree is the last radical degree. By the
[normalization of the layers](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#4-recovering-translation-and-loewy-length)
its normalized coefficient is one.

Homogenize each h_y separately to degree n_y−2. The resulting map
from the displayed sum of line bundles to 𝒪(−2)^Ω lands in (1)
by the omitted equations. It is split injective on the finite chart
by projection to Y, and on the other chart by projection to σ_C X
with the indicated permutation. It exhausts the kernel generically.
Indeed a solution with coordinates on Y zero is supported on D
and satisfies K_{DD} v = 0. The constant matrix there is the
identity. Since the displayed map has locally free cokernel, no
additional kernel supported at points is possible. This proves the
splitting and the three fibre formulas. In particular the subbundle
is intrinsic to E.

After twisting by −1 a basis for a summand in H¹ is

    z^{−k}        for 1 ≤ k ≤ n_y.

Indeed on the overlap the regular terms at zero and the terms of
degree ≤ −n_y−1 at infinity are quotiented out. See also
[Stacks Project, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS).
In H¹ of the ambient bundle retain just the coefficients of z^{−2}
and z^{−1}, in that order. Thus the image of this basis vector is

    ( [z^{k−2}]h_y, [z^{k−1}]h_y ).

These are exactly the normalized crossing roots. They are linearly
independent by [simultaneous reflection](2026-12-16-130743-simultaneous-reflection-of-defects-over-the-residue-division-rings.md). Alternatively
the cokernel of (1)'s kernel inclusion into 𝒪(−2)^Ω embeds in 𝒪^D,
so it has no sections after twisting by −1, proving injectivity
directly.

For F in Def C use h_F(z) with coordinates divided just by √c_v.
Membership of F in E is equivalent to h_F belonging to 𝒱_E at the
generic point. Necessity follows from support and the filtered
equations for every embedded defect. Conversely a generic linear
combination has polynomial coefficients, by projection to Y.
Applying (2) to the columns, or just taking consecutive coefficients,
shows that every two-layer class of F lies in S(E). Apply the
[linear recovery theorem](2026-12-16-134923-the-subspace-test-and-the-nilpotent-shift-of-a-mesh.md). This proves also that
inclusion of the categories implies inclusion of the bundles:
it holds generically, hence everywhere since the ambient quotient
by the larger subbundle is locally free. Taking H¹ after twisting
proves the middle implication in (3), and linear recovery proves
the last one.

There is a related appearance of H¹ of a subbundle twisted by −1
in the [bundle construction for ARC](../../auslander-reiten-counterexample/notes/2026-12-16-120651-two-bundle-operations-on-the-projective-line-give-the-full-commutator-comparison.md)
(also proved/agent). The bundle here is the kernel of the omitted
AR equations. The arguments above are direct.

## 3. Ordinary modules and the two torsion sheaves

Now let C = mod Λ for a representation-finite Artin algebra Λ,
with the ordinary exact structure on finite right modules.
Write J for its radical, I ⊆ J for a two-sided ideal, B_I for
mod(Λ/I), and D_I for the indecomposables outside B_I. Every simple
belongs to B_I. Denote its bundle by 𝒱_I. Let p run over original
indecomposable projectives and i over original indecomposable
injectives. Put

    a_p(I) = depth( p → p/pI ),
    b_i(I) = depth( {v∈i : vI=0} → i ).                             (4)

Depth is the largest d such that the map belongs to the d-th power
of the radical of C, with all maps in power zero. Both maps are
nonzero. Isomorphisms have depth zero.

For integral coordinates use composition multiplicities, thus
replacing a normalized entry K_{xy} by √(c_y/c_x) K_{xy}.
The middle entries of a paired column are the negatives of the
actual multiplicities of its AR middle, with their degree factor.
All matrices now have integral coefficients, and the h_y use the
actual simple multiplicities. There are no empty meshes. Write
𝒪_{d·0} and 𝒪_{d·∞} for the structure sheaves of the thickened
coordinate sections of multiplicity d, extended by zero to the
line, and use zero for d = 0.

**Boundary formula.** On the projective line over ℤ one has

    0 → 𝒱_I → 𝒪(−2)^N ─Kʰ_{D_I,N}→ 𝒪^{D_I} → 𝒯_I → 0,             (5)

    𝒯_I ≅ ⨁_p 𝒪_{a_p(I)·0} ⊕ ⨁_i 𝒪_{b_i(I)·∞}.

Here 𝒱_I has the splitting of §1 with the integral columns just
specified. In particular one may now use **all** the columns N.
These formulas commute with arbitrary change of the coefficient
ring of the projective line. For I ⊆ L ⊆ J, coordinate projection
from D_L to D_I gives a map 𝒯_L → 𝒯_I, which in these simultaneous
coordinates is just truncation on each summand.

**Proof.** On the first chart write D = D_I and B = B_I. The
matrix G = K_{DD}^{−1} is polynomial by [the approximation
theorem, §4](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#4-computing-the-actual-filtration), since
the ordinary projective sinks are monic. In integral coordinates
it has integer coefficients by the recursion with constant matrix
one. Multiply the displayed matrix on the left by G. Its columns
are

    e_x   (x∈D ∩ N),        −R_{−,y}   (y∈B ∩ N),

where R = −G K_{DB}. Eliminate the identity columns. Only the
rows for changed projectives p in D remain. By the dual of the
same approximation formula these rows in R record the homogeneous
components of the minimal left B-approximation of p.

That approximation is p → p/pI. It has just one indecomposable
target since it preserves the simple top, and is universal by the
quotient property. The targets for different p are distinct by
their tops. Each changed target is nonprojective in C since the
map cannot split, and these are precisely the new projectives of
B. The approximation row is therefore zero except for the single
monomial z^{a_p(I)} at p/pI. To check the degree directly, the
space of maps p → p/pI modulo maps with radical final B-factor
is the residue division ring of p/pI. Its image filtration is by
subspaces over that division ring. The approximation theorem
gives a lift of the nonzero leading class of the stated filtration
degree. Every such lift is the quotient map followed by a unit,
so has exactly the depth in (4).

Thus after polynomial row and column operations the nonzero part
consists of identities and these monomials. Its kernel is freely
given by the columns h_y for the nonprojectives Y of B: the other
retained coordinates are forced zero and the remaining D-coordinates
are R times the retained ones. This proves the first chart, with
a specific quotient map on a column w of the target,

    w ↦ ( (G w)_p mod z^{a_p(I)} )_p.                               (6)

The generators in the original coordinates are the columns K_{D,p}
for the changed p. Indeed G K_{D,p} = e_p for p in D. The same
column for an unchanged p represents zero, since no changed
projective has p as its new target and G K_{D,p} = −R_{−,p}.
This proves compatibility under every coordinate projection, as
the original columns simply restrict. In particular the lengths
are monotone in the ideal. Directly the map for a larger ideal
factors through that for a smaller one.

Near infinity use w = s/t and reverse the homogeneous matrix.
For a paired column y its reversal is the column at τ_C y of
the opposite category, with the same middle multiplicities. Thus
the second chart is exactly the dual calculation, with the
noninjective columns labelled by τ_C N. Its generators are the
corresponding opposite columns at injectives. The kernel basis
there is the reversal of the h_y to their individual degrees, with
the same permutation of ambient labels, by
[the dual layers](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#4-recovering-translation-and-loewy-length).
This gives the claimed gluing even integrally. The two torsion parts
have disjoint support. All chart calculations are valid over every
coefficient ring, since the only nonunit pivots used are powers of
the coordinate and these are non-zero-divisors over every base.

## 4. One system of coordinates for all ideals

Twist (5) by −1 and separate at the image of the middle map. The
sheaf 𝒪(−1) has no cohomology and the image after twisting has no
sections. The connecting maps give a natural exact sequence

    0 → H¹(𝒱_I(−1)) → H¹(𝒪(−3)^N) → H⁰(𝒯_I(−1)) → 0.              (7)

Indeed H¹ of the twisted image is H⁰ of the twisted torsion
sheaf and H² of the twisted kernel vanishes. In the case I = J
the kernel in (5) is zero, since all remaining modules are
semisimple. Thus (7) gives a **fixed** coordinate system on the
middle group, valid for every I. Trivialize the twist by the
standard coordinates on the two affine charts. In integral
coordinates it is

    H¹(𝒪(−3)^N) ≅ ⨁_p ℤ[z]/z^{a_p(J)} ⊕ ⨁_i ℤ[w]/w^{b_i(J)}.         (8)

In these coordinates S(E_I) after extension to ℝ and the fixed
change to normalized coordinates consists exactly of the tails

    z^{a_p(I)} ℝ[z]/(z^{a_p(J)}),   w^{b_i(I)} ℝ[w]/(w^{b_i(J)}).

This follows from the compatibility of (6). The image over ℤ
is given by the same formula over ℤ. In particular the whole
family of subspaces is simultaneously spanned by subsets of one
integral basis.

The two numbers of labels in the middle are N for each copy.
For the partition u_I of [the ideal theorem](2026-12-16-133521-two-sided-ideals-in-a-noncrossing-interval.md) we obtain

    2|N| − ℓ_T(u_I) = Σ_p a_p(I) + Σ_i b_i(I),                       (9)

and for any I,L inside J,

    I ⊇ L   ⇔   a_p(I) ≥ a_p(L) and b_i(I) ≥ b_i(L) for all p,i.     (10)

Indeed (9) is the rank of the last group in (7), and (10) follows
from (3), (8) and the reverse order in the ideal theorem. This
embeds the radical ideal interval into a product of at most twice
as many chains as there are simple labels. The chains measure
depths of maps in the module category. For comparison, in the
algebraically closed setting [the classical endpoint ideal
chains](../../normalization-form-theory/CLAIMS.md#1-representation-finite-endpoint-ideals-form-chains)
use the individual pairs of primitive idempotents. No assumption on
that classification is needed in (10).

The top-to-bottom version of (9) is

    Σ_s (depth(P_s → s) + depth(s → I_s)) = 2|N|,                    (11)

for the projective covers and injective envelopes of the simples.
For general I the sum of the **remaining** depths is precisely
ℓ_T(u_I). More explicitly replace P_s by P_s/P_s I and I_s by its
largest submodule killed by I in the left side of (11), measuring
depths still in C. To see this, apply [strictness of the
approximations](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#4-computing-the-actual-filtration) and
its dual to the maps into s and out of s. Since there is just one
indecomposable approximation target or source, depth adds on
composition with the canonical map. The same argument gives the
difference of the two boundary depths for nested ideals by the
depth of the intervening map.

## 5. Fibres and the fork

At any nonzero finite scalar z, the sheaf matrix of (5) is
surjective on fibres. In fact K(z) restricted to all nonsimple
rows and all nonprojective columns is invertible by the case J.
In those coordinates 𝒱_I at z is the coordinate subspace on the
nonsimple indecomposables of B_I. This is a second, smaller
subspace model for the ideal order. It recovers B_I by adjoining
all simples. At z = 1 these coordinates are the original AR
relations restricted to nonsimple rows. In this model intersections
give the fibre for I+L. At the level of sheaves one likewise has

    𝒱_I ∩ 𝒱_L = 𝒱_{I+L}

since the equations to impose are exactly the union of the two
sets of rows. The cohomology subspaces in (7) need not obey the
analogous equality.

For example take the fork 1 → 2 ← 3, with labels as in
[the calculation of its four partitions](2026-12-16-133521-two-sided-ideals-in-a-noncrossing-interval.md#4-four-noncrossing-partitions-for-the-fork).
For J the nonzero a's are both 2, at V₂ and W. The nonzero b is 2,
at V₃. For the ideal killing the arrow from 3 the changed projective
is W of depth 2 and the changed injective is V₃ with V₂ → V₃
of depth 1. The bundle of the hull on 1,2 is the single summand

    𝒪(−3) → 𝒪(−2)^N,          s e_{S₁} + t e_{V₃}.

Its H¹ after twisting has the three roots from the example.
The other edge replaces S₁ by S₃. The two lines are distinct on
the finite chart and meet at the point at infinity in the same
coordinate line. The two cohomology subspaces intersect in the
last injective coordinate of (8), while 𝒱_J is zero. Thus the
common rank-one lower bound in the noncrossing interval has a
specific location on the projective line.

## Canonical implications

All embedded defect categories are represented by subbundles with
crossings given by (2). In ordinary modules the two charts give
simultaneous truncations, the exact boundary rank formula (9)
and the depth test (10) for radical ideals.
