# Two regular observations exclude all tau-tilting approximations

Date: 2026-10-03T05:20:50+09:00
Agent: Codex /root
Status: proved/agent, a direct topological consequence of primary
Kronecker classifications; not independently reviewed; no novelty claim.

## Question, topology, and answer

Let A be a finite-dimensional algebra, and let tau_obs on tors A be generated
by the finite discrete complete module-observation quotients of Claim 26.
Equivalently, by finite completion, its clopen basis consists of the fibers
of T |-> t_T(M), for finite M and actual submodules as values.

Are functorially finite torsion classes dense? NO, already for the Kronecker
algebra over an algebraically closed field. Two distinct simple regular
bricks give a nonempty clopen neighborhood disjoint from all such classes.
This is an immediate use of known classification, not a new phenomenon in
Kronecker representation theory or a new resolution of Asai's conjecture.

Use right representations of x,y:a->b with no relations. Thus dim A=4.
Let Sa,Sb be the vertex simples, and choose

    R0 = (k,k; x=1,y=0),   Rinf = (k,k; x=0,y=1).

Both have exactly the submodules 0,Sb,R, with quotient R/Sb=Sa.
Their endomorphism rings are k and Hom(R0,Rinf)=Hom(Rinf,R0)=0,
directly from the two scalar arrow equations.

Define the neighborhood

    U = { T : t_T(R0)=R0 and t_T(Rinf)=0 }
      = [ tors(R0), left-perp(Rinf) ].                       (1)

It is a single raw-observation fiber for M=R0 direct-sum Rinf.
It is nonempty since tors(R0) is contained in left-perp(Rinf).
Finite completion makes it clopen in the EXACT topology in question.

## Primary classification and exclusion of functorially finite points

Write I for the additive category of preinjectives, and R for that of
regular modules. Classical Kronecker torsion theory describes the middle
interval

    [ T_I, T_R ] = [ tors(I), tors(R) ]

by all subsets S of the set Omega of regular tubes. The corresponding
class T(S) contains all preinjectives, the regular modules in the tubes S,
and no preprojectives. The endpoints are T(empty)=T_I and T(Omega)=T_R.

Outside this interval, the torsion classes are the two functorially finite
chains approaching its endpoints, together with the simple branch and
global endpoints. None of the middle interval is functorially finite.
This is explicitly in DIRRT's Kronecker examples and Ringel Section 2.11,
with the functorially finite Hasse quiver separately displayed in DIRRT.

In particular any functorially finite torsion class contains either ALL
simple regular bricks or NONE. Equation (1) requires R0 to belong and Rinf
not to belong. Thus U contains no functorially finite class.

More precisely, U consists exactly of T(S) with 0 in S and infinity not in S.
For such classes the unselected regular brick is torsion-free, not merely
absent: its only proper nonzero submodule is Sb, a preprojective simple,
which does not belong to T(S). Thus the statement concerns actual torsion
parts, not just regular-brick membership.

The argument already rules out convergence to any point in U by an arbitrary
net of functorially finite classes; it is not merely a failure of sequences,
monotone approximation, or a chosen mutation component.

## An existing seven-element quotient sees the entire failure

No new computation is necessary. The earlier fixed Kronecker note proves
symbolically that for

    N=Sa direct-sum Sb direct-sum R0 direct-sum Rinf

q_N is a seven-element complete module-observation quotient. Its values are

    O=0,
    U0=Sa,
    V=Sa+R0,             W=Sa+Rinf,
    Z=Sa+R0+Rinf,
    C=Sb+soc(R0)+soc(Rinf),
    J=N.

The sums mean the fixed summands or submodules inside N.

By the above classification, the image of the functorially finite classes
is exactly {O,U0,Z,C,J}. Witnesses are respectively 0, add(Sa), a proper
preprojective-chain torsion class, add(Sb), and mod A.
The omitted values are V and W. Equation (1) is exactly q_N^{-1}(V):
R0 in T forces Sa in T, while t_T(Rinf)=0 forces Sb not in T.
Consequently a genuine finite complete quotient, not just a raw test, already
has values unreachable by every functorially finite torsion class.

The previous certificate is NOT rerun or independently reverified here.
This new use is symbolic and relies on the previous explicit quotient proof
plus the checked primary classification; no bounded enumeration is being
extrapolated to all tau-tilting modules.

## Exact closure in this one example

The same classification gives the slightly sharper description

    closure_tau_obs(ftors A) = ftors A union {T_I,T_R}.       (2)

