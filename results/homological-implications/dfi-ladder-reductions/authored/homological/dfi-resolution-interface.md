# From relative kernel heights to the DFI global-dimension bound

Constructing author: `/root/homological_candidates`, 2026-09-27.
This is a new interface argument. No other agent's boundary proof is
independently rechecked here. The final D_n conclusion remains conditional
on the explicitly identified CN/DN boundary task.

## Scope and source locators

Take the complex complete curve singularity

    R = C[[x,y]]/(y(x^2+y^(n-2))),  n>=14,

and a nonzero finitely generated maximal Cohen--Macaulay R-module M. Let
Lambda=End_R(M), acting on Hom_R(M,X) on the right by precomposition.
The target is DFI Conjecture 4.7, arXiv:1508.06287v2, source
`references/items/arxiv/1508.06287v2/source/arxiv-source.tex`, lines947--949.
The already established inclusion {1,...,5} in gs(R) is Theorem 4.6,
lines932--945. We seek the converse inclusion.

Relevant exact source interfaces, in the same TeX file:

- lines244--250, `Lem:MoritaReduced`: reduction to a basic module;
- lines266--278, subsection `sub:structureEnd`: projectivization and
  recovery of global dimension from simple modules;
- lines346--368, `Lem:exactapprox` and `Lem:radicalminimal`: right
  approximations give exact Hom sequences and minimal projective
  resolutions;
- lines372--379, `Lem:resbegin`: the initial two projectives in a simple
  module's resolution;
- lines574--593, `Lem:Homfinitelength` and `Prop:JacobianNilpotent`:
  finite-length quotient Homs and nilpotent quotient radical;
- lines597--626, `Thm:ladder` (published Theorem 3.9): the terminating
  ladder gives a minimal approximation or minimal almost split map;
- lines971--984: the explicitly described integer program, including
  recording negative terms as kernel multiplicities before absorbing
  selected positive terms and iterating on unselected kernels.

The integer recurrence used in our graph constructions is the recurrence
in this program description: start y_(-1)=0,y_0=e_X, and form
`theta y_t - tau y_(t-1)`. Record the negative part as kernel, record the
selected positive part as middle term, and retain the other positive part
as y_(t+1). The selected initial source is retained at t=0 when computing
an almost split map. The formal zero vertex is always discarded.

## 1. Full support and termination

The reduction for proper-support M is the separate authored ingredient
`../root/partial-support-reduction.md`: its endomorphism ring is the same
as over a regular or type-A supported subcurve, so finite global dimension
is at most 3. We use that result at its constructing-author evidence level.
For the rest assume M has full support on all minimal primes of R.

The ring Lambda is a two-sided noetherian semiperfect ring: it is finite
over the complete local noetherian ring R. Its projectives are precisely
the objects Hom_R(M,P) for P in add(M), and repeated indecomposable
summands of M can be discarded by Morita equivalence.

For every nonzero CM module X, F(X)=Hom_R(M,X) is nonzero. Indeed, X has
positive generic rank on some branch p, and full support gives positive
rank for M_p. Localizing Hom at p gives the nonzero vector space
Hom_(R_p)(M_p,X_p). No hypothesis that R is a summand of M is used.

Full support also gives the required termination hypothesis for the source
ladder theorem. At each nonmaximal prime p of the curve, R_p is a field
and M_p is nonzero, so add(M_p)=add(R_p). Hence every localized map between
CM modules factors through add(M_p). Quotient Homs modulo maps through
add(M) are finite-length R-modules. Taking the direct sum G of the finitely
many indecomposable CM modules, End(G) modulo the ideal of maps factoring
through add(M) is therefore an artinian ring, whose radical is nilpotent.
This supplies precisely the finite quotient-radical condition used by the
DFI terminating ladder construction.

Thus every nonselected indecomposable X has a minimal right add(M)
approximation f_X:P_X->X and a CM kernel K_X, and the source ladder
computes both. Every selected indecomposable has the analogous minimal
right add(M)-almost split map and its CM kernel. These assertions concern
the actual finite D_n graph; an auxiliary unfolded strip is allowed to
have outgoing infinite positive rays if its exact boundary-transfer
lemma identifies the finite graph's kernel nevertheless.

## 2. The proper kernel graph

Let S be the indecomposable summands of basic M. Its proper kernel graph K
has the nonselected indecomposable CM modules as vertices and an edge
X->Y whenever Y is a nonselected indecomposable summand of K_X. Selected
summands of K_X contribute projective modules and are not vertices. The
zero module contributes neither a vertex nor an edge. Multiplicities may
be ignored for the height bound, but are retained by the ladder itself.

Applying F to a right approximation gives

    0 -> F(K_X) -> F(P_X) -> F(X) -> 0.

The epimorphism F(P_X)->F(X) is a projective cover. One way to see its
minimality directly is that a projective summand of F(P_X) killed by this
map corresponds, by projectivization on add(M), to a summand P' of P_X
on which f_X vanishes; this contradicts right minimality. Equivalently,
use the exact source statements `Lem:radicalminimal` and
`Lem:exactapprox`. Projective covers over the semiperfect ring are used
throughout, so these are minimal syzygies, not arbitrary presentations.

