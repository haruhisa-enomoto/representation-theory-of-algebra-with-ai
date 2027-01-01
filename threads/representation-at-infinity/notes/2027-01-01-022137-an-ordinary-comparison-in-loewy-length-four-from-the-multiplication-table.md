# An ordinary comparison in Loewy length four from the multiplication table

Date: 2027-01-01T02:21:37+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Let A be a split basic finite-dimensional algebra over k with
radical J satisfying J⁴=0. Write S=k^r for its vertex algebra.
Choose splittings as S-bimodules and put

    J=L⊕M⊕N,              J²=M⊕N,                 J³=N.

Write the multiplication as

    L⊗L → M⊕N       by (u,z),
    L⊗M → N         by v,               M⊗L → N        by w.

Tensor products in this note use S unless indicated otherwise.
Define R=ker u and M′={m in M | w(m⊗L)=0}. The condition is
surjectivity of the following map, where Hom_S uses only left
S-linearity,

    Hom_S(L,M′) → Hom_S(R,N),            t ↦ v(1⊗t)|_R.                (1)

This uses only the associated graded multiplication. It holds,
for instance, if u is injective, with no further restriction
on the cubic relations. Thus arbitrary quivers with only cubic
and higher relations and J⁴=0 are included. The condition
places no finiteness requirement on the representation type
of A/J².

**Theorem.** Suppose (1) holds. For every ordinary k-linear
triangle functor T_A→T_B of singularity categories of finite
right modules with thickly generating image, there are C,h
such that each finite left B-module X admits a finite left
A-module W with

    |Ω_B^{i+h} X| ≤ C |Ω_A^i W|,       |Ω_A^i W| ≤ C |Ω_B^i X|        (i≥0).

In particular finite little left finitistic dimension passes
from A to B. An equivalence between two such algebras gives
the comparison in both directions.

This extends the resolution part of the
[ordinary radical-cube comparison](2026-12-24-071341-ordinary-triangles-determine-the-ranks-and-arrays-for-radical-cube-zero.md)
in a direction complementary to
[finite representation type for a quotient](2027-01-01-014707-ordinary-singular-functors-when-a-quotient-has-finite-representation-type.md).
The additional issue is to choose the components of a
differential in the second radical layer compatibly in all
degrees.

## 2. The fixed diagrams

Use homological indices. Denote by H_i(Y) the arrays

    H_i(F(q_A Y)⊗ᴸ_B X),

