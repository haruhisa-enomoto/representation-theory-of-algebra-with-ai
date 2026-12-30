# Canonical minimal finite quotients preserving a module

Date: 2026-10-02T23:41:27+09:00
Agent: Codex (Astra, high)
Status: proved/agent for the deductions below, conditional on the recorded
Claim 26 completion theorem; not independently audited or owner-checked.
Finite-certificate assertions are separately verified-computationally.
The formal syntactic-congruence construction is established prior art.

## Question and convention

The owner authorized continued autonomous mathematics after the earlier
finite-completion and non-realizability checkpoints. This cycle asks for
the coarsest complete quotient retaining the torsion-part information of
a specified module M, and whether that particular quotient is itself a
module evaluation. The general non-realizable quotient does not settle
this narrower question.

Work with finite-dimensional right modules over a finite-dimensional
algebra A over an algebraically closed field. Let L=tors A, let
e_M(T)=t_T(M) be an ACTUAL submodule, and let E_M be equality of e_M.
Write b(M) for the finite set of brick labels in all brick chain
filtrations of M. Write B forces C when contracting a B-labelled cover
forces contraction of a C-labelled cover. Thus forcing predecessors
form an upper set in DIRRT's order convention.

## Formal existence is known; finiteness and completeness need an input

For any algebra and any equivalence E on its underlying set, the relation

    x Syn(E) y iff p(x) E p(y) for every unary polynomial p
                 with parameters from the algebra

is the greatest algebra congruence contained in E. Here the algebraic
operations are lattice meet and join. This is the standard syntactic
congruence construction, not a new definition or research result.

Primary source: D. M. Clark, B. A. Davey, R. S. Freese and M. Jackson,
*Standard topological algebras and syntactic congruences*, author-hosted
preprint, Lemma 2.1 (PDF page 3; definition on page 2):
https://www.math.hawaii.edu/~ralph/Preprints/stasc-org.pdf
The lemma also credits the earlier general formulation to Slominski.
No novelty is claimed for its use as an abstract universal construction.

Set sigma_M=Syn(E_M) and Q_M=L/sigma_M. Claim 26 supplies a finite
COMPLETE module-evaluation congruence theta_0 contained in E_M.
Maximality gives theta_0 contained in sigma_M. Thus sigma_M descends to
an ordinary congruence of the finite lattice L/theta_0. The quotient
map between finite lattices preserves all joins and meets, including
empty ones; composing it with L -> L/theta_0 shows that sigma_M is
COMPLETE and Q_M is finite.

This avoids the false shortcut that an arbitrary finite-index ordinary
congruence of an infinite complete lattice is automatically complete.
It also avoids taking arbitrary joins in the lattice of complete
congruences. The result is independent of which Claim 26 completion
was used.

Consequently Q_M is the canonical coarsest complete quotient preserving
e_M, and is in fact coarsest even among all ordinary lattice quotients
preserving e_M. Every such quotient factors onto Q_M. The induced map
Q_M -> Sol(M) is order-preserving: if q(T)<=q(U), then
q(T meet U)=q(T), so e_M(T)=e_M(T meet U)<=e_M(U).

## Changes of a finite module are detected by covers

For a solid V<=M, the fiber of e_M is the complete interval

    [tors(V), left-perp(M/V)].

This standard torsion-part interval formula is also the input used in
the earlier notes. In particular, each fiber is closed under arbitrary
nonempty joins and meets in L.

If X<Y in L and e_M(X)!=e_M(Y), take a maximal chain in [X,Y].
It is closed under nonempty joins and meets of its subsets. Its image
under e_M is a finite chain. For two consecutive distinct image values,
the lower fiber on the chain has a greatest element U and the upper
fiber has a least element V. No chain element lies strictly between
them. Maximality of the chain implies that U<V is a cover of L.
Their M-parts differ. Thus every interval on which e_M changes contains
a CHANGING cover. There is no unaddressed infinite-chain jump here.