Indeed every nonempty proper S contains some lambda and omits some mu.
Replacing R0,Rinf in (1) by R_lambda,R_mu gives a neighborhood of T(S)
disjoint from ftors A. This excludes every other middle-interval point.

Conversely, the increasing preinjective functorially finite chain has join
T_I, and the decreasing preprojective functorially finite chain has meet T_R.
For any complete observation quotient q into a finite lattice, a monotone
chain of q-values eventually stabilizes. Completeness identifies the
stabilized value with q(T_I) or q(T_R), respectively. This proves convergence
in tau_obs at both endpoints. All other points are already functorially
finite by the classification. No extra approximation theorem is assumed.

Thus finite observations detect partial choices of regular tubes that
tau-tilting approximation never reaches. At the two extreme tube choices,
there IS approximation from the preinjective or preprojective direction.

## Isolated points are a separate question

In general the earlier note proves Iso(tors A,tau_obs)=bicompact tors A,
and ftors A is contained in that set. Non-density of ftors alone would not
prove non-density of bicompact points if the two sets differed.

Here A is hereditary over an algebraically closed field, so Asai's PROVED
hereditary theorem identifies bicompact and functorially finite classes.
Therefore this same example also proves that isolated points need not be
dense in the observation profinite space. There is no use of the open
general bicompact conjecture.

For comparison, in general density of ftors would force every isolated point
to belong to ftors, and hence force Asai's equality for that A. The converse
fails: Kronecker satisfies that equality but fails density. These are
logically different proposed properties.

## Exact literature boundary

Local catalog lookup preceded the source comparison. The load-bearing
sources are:

- Demonet--Iyama--Reading--Reiten--Thomas, Lattice theory of torsion classes:
  Beyond tau-tilting theory, arXiv:1711.01785v4:
  references/items/arxiv/1711.01785v4/source/arxiv-source.tex,
  1463--1476 (Example kronecker2: complete torsion-class classification,
  tube subsets, and the preprojective/preinjective descriptions);
  2462--2472 (Example kronecker: full support tau-tilting Hasse quiver).
  The examples assume algebraically closed k. Their left-module convention
  transports to our right representations by the opposite algebra and
  vertex relabelling.
  https://arxiv.org/abs/1711.01785v4
- Ringel, Brick chain filtrations. A report, arXiv:2411.18427v4:
  references/items/arxiv/2411.18427v4/source/bricks5.tex,
  459--555, Section 2.11, especially the Boolean middle interval and the
  two-neighbor versus infinitely-many-neighbor distinction.
  The displayed two chains supply the endpoint limits in (2).
  https://arxiv.org/abs/2411.18427v4
- Asai, Bicompact torsion classes and conjectures on brick infinite algebras,
  arXiv:2604.04505v1:
  references/items/arxiv/2604.04505v1/source/bicompact_tors1_arXiv1.tex,
  1125--1144, hereditary theorem with algebraically closed field.
  https://arxiv.org/abs/2604.04505v1

Internal inputs:
[Exact topology and isolated-point criterion](2026-10-03-051341-isolated-finite-observations-are-bicompact.md);
[Existing seven-element observation](2026-10-03-021958-finite-observations-need-not-be-torsion-lattices.md).

No standard approximation theorem can contradict (1) in this topology:
a neighborhood specifies torsion-side and torsion-free-side finite data
simultaneously. Results concerning one-sided order approximation, geometric
density of g-vectors, or other topologies do not imply this density.

## Value assessment, verification, and canonical consequences

This is useful as a sharp limitation: finite observations genuinely retain
regular-tube choices beyond the closure of support tau-tilting points.
Its mathematical novelty value is low; the exclusion and exact closure
are elementary once the classical classification and exact topology are
put together. It should be retained as an interpretation and diagnostic.

A meaningful broader question would be a representation-theoretic
description of closure_tau_obs(ftors A), or effective criteria for a finite
interval [tors(X),left-perp(Y)] to contain a functorially finite class.
Merely restating density as this interpolation problem supplies no new
mechanism. We have not established its prior-art boundary outside Kronecker,
and do not allocate it as a new campaign or invent a conjecture from this
example. Recommendation: stop this diagnostic here unless a concrete new
structural mechanism is proposed.

Verification was symbolic and source-grounded: the scalar Hom zeros,
nonempty clopen interval, classification exclusion, five-value image of
the existing quotient, and endpoint convergence argument.
No new QPA computation, broad scan, independent audit, or durable data file.
Add the non-density boundary to Claim 26 and the ledger; leave other
mathematical claims and manuscripts unchanged.
