# Brick accessibility in restricted classes

Date: 2026-10-04T16:15:43+09:00
Agent: /root/brick_nogap_structure (constructing proofs); Codex /root (integration)
Status: proved/agent; not independently audited or owner-checked

The [no-gap campaign](../BRICK-NO-GAP-CAMPAIGN.md) remains unresolved.
Here a nonsimple brick is called accessible by a brick if it has a brick
submodule or quotient of dimension one less. This is a stronger requirement
than existence of some brick of that dimension. The arguments below prove
this requirement in the stated classes over an algebraically closed field
of arbitrary characteristic. They do not prove it for every finite-type
brick. Thin accessibility was independently constructed here and then
matched to the cited literature; no novelty claim is made.

## A. Thin bricks are recursively accessible

An A-module is thin if dim(e_i M) <= 1 for every primitive vertex idempotent.
For a thin representation M, let G(M) have its supported vertices and exactly
those quiver arrows whose maps are nonzero. An endomorphism assigns a scalar
at each supported vertex, and the arrow equations say that the scalars agree
along every edge of G(M). Consequently End(M) is a product of copies of k,
indexed by the connected components of the underlying undirected graph.
Thus a nonzero thin module is a brick precisely when G(M) is connected.

Moreover G(M) is directed acyclic. Otherwise, all arrows of an oriented cycle
act by nonzero maps between one-dimensional spaces, so every power of that
cycle acts nontrivially. This contradicts nilpotence of the radical of A.

Graph lemma: a connected DAG with at least two vertices has at least two
vertices which are sources or sinks and are not cut vertices of its underlying
graph. Induct on the vertex count. If there is no cut vertex, a source and a
sink supply two distinct vertices (a connected nontrivial DAG cannot have one
vertex both source and sink). If c is a cut vertex, choose two distinct
components C_1,C_2 after removing c. The induced graphs on C_j union {c} are
smaller connected DAGs. In each, induction supplies two suitable vertices,
at least one v_j different from c. Every edge of v_j in the original graph
belongs to that smaller graph, so its source/sink property persists. Removing
v_j leaves the smaller graph connected, including c, hence also leaves the
original graph connected. This proves the induction.

Now let M be a thin brick with d>1. Apply the lemma to G(M). If v is the
resulting source, erase its one-dimensional space: the remaining spaces form
a submodule, because every arrow from a retained vertex into v acts as zero.
If v is a sink, its space is a simple submodule, and quotienting by it erases
v. In either case the retained nonzero-arrow graph is connected; hence the
result is a thin brick of dimension d-1. Repeating gives every smaller length,
using at each step a codimension-one submodule or simple quotient.

This argument was developed independently during this campaign. Afterwards
the lead supplied the matching source Iovanov--Koffi, arXiv:1702.03356v5,
source/arxiv-source.tex lines 1238--1267. Those lines give the same graph
accessibility mechanism for thin indecomposables. This is a subclass result,
not a resolution of the full question.

## B. Every Loewy-length-two brick in finite type is brick-accessible

Let M be a nonsimple brick with rad(A)^2 M=0 and suppose A is representation-
finite. No simple occurs in both top M and soc M: otherwise choose a nonzero
quotient M -> S and embedding S -> M. Their composite is a nonzero
endomorphism with proper image, contradicting End(M)=k.

Also rad M = soc M. Inclusion rad M subset soc M follows from radical square
zero on M. If a simple submodule S of soc M is not contained in rad M, its
projection to top M is injective; a projection of the semisimple top onto that
copy of S gives a retraction M -> S. Then S splits off M, contradicting
indecomposability and nonsimplicity. Thus soc M subset rad M.

It follows vertexwise that the support is the disjoint union T union U,
where each vertex of T is purely in the top, and each vertex of U is purely
in the socle. All nonzero arrow maps run from T to U. Choose a Gabriel quiver
presentation A=kQ/I with I admissible. Kill vertices outside T union U and
all arrows except those from T to U. The resulting quotient is exactly the
path algebra kQ' of the retained bipartite quiver: it has no paths of length
two, so the admissible relations impose nothing. M is a module over this
quotient, with unchanged endomorphism ring.

