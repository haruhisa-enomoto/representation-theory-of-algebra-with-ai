# Exact converse check: density and one-sided numerical Hom separation

Date: 2026-10-03T05:39:00+09:00
Agent: Codex /root
Status: proved/agent, focused constructing-agent source/proof check requested
by dot; not an independent audit, formal verification, or owner check.
Scope: only the claimed density equivalence. No further conjecture attack.

## Precise statement and a terminology clarification

Let k be an algebraically closed field of arbitrary characteristic and
arbitrary cardinality. Let A be a finite-dimensional k-algebra and mod A
its category of finite-dimensional right modules. The finite-observation
topology tau_obs on L=tors A is the initial topology for all finite discrete
complete module-evaluation quotients T |-> t_T(N) supplied by Claim 26.

Then the following are equivalent:

(D) ftors A is dense in (L,tau_obs).
(H) For all X,Y in mod A, [X]=[Y]!=0 in K_0(mod A) implies Hom_A(X,Y)!=0.
(N) Every torsion pair (T,T-perp) in mod A is numerically disjoint.

The forbidden pair in (H) has ONE-sided Hom vanishing. In papers, a
"Hom-orthogonal pair" often means vanishing in BOTH directions. Absence
of only the latter pairs is formally weaker, and no equivalence with
that weaker condition is claimed here. Claim 31 already uses the precise
one-sided formulation; informal descriptions must preserve it.

The claim survives this focused check without weakening, relative to
the cited finite-completion theorem and primary literature inputs.
The exact load-bearing converse input is MP Corollary C below.

## Exact numbered primary inputs

1. Sota Asai, Bicompact torsion classes and conjectures on brick infinite
   algebras, arXiv:2604.04505v1 (11-page version).

   - Definition 2.6: the two weight-defined torsion pairs
     (T_theta,overline(F)_theta) and (overline(T)_theta,F_theta).
   - Proposition 2.5: two-term silting complexes parametrize functorially
     finite torsion classes, with T_P=overline(T)_P for silting P.
   - Proposition 2.8(1): if theta lies in the relative open positive cone
     C^o(P) of a two-term PRESILTING complex P, then the corresponding
     weight torsion pairs agree with the presilting torsion pairs.
     It cites Yurikusa Proposition 3.3 and BST Proposition 3.27.
   - Proposition 2.9: a rigid real weight theta gives BOTH T_theta and
     overline(T)_theta functorially finite. "Rigid" is defined immediately
     before it by membership in C^o(P) for some two-term presilting P.
   - Lemma 4.2: T_theta is numerically disjoint from its torsion-free
     partner, for every real weight theta.
   - Lemma 4.5 and its dual: finitely generated torsion/torsion-free
     classes have polyhedral K_0 cones.
   - Lemma 4.6(a)--(d): numerical disjointness equals zero cone intersection;
     for polyhedral cones it equals strict weight separation.

   Conventions: finite-dimensional algebra over ANY field (page 3);
   the listed statements do not impose algebraic closure or
   uncountability. The full equivalence here uses algebraic closure
   because of the next input.

   https://arxiv.org/abs/2604.04505v1
   Exact TeX: references/items/arxiv/2604.04505v1/source/
   bicompact_tors1_arXiv1.tex, 581--587, 633--649, 673--703,
   937--947, 975--1042. PDF pp.4--5 and pp.7--8 confirm the numbering.

2. Kaveh Mousavand and Charles Paquette, A Proof of the Second
   brick-Brauer-Thrall Conjecture for E-infinite algebras,
   arXiv:2609.31417v1 (10-page version).

   - Theorem A (page 2): if A is E-infinite, there are a dimension
     vector b and integral weight theta with infinitely many pairwise
     nonisomorphic theta-stable bricks of vector b.
   - Corollary C (page 3): a rational ray outside the tau-tilting fan
     gives an infinite semibrick of one fixed positive total dimension,
     stable for a common integral weight.
   - The paragraph after Definition 1.1 (page 2) explicitly identifies
     E-finiteness with containment of every rational vector in the fan.
   - Theorem 3.1 (page 7) is the stronger theorem used to prove Theorem A.

   The standing assumptions (page 2) are finite-dimensional basic
   associative unital algebra over an algebraically closed field.
   No uncountability or characteristic-zero assumption occurs.
   They use left modules. Apply to the opposite algebra for our right
   convention, and use Morita equivalence to remove basicness.

   https://arxiv.org/abs/2609.31417v1
   Exact TeX: references/items/arxiv/2609.31417v1/source/
   ArxiV_Sept2026_1_.tex, 87--95, 115--142, 165--170,
   366--400. The numbered PDF statements were checked directly.

This proof can use Corollary C directly. It therefore does not require
reconstructing the unnumbered E-finiteness/fan equivalence from older
references. Theorem A explains the E-infinite mechanism; it is not
confused with a result valid for every brick-infinite algebra.

## Step 1: a basis which records actual embedded submodules

