# Realizing canonical observations through length four

Date: 2026-10-03T00:10:36+09:00
Agent: Codex (Astra, high)
Status: proved/agent, using the recorded finite-completion theorem;
not independently audited or owner-checked. The finite checks have
their separate computational scope. No publication novelty is certified.

This continues the owner's autonomous investigation of canonical
module-observation quotients. It resolves the previously open length-four
case, closes the old retained brick as a possible canonical obstruction,
and identifies a smaller next problem. Manuscripts are untouched.

## Setting and what the canonical quotient measures

Let A be a finite-dimensional algebra over an algebraically closed
field, and let M be a finite-dimensional right module. As in the
previous note, sigma_M is the greatest lattice congruence contained
in equality of actual torsion parts t_T(M), and Q(M)=tors(A)/sigma_M.

Thus Q(M) distinguishes T and U precisely when some finite expression
p, made from joins and meets with fixed torsion classes, gives

    t_(p(T))(M) != t_(p(U))(M).

The identity expression is allowed. Q(M) therefore retains exactly the
information necessary to keep observing M after further lattice operations.
This interpretation is the standard syntactic-congruence construction,
not a new universal-algebra theorem. What the finite-completion input
adds is that the resulting complete lattice is finite.

Write b(M) for its brick-chain filtration labels and S_M for the retained
bricks of sigma_M. The previous proof gives

    S_M = {B : B forces C for some C in b(M)}.

Full proof and primary citations:
[canonical minimal observations](2026-10-02-234127-canonical-minimal-torsion-observations.md).
In particular, the standard syntactic construction is credited there to
Clark--Davey--Freese--Jackson, Lemma 2.1, with their earlier attribution.

Direct sums combine information by common refinement:

    sigma_(M direct-sum N) = sigma_M intersect sigma_N.

Q(M direct-sum N) is the image in Q(M) times Q(N), not generally
the whole product. This also reduces the realization problem to
indecomposable M. If each summand's canonical quotient has a module
realization, taking their direct sum realizes the intersection, with
actual componentwise submodule inclusion.

## Realization by a completion of the SAME module

If Q(M) has an exact module realization by N, appending M introduces
no extra distinctions. Its observation is already constant on sigma_M,
so

    ker(e_(M direct-sum N)) = E_M intersect sigma_M = sigma_M.

The induced observation of M is order-preserving on Q(M), while
the N component reflects order. Thus the direct sum realizes the
same quotient with the same lattice order. Accordingly realization
of Q(M) and realization by a completion of the same M are equivalent.
This does not solve existence, but removes an unnecessary distinction.

A particular bounded brick completion is

    N = M direct-sum (sum of B over B in S_M).

It realizes exactly Q(M) iff every B in S_M is sigma_M-compatible,
equivalently b(B) is contained in S_M for every such B. When compatible,
the added bricks do not refine the kernel, and their full-membership
tests reflect the quotient order. If compatibility fails, this
construction is finer; it must not be called a minimal realization.
This equivalence is the previous note's criterion, retained explicitly.

## Theorem: summands of length at most four suffice

**Theorem.** Suppose every indecomposable direct summand of M has
composition length at most four. Then the displayed N realizes exactly
Q(M), with actual inclusion order and arbitrary joins and meets.
All added bricks have length at most four.

More precisely, their lengths are at most the maximum length of an
indecomposable summand of M. Repetition of summands makes no difference.

**Proof.** Write M as a finite sum of indecomposables M_i. A cover
changes the M-part iff it changes some M_i-part, so

    b(M)=union_i b(M_i),     S_M=union_i S_(M_i).

A standard forcing necessity says that B forces C only if B is a
subfactor of C. In particular length(B)<=length(C), and equality
forces B isomorphic to C. This follows from DIRRT's complete
congruence equiv_B: it contracts the B-labelled cover, and a
C-labelled cover contracted by it has B as a subfactor of C.
Source: arXiv:1711.01785v4, Proposition labelled congbrk and the
proof of Proposition feq, local source/arxiv-source.tex lines
1589--1620. No tau-tilting-finiteness assumption is used.

