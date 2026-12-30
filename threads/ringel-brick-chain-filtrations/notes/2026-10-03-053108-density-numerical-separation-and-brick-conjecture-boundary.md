# Finite observational density, numerical separation, and the brick-conjecture boundary

Date: 2026-10-03T05:31:08+09:00
Agent: Codex /root
Status: proved/agent for the reductions below, using identified primary
theorems. No independent review or novelty certification.
Scope: bounded question-discovery cycle; no attack on the open conjectures.

## Outcome

Over an algebraically closed field, observational density of functorially
finite torsion classes admits the following precise characterization:

    ftors A is dense in tau_obs
      iff every torsion pair (T,F) is numerically disjoint
      iff Hom_A(X,Y) is nonzero whenever [X]=[Y] is nonzero.  (H)

The last quantifier is over all finite modules X,Y, not only bricks;
[X] is the class in K_0(mod A), not merely total vector-space dimension.
The converse density implication uses Mousavand--Paquette's September 2026
E-infinite theorem as well as Asai's finite-cone separation argument.
This is a source-grounded corollary/reduction, not a claim that density
forces tau-tilting finiteness.

The latter implication is not settled by this cycle. It follows, in
particular, from Enomoto's infinite-semibrick conjecture, from second brick
Brauer--Thrall, or from Demonet's lattice-point conjecture. No reverse
implication to those conjectures is established. No infinite algebra with
dense functorially finite observations is produced; such an example over
an algebraically closed field would refute all three conjectures.
This sharply limits the value of treating it as a new easy target.

## Exact topology and categorical interpolation

Use finite-dimensional right modules over finite-dimensional A.
The topology tau_obs is the initial topology for the finite discrete complete
module-observation quotients of Claim 26. By finite completion its clopen
basis consists precisely of nonempty intervals

    I(X,Y)=[tors(X),left-perp(Y)],    Hom_A(X,Y)=0,

since I(X,Y) is the fiber t_T(X direct-sum Y)=X.

Thus density means: every finite compatible assignment of modules to
the torsion and torsion-free sides can be extended to a functorially
finite torsion pair. It does not mean that a finite module has a right
approximation in a fixed subcategory, and does not ask for geometric
density of g-vectors. For the original research programme it asks whether
support tau-tilting objects can reproduce every finite set of actual
torsion decompositions, even when they cannot describe the entire class.

Write F(Y)=Filt(Sub Y), the smallest torsion-free class containing Y.
For I(X,Y), put C=tors(X)=Filt(Fac X) and D=F(Y). Hom(C,D)=0.

Every functorially finite T is numerically disjoint from T-perp:
Asai's weight realization gives a chamber weight theta with
T=T_theta=overline(T)_theta, so theta is strictly positive on nonzero
objects of T and strictly negative on nonzero objects of T-perp.

Consequently a usable categorical obstruction is

    there are 0!=V in C, 0!=W in D with [V]=[W].             (1)

If (1) holds, I(X,Y) contains no functorially finite point.
In particular, X,Y themselves with Hom(X,Y)=0 and [X]=[Y]!=0
already give a nonempty clopen excluded interval.
This necessary obstruction works over arbitrary fields.

## A finite cone criterion and an exact converse under E-finiteness

There are only finitely many K_0 classes of quotients of X and submodules
of Y. Therefore the cones cone(C) and cone(D) are rational polyhedral:
they are generated respectively by those quotient and submodule classes.
Asai's cone lemma says that C,D are numerically disjoint exactly when
these cones intersect only at zero, equivalently when there is a weight
theta strictly positive on C minus zero and strictly negative on D minus zero.

For completeness, real cone intersection gives a nonzero rational solution
to a finite system of integer linear equations and nonnegative inequalities.
Clearing denominators gives equal K_0 classes of finite direct sums of
quotients of X and submodules of Y. Conversely such equality gives a
nonzero cone intersection. Strict separation is a finite list of strict
rational inequalities, so a separating weight can be chosen rational
and then integral. Cases X=0 or Y=0 simply remove the corresponding
inequalities; X=Y=0 imposes none.

Suppose now A is E-finite in the sense that every rational vector lies
in the tau-tilting fan. Then the integral separating theta is rigid,
and Asai's presilting-weight result says T_theta is functorially finite.
It contains C. Since D is contained in the strict negative class F_theta,
it is contained in overline(F)_theta=T_theta-perp. Hence
T_theta belongs to I(X,Y).

Thus, for E-finite A,

    I(X,Y) meets ftors A
      iff C,D are numerically disjoint
      iff cone(C) intersect cone(D)={0}.                   (2)