Suppose gl.dim Lambda is finite. For every edge X->Y, full support makes
F(Y) nonzero, and F(Y) is a direct summand of the minimal syzygy F(K_X).
Consequently

    pd F(Y) <= pd F(X)-1.

In particular a projective F(X) cannot have any nonzero kernel summand.
Thus K is acyclic. This addresses a potential zero-Hom exception: it
cannot occur under full support. We do NOT assert that F(X) projective
implies X belongs to add(M); an unselected X can have zero approximation
kernel, and that is harmless.

## 3. Heights at most 3 give all CM Hom dimensions at most 3

For the finite acyclic graph K define

    h(X)=1+max{h(Y):X->Y},  max(empty)=0.

This is one plus the greatest number of edges in a directed path starting
at X. The graph height deliberately allows h(X)=1 when the actual
approximation kernel is zero, even though then pd F(X)=0.

If all h(X)<=3, induction on height gives pd F(X)<=h(X). At a vertex
without successors, K_X is selected or zero, so F(K_X) is projective or
zero and pd F(X)<=1. In general its selected summands have projective
dimension 0, while its unselected summands have dimension bounded by
h(Y). The short exact sequence above gives the claimed induction.
Therefore

    pd_Lambda Hom_R(M,X) <=3  for every CM module X.

Selected indecomposables already have projective Hom modules; direct
sums preserve the bound. No faithfulness or fullness of F beyond the
specific properties proved above is silently assumed.

## 4. The initial almost split step adds at most two

For every selected indecomposable Z, the minimal right add(M)-almost
split map P_Z->Z, with kernel L_Z, gives the exact sequence

    0 -> F(L_Z) -> F(P_Z) -> F(Z) -> S_Z -> 0,

where S_Z is the simple top of the indecomposable projective F(Z).
The middle two terms are projective. The source `Lem:resbegin` gives
this exact sequence for precisely the selected-source initialization
used by the ladder. Since L_Z is CM, the previous section implies

    pd S_Z <= pd F(L_Z)+2 <=5.

If L_Z=0 the stronger bound pd S_Z<=1 holds. Selected summands of L_Z
have dimension0; every nonselected summand is controlled by the same
proper kernel graph. These observations cover zero kernels, selected
initial sources, selected kernel summands and multiplicities without
an extra shift in the count.

For completeness the simple-module bound gives the usual global bound
on this semiperfect noetherian ring. Lambda/J is a finite direct sum of
right simples, so its right projective dimension is at most5. For any
finitely generated left module N, a minimal left projective resolution
has zero differentials after tensoring with Lambda/J. The vanishing of
Tor_i^Lambda(Lambda/J,N) for i>5 therefore forces that resolution to
terminate in degree at most5, by Nakayama's lemma. Hence left global
dimension is at most5 (the cyclic-module characterization suffices).
Weak global dimension is then at most5; every finitely generated right
module has flat dimension at most5. Its finitely generated fifth syzygy
is flat and finitely presented, hence projective. Applying again the
cyclic-module characterization gives right global dimension at most5.
This agrees with DFI's stated simple-module computation of global
dimension, and covers arbitrary modules in its definition.

Global dimension 0 cannot occur for a nonzero CM module over this curve.
Choose a parameter t in the maximal ideal that is regular on M. Its
central action on End_R(M) is injective, but it is not surjective by
Nakayama's lemma. A central nonzerodivisor in a semisimple artinian ring
is a unit, so End_R(M) cannot have global dimension0. This also covers
proper-support M and rules out an extra value0 in the global spectrum.

## 5. Conditional assembly outline and the one remaining boundary family

The preceding implication is now proved:

    full-support M, gl.dim End_R(M)<infinity,
    and h(K)<=3  ==>  gl.dim End_R(M)<=5.

The following are separate constructing-author ingredients, used by
statement and provenance, without independent rechecking:

1. `acyclic-strip-reduction.md` together with
   `../fresh/unit-square-image-height.md` proves: for any selected subset
   of the ordinary bi-infinite two-row strip, its acyclic adjacent-join
   graph has all heights<=3. Open frontiers and empty tails are allowed.
2. `../root/generic-rank-obstruction.md` excludes the even right fork
   with no selected fork vertices from finite global dimension (the
   proper-support cases were removed in Section1).
3. `../root/even-fork-elimination.md` reduces any fully selected fork
   arm to an ordinary strip endpoint.
4. `../root/reflective-strip-cover.md` transfers all combinations of
   ordinary walls, odd terminal folds, and CC/DD symmetric half-arm
   selections to the ordinary strip. Its added composition section uses
   the paper agent's independently authored CD transparent-tail
   construction and includes CD/CD and CD/reflector combinations.
5. The asymmetric CN/DN boundary family is being constructed separately
   by `/root/fresh_candidates`. Until its exact transfer or height bound
   is complete, the uniform D_n height bound and hence Conjecture4.7
   remain OPEN. No numerical diagnostic replaces this missing case.

Once item5 is supplied for all required combinations of the two ends,
the ordinary-strip bound supplies h(K)<=3. Sections1--4 then give the
upper bound5 for all nonzero M; the source Theorem4.6 supplies each value
1,...,5. At that point, and only at that point, the stated complex-field
Conjecture4.7 is proved at constructing-agent evidence level.
