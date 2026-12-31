# The signed forcing order for every representation-finite algebra

Date: 2026-12-31T18:09:24+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional representation-finite algebra over any
field, with finite right modules. Write PT(A) for the lattice of
pretorsion theories ordered by increasing T and decreasing F. A cover
is labelled +X when it adds X to the middle, and −X when it removes X.
By Claims 21–22 its principal congruence depends only on the signed label.
Write θ_{s,X} for this congruence. We orient forcing from larger to smaller
congruence, so +X→−Y means θ_{+,X} contains θ_{−,Y}.

**Theorem.** All 2|ind A| signed congruences are distinct. Every strict
forcing relation increases composition length. Their exact order is the
transitive closure of the two module rules below and their duals. This
settles O1 and the [length conjecture](2026-07-12-2215-claude-length-monotonicity-conjecture.md).
For every nonlocal connected Nakayama algebra the covers are precisely
the two shoulder families of §5, settling O2 in particular.

## 1. The two rules

For each indecomposable U, let T range over the quotient-closed additive
classes maximal among those omitting U. Such a class is called a copoint
at U. Put

    T⁺ = add(T∪{U}),
    H  = {Y : t_T(Y) ∈ Cogen U},
    T̂  = {Y : f_H(Y) ∈ T⁺},         f_H(Y)=Y/r_H(Y).

Here t and r are trace and reject. For each indecomposable X≇U use

1. If X is outside T and every other indecomposable in Gen X belongs to T,
   draw +X→+U.
2. If X is in T̂ but outside T, draw +U→+X and +U→−X.

Also use both rules on the opposite algebra, exchanging signs and applying
module duality. Equivalently interchange quotients with submodules, Gen
with Cogen, t with f and the signs. These tests involve the two boundary
geometries alone. No construction of PT(A) or its congruences is required.

For a version using maps only, take the classes
{X : im h⊆L for every h:X→U} for maximal submodules L of U and retain
the inclusion-maximal distinct classes. They are exactly the copoints at U.
Indeed each is additive quotient-closed and omits U. Any quotient-closed T
omitting U is contained in one of them by placing the proper submodule
t_T(U) inside a maximal submodule. The dual construction uses simple
submodules and maps out of U.

## 2. The two types of arrows strictly increase length

We use the boundary convex geometries and the global irreducible and
cover theorems of [Claim 21](2026-07-12-1900-claude-global-irreducibles-theorem.md)
and [Claim 22](2026-07-12-2140-claude-canonical-prime-selection.md).
A copoint T at U has unique cover T⁺ obtained by adjoining just U.
In particular U is T-critical, meaning it is outside T with all proper
quotients in T.

If X is T-critical, then Gen(T∪{X}) contains U by maximality.
Some map X→U must be monic. Otherwise all images of such maps are
proper quotients of X, hence belong to T, and every map from X or
a member of T into U lands in t_T(U)≠U. This proves the assertion
about rule 1, since X≇U makes the monomorphism proper. It also proves

    Cogen C(T)=Cogen U,     H=φ(T),                              (1)

where C(T) is the set of all T-critical modules, using the
[critical-quotient formula](2026-12-31-180806-critical-quotients-suffice-for-minimum-partners.md).
In particular H is the least partner of T.

Since (T,H) is a pair, the least partner of H containing T⁺ is exactly
T̂. Indeed the modules critical for H on the submodule side already lie
in T, so formula (3) of that note applies. We have

    T̂∩H = T⁺∩H,       U∈H.                                      (2)

If X∈T̂∖T, then f_H(X) lies in T⁺ and is outside T by reconstruction
for (T,H). It therefore has U as a summand. This gives an epimorphism
X→U, proper for X≇U. Also X≇U forces X outside H by (2).
This proves strict length increase for rule 2. The dual rules have the
same property. In particular every generating arrow realizes its source
module as a proper submodule or proper quotient of the target.

## 3. A finite-lattice fact

Let j range over join-irreducible elements of a finite lattice and m over
meet-irreducible elements. Write j_* and m^* for their unique lower and
upper covers. Label the prime intervals [j_*,j] and [m,m^*] so equal
labels have equal congruences, and assume every label occurs there.
For every j≰m use the implications

    j_*≤m   ⇒  label(j) → label(m),
    j≤m^*   ⇒  label(m) → label(j).                              (3)

These implications generate exactly the forcing preorder on the labels.
Indeed the first follows by joining with m and the second by meeting
with j. For the converse let D be a set of labels closed under (3).
Identify elements with the same join-irreducibles below them whose
labels are outside D. This is equivalent to having the same
meet-irreducibles above them whose labels are outside D.

To see this, if j has label outside D and j≰y, enlarge y maximally
subject to j≰m. The resulting m is meet-irreducible and j≤m^*.
Its label is outside D by (3). This separates y from any element above
j. Dually, for m with label outside D and x≰m, choose j minimal below
x with j≰m and use j_*≤m. Thus the two tests agree. The first test is
stable under meet with any element, the second under join with any
element. Together they define a lattice congruence. The only
join-irreducible below j and missing below j_* is j itself, and dually
for m. Hence the congruence collapses precisely the indicated
irreducible intervals whose labels are in D. Taking D to be the
reachable labels from any chosen label proves the claim.

## 4. Application to PT(A)

Use the following irreducibles, where F runs over submodule-closed
copoints at V and T over quotient-closed copoints at U.