If a retained B has length four, choose C in b(M_i) forced by B.
The length inequalities give

    4 = length(B) <= length(C) <= length(M_i) <= 4.

Hence B=C, and the filtration of M_i containing C has only one
factor, with one copy of C. Thus M_i is isomorphic to B. Since
M_i is a direct summand of M, its torsion part is constant on every
sigma_M-fiber. So every retained length-four brick is compatible.

Every remaining retained brick has length at most three. Claim 27's
short-brick lemma says that such a brick is compatible with ANY
finite complete quotient retaining it. All retained bricks are
therefore compatible, and the exact completion criterion applies.

This is a proof about the SAME canonical quotient, not merely the
existence of some finite refinement. It extends the previous
length-three bound. It does not assert that arbitrary finite
quotients with retained length-four bricks are realizable: Claim 27
continues to refute that statement.

## The shape of a possible first obstruction

A counterexample may be taken indecomposable and must have length
at least five, by the direct-sum law and the theorem above.

More precisely, failure of the all-retained-brick completion requires
a retained B and a contracted D-labelled cover T<U with a changing
B-part. Retention of B makes both its zero and full statuses constant
on each quotient fiber. Thus

    0 < t_T(B) < t_U(B) < B.

The middle quotient is a nonzero object of Filt(D), giving

    2 <= length(D) <= length(B)-2.

D cannot be simple, since every simple composition factor of a
retained B forces B and is therefore retained. The cover-filtration
statement is Ringel's/DIRRT's usual brick-label theorem; the
zero/full argument is recorded in the counterexample note.

For an indecomposable M of length five, an incompatible retained B
must have length four, and the missing D has length two. A retained
length-five brick would equal M and be compatible. Moreover B forces
some C in b(M), so there are only two possible origins:

- C=B: the filtration of M consists of B and a single simple factor;
- length(C)=5: M=C is itself a brick, with B a proper subfactor
  forcing M.

This is a useful search restriction, not a construction of a
counterexample. Failure of the all-retained-brick test would still
leave open realization by other compatible modules.

## An annihilator implication stronger than ordinary forcing

The following elementary mechanism applies to canonical quotients.
Suppose D labels a cover T_D<U_D, and I is a two-sided ideal such that,
for every finite module X,

    t_(T_D)(X)=t_(U_D)(X) implies X I=0.                 (*)

Then for every M, retaining a brick B with B I!=0 in Q(M) requires
retaining D.

Indeed, if sigma_M contracted D, (*) would give M I=0. The algebraic
congruence for A -> A/I preserves every torsion part of M, so is
contained in sigma_M by maximality. DIRRT's algebraic quotient theorem
contracts B because B I!=0, contradicting its retention. Source:
DIRRT arXiv:1711.01785v4, Theorems 5.12 and 5.15.

This is a sufficient way to prove additional retention implications
for canonical module observations. It is not the assertion that
D forces B in the ordinary lattice forcing order.

## The old length-four brick can NEVER cause a canonical obstruction

Use the algebra and names of
[the eight-element counterexample](2026-10-02-212458-nonrealizable-finite-torsion-quotient.md):
x:a->b, y,z:b->a, yx=xz=0, and B the length-four uniserial of word zxy.

Its brick labels are exactly

    b(B) = {Sa,Sb,Cx,Dy,Dz,B}.

The previous note proves that Sa,Sb,Dy,Dz force B, but Cx does not:
the non-realizable quotient retains B while contracting Cx.

For I=(x), the cover tors(Sa)<tors(Cx) satisfies (*). Indeed
tors(Cx)=Fac(P_a), and its torsion radical on X is the trace
X e_a A. Equality with the add(Sa)-part forces the b-component
X_a x to vanish. Also Bx!=0.

Consequently ANY canonical Q(M) retaining B must retain Cx.
The other four labels are already required by ordinary forcing.
Therefore b(B) is contained in S_M whenever B is retained, and B
is sigma_M-compatible for EVERY M, with no length bound.

This is stronger than saying that the old eight-element quotient
is not Q(M): its specific incompatible brick cannot witness failure
in any canonical quotient over this algebra. Enlarging M while
hoping to preserve that same missing-Cx mechanism cannot work.
Other retained bricks or other algebras remain outside this exclusion.