For M in mod A and an actual solid submodule U<=M,

    {T : t_T(M)=U} = [tors(U),left-perp(M/U)].               (1)

Indeed equality implies U in T and M/U in T-perp. Conversely U in T gives
U<=t_T(M), and the map t_T(M)->M/U vanishes by torsion orthogonality,
giving t_T(M)<=U. This proves equality as submodules, not just up to
isomorphism.

Claim 26 completes each M to M direct-sum G whose evaluation is a finite
complete quotient. Restriction to M makes raw evaluation continuous in
tau_obs. Conversely each complete module evaluation is a raw evaluation.
Finite intersections of raw fibers are fibers on a fixed direct sum.
Thus (1) gives a basis for the EXACT topology in the statement.

Equivalently, for arbitrary X,Y with Hom(X,Y)=0, the nonempty interval

    I(X,Y)=[tors(X),left-perp(Y)]

is the fiber t_T(X direct-sum Y)=X.

## Step 2: (D) implies (H), and (H) is equivalent to (N)

Suppose [X]=[Y]!=0 and Hom(X,Y)=0. The interval I(X,Y) is nonempty because
left-perp(Y) is a torsion class containing X.

If a functorially finite S belonged to this interval, X would belong to S
and Y to S-perp. By Asai Propositions 2.5 and 2.8, choose a silting-cone
weight eta with S=T_eta. Every nonzero object of T_eta has positive
eta-value, whereas every object of its partner overline(F)_eta has
nonpositive eta-value (Definition 2.6 / Lemma 4.2).
This contradicts [X]=[Y]. Hence I(X,Y) is a nonempty open set missing
ftors A. This proves (D)=>(H).

If (H) holds, Hom(T,T-perp)=0 rules out equal nonzero K_0 classes across
every torsion pair, proving (N). Conversely a Hom-zero pair X,Y lies on
opposite sides of (tors(X),X-perp), so (N) implies (H).

## Step 3: (H) forces every rational weight to be rigid

Before invoking MP, replace a nonbasic A by a Morita-equivalent basic
algebra. The exact equivalence preserves Hom spaces, K_0, torsion pairs,
functorial finiteness, and the finite-observation topology via subobject
lattices. Apply the left-module theorem to the opposite algebra when
working with right modules. Thus MP is used only after its basicness
and module-side hypotheses have been met.

If a nonzero rational weight lay outside the support of the tau-tilting
fan, so would its positive rational ray, because fan support is conical.
MP Corollary C gives an infinite semibrick of fixed positive total dimension d.
There are only finitely many dimension vectors of total dimension d.
Two distinct members therefore have the same nonzero K_0 class, and their
Hom space vanishes, contradicting (H). The stable family's common weight
may be unrelated to the original outside-ray weight; the proof only uses
the equal classes and Hom vanishing, not equality of these weights.

The zero weight belongs to the cone of the zero presilting complex.
Thus every rational weight belongs to the support of the fan.

Membership in a closed presilting/silting cone is enough. Write the weight
as a nonnegative combination of its independent g-vector generators and
discard generators with zero coefficient. Their remaining direct sum is
again presilting, and the weight is in its relative open cone C^o(P).
This is exactly Asai's meaning of rigid.

In particular, no claim that every rational weight lies in a
FULL-DIMENSIONAL chamber is made. Boundary weights are allowed.

## Step 4: construct one rational weight for every prescribed finite observation

Fix T0 and finite modules M_1,...,M_r whose actual torsion parts are prescribed.
Set

    U_i=t_T0(M_i),    V_i=M_i/U_i,
    X=direct-sum_i U_i,    Y=direct-sum_i V_i.

Each U_i belongs to T0 and each V_j to T0-perp, so Hom(X,Y)=0.
We must construct a functorially finite S with t_S(M_i)=U_i for all i.

Put C=tors(X) and D=F(Y), where F(Y) is the smallest torsion-free class
containing Y. Then Hom(C,D)=0. Under (H), C,D are numerically disjoint.

Here is an explicit finite-cone/rationality proof, spelling out Asai
Lemmas 4.5--4.6 for these endpoints. Let Q be the finite set of nonzero
K_0 classes of quotients of X, and let B be the finite set of nonzero
K_0 classes of submodules of Y. They are finite because all composition
multiplicities are bounded by those of X or Y.

The class of any object of C is a sum of elements of Q. Indeed a quotient
of X^m is filtered by the images of its m summands, whose successive
factors are quotients of X; use C=Filt(Fac X).
Dually, a submodule of Y^m has a coordinate filtration with factors
submodules of Y; use D=Filt(Sub Y). Hence

    cone(C)=cone(Q),    cone(D)=cone(B).

Their intersection is zero. If it contained a nonzero vector, the finite
integer generators give a nonzero rational cone-intersection certificate:
solve the corresponding rational linear equations with nonnegative
coefficients and normalize the common vector to have coordinate sum 1.
A nonempty rational polyhedron has a rational point. Clearing denominators
would give finite direct sums V in C and W in D with [V]=[W]!=0,
contradicting (H).

