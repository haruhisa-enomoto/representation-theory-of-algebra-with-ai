# Claims: Ringel brick chain filtrations

### 1. Uniform finiteness of torsion parts, filtrations, and brick labels

Status: proved/agent (Cohen structure and Witt coordinates as literature inputs; Heintz's Bézout inequality for the field bound)

Statement: For every Artin algebra A and finitely generated module M, the
set of actual submodules U with `Hom_A(U,M/U)=0`, equivalently its set of
torsion parts, is finite. Its actual brick chain filtrations and the brick
isomorphism classes occurring in their types are also finite, without
restrictions on the Artin base or residue fields. If `A` is finite-dimensional
over a field `k` and `n = dim_k M`, the number of those submodules U is at
most `Σ_d C(n,d) 2^{d(n-d)}`. The number of actual brick chain filtrations
of `M` is at most `2^(n^2)`, independent of `A` and `k`. If k is
algebraically closed and M has composition length m, this number is at
most `2^(m^2)`, without a basicness hypothesis on A. In particular only
finitely many brick labels occur among the filtrations of any fixed M.

Evidence:

- [Full Artin-base proof and finite-interval HRS consequence](notes/2026-09-06-235604-torsion-part-finiteness-over-artin-bases.md)
- [`2026-09-03-090503-torsion-part-theory.md`](notes/2026-09-03-090503-torsion-part-theory.md) (Theorem B)
- [Explicit filtration bound](notes/2026-09-05-144656-kronecker-factorial-counterexample.md) (Section 4)
- [`2026-08-12-202140-brick-chain-filtration-finiteness-over-fields.md`](notes/2026-08-12-202140-brick-chain-filtration-finiteness-over-fields.md)
- [Hom-semicontinuity proof](notes/2026-09-05-195823-solid-submodule-finiteness-by-hom-semicontinuity.md) (alternative proof over algebraically closed fields, using classical varieties)
- [`2026-09-03-064451-brick-chain-finiteness-proof-audit.md`](notes/2026-09-03-064451-brick-chain-finiteness-proof-audit.md) (independent proof and citation audit; passes)
- [`2026-09-03-073547-torsion-parts-literature-check.md`](notes/2026-09-03-073547-torsion-parts-literature-check.md) (literature check; the finiteness of torsion parts answers Pavon's question in arXiv:2509.12983v2)
- [`2026-09-03-083402-torsion-part-directions.md`](notes/2026-09-03-083402-torsion-part-directions.md) (directions and hand-checked examples; no status change)

Dependencies: none (literature inputs identified in the evidence notes)

### 2. Distributive modules satisfy the weighted foundation and factorial bounds

Status: proved/agent

Statement: Let `M` be a module of length `m` over an Artin algebra whose
submodule lattice is distributive. For the set `H(M)` of nonzero homogeneous
submodules `U` with `Hom(U,M/U)=0`, one has
`sum_{U in H(M)} (m-length(U))! <= m!`. Consequently `M` has at most
`m!` brick chain filtrations. More generally, if the basic module `N`
obtained by keeping one copy of each indecomposable summand of `M` is
distributive and has length `b`, then `M` has at most `b!` such
filtrations: `add(M)=add(N)` preserves all ordered filtration types.
This includes the multiplicity-free case.

Evidence:

- [`2026-09-05-101415-distributive-factorial-bound.md`](notes/2026-09-05-101415-distributive-factorial-bound.md)
- [`2026-09-03-090503-torsion-part-theory.md`](notes/2026-09-03-090503-torsion-part-theory.md) (earlier multiplicity-free proof)

Dependencies: none

### 3. Pairwise compatibility characterizes simultaneous filtration terms

Status: proved/agent (Ringel's complete-chain theorem as literature input)

Statement: For a finite-length module `M` over an Artin algebra, proper
nonzero submodules occur together in a brick chain filtration exactly when
they can be ordered `U_1<...<U_s` with `Hom(U_i,M/U_j)=0` for all
`i<=j`. Thus every solid filtration has a brick chain refinement, and
pairwise co-occurrence implies simultaneous occurrence. The graph on proper
nonzero solid submodules joining `U<V` when `Hom(U,M/V)=0` has clique
complex equal to the solid flags; every maximal face is a brick chain
filtration. Over finite-dimensional field algebras this complex is finite.

Evidence:

- [`2026-09-05-101536-compatible-cuts-and-extension-refinements.md`](notes/2026-09-05-101536-compatible-cuts-and-extension-refinements.md) (Sections 1--2)

Dependencies: claim [1](CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels) (field-case finiteness only)

### 4. Obstruction and sufficient exactness criterion for homogeneous refinement

Status: proved/agent

Statement: Let `0->U->B->V->0` be a solid cut of a brick over an Artin
algebra. A self-extension `0->B->X->B->0` admits a submodule inducing
`U` on both endpoint copies exactly when its pullback-pushout class in
`Ext^1(U,V)` vanishes; the lift is unique. If `Ext^1(U,V)=0`, every
`X in E(B)` has a unique functorial submodule `U_X in Filt(U)` with
`X/U_X in Filt(V)`, and both part functors are exact on `E(B)`.
When `U,V` are homogeneous, these are brick chain refinements of the
same two types on every nonzero object of `E(B)`.

Evidence:

- [`2026-09-05-101536-compatible-cuts-and-extension-refinements.md`](notes/2026-09-05-101536-compatible-cuts-and-extension-refinements.md) (Sections 3--5)

Dependencies: none

### 5. Homogeneous refinement can change at an arbitrarily delayed Loewy layer

Status: proved/agent (all fields; finite QPA checks recorded separately)

Statement: Over any field and for every `d>=2`, the two-vertex algebra
with loops `x,y`, arrows `a:1->2,b:2->1`, and relations
`x^(d+1)=y^(d+1)=0, xa=ay, yb=bx, ab=x^d, ba=y^d` has dimension
`4(d+1)` and exactly four bricks `S_1,S_2,B=(1 over 2),C=(2 over 1)`
in right-module convention. Its category `E(B)` is equivalent to
`mod k[t]/(t^(d+1))`. Every nonzero `X in E(B)` has exactly two brick
chain filtrations: one of type `(B)`, and one of type `(S_2,S_1)`
when `t^d X=0`, otherwise of type `(S_2,C,S_1)`. Thus its first
self-extension obstruction map is zero although refinement by
`(S_2,S_1)` fails at intrinsic Loewy length `d+1`.

Evidence:

- [`2026-09-05-102609-arbitrarily-delayed-homogeneous-refinement.md`](notes/2026-09-05-102609-arbitrarily-delayed-homogeneous-refinement.md)
- [QPA verification summary](../../results/paper-conjecture-resolutions/ringel-refinement-obstruction.md)

Dependencies: claim [4](CLAIMS.md#4-obstruction-and-sufficient-exactness-criterion-for-homogeneous-refinement) (interpretation of the obstruction map)

### 6. Direct-sum assembly reduces the factorial conjecture to indecomposables

Status: proved/agent (Ringel's summand restriction as literature input)

Statement: For finite-dimensional algebras over an algebraically closed field,
chosen brick chain filtrations on summands assemble exactly when the directed
graph on their distinct brick types is acyclic, with edges for each prescribed
earlier-to-later order and `C->B` whenever `Hom(B,C)!=0` for distinct types.
The assemblies correspond to its linear extensions. Writing `f(M)` for the
filtration count and `m=length(M), n=length(N)`, one has
`f(M direct_sum N)<=binom(m+n,m)f(M)f(N)`. Thus the factorial conjecture
reduces to indecomposable modules and holds for all direct sums of
distributive modules, including all modules over Nakayama algebras. The
level estimates `|{U in Sol(M):length(U)=d}|<=binom(length(M),d)` likewise
reduce to indecomposables and hold for direct sums of distributive modules.

Over any field, for finite M=direct_sum_i M_i, Sol(M) is the coordinate
poset of U_i in Sol(M_i) with Hom(U_i,M_j/U_j)=0 for all i,j.
A prescribed tuple is realized by one torsion class iff every pair is;
its fiber is [join_i T(U_i), intersect_i ^perp_0(M_i/U_i)].
If add(M)=add(N), their solid posets are order-isomorphic.
This tuple statement does not imply a local-to-global latticehood test.

Evidence:

- [`2026-09-05-104755-direct-sums-and-the-factorial-reduction.md`](notes/2026-09-05-104755-direct-sums-and-the-factorial-reduction.md)
- [General cut assembly, interval fibers, additive invariance and exact limits](notes/2026-10-03-153036-direct-sum-solid-parts-pairwise-fibers-and-limits.md)

Dependencies: claims [1](CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels) (finiteness), [2](CLAIMS.md#2-distributive-modules-satisfy-the-weighted-foundation-and-factorial-bounds) (distributive factorial bound)

### 7. The universal brick module has a spherical compatibility complex

Status: proved/agent (Ringel's complete-chain results as literature input)

Statement: Let `A` be a nonzero brick-finite finite-dimensional algebra over
an algebraically closed field, with `n` simple isomorphism classes, and let
`G` be the direct sum of one copy of each brick. Then `Sol(G)` is order
isomorphic to `tors A`, its brick chain filtration types are exactly the
complete brick chains, and `K(G)` is the order complex of the proper torsion
classes. It collapses onto the Boolean complex of nonempty proper simple
supports, hence is homotopy equivalent to `S^(n-2)` for `n>=2` (empty for
`n=1`). Moreover `sup_M f(M)=f(G)` is the number of complete brick chains.
For an ideal generated by central nilpotent elements, `A` and `A/I` have
the same universal module and complex and the same maximal filtration count.
In particular every module over any algebra `A_d` of claim [5](CLAIMS.md#5-homogeneous-refinement-can-change-at-an-arbitrarily-delayed-loewy-layer) has at most
two brick chain filtrations.

Evidence:

- [`2026-09-05-104926-universal-brick-module-and-spherical-complex.md`](notes/2026-09-05-104926-universal-brick-module-and-spherical-complex.md)

Dependencies: claims [3](CLAIMS.md#3-pairwise-compatibility-characterizes-simultaneous-filtration-terms) (compatibility complex), [5](CLAIMS.md#5-homogeneous-refinement-can-change-at-an-arbitrarily-delayed-loewy-layer) (the delayed family)

### 8. Every filtration complex has a finite torsion-class homotopy model

Status: proved/agent (Barmak's simplicial fiber theorem as literature input)

Statement: Let `M!=0` be a finite-dimensional module over a finite-dimensional
algebra over an algebraically closed field. Let `L` be any finite collection
of torsion classes containing `0,mod A,T(U)` for every `U in Sol(M)` and
closed under joins in `tors A`; such an `L` exists. Evaluation induces a
simple homotopy equivalence
`order_complex({T in L:0<t_T(M)<M})->K(M)`. For brick-finite `A`, taking
`L=tors A` identifies the source with the order complex of
`tors A minus (downarrow(^perp M) union uparrow(T(M)))`, where
`^perp M={X:Hom(X,M)=0}`. The empty-complex case is included.

Evidence:

- [`2026-09-05-105534-torsion-class-model-for-filtration-complexes.md`](notes/2026-09-05-105534-torsion-class-model-for-filtration-complexes.md)

Dependencies: claims [1](CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels) (finite solid-submodule set), [3](CLAIMS.md#3-pairwise-compatibility-characterizes-simultaneous-filtration-terms) (compatibility complex)

### 9. Indecomposable Nakayama filtration complexes are balls with path or grid exchanges

Status: proved/agent (finite QPA checks recorded separately)

Statement: Let `M` have length `m` over a basic connected cyclic Nakayama
algebra with `n>=2` simples over an algebraically closed field, and suppose
`M` is indecomposable. For `m>=2`, `K(M)` is a shellable triangulated ball
except for `n=2` and odd `m>=3`, when it is `S^0`. All maximal refinements
have the same length: `m` if `m<=n`, `n` if `n<m<2n`, and, for `m>=2n`
with `r=m mod n`, `n` if `r=n-1`, otherwise `n+1`. Their single-cut exchange graph
is respectively `P_1`, `P_(m-n+1)`, `P_n`, or
`P_(r+1) square P_(n-r-1)`, where `P_t` is the path on `t` vertices and
`square` is Cartesian product. For a linear Nakayama algebra, an
indecomposable of length `m` has `K(M)=Delta^(m-2)`; simple modules and
indecomposables over local Nakayama algebras have empty complexes.

Evidence:

- [`2026-09-05-111354-nakayama-filtration-balls-and-exchanges.md`](notes/2026-09-05-111354-nakayama-filtration-balls-and-exchanges.md)
- [QPA verification record](../../results/paper-conjecture-resolutions/nakayama-filtration-complex.md)

Dependencies: claim [3](CLAIMS.md#3-pairwise-compatibility-characterizes-simultaneous-filtration-terms) (compatibility and maximal refinements)

### 10. Nakayama filtration types stabilize periodically and obey the support factorial bound

Status: proved/agent (finite QPA checks recorded separately)

Statement: In cyclic Nakayama rank `n>=2` over an algebraically closed field,
indecomposables of lengths `m` and `m+n` with the same top have identical
ordered brick filtration types whenever both exist and `m>=2n-1`; the
uniform threshold is sharp. Their count is `f_n(m)=2^(m-1)` for `m<=n`,
`f_n(n+r)=(r+2)2^(n-2)-(r+1)2^(r-2)` for `1<=r<=n-1`, and
`f_n(m)=c_r+(n-r-1)(r+2)2^(n-3)` for `m>=2n`, where `r=m mod n`,
`c_0=1` and `c_r=(r+3)2^(r-2)` for `r>=1`. In particular every
indecomposable Nakayama module with `s` distinct simple composition factors
has at most `s!` brick chain filtrations.

Evidence:

- [`2026-09-05-111656-periodic-nakayama-types-and-support-bound.md`](notes/2026-09-05-111656-periodic-nakayama-types-and-support-bound.md)
- [QPA verification record](../../results/paper-conjecture-resolutions/nakayama-filtration-complex.md)

Dependencies: claim [9](CLAIMS.md#9-indecomposable-nakayama-filtration-complexes-are-balls-with-path-or-grid-exchanges) (uniserial cut analysis in its evidence note)

### 11. One-point extensions realize cones and nonpure projective-brick refinements

Status: proved/agent (finite QPA checks recorded separately)

Statement: For a nonzero right module `M` over a finite-dimensional algebra
`A` over an algebraically closed field, let
`Lambda=[[k,M],[0,A]]` and `P=e_0 Lambda`. Then `P` is a projective brick,
`rad(P)=M`, every nonzero quotient of `P` is a brick, and
`K_Lambda(P)={M}*K_A(M)`. Thus `K_A(M)` is the link of the vertex `M`.
Maximal filtration lengths increase by one. For each `n>=2` there is
such a `Lambda_n` of global dimension two whose projective brick has
maximal filtration lengths `n+1` and `n(n+1)/2+1`. Consequently purity,
a triangulated ball-or-sphere description, and single-cut exchange
connectivity of maximal filtrations fail in this class, with unbounded
length gaps. An eight-dimensional algebra and a length-five projective
brick realize the lengths three and four.

Evidence:

- [`2026-09-05-113620-one-point-cones-and-nonpure-projective-bricks.md`](notes/2026-09-05-113620-one-point-cones-and-nonpure-projective-bricks.md)
- [Certificate and verification record](../../results/paper-conjecture-resolutions/nonpure-projective-brick.md)

Dependencies: claims [3](CLAIMS.md#3-pairwise-compatibility-characterizes-simultaneous-filtration-terms) (compatible flags), [7](CLAIMS.md#7-the-universal-brick-module-has-a-spherical-compatibility-complex) (universal brick module)

### 12. Multiplicity-free filtrations are connected partitions of an order cone

Status: proved/agent (standard chamber correspondence identified in evidence)

Statement: Let `M` be multiplicity-free of length `m>=2` over a
finite-dimensional algebra over an algebraically closed field, and let
`L(M)=J(P)`. Then `K(M)` is the proper ideal-lattice order complex,
triangulating `S^(m-2)` if `M` is semisimple and an `(m-2)`-ball otherwise.
Its maximal filtrations are the composition series, identified with linear
extensions of `P`; their single-cut exchange distance is the number of
pairs ordered differently. All brick filtrations correspond to ordered
partitions into connected nonempty blocks with order-ideal initial unions,
equivalently braid chambers on faces of the closed order cone of `P`.
When `M` is not semisimple, every nonmaximal brick filtration lies in
the boundary of `K(M)`. These statements determine the refinement
combinatorics, not the extension categories of its actual brick labels.

Evidence:

- [`2026-09-05-113811-multiplicity-free-order-cones-and-brick-coarsenings.md`](notes/2026-09-05-113811-multiplicity-free-order-cones-and-brick-coarsenings.md)

Dependencies: claim [3](CLAIMS.md#3-pairwise-compatibility-characterizes-simultaneous-filtration-terms) (compatibility complex)

### 13. Finite brick tests detect torsion parts and HRS derived equivalence

Status: proved/agent (Ringel, Pavon, and Chen--Han--Zhou as literature inputs)

Statement: Let `A` be finite-dimensional over an algebraically closed field
and `M` a finite-dimensional module. The finite set `B(M)` of bricks in
its brick chain filtration types determines `t_T(M)` from membership of
these bricks in `T`. It is exactly the set of labels of torsion-class
covers on which this torsion part changes. If `gldim A<=2` and
`G=A direct-sum DA`, then `tors^d(A)` is the finite disjoint union of
`[T(U),^perp(G/U)]` over solid cuts `U` for which
`G/tr_(G/U)(G)` embeds in a finite sum of copies of `U`. Thus membership
in `tors^d(A)` is determined by `T intersect B(G)`, and every cover
labelled outside `B(G)` preserves the HRS derived-equivalence property.
For arbitrary global dimension, the same trace-and-embedding test detects
HRS equivalence among torsion classes satisfying `Ext^3_A(T,T-perp)=0`;
the cover assertion holds when both endpoints satisfy this vanishing.

Evidence:

- [`2026-09-05-120025-finite-brick-tests-and-hrs-equivalence.md`](notes/2026-09-05-120025-finite-brick-tests-and-hrs-equivalence.md)
- [Relative Ext3 extension](notes/2026-09-05-125232-relative-ext3-and-a-projective-chz-obstruction.md)

Dependencies: claims [1](CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels) (finiteness), [3](CLAIMS.md#3-pairwise-compatibility-characterizes-simultaneous-filtration-terms) (realization of solid cuts)

### 14. Simple membership classifies HRS equivalence for radical-square-zero algebras of global dimension two

Status: proved/agent (the functorially finite criterion is already Aoki's)

Statement: Let `A=kQ/J^2` over an algebraically closed field, with
`gldim A<=2`. A torsion pair induces HRS derived equivalence exactly when
`S_j in T` implies `S_i in T` for every arrow `i->j`. Thus `tors^d(A)` is
the union of the sign intervals `[Filt(S_I),Gen(P_I)]` for predecessor-closed
vertex sets `I`, where `P_I` is the sum of the corresponding projectives.
Every member lies on a maximal torsion chain entirely in `tors^d(A)`;
the corresponding complete brick chains are exactly those whose simple
labels respect the arrow order. All nonsimple-labelled covers preserve
admissibility. If `A` is also tau-tilting finite, its two-term tilting
complexes are connected by irreducible silting mutations remaining tilting.

Evidence:

- [`2026-09-05-122637-simple-tests-and-infinite-hrs-mutation-obstructions.md`](notes/2026-09-05-122637-simple-tests-and-infinite-hrs-mutation-obstructions.md)
- [Aoki criterion and exact scope comparison](notes/2026-09-05-124111-aoki-tilting-criterion-and-application-attribution.md)
- [Finite QPA checks](../../results/paper-conjecture-resolutions/radical-square-zero-hrs.md)

Dependencies: none (literature inputs specified in the proof note)

### 15. Two admissible intervals can have infinite mutation obstructions

Status: proved/agent (finite QPA checks recorded separately)

Statement: For `r>=2`, let
`A_r=k(1 --a_1,...,a_r--> 2 --b--> 3)/(a_1 b,...,a_r b)` over an
algebraically closed field `k`, and let `K` be the modules supported on
vertices `1,2`. Then
`tors^d(A_r)=[0,Gen P_1] disjoint-union [K,mod A_r]`; two is the minimum
number of intervals, and the upper interval has three members. For the
bricks `R_lambda` of dimension `(1,1,0)` with arrow scalars
`a_1=1,a_2=lambda,a_i=0 (i>2)`, the sets
`{lambda:R_lambda in T}` change by at most one element on each admissible
cover. All subsets of `k` occur, so infinite symmetric difference obstructs
finite admissible cover paths, including any path from `0` to `mod A_r`.
Every admissible class lies on an admissible maximal chain, and each such
chain contains all `R_lambda`, hence is infinite.

Evidence:

- [`2026-09-05-122637-simple-tests-and-infinite-hrs-mutation-obstructions.md`](notes/2026-09-05-122637-simple-tests-and-infinite-hrs-mutation-obstructions.md)
- [Finite QPA checks](../../results/paper-conjecture-resolutions/radical-square-zero-hrs.md)

Dependencies: claim [14](CLAIMS.md#14-simple-membership-classifies-hrs-equivalence-for-radical-square-zero-algebras-of-global-dimension-two) (classification and maximal-chain existence)

### 16. The CHZ obstruction can survive at a projective middle module in global dimension three

Status: proved/agent (the general obstruction is already Chen--Han--Zhou's)

Statement: For `A=k(1->2->3->4)/J^2` over any field, with simple modules
`S_i` and projective covers `P_i`, the categories
`T=add(S_1,S_3,P_1)` and `F=add(S_2,S_4,P_3)` form a torsion pair with
`mod A=gen F*cogen T`, but its HRS realization is not an equivalence.
Here `gldim A=3`; every CHZ candidate with middle module `P_2` has a
nonzero component in `Ext^3_A(S_1,S_4)=k`, although `pd(P_2)=0`.
Thus finite global dimension or projectivity of the middle module does
not make the trace-and-embedding condition sufficient.

Evidence:

- [Proof and literature comparison](notes/2026-09-05-125232-relative-ext3-and-a-projective-chz-obstruction.md)
- [QPA certificate verification](../../results/paper-conjecture-resolutions/hrs-ext3-obstruction.md)

Dependencies: none (CHZ and Aoki inputs specified in the proof note)

### 17. Uniform ambient brick finiteness is equivalent to a finite test for a category

Status: proved/agent (Ringel's complete-chain theorem as literature input)

Statement: Let C be a full subcategory of finite-dimensional modules over
a finite-dimensional algebra over an algebraically closed field, containing
zero and closed under finite direct sums. Finiteness of
`B(C)=union_{X in C} B(X)` is equivalent to finiteness of the restricted
ambient torsion radicals `t_T|C`, and to existence of `G in C` such that
`t_T(G)=t_T'(G)` implies `t_T|C=t_T'|C`. Every such G has `B(G)=B(C)`.
Complete brick chains induce the same filtrations on all of C exactly
when they do so on G; these distinct functorial filtrations are therefore
in bijection with the finitely many brick chain filtrations of G.

Evidence:

- [Proof, homogeneous tubes, and necessary test depth](notes/2026-09-05-130824-uniform-tests-for-homogeneous-categories.md)

Dependencies: claims [1](CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels) (pointwise finiteness), [13](CLAIMS.md#13-finite-brick-tests-detect-torsion-parts-and-hrs-derived-equivalence) (brick detection and covers)

### 18. Generic Kronecker filtration counts and failure of the factorial bound

Status: proved/agent (literature inputs specified in the proof notes)

Statement: Let A be the complex path algebra with q>=3 arrows 1->2,
and a,b>=1. A nonempty Zariski-open subset of
`Rep(A,(a+(q-1)b,a+b))` consists of bricks M having exactly
`K(q,a,b)=sum c(lambda_1,...,lambda_(q-1);nu)^2` two-step brick chain
filtrations with first-term dimension `(a,a)`. Here every partition in
the sum lies in the rectangle b^a and c is the coefficient of s_nu in
the product of the indicated Schur functions. The factors are bricks,
and the first terms are pairwise nonisomorphic. For any nu in b^a,
of size D and hook product H, one has `K(q,a,b)>=(q-1)^D D!/H^2`.
For q=3 and a=b=n, there is an absolute constant C such that
`log K(3,n,n)>=(1-log 2)n^2-Cn`, with natural logarithms.
The universal factorial bound is false already for bricks over a fixed
hereditary radical-square-zero algebra, and no uniform bound `2^o(m^2)`
in composition length m is possible.

Evidence:

- [Uniform hook-length proof and geometric audit](notes/2026-09-05-160359-uniform-hook-proof-and-geometric-audit.md)
- [Rectangular counting theorem and smaller examples](notes/2026-09-05-151356-smaller-kronecker-counterexamples.md)
- [Hook-length certificates and Sage/QPA comparisons](../../results/paper-conjecture-resolutions/smaller-kronecker-counterexamples.md)
- [Literature comparison and attribution](notes/2026-09-05-160711-ringel-literature-comparison.md)

Dependencies: none

### 19. A homogeneous wide category can expose every ambient brick

Status: proved/agent

Statement: For every field k and r>=2 there is a connected basic algebra
A_r of dimension 3+4r and Loewy length four, with a brick B of dimension
vector (1,1), such that W=Filt(B) is functorially finite and equivalent to
mod R_r, where R_r=k[x_1,...,x_r]/(x_i x_j:1<=i,j<=r).
Thus W has a projective generator, intrinsic Loewy length two, and
dim Ext^1_A_r(B,B)=r. The union of ambient brick-chain labels of objects
of W is the entire brick set of A_r, consisting of B and the bricks of
the reverse r-arrow Kronecker quotient; it has unbounded dimensions.
For r=2, a P^1(k)-family of length-four uniserials in W has exactly two
filtrations each, with types (B) and (S_2,C_lambda,S_1), where C_lambda
are pairwise nonisomorphic length-two bricks. Over algebraically closed
k, no finite object of W detects all restricted ambient torsion radicals.

Evidence:

- [Construction, classification, and proof](notes/2026-09-06-132548-homogeneous-categories-with-all-ambient-bricks.md)
- [QPA verification](../../results/paper-conjecture-resolutions/homogeneous-infinite-labels.md)

Dependencies: claim [17](CLAIMS.md#17-uniform-ambient-brick-finiteness-is-equivalent-to-a-finite-test-for-a-category) for the finite-test consequence.

### 20. Rigid hereditary modules have exceptional brick chains and polynomial filtration bounds

Status: proved/agent

Statement: Let M be a rigid representation of a finite acyclic quiver over
an algebraically closed field, with dimension vector alpha and support size
s. Every solid submodule U and M/U is rigid, and T(U)=Fac U. For each beta
there is at most one solid submodule of dimension beta; a nonempty
Gr_beta(M) is a single reduced point exactly when <beta,alpha-beta>=0.
Every brick chain filtration has factors B_i^{r_i} with B_i exceptional,
and Hom(B_i,B_j)=Ext^1(B_i,B_j)=0 for i<j. Its brick dimension vectors
are linearly independent, so it has at most s factors. The filtration is
uniquely determined by its ordered factor dimension vectors. For M nonzero,
its number is at most sum_{t=1}^s product_{i in supp(alpha)}
binom(alpha_i+t-1,t-1), hence O_s(length(M)^{s(s-1)}).

Evidence:

- [Proof and literature comparison](notes/2026-09-06-180926-rigid-hereditary-brick-chain-filtrations.md)

Dependencies: none (standard hereditary Euler and orbit formulas).

### 21. Brick chain filtrations vary in finite étale covers after stratification

Status: proved/agent

Statement: Let A be any finite-dimensional algebra over an algebraically
closed field, and M a vector bundle with A-action on a reduced finite-type
variety S. There is a finite locally closed stratification of S on which
all solid submodules and all brick chain filtrations of geometric fibers
are parameterized by finite étale covers carrying universal submodules and
flags. Their incidence relations and term dimensions become constant after
finite étale surjective base change and restriction to connected components.
Consequently their counts, including counts with prescribed term dimensions,
are constructible functions on S. Zariski-local labelling need not exist:
for every q>=3 over C a family of bricks for the q-arrow Kronecker algebra
has full symmetric monodromy on its q two-step filtrations with first term
of dimension (1,1).

Evidence:

- [Family theorem and obstruction to labelling](notes/2026-09-06-183408-families-and-global-brick-chain-counts.md)

Dependencies: none (standard geometric inputs specified in the proof note).

### 22. Global filtration counts detect the number of complete brick chains

Status: proved/agent

Statement: For any finite-dimensional algebra A over an algebraically
closed field, let b(M) count actual brick chain filtrations of M, and let
c(A) count complete brick chains, allowing infinite chains and replacing
any infinite cardinality by infinity. Then sup_M b(M)=c(A) in
N union {infinity}. Every finite collection of distinct complete brick
chains induces distinct filtrations on a single finite direct sum of
bricks. In particular the filtration counts are bounded independently of
M exactly when there are finitely many complete brick chains, equivalently
finitely many maximal chains of torsion classes; in that case one module
attains the bound.

Evidence:

- [Global counting identity](notes/2026-09-06-183408-families-and-global-brick-chain-counts.md)

Dependencies: claim [1](CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels) (pointwise finiteness); Ringel's complete-chain theorem.

### 23. Tau-tilting-finite algebras satisfy a multinomial filtration bound

Status: proved/agent

Statement: Let A be a tau-tilting-finite finite-dimensional algebra over
any field, and let M be a finite-dimensional left A-module with simple
composition multiplicities d_1,...,d_r and length m=sum_i d_i. Its actual
brick chain filtrations inject into the coordinatewise increasing edge
paths from 0 to [M] in its submodule polytope. Their number is at most
m!/(d_1! ... d_r!), hence at most m!. In particular the factorial bound
holds for every module over every representation-finite algebra. The
bound m! is attained by sums of m pairwise nonisomorphic simple modules.
For nonzero M supported on s simple types, the count is at least s
and equals s when s<=2. Over an algebraically closed field and m>=3,
equality with m! holds exactly for multiplicity-free semisimple M.
Over an algebraically closed field, every nonsemisimple M of length
m>=2 satisfies b_A(M)<=m!/2+(m-1)!, and this bound is attained for each
m by modules over representation-finite algebras. For multiplicity-free
nonsemisimple M, this last bound holds without tau-tilting finiteness.

Evidence:

- [Proof and source comparison](notes/2026-09-06-205026-tau-tilting-finite-multinomial-filtration-bound.md)
- [Independent proof audit and manuscript assessment](notes/2026-09-06-215011-multinomial-bound-independent-audit.md)
- [Sharpness, two-simple support, and indecomposable strictness](notes/2026-09-06-215706-sharpness-and-indecomposable-filtration-counts.md)
- [Equality cases and the support lower bound](notes/2026-09-06-221318-filtration-edges-first-bricks-and-equality.md)
- [Simpler proofs and the sharp nonsemisimple bound](notes/2026-09-06-225324-simplified-path-counting-and-nonsemisimple-bound.md)

Dependencies: Ringel's torsion-cover theorem; Aoki–Higashitani–Iyama–Kase–Mizuno's Newton-polytope contraction theorem, with exact locators in the proof note; claim [24](CLAIMS.md#24-first-bricks-are-the-extreme-rays-of-the-submodule-cone) for the support lower bound.

### 24. First bricks are the extreme rays of the submodule cone

Status: proved/agent

Statement: For a nonzero finite-dimensional right module M over a
tau-tilting-finite finite-dimensional algebra over any field, solid
submodules correspond to vertices of its submodule polytope, and
U<V occur consecutively in some brick chain filtration exactly when
their classes form an increasing edge. Bricks B which can be the first
label correspond bijectively, by B -> R_{>=0}[B], to extreme rays of
cone{[U]:U<=M}. Their simple-multiplicity vectors are pairwise
nonproportional and span the simple-support space of M. The dual
assertions hold for last bricks and the cone of quotient vectors.
The correspondence of whole filtrations with increasing edge paths
need not be surjective, even for representation-finite algebras.

Evidence:

- [Proofs and a nonsurjectivity example](notes/2026-09-06-221318-filtration-edges-first-bricks-and-equality.md)
- [Shorter complete-chain proof of the edge correspondence](notes/2026-09-06-225324-simplified-path-counting-and-nonsemisimple-bound.md)

Dependencies: Ringel's complete-chain and homogeneous-label theorems;
Aoki–Higashitani–Iyama–Kase–Mizuno's Newton-polytope contraction theorem.

### 25. Torsion-simple modules over semiprimary rings

Status: proved/agent

Statement: Let R be a semiprimary ring and M a nonzero right R-module
of arbitrary cardinality. Then M is torsion-simple in Mod-R if and
only if all its simple subquotients are isomorphic to one simple S,
equivalently if M admits a continuous transfinite filtration by S.
For every torsion pair (T,F), such M lies in T exactly when S does,
and lies in F exactly when S does. Here semiprimary means that the
Jacobson radical is nilpotent and R modulo its radical is semisimple
Artinian; thus the result includes every right Artinian ring.

Evidence:

- [Proof and Pavón's Artinian-ring question](notes/2026-09-07-090917-torsion-simple-modules-over-semiprimary-rings.md)

Dependencies: none.

### 26. Finite completion of torsion observations and finite lattice quotients

Status: proved/agent (not independently audited or owner-checked)

Statement: For a finite-dimensional algebra A over any field and each
finite-dimensional right module M, there is N=M direct-sum G,
with G a finite sum of bricks of length at most length(M), such that the
actual submodules Sol(N)={V<=N : Hom(V,N/V)=0}, ordered by inclusion,
form a finite lattice and T -> t_T(N) is a surjective homomorphism
preserving arbitrary joins and meets, including empty families. These quotients separate torsion classes and recover tors A
as their inverse limit. Every finite complete lattice quotient of tors A
factors through one of these finite module-evaluation quotients. If the
field is algebraically closed, for each brick C only finitely many brick labels B
have the property that contracting a B-labelled cover forces contraction
of C-labelled covers; all such B have length at most length(C).

For the topology generated by these finite discrete observation quotients,
a torsion class T is isolated exactly when it is lattice-compact and
lattice-cocompact, equivalently T=tors(X)=left-perp(Y) for finite X,Y.
By [`asai-bicompact:1`](../asai-bicompact/CLAIMS.md) (`proved/agent`, Artin-algebra proof Lean-verified and audited in `asai-bicompact-formalization`, not owner-checked), bicompactness is equivalent to functorial finiteness over every Artin algebra (hence over every field), so the isolated points of `tors A` in the finite-observation topology are **exactly the functorially finite torsion classes**.
Functorially finite classes need not be dense: for the Kronecker algebra
over an algebraically closed field their closure adds exactly the
preinjective and regular-plus-preinjective endpoint classes. Two distinct
regular-brick observations give a nonempty clopen set missing all of them;
isolated points are also non-dense in this hereditary example.

Evidence:

- [Prior-theorem comparison: known cofinality, finite-field separation, and bounded-brick special case](notes/2026-10-03-065951-profinite-torsion-lattices-prior-theorem-comparison.md)
- [Finite completion, proof and known/new boundary](notes/2026-10-02-200448-finite-completion-of-torsion-observations.md)
- [Focused self-check and primary comparison](notes/2026-10-02-202154-finite-completion-focused-self-check.md)
- [Self-contained core proof and reported bounded external core review; excludes brick strengthening and later examples](notes/2026-10-03-020536-core-finite-completion-proof.md)
- [Focused source-grounded brick-strengthening check; arbitrary-field proof](notes/2026-10-03-035259-brick-only-completion-source-check.md)
- [Kronecker non-density, seven-element diagnostic and exact closure](notes/2026-10-03-052050-kronecker-finite-observations-exclude-tau-tilting-approximation.md)
- [Isolated observations, finite split witnesses and the exact Asai-conjecture boundary](notes/2026-10-03-051341-isolated-finite-observations-are-bicompact.md)
- [Global endpoints; arbitrary-field cofinality proof independent of forcing](notes/2026-10-03-043844-global-fiber-endpoints-and-simultaneous-realization-gap.md)
- [Small exact certificate](../../results/ringel-brick-chain-filtrations/finite_torsion_completion.md)
- [Prior art and torsion-shadow comparison](notes/2026-10-02-204102-finite-completion-prior-art-and-torsion-shadows.md)
- [Known all-bricks realization and the trim-lattice paper](notes/2026-10-02-214940-trim-lattices-and-torsion-observations.md)
- [Finite quotient cofinality and exact brick-sum realization criterion](notes/2026-10-02-205737-finite-quotient-realization-criterion.md)

Dependencies: Claim 1 (core completion); Claim 13 and Ringel's summand
restriction, duality and complete-chain theorem (brick refinement); DIRRT's
brick labelling and forcing equivalence (forcing consequence); Barkley's
Lemma 2.4.8 and Proposition 2.4.11 (known abstract cofinality and inverse-limit
consequences after finite separation).


### 27. Finite complete torsion quotients need not be module evaluations

Status: proved/agent (dot reports an independent bounded no-gap check of the
central arbitrary-field nonrealizability proof; trimness and minimality
remain outside that review; not owner-checked)

Statement: Over every field k, the eight-dimensional algebra with arrows
x:a->b and y,z:b->a and relations yx=xz=0 admits an eight-element trim complete
lattice quotient of tors A whose kernel is not the kernel of
T -> t_T(N) for any finite-dimensional module N. An uncontracted brick
of length four has nonconstant torsion part on a fiber. In contrast,
for any finite-dimensional algebra, every finite complete quotient whose
retained bricks all have length at most three is realized by their
finite direct sum. Thus length four is minimal for failure of
retained-brick compatibility.

Evidence:

- [Explicit quotient, non-realizability proof and structural boundary](notes/2026-10-02-212458-nonrealizable-finite-torsion-quotient.md)
- [Self-contained central negative proof and bounded certificate replay; arbitrary modules and fields](notes/2026-10-03-045508-eight-element-nonrealizability-self-contained-proof.md)
- [QPA certificate and finite verifier](../../results/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.md)
- [Trimness comparison and precise prior-art boundary](notes/2026-10-02-214940-trim-lattices-and-torsion-observations.md)

Dependencies: DIRRT's brick labelling, simple-brick forcing and algebraic
quotient theorems; exact locators are in the proof note.

### 28. Canonical finite quotients preserving a module

Status: proved/agent (not independently audited or owner-checked)

Statement: For a finite-dimensional algebra A over an algebraically closed
field and a finite-dimensional right module M, the greatest ordinary
lattice congruence sigma_M contained in equality of actual torsion parts
t_T(M) is complete and has finite quotient. Its retained brick labels
are exactly the bricks B forcing some brick in a brick chain filtration
of M; their lengths are at most the maximum length of an indecomposable
summand of M (maximum zero if M=0). Moreover
sigma_(M direct-sum N)=sigma_M intersect sigma_N.
If every indecomposable summand has length at most four, this canonical
quotient is realized, with actual inclusion order, by M plus the sum
of its retained bricks. For the algebra and distinguished length-four
brick B of Claim 27, B is sigma_M-compatible whenever it is retained,
for every M. In particular the quotient of Claim 27 is never sigma_M.

Evidence:

- [Canonical quotient, forcing description and realization boundary](notes/2026-10-02-234127-canonical-minimal-torsion-observations.md)
- [Exact finite-support checks](../../results/ringel-brick-chain-filtrations/minimal_torsion_observation.md)
- [Length-four realization and the canonical annihilator implication](notes/2026-10-03-001036-realizing-canonical-observations-through-length-four.md)
- [Focused homological and order checks](../../results/ringel-brick-chain-filtrations/canonical_realization_boundary.md)

Dependencies: Claims 26 and 27; the standard syntactic-congruence
construction; Ringel's complete-chain theorem; DIRRT's arrow-determined
congruence and algebraic quotient theorems.

### 29. Canonical quotients can require non-brick test modules

Status: proved/agent (not independently audited or owner-checked)

Statement: Over every field k, the eleven-dimensional algebra with
x:a->b, y,z:b->a, t:b->b and relations yx=xz=ty=tz=t^2=0 admits a
faithful indecomposable right module M of dimension vector (2,3)
whose canonical observation quotient has nine elements. It retains a
length-four brick B in b(M) but contracts a length-two label in b(B).
It is realized, with actual inclusion order, by adding five compatible
bricks of length at most three to the same M, but no finite direct
sum of bricks realizes even its kernel. Thus retained-label closure
under brick-chain filtrations is false for canonical quotients, and
compatibility need not pass to a solid quotient of M.

Evidence:

- [Explicit module, canonical quotient and non-brick replacement proof](notes/2026-10-03-005256-canonical-quotients-can-require-nonbrick-tests.md)
- [QPA certificate and finite verifier](../../results/ringel-brick-chain-filtrations/canonical_nonbrick_substitute.md)
- [Focused self-check, dual generator obstruction and mixed criterion](notes/2026-10-03-012214-compatible-replacements-need-both-torsion-sides.md)
- [Duality and order verification](../../results/ringel-brick-chain-filtrations/compatible_replacement_duality.md)

Dependencies: Standard syntactic congruence; DIRRT's brick labelling,
same-label forcing and retained-label description; torsion-pair duality.
The construction does not depend on Claim 26's general completion theorem.


### 30. A retained brick can lack compatible generators on both sides

Status: proved/agent (not independently audited or owner-checked)

Statement: Over every field there is a finite-dimensional algebra A,
a faithful indecomposable finite module M and a brick B retained by
the canonical quotient Q(M) such that Q(M) is realized exactly by M
plus finitely many compatible brick summands, including actual
submodule inclusion order, but there is no compatible finite X with
tors(X)=tors(B) and no compatible finite Y with F(Y)=F(B).
Here F denotes the smallest torsion-free class and compatibility means
constancy of actual torsion parts on the Q(M) fibers. Thus the mixed
torsion/torsion-free generator criterion is sufficient but neither
necessary for exact realization nor universally available for canonical
quotients.

Evidence:

- [Two-sided obstruction and exact positive realization](notes/2026-10-03-015236-two-sided-compatible-generators-can-fail.md)
- [Fixed-witness certificate and verifier](../../results/ringel-brick-chain-filtrations/two_sided_substitute_obstruction.md)
- [Mixed sufficient criterion](notes/2026-10-03-012214-compatible-replacements-need-both-torsion-sides.md)

Dependencies: Standard syntactic congruence, finite Hom-orthogonal
restriction, DIRRT brick labelling and same-label forcing, torsion-pair duality.


### 31. Observational density is equivalent to numerical disjointness

Status: proved/agent (dot reports a bounded independent no-gap check of
the exact density dependencies and their use; no audit of the cited
papers or novelty assessment; not owner-checked)

Statement: For a finite-dimensional algebra A over an algebraically closed
field of arbitrary characteristic, functorially finite torsion classes
are dense in the finite-observation topology of Claim 26 if and only if
Hom_A(X,Y) is nonzero for every pair of finite modules with
[X]=[Y]!=0 in K_0(mod A), equivalently every torsion pair is numerically
disjoint. E-finiteness, brick-discreteness, and linear independence
of the K_0 classes of every finite semibrick are each equivalent to
this condition by the stable-subquotient theorem (proved/agent,
without independent audit or owner check).
For E-finite A, the nonempty basic interval [tors(X),left-perp(Y)]
contains a functorially finite point exactly when
cone(tors(X)) intersects cone(F(Y)) only at zero.
Density forces tau-tilting finiteness for hereditary A in this field
scope. The implication from density to tau-tilting finiteness
remains open in general.

Evidence:

- [Self-contained exact converse; numbered source inputs, rational weights and actual observations](notes/2026-10-03-053900-density-converse-explicit-proof-and-source-check.md)
- [Finite endpoint cones, numerical density criterion and exact conjectural boundary](notes/2026-10-03-053108-density-numerical-separation-and-brick-conjecture-boundary.md)
- [Stable subquotients from any finite zero-Hom witness](../brick-semibrick-bicompact/notes/2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md)

Dependencies: Claim 26; Asai's numerical-cone separation and rigid-weight
theorems; Mousavand--Paquette's E-infinite stable-brick theorem and
fixed-dimension semibrick theorem, with exact locators in the note.


### 32. A brick invisible to all finite categorical torsion quotients

Status: proved/agent (symbolic, all fields; dot reports a bounded independent
check after an explicit arbitrary-field image-condition repair; the supplied
repair was checked on incorporation; not owner-checked, formally verified
or novelty-certified)

Statement: Let k be any field and A the three-arrow Kronecker algebra,
with arrows x,y,z:a->b. The brick E of dimension (2,2), with matrices
X=diag(1,0), Y=diag(0,1), Z=[[0,1],[0,0]], has
J=T(E) with unique lower cover J_*=T(E) intersect left-perp(E).
For every finite-dimensional unital algebra B over any field with
tors B finite, every surjective complete lattice map
q:tors A->tors B satisfies q(J_*)=q(J).
Moreover E is a nonsplit extension of the Hom-orthogonal bricks
R=(1,0,0), S=(0,1,0), each separately retained by a finite complete
quotient isomorphic to tors(k(1->2)). Thus such categorical quotients
need not separate torsion classes, and single-brick detectability by them
is not closed under nonsplit brick extensions.

Evidence:

- [Repaired consolidated proof, arbitrary-field image lemma and precise independent-review scope](notes/2026-10-03-084252-arbitrary-field-image-condition-repair-and-reviewed-boundary.md)
- [Original proof and two-arrow precursor; read with the citation-scope correction above](notes/2026-10-03-081209-a-brick-invisible-to-finite-categorical-torsion-quotients.md)
- [Bounded primary-literature comparison; exact algebraic-versus-categorical boundary](notes/2026-10-03-082508-categorical-nondetection-bounded-literature-check.md)

Dependencies: RST Theorems 8.6 and 6.3 with the arbitrary-field
image-condition lemma supplied in the review; DIRRT brick labelling,
arrow-determined quotients, Hasse regularity and algebraic quotient
criteria. No dependence on Claim 26 is needed for the negative statement.

### 33. Fixed-module solid posets and projective/injective rigidity

Status: proved/agent (symbolic over every field; dot reports a bounded
independent check of the regular-module nonlattice example and the
projective/injective rigidity descriptions only; other examples and the
length-minimality assertion retain constructing-agent evidence;
not owner-checked or novelty-certified)

Statement: For finite modules over a finite-dimensional algebra, Sol(M)
need not be a lattice, already for a nonrigid length-four module over
hereditary A3. Composition length four is minimal for a nonlattice
Sol(M). Failure also occurs for M=A_A or M=D(_A A), or for an
indecomposable M whose full submodule lattice is distributive. When Sol(M) is a
lattice it need not be modular or join-semidistributive (dually, need not
be meet-semidistributive). For projective P, U<=P is solid exactly when
U is fully invariant and Ext^1_A(P/U,P/U)=0. For injective E, U<=E is
solid exactly when U is fully invariant and Ext^1_A(U,U)=0. In particular
Sol(A_A) is the inclusion poset of two-sided ideals I with rigid right
module A/I; Sol(D(_A A)) is the opposite of the corresponding left-module
poset. For a sum of distinct simple representatives, Sol is Boolean.

Evidence:

- [Symbolic proofs, exact standard-module examples, and prior-art map](notes/2026-10-03-090955-fixed-module-solid-posets-and-standard-generators.md)
- [Hereditary A3 extension obstruction and composition-length minimality](notes/2026-10-03-110524-hereditary-a3-obstruction-and-the-failed-cut-extension.md)
- [Indecomposable distributive-module counterexample, Section 5](notes/2026-10-03-092309-when-solid-parts-form-a-lattice-prior-art-and-criteria.md)
- [Precise reported independent-review scope, Section 6](notes/2026-10-03-093640-single-repeated-simple-lattice-criterion-and-review-scope.md)

Dependencies: none

### 34. Sufficient closure conditions and hereditary projective solid lattices

Status: proved/agent (symbolic, all fields; dot reports a bounded
independent check of the shadow criterion and its dual only; hereditary
trace claims retain constructing-agent evidence; not owner-checked;
priority unestablished, not an exact theorem attribution to GMM)

Statement: If every solid submodule of M lies in add(M), then Sol(M) is
order-isomorphic to the lattice of add(M)-torsion shadows and evaluation
preserves arbitrary meets. Dually, solid quotients in add(M) suffice for
arbitrary join preservation. Submodule/quotient closure of add(M) are
respective sufficient conditions. Over a hereditary finite-dimensional
algebra, every projective P has Sol(P) equal to its projective traces
Tr_J(P), with join given by submodule sum; dually every injective E has
Sol(E) a lattice with meet given by intersection. For the regular module
and the injective cogenerator these lattices are Boolean on the simple
isomorphism classes. These assertions do not imply two-sided preservation
by evaluation for arbitrary projective or injective modules.

Evidence:

- [Proofs, exact operation formulas, and bounded prior-art comparison](notes/2026-10-03-092309-when-solid-parts-form-a-lattice-prior-art-and-criteria.md)
- [Precise reported independent-review scope, Section 6](notes/2026-10-03-093640-single-repeated-simple-lattice-criterion-and-review-scope.md)

Dependencies: none

### 35. Lattice criterion with one repeated simple in Loewy length two

Status: proved/agent (symbolic over every field for split basic
radical-square-zero algebras; not independently audited, owner-checked,
or novelty-certified)

Statement: Let A be split basic with rad(A)^2=0. Suppose T=top M and
R=rad M are composition-multiplicity-free and share exactly one simple S.
For the defining extension components xi_{j,i}, Sol(M) is a lattice iff
all xi_{j,S} with R_j!=S vanish, or all xi_{S,i} with T_i!=S vanish.
The first condition gives join by submodule sum; the second gives meet
by intersection. The self component may be zero. The order type of
Sol(M) depends only on off-diagonal nonvanishing, not component values
or the self component, with T and R fixed. If the self component is
nonzero then Sub(M) is distributive and all submodules are coordinate;
if zero, diagonal submodules may occur but are never solid.

Evidence:

- [Full same-family criterion, diagonal exclusion and parameter comparison](notes/2026-10-03-094220-zero-self-extension-and-single-repeated-simple-classification.md)
- [Extension-component Hom lemma, exact criterion and discriminating examples](notes/2026-10-03-093640-single-repeated-simple-lattice-criterion-and-review-scope.md)

Dependencies: none

### 36. Atoms, cover bricks and observed generators of solid lattices

Status: proved/agent (symbolic consequences of Ringel's refinement and
homogeneous-type uniqueness, with standard closure-system arguments;
not independently audited, owner-checked or novelty-certified)

Statement: Every atom of Sol(M) is homogeneous of a uniquely determined
brick type, and distinct atoms have distinct types. If all solid
submodules of M lie in C=add(M), every inclusion chain is compatible and
each cover U<V has V/U in Filt(B) for a unique brick B. Every maximal
chain is a brick chain filtration. Every join-irreducible C-shadow equals
T(X) intersect C for an indecomposable X in C; it is join-irreducible
exactly when X is not torsion-generated by the observed Y with
T(Y) properly contained in T(X). These generators can be nonbricks and
cover bricks can lie outside C. Even submodule-closed C can give a
non-join-semidistributive solid lattice.

Evidence:

- [Proofs, prior-art map, natural cases and explicit boundary examples](notes/2026-10-03-100216-atoms-cover-bricks-and-generators-of-solid-lattices.md)
- [Explicit refinement and strict principal-shadow containment checks](notes/2026-10-03-100740-cover-refinement-and-strict-principal-shadow-check.md)

Dependencies: claims [3](CLAIMS.md#3-pairwise-compatibility-characterizes-simultaneous-filtration-terms)
and [34](CLAIMS.md#34-sufficient-closure-conditions-and-hereditary-projective-solid-lattices);
Ringel Section 9.7.

### 37. Rigid hereditary modules have intrinsic solid lattices

Status: proved/agent (symbolic over every field; dot reports a bounded
independent check of the core, formulas, cut retention, rigid covers
and A3 example; not owner-checked or formally verified; novelty unverified)

Statement: Let A be a finite-dimensional hereditary algebra over any
field and M a finite rigid right A-module. Every inclusion U<=V in
Sol(M) satisfies Hom(U,M/V)=0. Sol(M) is a finite lattice, with
join t_{T(U direct-sum V)}(M) and meet
t_{ ^perp_0 F((M/U) direct-sum (M/V)) }(M), where T and F denote
generated torsion and torsion-free classes. Every maximal chain is a
brick chain filtration; each cover quotient is B^r for a unique rigid
brick type B. Along a maximal chain the brick types are forward
Hom- and Ext^1-orthogonal. For A=kQ with Q finite acyclic, these
bricks have End(B)=k over every field. Neither ambient sum/intersection
closure nor semidistributivity follows, already for rigid Dynkin modules.

Evidence:

- [Two-cut proof, operation formulas, literature boundary and rigid A3 example](notes/2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md)

- [Reported review scope and bounded prior-art comparison](notes/2026-10-03-105539-rigid-solid-lattice-review-and-prior-art-boundary.md)

Dependencies: claim [3](CLAIMS.md#3-pairwise-compatibility-characterizes-simultaneous-filtration-terms);
Enomoto's finite-dimensional solid-part finiteness; Ringel Section 9.7;
the path-algebra stone theorem for End(B)=k.

### 38. Equioriented type-A solid lattices are exactly image-closed supports

Status: proved/agent (bounded independent no-gap check reported by dot:
full equivalence and least repair, arbitrary fields and multiplicities;
not owner-checked, formally verified, or novelty-certified)

Statement: Let A=k(1->...->n), M a finite module and S its set of
interval summand types. Sol(M) is a lattice iff S is closed under
nonempty intersections, equivalently add(M) is image-closed, equivalently
add(M)=Fac(M) intersect Sub(M). These conditions are also equivalent
to Hom(U,M/V)=0 for all nested solid U<=V. Positive multiplicities
do not affect the solid poset up to order isomorphism. In the lattice
case join is t_{T(U direct-sum V)}(M) and meet is
t_{ ^perp_0 F((M/U) direct-sum (M/V)) }(M).
The unique smallest summand-support enlargement producing a lattice
adjoins all missing nonempty pairwise intersections from S; every
lattice-producing summand enlargement must contain them. Other
summands cannot repair a missing intersection of a crossing pair.
Unconditionally in this type-A setting, Fac(M) intersect Sub(M) is
add{I intersect J : I,J in S with nonempty intersection}; least repair
is at the support/additive-category level, independent of copies.

Evidence:

- [Interval/image-closure proof, persistent obstruction and exact repair](notes/2026-10-03-111939-equioriented-type-a-solid-lattices-image-closure-and-repair.md)
- Self-contained proof packet
- [Reported review scope and bounded prior-art comparison](notes/2026-10-03-114100-type-a-solid-lattice-review-and-bounded-prior-art.md)

Dependencies: the standard interval Hom and indecomposable classification;
elementary finite-length torsion facts. No general shadow
join-preservation or completion theorem is used.

### 39. Source framing preserves solid-lattice obstructions inside bricks

Status: proved/agent (standard elementary framing consequence over every
field; not independently audited or owner-checked; no novelty claim)

Statement: Let Q be finite acyclic, M a finite-dimensional kQ-module,
and E its generating source framing: adjoin one dimension-one source
and finitely many arrows whose images generate M. No relations are
required; kQhat remains finite-dimensional hereditary. Then End(E)=k,
every proper submodule of E is an old submodule of M, and
Hom_Qhat(U,E/V)=Hom_Q(U,M/V) for old submodules U,V.
Consequently Sol(E) is Sol(M) with one new greatest element adjoined,
including M=0; lattice existence and compatibility of all nested solid
pairs are preserved and reflected. Also add(E) is image-closed and
Fac(E) intersect Sub(E)=add(E). Applied to the A3 obstruction, this gives
a length-five brick of dimension vector (1,1,2,1) on arrows
0->1,0->2,1->2,2->3 whose solid poset is not a lattice.
Thus brickness, indecomposability and image closure alone are
insufficient even for hereditary path algebras; necessity is not asserted.

Evidence:

- [Full transfer proof, zero/full cases, standard-source attribution and scope](notes/2026-10-03-115352-source-framing-transfer-and-solid-lattice-boundary.md)
- [Explicit length-five brick and missing join](notes/2026-10-03-114844-image-closure-fails-for-a-hereditary-brick.md)

Dependencies: standard generating source framing and elementary arrow
commutativity; the existing A3 obstruction supplies the negative instance.

### 40. Image closure is not necessary for solid lattices in alternating type A

Status: proved/agent (bounded independent no-gap check reported by dot:
all-field symbolic proof and separate rank minimality; not owner-checked,
formally verified, or novelty-certified). The fixed QQ instance also has
an exact QPA certificate.

Statement: For Q: 1->2<-3->4 and thin interval modules, set
M=I[1,2] direct-sum I[2,4] direct-sum I[1,3] direct-sum I[3,4]
direct-sum I[2,3]. Every nested solid U<=V satisfies Hom(U,M/V)=0,
and Sol(M) is a finite lattice, although add(M) is not image-closed.
Images of maps between its indecomposable summands are in add(M),
but a map I[1,2] direct-sum I[2,4] -> I[1,3] direct-sum I[3,4]
has image I[1,4], which is absent. Rank four is minimal among
type-A orientations for failure of necessity of image closure;
no composition-length minimality is asserted. Claim 41 separately refutes
sufficiency of image closure for arbitrary type-A orientations.

Evidence:

- [All-field symbolic proof, rank minimality and source scope](notes/2026-10-03-133252-alternating-a4-solid-lattice-without-image-closure.md)
- Self-contained symbolic review packet
- Reported bounded independent proof check
- [Exact QQ computation manifest](../../results/ringel-brick-chain-filtrations/alternating_a4_image_closure_boundary.md)

Dependencies: the hereditary rigidity argument and torsion-radical
lattice construction in Claim 37's proof; Claim 38 for equioriented
rank-three necessity; elementary interval maps and the Euler form.


### 41. Image closure does not suffice for solid lattices in non-equioriented type A

Status: proved/agent over every field; not independently audited or
owner-checked; novelty unverified. A fixed-witness QQ certificate
checks the four solid bounds and the obstructing Hom.

Statement: For Q: 1->2<-3<-4, let X=I[1,4], Y=I[2,3], M=X direct-sum Y.
The category add(M) is closed under images of all maps between its
objects, but nested solid cuts U=I[1,3] direct-sum 0 and
V=X direct-sum S2 satisfy Hom(U,M/V)=k. Moreover Sol(M) is not a
lattice: the solid cuts L=I[1,2] direct-sum S2 and U have no join,
and the solid cuts R=I[1,3] direct-sum Y and V have no meet.
Thus indecomposable-image closure, full image closure, and even
closure of the observed interval supports under all nonempty
intersections do not suffice for nested compatibility or lattice
existence. Rank four is minimal for the sufficient implication's
failure; no composition-length minimality is asserted.

Evidence:

- [All-field matrix-image proof, four-bound obstruction and exact scope](notes/2026-10-03-140037-nested-a4-image-closure-does-not-imply-solid-compatibility.md)
- Explicit column convention, image decomposition and direct cut checks
- [Fixed-witness QQ computation manifest](../../results/ringel-brick-chain-filtrations/nested_a4_image_closed_nonlattice.md)

Dependencies: elementary interval representations and scalar arrow
commutativity; Claim 38 and the hereditary rigidity argument in
Claim 37 are used only for the separate rank-minimality statement.

### 42. Rigid solid intervals are internal solid posets in a wide category

Status: proved/agent (proposed by a research partner through dot and
independently checked by Codex; elementary classical-perpendicular
consequence; not owner-checked, formally verified, or novelty-certified)

Statement: Let A be a finite-dimensional hereditary algebra over any
field, M a finite rigid right A-module, and U<=V in Sol(M). Put
C=V/U, Q=M/V and W=U^{perp(0,1)} intersect ^{perp(0,1)}Q,
where both Hom and Ext^1 vanish. Then W is a full wide abelian length
subcategory, C is rigid in W, and L |-> L/U is an isomorphism of
finite lattices from [U,V] in Sol(M) to Sol_W(C). The target uses
subobjects and quotients inside W, not all ambient submodules of C.
Its inverse takes preimages under V->C. This does not identify the
interval with tors W.

Evidence:

- [Complete vanishing check, inverse construction, and exact classical comparison](notes/2026-10-03-144312-rigid-solid-intervals-in-two-sided-perpendicular-categories.md)

Dependencies: Claim 37; Geigle--Lenzing Proposition 1.1 and its dual.

### 43. Regular solid ideals can fail to form a lattice even for symmetric algebras

Status: proved/agent over every field; not independently audited or
owner-checked; novelty unverified. Eight specified ideals additionally
have an exact QQ QPA certificate.

Statement: For any finite-dimensional A and two-sided ideal I, with B=A/I,
Hom_A(I,B) is naturally Hom_B(I/I^2,B) and Ext^1_A(B,B).
More generally Ext^1_A(B,X)=Hom_B(I/I^2,X) for every finite right B-module X.
For self-injective A, I is solid iff I is rigid iff B is rigid, but this
does not force I^2=I or intrinsic latticehood. Over every field the symmetric
algebra A=k(1 -a-> 2 -b-> 1)/(aba,bab) has square-zero solid ideals kab,kba
with no join in Sol(A); the solid ideals Ae1A,Ae2A have no meet.
Thus even a projective-injective generator can have nonlattice Sol.
No classification of symmetric algebras or general lattice criterion follows.

Evidence:

- [General mechanism, classical comparison and all-field symbolic witness](notes/2026-10-03-150822-regular-solid-ideals-conormal-detection-and-symmetric-obstruction.md)
- [Fixed eight-ideal QPA computation manifest](../../results/ringel-brick-chain-filtrations/symmetric_regular_solid_obstruction.md)

Dependencies: the general projective/injective identities in Claim 33;
classical idempotent-ideal/TTF theory is comparison, not a prerequisite
for the counterexample.

### 44. The five-element diamond is a solid lattice

Status: proved/agent (elementary general lemma; basic realization is a
direct corollary of Ringel 2606.27879v1, Section 5.2; no novelty claim,
independent audit, or owner checking)

Statement: Over any finite-dimensional algebra, let S,T be distinct
simple modules and X,Y nonisomorphic nonsplit extensions of S by T.
For M=X direct-sum Y, its entire solid poset is
{0, X direct-sum 0, 0 direct-sum Y, soc M, M}, ordered as M3.
Thus M3 is realizable over every field, and bidirectional Hom
orthogonality of two summands does not make their solid poset a product.

Evidence:

- [Complete two-extension proof and exact known-result attribution](notes/2026-10-03-152004-m3-solid-lattice-from-two-distinct-extensions.md)

Dependencies: the standard endomorphism invariance of torsion parts;
Ringel Section 5.2 provides prior art for the explicit realization.

### 45. A canonical minimal quotient can fail realization by any module

Status: proved/agent (universal realization refuted, no independent audit or owner check)

Statement: Over every field there is a finite-dimensional monomial algebra A
and a seven-dimensional right brick M for which two torsion classes are
distinct modulo the greatest lattice congruence sigma_M preserving the
actual M-parts, yet give equal parts on every finite module whose evaluation
is constant on sigma_M-classes. No module evaluation has kernel sigma_M.

Evidence:

- [Construction and all-module obstruction](notes/2026-12-31-185339-a-canonical-minimal-torsion-quotient-which-no-module-realizes.md)

Dependencies: Claim 26 and the syntactic-congruence construction of Claim 28.

### 46. Bounded filtration counts characterize tau-tilting finiteness

Status: proved/agent (no independent audit or owner check)

Statement: For a finite-dimensional algebra A over any field the supremum m
of the actual brick chain filtration counts over finite modules equals the
number of maximal chains of tors A, with infinite values identified. It is
finite exactly when A is tau-tilting finite. For finite m and n≥3 simple
types, (n−2)|tors A|≤2m−4.

Evidence:

- [Flag comparison, branching bound and rank-two reduction](notes/2026-12-31-185527-uniformly-bounded-filtration-counts-characterize-tau-tilting-finiteness.md)

Dependencies: Adachi–Iyama–Reiten and Demonet–Iyama–Jasso via DIRRT §4,
brick-semibrick-bicompact Claims 1 and 9.

### 47. An approximation criterion for intrinsic solid lattices

Status: proved/agent (no independent audit or owner check)

Statement: For a finite right module M over any finite-dimensional algebra
and each pair of quotients Y₁,Y₂ of M, take the union C of the torsion
classes T for which every composite X→M→Z vanishes for X in T and Z in
either torsion-free class generated by Y₁ or Y₂. Then Sol(M) is a lattice
iff for every pair there is a map H→M with H in C through which every
map from an object of C to M factors. For solid V₁,V₂ and Yᵢ=M/Vᵢ
its image is the intrinsic meet. The dual construction gives the join.

Evidence:

- [Approximation, test by maps inside M and both benchmark mechanisms](notes/2026-12-31-190018-an-approximation-criterion-for-the-lattice-of-solid-parts.md)

Dependencies: fixed-module torsion parts and their finiteness in Claim 1.