The labels of changing covers are exactly b(M). A complete torsion
chain containing a changing cover induces a filtration with that label.
Conversely, extend the type of any brick chain filtration to a complete
brick chain. Ringel's uniqueness theorem for the induced filtration
recovers the specified filtration; every one of its labels occurs at a
changing cover. Sources: Ringel arXiv:2411.18427v4, Section 11.1(1)--(2)
and Section 11.2, local source/bricks5.tex lines 1593--1655.

## The retained bricks of the canonical quotient

Define the finite set

    S_M = {B : B forces C for some C in b(M)}.

It is finite and its bricks have length at most length(M), by Claim 26
applied to the finitely many C in b(M).

**Proposition.** The retained brick labels of sigma_M are exactly S_M.

Any congruence contained in E_M must retain every label in b(M), since
one of its covers changes the M-part. The forcing implication therefore
requires it to retain every B in S_M.

For the converse, the complement of S_M is closed under forcing:
if B is outside S_M and B forces D, then D cannot force a member of
b(M). DIRRT's arrow-determined congruence theorem gives the complete
congruence theta whose contracted labels are exactly that complement.
The completion congruence theta_0 retains b(M), hence S_M. The
order isomorphism with forcing-closed contracted sets gives
theta_0 contained in theta. Therefore theta has a finite quotient.

Suppose an interval in a theta-fiber changed the M-part. The preceding
lemma supplies a changing cover inside it, with label in b(M).
That cover is retained by theta, a contradiction. Every fiber is an
interval, so theta is contained in E_M. It follows that theta is
contained in sigma_M. Both quotients are finite, hence their complete
congruences are arrow-determined. The forced retention already proved
now gives equality.

Load-bearing source: DIRRT arXiv:1711.01785v4, Proposition 2.6,
Theorem 2.12, and the brick-label forcing equivalence. Local
source/arxiv-source.tex lines 927--933, 1025--1031, 1564--1569.
These are complete-congruence results; no tau-tilting-finiteness
hypothesis is silently imposed on A.

## Direct sums, and a limit to functoriality

The polynomial formula immediately gives

    sigma_(M direct-sum N) = sigma_M intersect sigma_N.

Indeed E_(M direct-sum N)=E_M intersect E_N, and Syn preserves
intersections of equivalence relations. Thus Q_(M direct-sum N)
is the image, as a subdirect product, in Q_M times Q_N. Repeated
copies of a summand make no difference. A direct summand's canonical
quotient is a quotient of the whole module's canonical quotient.

There is no analogous general monotonicity for module quotients.
For the complex Kronecker algebra, the indecomposable projective
P at the source surjects onto every regular simple brick R_lambda,
lambda in the projective line. The finite Q_P retains only finitely
many bricks, whereas Q_(R_lambda) necessarily retains R_lambda.
Choose an R_lambda not retained by Q_P. Then sigma_P is not contained
in sigma_(R_lambda), so Q_P does not preserve even the canonical
information of this quotient of P. This uses only the usual explicit
one-dimensional regular representations and finite retention.
One must not assume compatibility is closed under arbitrary subquotients.

## Exact realization: a narrower, still open problem

For any finite complete torsion quotient with retained set S, a module
X has constant torsion part on every quotient fiber iff b(X) is
contained in S. Necessity follows from a changing cover for each
label of b(X); sufficiency is the interval changing-cover lemma.

In particular, all retained bricks are compatible iff

    b(B) is contained in S for every B in S.                 (1)

When (1) holds, the sum G of those bricks realizes the quotient,
with the ACTUAL inclusion order. Constancy gives factorization;
full brick summands detect membership on S, which identifies and
orders any finite complete quotient by the retained-brick lemma
in the earlier realization note. Appending a compatible M preserves
both the kernel and this order.

Apply this to S=S_M. Condition (1) is therefore necessary and
sufficient for realizing Q_M specifically by

    M direct-sum (sum of all bricks in S_M).

This is not claimed necessary for realization by arbitrary modules
or by a different proper subset of compatible bricks.

