# Atoms, cover bricks, and generators of solid lattices

Date: 2026-10-03T10:02:16+09:00
Agent: Codex (GPT-6)

Scope: the owner's intrinsic fixed-M structural questions.
No higher-multiplicity classification family is added. Symbolic consequences
and examples below are proved/agent, with the precise known inputs indicated.
They are not independently audited, owner-checked, or novelty-certified.
Unrelated shared repository edits and inbound attachments are not used.

## 1. Completing the check of the single-repeated-simple obstruction

Keep exactly the hypotheses of Claim 35; no additional arrow restrictions.
Use O+, I+, N(i) from the
[full criterion](2026-10-03-094220-zero-self-extension-and-single-repeated-simple-classification.md).
Suppose both branching sets have more than one type. Pick i in I+ minus {S}.
Let K have radical types O+ and no top types, and write K=U direct-sum V,
with U its S summand and V all its other simple summands.

Define actual coordinate submodules

    L: radical O+, top {S},
    W: radical O+ union N(i), top {i}.

Every nonzero outgoing component of top S ends in O+, so L is a submodule.
EVERY nonzero outgoing component of i ends in N(i), so W is a submodule:
extra arrows out of i are included, not assumed absent.
Their radical spaces are annihilated by rad(A), so no further closure
condition arises.

L is solid because it contains both copies of S; source and quotient have
disjoint simple types. W is solid because the nonzero component i->S
forces the only possible map from radical S to quotient top S to vanish.
Here i!=S is a top-only type, since S is the sole overlap of top and radical.

The top parts of L and W are distinct, and
O+ intersect (O+ union N(i))=O+. Hence L intersect W=K EXACTLY.
The extra radical types N(i) minus O+ are absent from L and cannot enlarge
the intersection. U,V are solid, while K is not by the Hom lemma.
This proves the missing join and missing meet with all extra arrows allowed.
The original argument needs no correction.

## 2. Three established inputs and what they do not identify