This is an actual finite-generator criterion using the interval endpoints;
it is not just a rewording of the demand for an unknown tau-tilting module.
It does not assert that quotient/submodule K_0 lists are cheaply computable
for arbitrary input modules.

Without E-finiteness, strict numerical separation alone is not asserted
sufficient here. A separating weight need not lie in the tau-tilting fan.
No g-tameness theorem or unproved fan completeness is silently assumed.

## Proof of (H) over an algebraically closed field

Density implies (H): if nonzero X,Y with equal K_0 classes had Hom(X,Y)=0,
the nonempty interval I(X,Y) would be excluded by (1).

(H) is equivalent to numerical disjointness of every torsion pair.
One direction uses Hom(T,T-perp)=0. For the converse, any Hom-zero X,Y
are on opposite sides of the torsion pair (tors(X),X-perp).

It remains to show (H) implies density. First (H) forces E-finiteness.
Indeed the primary theorem of Mousavand--Paquette, arXiv:2609.31417v1,
says that an E-infinite algebra has infinitely many stable bricks of a
single nonzero dimension vector for a common weight. Two nonisomorphic
members are Hom-orthogonal, contradicting (H).

Now take any nonempty basic I(X,Y). Its C,D satisfy Hom(C,D)=0, so (H)
makes them numerically disjoint. E-finiteness and (2) provide a
functorially finite point in this interval, as required.

For nonbasic or disconnected algebras use Morita equivalence and the
finite product of blocks. All the properties in this argument are
preserved, and the obstruction can be supported on one block.
For right modules apply the cited left-module results to A opposite.

## Finite semibricks and the actual conjectural frontier

Let B_1,...,B_m be a finite semibrick. If their classes are linearly
dependent over Q, choose a nonzero integer relation and move its positive
and negative coefficients to opposite sides:

    sum_(i in P) a_i[B_i] = sum_(j in N) b_j[B_j] != 0,

where P,N are disjoint, and all a_i,b_j are positive integers.
Both sides occur because each [B_i] has nonnegative composition
multiplicities and is nonzero. The modules
X=direct-sum_(P) B_i^(a_i) and Y=direct-sum_(N) B_j^(b_j)
have equal nonzero classes and Hom(X,Y)=0.

Thus density forces the K_0 classes of EVERY finite semibrick to be
linearly independent. In particular, if A has n simple modules,
any semibrick of size n+1 already certifies non-density. No equal-size
bricks, fixed-dimensional family, uncountability, or Kronecker subcategory
is needed for this implication.

Therefore Enomoto's conjecture (brick-infinite implies an infinite
semibrick) would imply density => brick-finite => tau-tilting finite.
Even the weaker universal assertion that a brick-infinite algebra has a
semibrick of size n+1 would suffice. We do not assert that assertion,
or assume it in any proof.

Second brick Brauer--Thrall also suffices: Mousavand--Paquette
arXiv:2407.20877v2 proves that infinitely many bricks of a fixed dimension
yield an infinite semibrick. In particular density implies brick-discreteness:
only finitely many bricks of each fixed dimension.

Demonet's conjecture also suffices, since density implies E-finiteness
and that conjecture predicts E-finite => brick-finite. Conversely,
tau-tilting finiteness plainly gives density because all torsion classes
are functorially finite.

The exact known implications here are

    tau-tilting finite => observational density iff (H);
    observational density => E-finite and brick-discrete;
    observational density => no finite semibrick with dependent K_0 classes.

No implication between the latter two necessary conditions is asserted. Neither E-finiteness nor
brick-discreteness is claimed sufficient for density.
The missing density => finiteness arrow is a weaker consequence of the
named open conjectures, not an established equivalent reformulation of them.

## Hereditary case, fields, and reduction theory

For a finite-dimensional hereditary algebra over an algebraically closed
field, density DOES force tau-tilting finiteness. In the connected
representation-infinite case, the preprojective component is generalized
standard. Mousavand--Paquette's Theorem C gives a fixed-dimensional brick
family and an infinite semibrick, hence the obstruction above.
The representation-finite hereditary case is Dynkin and is tau-tilting
finite. Products are handled blockwise. This goes beyond Kronecker but is
again an immediate application of a known theorem.

The equivalence (H) and all the stated conjectural implications above use
algebraically closed fields of arbitrary characteristic, including both
countable and uncountable fields. The cited MP theorems have no
uncountability hypothesis. Only finitely many semibrick members are used
for the obstruction; no countable intersection of nonempty Zariski opens
or Baire argument is used. Countably many tau-tilting objects by itself
cannot decide density.