where F is the given functor and bounded lifts and roofs are
understood. As in
[the ordinary comparison, §2](2027-01-01-005336-ordinary-singularity-comparison-for-tensor-constructions.md#2-homological-functors-with-values-in-arrays),
a fixed finite collection of triangles and maps gives actual
long exact pieces and commuting squares on a common high tail
in i, uniformly over X. Work at each position on such a tail,
suppressing X. Use the boundary convention of taking the
differential of a lift. In particular H_i(A)=0 there.

Write V_i=H_i(S) with its left S-action. For semisimple right
modules D the evaluations are D⊗V_i by sums and summands.
Let

    a_i:V_i→L⊗V_{i−1}

be the boundary for L→A/J²→S. Put

    b_i=(u⊗1)(1⊗a_i):L⊗V_i→M⊗V_{i−1},
    c_i=(w⊗1)(1⊗a_i):M⊗V_i→N⊗V_{i−1}.

These are the boundaries for M→J/J³→L and N→J²→M. Indeed
left multiplication by elements of L and M gives the
corresponding maps from the first sequence. It suffices to
take bases. Hence b_{i−1}a_i=0 and c_{i−1}b_i=0 by the
lifts through A/J³ and J respectively. For example a_i
factors through H_{i−1}(J/J³) and b_i through H_{i−1}(J²).

Put D_i=H_i(J/J³) and choose left S-linear splittings

    D_i = ker b_i ⊕ coker b_{i+1}

respecting the projection to L and the inclusion from M.
Write the boundary for J/J³→A/J³→S and that for N→J→J/J³
in these splittings as

    σ_i=(a_i,X_i):V_i→D_{i−1},
    τ_i=(Y_i,c_i):D_i→N⊗V_{i−1},

where c_i also denotes the map on the cokernel. We have

    Y_{i−1} a_i + c_{i−1} X_i=0                                        (2)

since σ_i lifts through H_{i−1}(J).

There is an additional compatibility on L⊗ker a_i. For
q∈ker a_i lift q to H_i(A/J²). Its boundary for
M→A/J³→A/J² gives a lift of X_i(q) in M⊗V_{i−1}, by the
map of this sequence to J/J³→A/J³→S. For l∈L multiply the
first sequence on the left by l, into N→J→J/J³. The resulting
element of D_i projects to l⊗q. Thus

    Y_i(l⊗q) ≡ (v⊗1)(l⊗X_i(q))             modulo im c_i.              (3)

The right side uses any lift of X_i(q). Changing it by im b_i
changes the result by im c_i, by associativity. In formulas
with l and q one may work at matching vertices and extend
linearly.

## 3. Choosing the second layer

For an S-linear map x_i:V_i→M⊗V_{i−1} define

    y_i=(z⊗1)(1⊗a_i)+(v⊗1)(1⊗x_i):L⊗V_i→N⊗V_{i−1}.

We will arrange the following conditions throughout a tail.

    x_i ≡ X_i             on ker a_i       modulo im b_i,                (4)
    y_i ≡ Y_i             on ker b_i       modulo im c_i,                (5)
    c_{i−1} x_i + y_{i−1} a_i = 0.                                     (6)

Start at a high index with just (4),(5) and proceed upwards.
First choose x_i as in (4), imposing also (6) once the
previous choice is made. This is possible. On ker a_i the
condition follows from (2) and c_{i−1} b_i=0. Elsewhere
the prescribed value −y_{i−1} a_i lies in im c_{i−1} by (5)
at i−1, since im a_i⊆ker b_{i−1}, and by (2). Split over S.

The discrepancy in (5) vanishes on L⊗ker a_i by (3).
Therefore on ker b_i it factors through the image of

    1⊗a_i : ker b_i → R⊗V_{i−1}.

Extend this discrepancy, with sign chosen to add Y_i−y_i,
to R⊗V_{i−1} and lift it from coker c_i to N⊗V_{i−1}.
All maps here are left S-linear. By (1) the lift has the form

    (v⊗1)(1⊗T)|_{R⊗V_{i−1}}

with T:L⊗V_{i−1}→M′⊗V_{i−1} left S-linear. To check this
amplified surjectivity, take bases of each vertex space of
V_{i−1}. For each input and output coordinate apply (1)
to the map on the corresponding right-vertex part of R
into that of N, extending it by zero. Project the solution
onto the indicated output right-vertex part and restrict
to the indicated input right-vertex part. These operations
commute with the formula by S-bilinearity and the fact that
the right vertex in L⊗L is the right vertex of the second
factor.

Add T a_i to x_i. This preserves (4), corrects (5) and
preserves (6) by w(M′⊗L)=0. The recursion is complete.

## 4. Exactness after a last correction

Use Q_i=A⊗V_i with differential induced by a_i+x_i.
Equations b_{i−1}a_i=0 and (6) say precisely that the square
of the differential is zero in the M and N components. All
other components are automatically zero. On tensoring a right
module with Q over A the resulting complex is called the model
for that module.

On J/J³ the model homology is canonically
ker b_i ⊕ coker b_{i+1}. The two model boundaries corresponding
to σ_i and τ_i are given by (a_i,x_i) and (y_i,c_i), with
the appropriate projection or restriction understood. There
are isomorphisms from these model homologies to D_i respecting
both boundaries and identical on the ends of the split
sequences of §2. Indeed an isomorphism adding s_i:ker b_i→
coker b_{i+1} to the second coordinate must satisfy

    s_i a_{i+1} = X_{i+1}−x_{i+1},             c_i s_i = y_i−Y_i.

The first equation prescribes s_i on im a_{i+1} by (4).
The second allows a lift by (5). They agree there by
(2),(6), so one extends by splitting over S.

For J→A→S the H boundary is an isomorphism, and its projection
to D_{i−1} is σ_i. By the previous paragraph the model has
the same projected boundary. Its target on J maps onto
ker τ_{i−1} in D_{i−1} with kernel coker τ_i, just as for H.
Thus the H boundary identifies ker σ_i with coker τ_i.
The model boundary on this kernel is an S-linear map between
these same two spaces. Add to the differential an arbitrary
S-linear term V_i→N⊗V_{i−1}. This preserves its square and
the model on J since JN=NJ=0. It changes the last map by
the restriction to ker σ_i followed by projection to coker τ_i.
Over S we can therefore make that map invertible. This makes
the entire boundary an isomorphism. All such changes are
independent, so Q is exact on a common high tail by the
sequence J→A→S.

The terms are minimal, of top size |V_i|. Take W from a
fixed high cokernel and apply the size comparison of
[§6 for the finite-type quotient](2027-01-01-014707-ordinary-singular-functors-when-a-quotient-has-finite-representation-type.md#6-finishing-the-estimate).
That argument uses only this common exact tail and the top
sizes, proving the theorem.
