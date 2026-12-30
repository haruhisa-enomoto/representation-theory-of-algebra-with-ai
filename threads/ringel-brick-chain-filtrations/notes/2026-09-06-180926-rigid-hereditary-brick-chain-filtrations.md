# Rigid hereditary modules: exceptional brick chains and dimension-vector uniqueness

Date: 2026-09-06T18:09:26+09:00
Agent: Codex
Status: proved/agent, using the standard hereditary Euler formula and orbit-dimension formula. Not owner-checked or independently audited. Novelty is not established.

**Correction (2026-10-03).** The sentence after formula (c)
saying containment need not imply cross-Hom vanishing is false under
this note's rigid-hereditary hypotheses. Nested solid cuts always
satisfy that vanishing; see the [explicit correction and lattice proof](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md).
The Euler criterion and the theorem below are unaffected.

## Scope and purpose

The owner authorized further mathematical exploration around the completed
brick chain manuscript, in the existing mathematical thread. The manuscript
is unchanged. Work here concerns A=kQ, with Q a finite acyclic quiver and k
algebraically closed. Modules use the paper's right-module, traversal-order
convention. A module M is rigid if Ext^1_A(M,M)=0. A brick B is exceptional
here if Ext^1_A(B,B)=0 as well (End_A(B)=k is part of being a brick).
Write alpha=dim M, s=|supp(alpha)|, and m=sum alpha_i.
A solid submodule is U with Hom_A(U,M/U)=0. A brick chain filtration has
successive nonzero factors in E(B_i) and Hom(B_i,B_j)=0 for i<j.

The result gives a structural distinction between rigid modules and the
nonrigid Kronecker modules used for the manuscript's lower bounds. Its core
is an exceptional-sequence statement; a polynomial counting bound follows.
It does not prove the factorial bound for every rigid module.

## Theorem

Let M be rigid.

1. Every solid submodule U and its quotient M/U are rigid. Every torsion
   part of M is therefore rigid, and T(U)=Fac U for every such U.
2. For each dimension vector beta there is at most one solid submodule of M
   of dimension beta. If Gr_beta(M) is nonempty, it consists of one reduced
   point precisely when <beta,alpha-beta>=0. In that case its unique
   submodule is solid. The last equivalence uses the usual scheme structure
   on the quiver Grassmannian; a singleton as a mere set is not substituted
   for a reduced point.
3. In every brick chain filtration, every interval M_j/M_i is rigid and
   every factor is B_i^{r_i} for an exceptional brick B_i and r_i>=1.
   For i<j both Hom(B_i,B_j) and Ext^1(B_i,B_j) vanish. The vectors dim B_i
   are linearly independent; hence the number t of factors is at most s.
   (With the convention that an exceptional sequence has vanishing from
   later terms to earlier ones, this says that (B_t,...,B_1) is exceptional.)
4. A brick chain filtration is uniquely determined by the dimension vectors
   of its terms, equivalently by the ordered dimension vectors of its
   successive factors. Consequently, for M nonzero,

       #Sol(M) <= product_{i in supp(alpha)} (alpha_i+1),
       b(M) <= sum_{t=1}^s product_{i in supp(alpha)} binom(alpha_i+t-1,t-1).

   In particular b(M)=O_s(m^{s(s-1)}), uniformly in the arrows of Q.
   For M=0, b(M)=1 by convention.

## Proof

### 1. Submodules versus quotients of a rigid module

For every submodule X of M and every quotient Y of M,

    Ext^1_A(X,Y)=0.                                      (a)

Indeed, if 0->K->M->Y->0, the hereditary long exact sequence makes
Ext^1(M,M)->Ext^1(M,Y) surjective, so Ext^1(M,Y)=0.
Applying Hom(-,Y) to 0->X->M->M/X->0 then makes
Ext^1(M,Y)->Ext^1(X,Y) surjective. Both surjections use Ext^2=0.
This is where hereditaryness is essential; rigidity alone over a general
finite-dimensional algebra does not justify (a).