Over an arbitrary field, the clopen interval, obstruction (1), finite
semibrick dependence test, and conditional E-finite criterion (2) still
make sense with K_0 composition classes. We do NOT transfer the MP
geometric theorem or the converse (H)=>density to that setting.
Equal total k-dimension is not enough to replace equality in K_0.
No claim about all Artin algebras or arbitrary artinian rings is added.

Jasso reduction gives a precise but limited transport mechanism:
for tau-rigid U, [Fac U,left-perp(tau U)] is order-isomorphic to tors C,
and the isomorphism restricts to functorially finite classes.
A subinterval inside that reduction interval lacks functorially finite
points exactly when its image does. The reduction interval itself
contains its functorially finite endpoints. One cannot apply the
theorem to arbitrary X in I(X,Y) by silently assuming X is tau-rigid;
a general tors(X) need not even be functorially finite. No preservation
of K_0 classes under an arbitrary reduction is needed or asserted.

Asai's separate paper on interval neighborhoods concerns subsets of the
real Grothendieck group. Its terminology does not identify those
neighborhoods with the profinite topology on tors A used here.

## Primary sources and exact evidence

1. Asai, Bicompact torsion classes and conjectures on brick infinite
   algebras, arXiv:2604.04505v1:
   references/items/arxiv/2604.04505v1/source/bicompact_tors1_arXiv1.tex,
   630--703 (weight torsion pairs, rigid weights and functorial finiteness),
   920--955 (numerical disjointness),
   963--1042 (finite polyhedral cones and strict separation).
   https://arxiv.org/abs/2604.04505v1
2. Mousavand--Paquette, A Proof of the Second brick-Brauer-Thrall Conjecture
   for E-infinite algebras, arXiv:2609.31417v1:
   references/items/arxiv/2609.31417v1/source/ArxiV_Sept2026_1_.tex,
   87--93 (field conventions), 115--166 (E-finiteness, rational fan
   criterion, Theorem A, Demonet boundary and stable Hom-orthogonality).
   Theorem A is a primary-preprint input, not independently re-audited
   in this cycle; the local brick thread already records its source audit.
   https://arxiv.org/abs/2609.31417v1
3. Mousavand--Paquette, Hom-orthogonal modules and brick-Brauer-Thrall
   conjectures, arXiv:2407.20877v2:
   references/items/arxiv/2407.20877v2/source/arxiv-source.tex,
   269--282 (Theorem C and preprojective components),
   331--335 (algebraically closed conventions),
   408--448 (conjectural boundary), 580--612 (fixed-dimensional
   family to semibrick and strong-semibrick distinction).
   https://arxiv.org/abs/2407.20877v2
4. Jasso, Reduction of tau-tilting modules and torsion pairs,
   arXiv:1302.2709v4:
   references/items/arxiv/1302.2709v4/source/sections/main-results.tex,
   367--381 (torsion interval reduction), 411--421
   (restriction to functorially finite classes).
   https://arxiv.org/abs/1302.2709v4
5. Asai, The interval neighborhoods in the real Grothendieck groups,
   arXiv:2604.17962v1:
   references/items/arxiv/2604.17962v1/source/face_NU4_arXiv1.tex,
   282--310 (its distinct ambient space and reduction setup).
   https://arxiv.org/abs/2604.17962v1

Local catalog and exact TeX statements were checked first. Current arXiv
records were consulted; bounded public searches did not supply an exact
prior density formulation. This is not an exhaustive novelty or citation
audit. No new computation, dataset, model setting, subagent, independent
review, publication or external correspondence was used.

## Candid value assessment and stopping point

The useful outcome is the finite cone/endpoint obstruction and the exact
numerical-disjointness characterization of density. These identify a
representation-theoretic content: whether compatible finite torsion data
can always be separated by the numerical conditions of a support
tau-tilting object. A dependent semibrick exposes incompatible numerical
requirements even though the Hom-orthogonal torsion data are consistent.

The general finiteness question is not a freshly isolated tractable problem.
Its unknown infinite cases lie in the E-finite, brick-discrete regime with
no dependent finite semibrick, precisely a difficult boundary of existing
brick conjectures. The reduction adds a useful diagnostic, but no mechanism
for excluding that regime. Do not begin an open-ended proof campaign.
Record it as a resumable reduction, not as a new named conjecture or solution.


## Focused converse check

The [self-contained converse and numbered source check](2026-10-03-053900-density-converse-explicit-proof-and-source-check.md)
spells out the rational finite-cone argument, MP Corollary C, Asai
Proposition 2.9 for weights on presilting faces, and recovery of actual
torsion submodules in every prescribed finite observation. No weakening
was needed. The forbidden pair is ONE-sided Hom-zero with equal nonzero
K_0 classes; absence only of pairs orthogonal in both directions is not
asserted equivalent. Status remains proved/agent, without independent review.