Since this quotient is representation-finite, Q' is a disjoint union of
Dynkin quivers. M lies in one connected component. Every indecomposable over
a Dynkin path algebra is a brick. Bongartz's finite-type accessibility theorem
therefore gives an indecomposable, hence brick, submodule or quotient of M of
dimension d-1. This proves the stronger brick-accessibility assertion for M.
The shortened module remains annihilated by rad(A)^2, so iteration gives all
smaller lengths as bricks.

Ingredients: classical Gabriel theorem for finite-type hereditary algebras;
Bongartz, "Indecomposables over representation-finite algebras are extensions
of an indecomposable and a simple", Math. Z. 187 (1984), 75--80, theorem p.75.
Local derivative references/derived/text/bongartz-indecomposables-representation-
finite-extensions.txt, page 1. Its proof in section 3 (p.79) explicitly
uses a simply connected covering and exact pushdown.

## C. Simple cuts: exact necessary inequality

Take 0 -> N --i--> M --p--> S -> 0 with M a nonsimple brick and S simple,
and write e for its extension class. Then Hom(S,N)=0, since composing a
nonzero S -> N with i and p would give a nonzero proper-image endomorphism
of M.

The linear map

  End(N) -> Ext^1(S,N),  f |-> f_* e

is injective. Indeed the long exact Hom(-,N) sequence says f_*e=0 iff f
extends to h:M -> N. Then i h is an endomorphism of M with image in the
proper submodule N, so i h=0, whence h=0 and f=0. In particular,

  dim Ext^1(S,N) >= dim End(N).

Dually, for 0 -> S -> M -> Q -> 0, the map End(Q) -> Ext^1(Q,S) obtained
by pullback is injective.

One sufficient condition is Ext^1(S,M)=0: applying Hom(-,M) gives
Hom(N,M)=k i (Hom(S,M)=0), so every endomorphism of N is scalar. Dually,
Ext^1(M,S)=0 forces Q brick. These conditions are not necessary and do not
hold at every available boundary even for Dynkin highest roots.

## D. Precise covering obstruction

Pass first to A/ann(M), still representation-finite, so M is faithful.
Bongartz's standardness theorem for faithful indecomposables allows the
usual universal-cover reduction. Suppose F is a Galois covering, M=F_*(X),
and X is the lift supported on a finite simply connected convex algebra.
The covering Hom formula is

  End_A(F_*X) = direct_sum over g in G of Hom(X,gX).

Hence brickness of M says Hom(X,gX)=0 for all nonidentity g, and End(X)=k.
The ordinary finite-type accessibility proof gives a codimension-one
indecomposable submodule or quotient Y of X. It remains a brick upstairs.
But it only gives a brick downstairs if Hom(Y,gY)=0 for every nonidentity g.
That vanishing is the exact missing step; it does not follow formally from
Hom(X,gX)=0.

A complete easy sufficient case is that the covering is injective on the
vertex support of X. Then supports of X and gX are disjoint for nonidentity
g, so supports of Y and gY are disjoint too; therefore F_*Y is a brick.
Repeated-fiber support is the unresolved case in this route.

## E. Simple top and simple socle over a distributive algebra

Theorem. Let A be a basic finite-dimensional distributive algebra over k, and
let M be a brick with simple top S_i and simple socle S_j. Then either

  (i) dim e_iM=1, and every nonzero quotient of M is a brick; or
  (ii) dim e_jM=1, and every nonzero submodule of M is a brick.

In particular M has bricks of every smaller positive dimension, all obtainable
as quotients in case (i), or all as submodules in case (ii). This applies to
all uniserial bricks over representation-finite algebras.

Proof. Put R_i=e_iAe_i, R_j=e_jAe_j, B=e_jAe_i. Kupisch's characterization
of distributive algebras says that both corner algebras are truncated
polynomial rings, and B is cyclic either as a left R_j-module or as a right
R_i-module. First suppose it is cyclic on the left. Then B is uniserial as
an R_j-module, so every R_j-submodule is invariant under every R_j-linear
endomorphism of B. In particular every such submodule is invariant under
right multiplication by elements of R_i.