Let 0->U->M->V->0 be solid. Applying Hom(U,-) gives an injection
Ext^1(U,U)->Ext^1(U,M), since Hom(U,V)=0. The target vanishes by (a).
Applying Hom(-,V) gives an injection Ext^1(V,V)->Ext^1(M,V), again because
Hom(U,V)=0; its target also vanishes. Thus U and V are rigid.

For completeness, rigidity of U implies Ext^1(U,X)=0 for every X in Fac U:
apply Hom(U,-) to an epimorphism U^r->X and use Ext^2=0.
If 0->X->E->Y->0 has X,Y in Fac U, generators U^b->Y lift to E, since
Ext^1(U^b,X)=0. Together with an epimorphism U^a->X these lifts give
an epimorphism U^{a+b}->E. Thus Fac U is extension-closed, hence is the
smallest torsion class containing U: T(U)=Fac U. This conclusion needs no
appeal to a functorial-finiteness theorem.

### 2. Dimension-vector uniqueness

Over an algebraically closed field, two rigid representations of an acyclic
quiver with the same dimension vector are isomorphic. Here is the short
standard argument. The representation variety Rep(Q,beta) is an irreducible
affine space. The Euler and orbit-dimension formulas give

    codim orbit(X) = dim Ext^1(X,X).

Thus a rigid orbit is open, and two different rigid orbits would be disjoint
nonempty open subsets of an irreducible variety, which is impossible.

Now let U,U' be solid submodules of M with the same dimension vector.
Part 1 makes them rigid, so U is isomorphic to U'. The composite
U'->M->M/U vanishes. Thus U' is contained in U and their equal dimensions
force equality. This is the paper's solid-submodule uniqueness argument.

For arbitrary X in Gr_beta(M), (a) and the Euler formula give

    dim Hom(X,M/X) = <beta,alpha-beta>.                   (b)

If the right side is zero, every point is solid; nonemptiness and uniqueness
then give one point. Its tangent space is Hom(X,M/X)=0, so the point is
reduced, by the finite-type local-ring argument already in the manuscript.
Conversely, a single reduced point has zero tangent space, and (b) forces
the Euler value to be zero. This avoids relying on irreducibility of an
arbitrary positive-dimensional quiver Grassmannian.

For two solid submodules U,V one also has the useful exact criterion

    Hom(U,M/V)=0  iff  <dim U,alpha-dim V>=0.             (c)

The vanishing forces U subseteq V, since the natural composite is zero.
Containment alone need not imply this vanishing. Formula (c) therefore
computes compatibility of solid cuts from their dimension vectors, while
retaining the actual submodule-existence condition.

### 3. All factors and intervals remain rigid

Every term M_j of a brick chain filtration is solid in M, by the manuscript's
Hom-extension argument. Hence M_j is rigid. For i<j, the quotient M_j/M_i
embeds into M/M_i, so Hom(M_i,M_j/M_i)=0. Thus M_i is a solid submodule of
the rigid M_j, and the first part proves rigidity of M_j/M_i.

Let F be such a factor, with F in E(B) nonzero. If its B-filtration has r
factors, dim F=r dim B. Writing q(x)=<x,x>, rigidity gives

    r^2 q(dim B) = q(dim F) = dim End(F) > 0.

Since B is a brick over an algebraically closed field,
q(dim B)=1-dim Ext^1(B,B) is an integer at most one. Positivity forces it
to be one, so B is exceptional. Extensions of copies of B split, and
F is isomorphic to B^r.

For i<j, take R=M_j/M_{i-1}, which is rigid by the interval argument.
F_i is a submodule of R and F_j a quotient of R; applying (a) to R gives
Ext^1(F_i,F_j)=0. Hom(F_i,F_j)=0 follows directly from the brick-chain
condition and the fact that these factors are sums of copies of their bricks.
Thus Hom(B_i,B_j)=Ext^1(B_i,B_j)=0.