1. Musson, *The lattice of submodules of a multiplicity free module*,
   [arXiv:1310.4083v1](https://arxiv.org/abs/1310.4083v1),
   source/ArXiv1.tex 359--360, 410--449, 482--486:
   the submodule lattice is distributive; join-irreducibles have a unique
   maximal submodule and a simple top, and their poset determines the lattice.
   This is direct prior art for the composition-multiplicity-free case.

2. Ringel, *Brick chain filtrations*,
   [arXiv:2411.18427v4](https://arxiv.org/abs/2411.18427v4),
   Section 9.7, source/bricks5.tex 1446--1462:
   a nonzero homogeneous module has a unique brick type, recoverable as a
   brick image of an endomorphism. Sections 11.1--11.2 support the existing
   [compatible-cut refinement theorem](2026-09-05-101536-compatible-cuts-and-extension-refinements.md).
   Section 5.5, around 775--797, gives the iterated-endotop/top-brick
   description of T(X).

3. DIRRT, [arXiv:1711.01785v4](https://arxiv.org/abs/1711.01785v4),
   source/arxiv-source.tex 518--534, Theorem 3.3(c):
   bricks biject with completely join-irreducible TORSION CLASSES.
   This does not assert the same bijection for fixed-M solid posets.

GMM's shadow definition and the independent intersection/closure-system
proof are used as in the
[recorded source caveat](2026-10-03-093640-single-repeated-simple-lattice-criterion-and-review-scope.md#6-incorporating-the-reported-independent-review).
No semidistributivity is transferred through a meet-only evaluation.

## 3. Atoms always have a canonical homogeneous brick type

Let U be an atom of Sol(M), for an arbitrary finite module M.
Refine the chain through U (allowing U=M) to a brick chain filtration, using the
existing compatible-cut theorem. Its first nonzero term lies in U
and is itself solid in M. Minimality forces that term to be U.
Thus U belongs to Filt(B) for a brick B.

The brick B is unique by Ringel 9.7. Also

    T(U)=T(B),      U=t_{T(B)}(M).

Indeed U is B-filtered and has B as a quotient. Consequently distinct
atoms have different homogeneous brick types: the same B would give
the same actual torsion part. This is an injection into bricks, not
a claim that every brick gives an atom, or that atoms themselves are bricks.

These atom labels need NOT be pairwise Hom-orthogonal. The hereditary
regular-module example below already demonstrates that.

## 4. Under the shadow hypothesis, every cover has a brick label

Assume every solid submodule of M lies in C=add(M), as in Claim 34.
If U<=V are solid, monotonicity on all summands of powers of M gives

    T(U) intersect C <= T(V) intersect C.

Since U is itself in C intersect T(U), we get U in T(V).
Therefore Hom(U,M/V)=0.

Thus EVERY inclusion chain in Sol(M) satisfies the cross-Hom compatibility
condition. The compatible-cut theorem refines it to a brick chain filtration.
In particular, if U<V is a cover, no extra solid term can be inserted
between them, so

    V/U belongs to Filt(B)

for a unique brick B. Every maximal chain of Sol(M) is a brick chain
filtration. These are consequences of the existing refinement theorem,
not new claims of a general torsion-lattice quotient structure.

For a join-irreducible V with unique lower cover V_*, this gives the
intrinsic cover label B from V/V_*. V need not itself be homogeneous
or a brick. Nor is a general bijection between these labels and all
ambient bricks proved here.

## 5. The exact observed-generator interpretation of join-irreducibles

The following is a finite closure-system argument applied to modules.
Let C=add(M) and let X run through its indecomposable types. Put

    J_X = T(X) intersect C.

Every shadow S is the join of J_X for X in S. Indeed the join is
Tors(union J_X) intersect C, which lies in S and contains every object of S.
Therefore every join-irreducible shadow is J_X for at least one observed
indecomposable X.

There is a precise module-theoretic test. Let D_X be the direct sum of
one copy of each Y in ind C such that

    T(Y) is properly contained in T(X).

Then

    J_X is join-irreducible iff X is NOT in T(D_X).       (4)

Also J_X=J_Y iff T(X)=T(Y), since X,Y belong to C.
Thus repeated generators are identified by equality of the torsion
classes they generate, not by isomorphism of the modules.

Proof of (4). Every proper shadow below J_X contains only observed Y
with T(Y) properly contained in T(X); otherwise it would contain J_X.
Conversely each such Y gives a proper principal shadow below J_X.
The join of all these proper principal shadows is T(D_X) intersect C.
It is strictly below J_X exactly when it omits X. In that event it is
the unique lower cover; otherwise J_X is a join of proper shadows.

This test asks whether X can be built by quotients, finite sums and
extensions from strictly lower observed generators. It is not a
unique-extrema restatement and is not claimed as a new lattice theorem.

Under the shadow hypothesis the corresponding actual submodule is
t_{T(X)}(M). The observed generator X and the brick label of its lower
cover play DIFFERENT roles. A small example below has a nonbrick X and
a cover brick absent from C.

## 6. The two basic positive cases label different things

### Composition-multiplicity-free M

Here Sol(M)=Sub(M), since each U and M/U have disjoint composition factors.
Its atoms are exactly the simple submodules, one for each socle type.
Its join-irreducibles are exactly the submodules with simple top.
There is one such submodule U_i for each composition type S_i, with
top U_i=S_i; it is the principal-ideal submodule in Musson's poset.
For a split basic algebra it can also be written M e_i A.

Each U_i is a brick. If an endomorphism induces zero on its simple top,
its image lies in rad(U_i), which has no S_i composition factor; a nonzero
quotient of the local module U_i has top S_i, so the endomorphism is zero.
A nonzero endomorphism therefore induces an isomorphism on top and is
surjective by Nakayama, hence invertible.

But the intrinsic COVER label of rad(U_i)<U_i is S_i, not U_i.
For P=[1,2] over A2, Sol(P)=0<S2<P: P is a join-irreducible brick,
while the label of its lower cover is S1. The ambient torsion class
T(P) instead has DIRRT brick label P. These are distinct correspondences.

### Hereditary regular module A_A

Sol(A)=B_n with atoms and join-irreducibles I_i=Ae_iA.
Each I_i is projective and generated by P_i=e_iA. An epimorphism from a
finite sum of P_i onto I_i splits, so I_i is a direct sum of copies of P_i.
Every indecomposable hereditary projective is a brick: the image of any
nonzero endomorphism is projective, so the epimorphism onto the image
splits; indecomposability makes its kernel zero, and finite length then
makes the map invertible.

Thus the canonical homogeneous label of the atom I_i is P_i.
The atoms need not be bricks themselves. For k(1->2), I_2 is S2^2.
Nor are their labels a semibrick: Hom(S2,P1) is nonzero.
This explains why Boolean structure here does not import the canonical
join/semibrick interpretation of the full torsion lattice.

## 7. A join-irreducible shadow whose brick is not observed

Take A=k(1 --a-> 2 --b-> 1)/(ba), with successive-path convention.
Write X=P1=(1,2,1), Y=P2=(2,1), B=(1,2), and let

    N=X direct-sum Y direct-sum S1,     C=add(N).

This Nakayama algebra has the five indecomposables S1,S2,B,Y,X.
Exactly X,Y,S1 have socle of type S1. Hence C is the category of modules
with socle consisting of S1 copies, and is submodule-closed.

The shadows, specified by their indecomposable types, are exactly

    empty, {S1}, {Y}, {S1,X}, {S1,Y,X}.

If X occurs then its quotient S1 occurs. If Y and S1 occur, then
the quotient S2 of Y occurs in the representing torsion class, so that
class contains all simples and is mod A. These implications leave just
the five displayed subsets. They are realized by 0,T(S1),Fac(Y),Fac(X),mod A.
Here Fac of either projective is extension-closed by projective lifting.

The shadow {S1,X} is join-irreducible, generated by the NONBRICK X.
The only bricks in C are S1 and Y, and neither generates this shadow.
The ambient brick B, which is not in C, satisfies T(B)=T(X):
B is a quotient of X, while X is an extension of B by its quotient S1.
Equivalently B is the iterated endotop of X in Ringel's construction.

On the actual module N the join-irreducible part is

    U = X direct-sum soc(Y) direct-sum S1,

and its lower cover is

    U_* = soc(X) direct-sum soc(Y) direct-sum S1.

Their quotient is B. Thus the cover label is visible as a quotient
even though it is not one of the modules in C. This is why observed
indecomposable generators and ambient brick labels must be distinguished.

## 8. Submodule-closed shadows still need not be join-semidistributive

Let Q=(2<-1->3), with X=[1->2], Y=[1->3], and Z the thin projective
supported on all three vertices, both arrows identity.
Put N=S2 direct-sum S3 direct-sum X direct-sum Y direct-sum Z.

Then C=add(N) is the submodule-closed category {L:Hom(S1,L)=0}.
For a direct linear-algebra proof, this Hom condition says the combined
arrow map L1->L2 direct-sum L3 is injective.
Split L1 into ker(second arrow), ker(first arrow), and a complement.
These pieces give X,Y,Z summands respectively; the remaining leaf spaces
give S2,S3. Thus these five types exhaust C, with no enumeration assumption.

In its shadow lattice consider

    c=add(S2,S3),       d=add(X),       e=add(Y).

They are shadows: T(X)=add(S1,X), T(Y)=add(S1,Y), and the two leaf
simples generate add(S2,S3). Since X and Y both have quotient S1,
the torsion classes generated by either {S2,S3,X} or {S2,S3,Y}
are mod A. Therefore

    c join d = c join e = C,
    d meet e = 0,
    c join (d meet e) = c != C.

So the shadow lattice, hence Sol(N), is NOT join-semidistributive
despite submodule closure of C and homogeneous brick labels on covers.
No count of all torsion classes or shadows is needed.

## 9. Interpretation and present boundary

Atoms always have a homogeneous brick type. Under the shadow sufficient
hypothesis, this extends to all cover quotients, and maximal chains are
compatible brick filtrations. Join-irreducibles themselves are best
described by observed indecomposable generators modulo torsion generation,
with test (4). Their generators, actual submodules, and cover brick labels
need not be the same modules.

Musson already supplies the multiplicity-free lattice framework; Ringel
supplies homogeneous uniqueness, refinement and iterated endotops; DIRRT
supplies the full torsion-lattice brick correspondence. The translations,
examples and scope distinctions above do not establish a new publication
claim or a general classification of Sol(M).

## Canonical implications

Record Claim 36 for the atom/cover structure and observed-generator test,
with the semidistributivity boundary explicit. Claim 35's extra-arrow
construction was checked as written and is not broadened.