Choose m in e_iM generating M; this exists because top M=S_i. The map
Ae_i -> M, a -> am, has kernel K. The subspace K_j=e_jK is an R_j-submodule
of B, hence K_j R_i subset K_j. I claim that K R_i subset K. Suppose to the
contrary that x in K and r in R_i satisfy xr not in K. Then y=xrm is
nonzero. The socle S_j is essential in M (every nonzero submodule of a
finite-length module has a simple submodule), so Ay contains a nonzero
vector in S_j. Thus there is an a in e_jA with a y nonzero. Now ax belongs
to e_jK=K_j. By its right stability, axr belongs to K_j, so axrm=0, contrary
to the choice of a. This proves the claim.

Consequently right multiplication by each r in R_i descends from Ae_i to
an A-endomorphism of M. As a linear map R_i -> End_A(M), its kernel is
precisely {r : rm=0}: a descended endomorphism is zero exactly when it is
zero on the generator m. Its image therefore has dimension

  dim R_i m = dim e_iM.

Since End_A(M)=k, dim e_iM=1. Every nonzero quotient Q of M remains generated
by the image of m, which spans e_iQ. Evaluation at that generator embeds
End_A(Q) into e_iQ, a one-dimensional vector space, so End_A(Q)=k.

If B is cyclic as a right R_i-module, apply the preceding argument to the
right module D(M) over A^op. Its simple top is S_j and its simple socle is
S_i. This gives dim e_jM=1, and every nonzero submodule of M is a brick.
The dimension statements follow by taking a composition series; A is basic
and k is algebraically closed, so each simple has vector-space dimension one.
This proves the theorem.

Source for the load-bearing characterization: Klaus Bongartz, "On
representation-finite algebras and beyond", arXiv:1301.4088v2,
source/arxiv-source.tex lines 166--176, proposition labelled JansKupisch,
part (2), citing Kupisch, Satz 1.1. The same source, lines 198--209, recalls
that nondistributive algebras have indecomposables in every dimension; hence
representation-finite algebras are distributive. The proof above is a new
constructing-agent argument in this campaign; novelty has not been assessed.
No independent audit and no owner check.

## F. Simple top with top-vertex multiplicity at most three

Theorem. Let A be distributive and M a nonsimple brick with simple top S_i.
If dim e_iM <= 3, then M has a brick submodule or quotient of dimension
(dim M)-1. There is a dual theorem for simple socle S_j with dim e_jM <= 3.

Proof. Replace A by A/ann(M), preserving distributivity and all relevant
submodules, quotients, and endomorphism rings. Thus M is faithful. Let
R=e_iAe_i, and choose a generator m in e_iM. Then e_iM=Rm. The commutative
algebra R is a truncated polynomial ring k[t]/(t^n). The cyclic R-module
Rm is faithful: an element of e_iAe_i acting trivially on e_iM acts trivially
on all M, hence is zero. A faithful cyclic module over a commutative algebra
is its regular module, so R -> e_iM, r -> rm, is an isomorphism and
n=dim e_iM <=3.

No simple submodule of M is isomorphic to its top S_i, since otherwise the
top quotient followed by that embedding is a nonzero proper-image
endomorphism. For every simple submodule S subset M, therefore, e_iS=0 and
R -> e_i(M/S) remains an isomorphism.

Put P=Ae_i and K=ker(P -> M). For a simple submodule S of M let K_S be its
inverse image in P. Because M/S is cyclic, every endomorphism is determined
by the image of its generator; by R ~= e_i(M/S), that image is uniquely rm
modulo S, for some r in R. Thus End(M/S) is naturally the subalgebra

  E_S={r in R : K_S r subset K_S}

of R (up to opposite multiplication, harmless since R is commutative).
The analogous stabilizer for K is End(M)=k. If S and T are distinct simple
submodules then S intersection T=0, whence K_S intersection K_T=K. Therefore

  E_S intersection E_T = k.

For n=1 all these algebras are k. For n=2 every subalgebra properly containing
k contains t. For n=3 every such subalgebra contains t^2: a nonconstant
r=a t+b t^2 with a nonzero has r^2=a^2t^2, while if a=0 the assertion is
immediate. This argument is valid in every characteristic.

Consequently, for n<=3 at most one simple submodule S can give a nonbrick
quotient M/S. If soc M has length at least two, choose another simple
submodule and obtain the required brick quotient. If soc M is simple,
Section E gives the required brick quotient or submodule. Duality proves
the simple-socle version.