The matrix (<dim B_i,dim B_j>) is triangular with diagonal entries one:
the entries for i<j vanish. It is invertible. Any linear dependence among
the dim B_i over Q would produce a dependence among its rows; hence these
vectors are independent. They all lie in Q^{supp(alpha)}, so t<=s.

### 4. Counting by dimension vectors

Each term of a brick chain filtration is solid in M. Part 2 therefore
identifies it uniquely from its dimension vector. For fixed t, distributing
alpha_i among the t successive factors gives at most
binom(alpha_i+t-1,t-1) choices at vertex i. This permits zero factor vectors
and inadmissible choices, so is an upper estimate. Multiplying over supported
vertices, then summing over 1<=t<=s proves the displayed bound. Its highest
polynomial degree is s(s-1). The bound on solid submodules simply counts all
coordinatewise possibilities 0<=beta<=alpha.

## Relation to literature and the manuscript

- The hereditary Euler formula and the uniqueness of a rigid representation
  of a fixed dimension vector are standard. They are stated together in
  Cerulli Irelli–Esposito–Franzen–Reineke, *Cell decompositions and algebraicity
  of cohomology for quiver Grassmannians*, Advances in Mathematics 379 (2021),
  107544, DOI 10.1016/j.aim.2020.107544. Checked source:
  `references/items/arxiv/1804.07736v4/source/CEFR.tex`, lines 180–204.
  Their irreducibility proposition is at lines 782–805, including the
  positive-characteristic remark. It also implies dimension-vector
  uniqueness when combined with isolation, but is stronger than what is
  needed for the proof above.
- Ringel already explains the relation between Schofield induction and
  special two-step brick chain filtrations by exceptional bricks:
  `references/items/arxiv/2411.18427v4/source/bricks5.tex`, lines 1829–1840,
  Section 12.11. Our statement concerns every brick chain filtration of
  every rigid module, including decomposable rigid modules, and also proves
  forward Ext-vanishing and dimension-vector uniqueness.
- The geometric smoothness background is also in Caldero–Reineke,
  `references/items/arxiv/math-0611074v2/source/arxiv-source.tex`, lines
  658–674. It is not needed as a separate load-bearing input here.
- The CEFR published identity and DOI were checked on the publisher-formatted
  article hosted by Sapienza: https://iris.uniroma1.it/bitstream/11573/1472718/1/CerulliIrelli_Celldecompositions_2021.pdf .
- Targeted searches for brick chain filtrations with exceptional/rigid
  modules found Ringel's special-filtration discussion. This is not an
  exhaustive novelty check. In particular, do not market the standard
  rigidity/Grassmannian facts as new results.

The current Kronecker construction has alpha=(a+(q-1)b,a+b), with q>=3 and
M a brick. Direct calculation gives

    q_Q(alpha) = -(q-2)(a^2+qab+b^2) < 0,
    dim Ext^1(M,M) = 1-q_Q(alpha) > 0.

Thus none of those bricks is rigid. The fixed-three-arrow exponential growth
cannot occur in the rigid class, where the support has size two and the
above estimate is polynomial. This explains a structural source of the
large counts without asserting that every nonrigid module has many filtrations.

## Editorial assessment and further boundary

A compact proposition about exceptional factors, the bound t<=s, and
uniqueness from dimension vectors is a plausible addition to the paper.
The polynomial bound is a short consequence, not the conceptual starting point.
The proof can use the same elementary Euler/orbit facts as its existing
quiver section; no new scheme-theoretic machinery is required.

A full classification by exceptional sequences, a sharp count for rigid
modules, and a factorial inequality for all rigid modules are not proved
here. Nor is there an extension to rigid modules over arbitrary algebras:
the two hereditary Ext-surjections are the precise missing mechanism.
No numerical experiment, QPA run, or new data artifact was needed.

## Canonical implications

Adds the rigid hereditary refinement to the Ringel strand: rigidity of all
torsion parts and filtration intervals, exceptional-sequence types, unique
filtrations for prescribed dimensions, and polynomial bounds for fixed support.
The manuscript and all existing evidence statuses remain unchanged.