## A six-element example explains why the order check matters

Use M_0=Cx direct-sum Dy in the saved nine-element shadow. Its torsion
parts, encoded by the two uniserial lengths, are exactly

    (0,0), (0,1), (1,0), (2,1), (1,2), (2,2).

Their equality relation already IS a lattice congruence. Hence Q(M_0)
has six elements, with the two chains

    0 < [Sa] < [tors(Cx)] < 1,
    0 < [Sb] < [tors(Dy)] < 1.

But the inclusion order on the actual parts has extra comparisons:
(0,1)<(1,2) and (1,0)<(2,1). The two atoms have two incomparable
minimal upper bounds, so Sol(M_0) is not a lattice.

Adding Sa and Sb keeps EXACTLY the same six fibers and removes these
extra comparisons. Thus M_0 direct-sum Sa direct-sum Sb realizes
Q(M_0) without passing to a finer quotient. This separates kernel
minimality from actual-submodule order, using only the existing data.

The direct-sum law here gives a six-element image in
Q(Cx) times Q(Dy), although each factor has five elements.

There is also a one-step illustration of contextual information.
On B, torsion classes with shadow masks 0 and 2 both give zero.
Joining with tors(Sa), shadow 1, gives shadows 1 and 63, whose
B-parts have lengths 1 and 4. Q(B) must distinguish the original
classes despite their identical current B-parts. The masks are
only certificate coordinates; the mathematical operation is join
with tors(Sa).

These are explanations and finite examples of the established
construction, not separate novelty claims about lattice machinery.

## Focused homological check and reproducibility

The old B also has no self-extensions. A short exact sequence

    0 -> Sa -> P_b -> B -> 0

is its projective cover, and restriction Hom(P_b,B)->Hom(Sa,B) is
surjective: the y-action has rank one onto the socle. Hence
Ext^1(B,B)=0 over every field. This rules out a nontrivial homogeneous
self-extension of this particular B as a way to change its labels.

The exact Hom/Ext table with simples is

    Hom(Sa,B), Hom(Sb,B) = 1,0
    Hom(B,Sa), Hom(B,Sb) = 0,1
    Ext1(B,Sa), Ext1(B,Sb) = 1,0
    Ext1(Sa,B), Ext1(Sb,B) = 0,1.

For Ext1(Sa,B), use rad(P_a)=Dy and the surjection
Hom(P_a,B)->Hom(Dy,B) induced by the rank-one x-action.
The other entries follow from the displayed projective cover,
and rad(P_b)=Sa direct-sum P_a. The non-split simple extensions
are P_b and I_a, of dimensions (3,2) and (2,3); each has a
two-dimensional endomorphism ring. These field-independent
matrix/projective arguments underlie, rather than follow from,
the two sampled-field calculations.

Script:
experiments/ringel-brick-chain-filtrations/canonical_realization_boundary.py

It checks the Hom/Ext data, projective cover, injective envelope and
endomorphism dimensions through source-faithful QPA over QQ and GF(5).
It then checks all 729 congruence triples for the six-fiber example,
the unchanged fibers after adding simples, all 81 order pairs in
the saved ambient quotient, the failed join, and the explicit
contextual witness. An initial API-name error (target instead of
range) was corrected; the recorded script completes successfully.

Result:
results/ringel-brick-chain-filtrations/canonical_realization_boundary.md

Ignored local certificate:
data/ringel-brick-chain-filtrations/canonical_realization_boundary.json

## Canonical implications and continuation

Strengthen Claim 28 and the index to the summand-length-four theorem.
Retain Claim 27's length-four counterexample for arbitrary quotients.
Record that its B can never be an incompatible canonical retained
brick; no further search using that mechanism is warranted.

The general realization problem remains open. The next meaningful
test is the length-five indecomposable configuration above, with a
length-four retained B and a missing length-two filtration label D,
in a setting where a contracted D-cover does not already force an
annihilator that kills B. That is a precise representation-theoretic
obstruction to investigate, rather than another enumeration of
the closed nine-element shadow. No stronger model, schedule,
manuscript change, publication or push was used.