| Element | Coordinates | Label |
|---|---|---|
| j_X | (Gen X, mod A) | +X |
| j_F | (ψ(F), F) | −V |
| m_Y | (mod A, Cogen Y) | −Y |
| m_T | (T, H) | +U |

This is the complete list by Claim 21. The lower cover of j_X deletes
only X in the first coordinate. The upper cover of m_T is (T̂,H) by
(2), since its middle gains exactly U and fixed-half middles determine
the pair. The remaining two assertions are dual. Thus the labels are
indeed the indicated ones by Claim 22.

For j_X and m_T, the noncomparison is X∉T. The condition (j_X)_*≤m_T
is exactly rule 1 (allowing the trivial self-arrow), since the lower
cover removes precisely X from Gen X. In particular it implies
T-criticality, which is all §2 needed for the length assertion.
The condition j_X≤(m_T)^* gives exactly the same-sign part of rule 2.
The comparisons of j_F with m_Y are dual, and j_X≤m_Y always holds.

It remains to analyze j_F and m_T. Consider the arrow from +U to −V.
The conditions in (3) are

    H⊆F,        ψ(F)⊆T̂,        ψ(F)⊈T.                          (5)

We claim these arrows, as F varies, are precisely the opposite-sign part
of rule 2. Put R=ψ(F). The last condition implies U∈R by the copoint
property of T. The missing point V of F belongs
to R by submodule criticality, and V∉H since H⊆F. Now U∈R∩H⊆R∩F.
The dual of (1) for F gives

    R∩F = F∩Gen V.

Hence U∈Gen V, so V∉T. Also V∈R⊆T̂, which gives rule 2 with X=V,
and V≇U since U∈H.

Conversely, suppose X∈T̂∖T and X≇U. By (2), X∉H. Extend H maximally
among submodule-closed classes avoiding X to a copoint F at X.
Then X∈R=ψ(F), so R⊈T. For any Y∈R, its quotient f_H(Y) belongs to
R∩H⊆R∩F⊆Gen X. Since X∈T̂ and T̂ is quotient-closed, this puts f_H(Y)
in T̂∩H=T⁺∩H. The definition of T̂ gives Y∈T̂. Thus R⊆T̂, proving (5).
The arrow from −V to +U follows by duality. This exhausts (3) and proves
the order description. Strict length increase excludes every collision
of distinct labels. Since all join-irreducible congruences occur by
Claim 22, the congruence lattice is the lattice of sets of signed labels
closed under these forcing arrows.

## 5. The shoulder order, including cyclic Nakayama blocks

Suppose every indecomposable is uniserial. On each connected block with
at least two simple isomorphism classes, the forcing covers are exactly

    +(Y/soc Y) → +Y, −Y,         −(rad Y) → +Y, −Y                (6)

for every indecomposable Y of length at least two. A block with one simple
has no strict forcing arrows. Different blocks do not interact.

To prove this, in a nonlocal connected block consecutive composition
factors of an indecomposable are distinct. If a length-two subquotient
were a self-extension of a simple S, uniseriality of its projective
cover and injective hull would exclude every extension arrow between S
and a different simple in either direction. The vertex would be an
isolated block. Here one may see the last assertion directly by passing
to a basic algebra. The off-diagonal spaces between the vertex and
its complement vanish modulo the radical square, hence in every radical
layer by multiplication, and the radical is nilpotent.

Every epimorphism onto a uniserial indecomposable from a finite sum has
an epimorphic component, since proper submodules lie in the radical.
Thus the unique copoint T at U omits precisely the modules having U as
a quotient, on indecomposables. No nontrivial rule 1 arrow is possible,
since X outside T already has U in Gen X. We have

    φ(T)=Cogen U,       T̂=mod A.

Indeed use (1). An indecomposable Y in T has t_T(Y)=Y. For Y outside T
with proper quotient U the trace equals rad Y, since this radical has
different top from U and thus belongs to T. Its length is at least the
length of U, and it is not isomorphic to U, so it cannot be cogenerated
by U. Here a monomorphism into a sum has a monomorphic component by
simplicity of the socle. For Y=U the trace is a submodule of U. This
proves the first formula. Every indecomposable in Cogen U other than U
is shorter and belongs to T, so the second formula follows.

Rule 2 therefore draws +U→±Y for every proper quotient Y→U, and dually
−U→±Y for every proper submodule U⊂Y. Factoring a quotient or inclusion
through successive lengths shows exactly (6) generates these arrows.
Each displayed arrow increases length by one, so none is redundant.

For a one-simple block let d be the maximum length. There is a unique
indecomposable of each length from 1 to d, since each is a quotient of
the uniserial projective. The two halves are cutoffs h,j by length.
On the length-d module the identity r(X)=r(t(X)) gives
d−j=max(0,h−j), forcing h=d or j=d. These boundary pairs form a chain
of 2d+1 elements with independent prime intervals. Direct products
split the module and pair conditions componentwise, and the rules in §1
also act componentwise. This proves the block statements.

In particular (6) gives the proposed shoulder order for equioriented
A_n over every field. More generally for any Nakayama algebra the two
boundary lattices are products of chains with one step per indecomposable.
Claim 21 and its dual count 2|ind A| join-irreducible elements and the
same number of meet-irreducible elements. Both canonical surjections
onto the join-irreducible congruences are now bijections, proving
congruence-uniformity. ∎