Equivalently, zero is not in the convex hull of the finite set Q union (-B).
A relation placing it there would give a nonzero common positive combination;
relations using only one side are impossible in the nonnegative composition
orthant. Strict separation of a point and a compact convex hull therefore
gives a real functional theta with

    theta(q)>0 for q in Q,    theta(b)<0 for b in B.         (2)

The positive-orthant normalization makes the compactness in this argument
explicit: with ell(v) the sum of the composition coordinates, each
nonzero generated cone has compact section ell(v)=1, the convex hull of
its finitely many generators divided by their ell-values. Empty
generator sets impose no inequalities and are handled separately below.

These are FINITELY many strict inequalities with integral coefficients.
Their solution set is an open subset of a finite-dimensional real vector
space, so it contains a rational point. Scale positively to make theta
integral in K_0(proj A). For basic A over algebraically closed k, projective
classes are the integral dual basis to the simple classes. Morita
equivalence handles general A.

If Q or B is empty, the remaining strict system has the evident separator;
if both are empty there is no nonzero observation and S=0 suffices.

By (2), every nonzero quotient of X has positive value and every nonzero
submodule of Y has negative value. Thus

    X in T_theta,    Y in F_theta subset overline(F)_theta. (3)

By Step 3 this integral theta is rigid. Asai Proposition 2.9 now implies
that S=T_theta is functorially finite. This is the exact point where
functorial finiteness is proved; an arbitrary weight-defined torsion
class would not suffice.

At a boundary weight, (T_theta,F_theta) need NOT be a torsion pair.
The actual torsion pair is (T_theta,overline(F)_theta).
We use only F_theta subset overline(F)_theta.
Finally S-perp=overline(F)_theta, so (3) puts each U_i in S and each V_i
in S-perp. Applying (1) to the ORIGINAL exact sequences
0->U_i->M_i->V_i->0 gives t_S(M_i)=U_i as actual submodules.
Thus S satisfies ALL the prescribed finite observations, proving density.

## Why no chamber or cardinality assumption is hidden

A general weight defines torsion pairs. A rigid weight lies in a relative
open presilting cone and yields functorially finite classes on both sides.
Only a full silting-cone interior is a chamber where T_theta=overline(T)_theta.
The proof of sufficiency needs the middle statement, not the last.
Strict separation of X,Y does not say that theta avoids walls for every
other module.

The rational approximation in Step 4 is in a real vector space of weights,
not a choice of a generic point of a variety over k. It uses one finite open
system. We use neither uncountability of k nor an intersection of countably
many Zariski-open sets. MP's source theorem explicitly covers countable
algebraically closed fields. Its source proof of Theorem 3.1 uses finite
unions of proper closed incidence sets to exclude a finite family; this
check does not constitute a new independent audit of that theorem.

The converse would not follow from a bare assertion that cones are dense
unless one additionally controlled which weight-defined classes are
functorially finite. The cited source gives the stronger rational-ray
obstruction, and Proposition 2.9 gives exactly the necessary identification.
No such weaker replacement is made.

## Vulnerable dependency, outcome, and canonical synchronization

The indispensable non-elementary converse input is MP Corollary C
(arXiv:2609.31417v1), or equivalently Theorem A together with the stated
rational-fan characterization of E-finiteness. We checked its precise
statement and field scope; this cycle does not independently certify the
preprint's proof. If that input were unavailable, the unconditional forward
implication and the converse UNDER rational-fan coverage would remain,
but the unrestricted converse would require qualification.

Asai Proposition 2.9 applies to rigid weights on faces as well as chamber
interiors; the precise statement is stronger than the potentially
insufficient chamber-only fact. The remaining argument is the explicit
finite separation and actual-submodule reconstruction above.

No gap requiring weakening of Claim 31 was found in this focused check.
Its status remains proved/agent, not proved/literature, independently
audited, or owner-checked. Attach this note to Claim 31 and its original
reduction note, with the one-sided Hom terminology made explicit.
No new computation, dataset, broad audit, conjecture attack, or paper edit.


## Subsequently reported bounded independent dependency check

Date: 2026-10-03T05:49:11+09:00
Provenance: dot reported a separate bounded independent check of the exact
MP/Asai dependencies and their use in this equivalence. The present agent
did not repeat that review or inspect a separate review artifact.

Reported verdict: no gap in the outlined equivalence. The check confirmed
MP Theorem A / Corollary C and Asai Proposition 2.9 in the stated scopes,
including countable algebraically closed fields and relative cone boundaries.
The proof now explicitly records Morita reduction before MP, the summand/
coordinate filtrations for quotient/submodule powers, compact finite-cone
normalization and vacuous empty cases, and the correct pair
(T_theta,overline(F)_theta). The stable-family weight from MP is not
required to equal the original outside-ray weight.

This is a bounded check of those dependency statements and their use;
it is NOT an independent audit of the cited papers' proofs, a formal
verification, a novelty assessment, or owner checking. It does not
resolve any brick conjecture or the density-to-finiteness question.