Precise remaining algebraic obstruction: for n=4 the two nontrivial
subalgebras k+kt^2 and k+kt^3 of k[t]/(t^4) intersect only in k. Thus pairwise
intersection alone cannot extend this argument. One would need additional
restrictions on the particular stabilizer subalgebras E_S imposed by finite
representation type or by the module's other corner bimodules.

Additional bound. Still with simple top and faithful reduction, if every
simple-socle quotient M/S is nonbrick, then length(soc M) <= n-1. To see this,
choose a decomposition soc M = direct_sum_{a=1}^r S_a and choose
r_a in E_{S_a} minus k. The maps K -> M, x -> x r_a m, are nonzero (otherwise
r_a would belong to End M=k) and have image in S_a. They are linearly
independent, by projecting to the pairwise disjoint simple summands. They
are images of the classes of r_a under the injective linear map
R/k -> Hom_A(K,M), so r<=dim R/k=n-1. In particular, if socle length is at
least dim e_iM, then at least one simple-socle quotient is a brick, for every
n. The dual statement holds for modules with simple socle.

Strengthening of the final bound in Section F. In fact, if every simple-socle
quotient is nonbrick then

  length(soc M) <= floor(n/2).

For each simple summand S_a choose a nonzero nilpotent element in E_{S_a};
taking its highest nonzero power gives a nonzero element h_a with h_a^2=0.
In k[t]/(t^n), every square-zero element belongs to
V=t^{ceil(n/2)}R, which has dimension floor(n/2): the leading nonzero
coefficient of the square is the square of the leading coefficient, so it
cannot cancel, in any characteristic. The obstruction maps K -> M,
x -> x h_a m, are again nonzero and have disjoint simple images, hence are
linearly independent. Their preimages h_a all lie in V, giving the displayed
bound. Consequently socle length > floor(dim e_iM/2) guarantees a brick
simple-socle quotient in arbitrary n. The dual statement holds as well.

Thus a failure of brick accessibility for a simple-top brick over a
distributive algebra must have n>=4 and

  2 <= length(soc M) <= floor(n/2).

The lower bound uses Section E, which rules out simple socle. All statements
in Sections E and F were constructed by /root/brick_nogap_structure during
this campaign and have not been independently audited.

## G. Scope and sources

The exact question remains open in this work. No proof of the general
no-gap statement, no general brick-accessibility theorem, and no
representation-finite counterexample were obtained.

Complete positive cases proved above are:

* thin bricks, without any finite-type hypothesis;
* Loewy-length-two bricks in representation-finite algebras;
* bricks with simple top and simple socle over distributive algebras,
  including every uniserial brick;
* simple-top bricks whose top vertex has dimension at most three, and the
  dual simple-socle case;
* a brick simple-socle quotient whenever M has simple top S_i and
  length(soc M) > floor(dim e_iM/2), with the dual assertion as well.

The last three cases rely on the complete constructing arguments in E--F,
not on numerical tests. The thin case has matching existing literature.
Novelty of the other restricted statements has not been assessed.

Exact Kupisch bibliography, as given by the checked Bongartz source:
H. Kupisch, "Symmetrische Algebren mit endlich vielen unzerlegbaren
Darstellungen. I.", J. Reine Angew. Math. 219 (1965), 1--25; cited Satz 1.1.
Bongartz source arXiv:1301.4088v2 lines 166--176 gives the needed statement,
and line 1694 gives that bibliography. The original Kupisch paper itself was
not checked in this work.

For the remaining simple-top case, arbitrary subalgebras of k[t]/(t^4)
already show that the stabilizer-intersection argument needs additional
representation-theoretic input. The outstanding candidate restriction is
that the actual stabilizers E_S arising from quotient kernels may be more
constrained than arbitrary subalgebras. No proof of that restriction was
found. The lead's cleaving-diagram proposal for a large free corner
bimodule also remains only a proposal; it is not used above.

## Canonical implications

The finite-type no-gap campaign has positive restricted cases, not a general
resolution. In particular a counterexample brick to the stronger accessibility
assertion must have Loewy length at least three and fail the simple top/socle
conditions established above. The covering obstruction is the extra Hom
between distinct translates of the shortened module.