There is an equivalent useful test for the earlier construction.
Start with b(M) and close repeatedly under B |-> b(B), obtaining
the finite set s of Claim 26. That construction's retained labels
are exactly s: direct sums change on a cover iff some summand does,
and b(M direct-sum sum(s))=s. Hence s is already forcing-closed
on the retained side, and S_M is contained in s. The old construction
is the canonical minimal quotient iff

    s=S_M,

equivalently iff S_M satisfies (1). The potential unnecessary
refinement is now a precise question about filtration labels.

For length(M)<=3, every member of S_M has length at most three.
Claim 27's short-brick compatibility result supplies (1), proving
that Q_M is realized by the displayed bounded brick completion.
For length four and above this cycle has NO general proof or
counterexample to (1). Failure of (1) would refute minimality of
the all-retained-brick construction; it would not by itself refute
all module realization.

If Q_M is realizable by any finite sum of bricks at all, every
brick summand must be retained, so the length bound at most length(M)
is automatic. The outstanding issue is compatibility/separation,
not an additional length-bound problem.

## Why the existing eight-element counterexample is not canonical

Let q_8 be the quotient in Claim 27, with arrows x:a->b and y,z:b->a
and relations yx=xz=0. Its proof shows that ANY module M whose
observation is constant on q_8-fibers is annihilated by x:
q_8 identifies tors(S_a) and tors(C_x), whose radical equality
forces xM=0.

Consequently the algebraic congruence alpha for A -> A/(x) is
contained in E_M, hence in sigma_M. By DIRRT's algebraic quotient
theorem, alpha contracts every brick not annihilated by x, including
the retained length-four brick B of q_8. Thus sigma_M cannot equal
ker(q_8), for ANY finite M.

This is a new deduction from the existing obstruction, not a direct
consequence of non-realizability. It explains why q_8 cannot settle
the present narrower question.

## Reproducible finite evidence and next discriminator

The saved QPA certificate contains eight uniserial test modules and
a complete nine-element observation quotient. Finite host-lattice
arithmetic enumerates all its thirteen congruences and all 256
supports of the eight modules. Every such observation factors through
this nine-element quotient, so maximality ensures its global canonical
congruence also descends to it. For each support it finds the unique
greatest congruence refining its actual trace partition.

All 256 canonical quotients are realized by bounded brick additions,
and in all cases s=S_M. They give exactly the twelve realizable
congruences; q_8 is the only missing one. All 65,536 ordered pairs
of supports satisfy the direct-sum formula. All realization checks
include actual inclusion order, using uniserial trace lengths;
partition equality alone is not accepted.

For the length-four B, five raw torsion parts require the full
nine-element canonical quotient. The minimal additional brick
support within the six recorded bricks has four members:
S_a,S_b,D_y,D_z. This is a finite-family minimum, not a universal
optimization theorem.

Script: experiments/ringel-brick-chain-filtrations/minimal_torsion_observation.py
Result: results/ringel-brick-chain-filtrations/minimal_torsion_observation.md
Certificate: data/ringel-brick-chain-filtrations/minimal_torsion_observation.json

The next focused discriminator is (1): can a brick retained by
S_M have a filtration label outside S_M? Start with modules having
nontrivial homogeneous extension/refinement behavior, rather than
another census of the closed nine-element example. A failure would
separate the natural canonical quotient from the earlier recursive
brick completion. If (1) always holds, it proves that completion is
canonical with no redundant retained labels. Neither outcome is
asserted here. No manuscript, independent-audit program or schedule
was started.

## Canonical implications

Add the canonical finite quotient, its forcing description and
direct-sum law to the claim catalog. Retain Claim 26: the stronger
module-realization assertion for Q_M is still open, so the present
canonical construction does not subsume the explicit completion.
Retain Claim 27: arbitrary finite complete quotients still need not
be realizable. Record that its q_8 can never be Q_M, and replace
the earlier closed-cycle phrasing with this active, narrowed question.
