# Durable claims: large-torsion-fibers

### 1. Fiber intervals, definable preabelian cores, and elementary duality

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over any field `k`, and let `t in tors(mod A)` have paired torsion-free class `f = t^{perp_0} cap mod A` and dual torsion class `t^* = D(f) in tors(mod A^{op})`. Then `Fib(t) = { T in Tors(Mod A) : T cap mod A = t }` is the complete interval `[U(t), V(t)]` where `U(t) = lim-> t` is its unique finite-type member and `V(t) = {}^{perp_0} f` is its unique definable member. Its core `D(t) = U(t)^{perp_0} cap V(t)` is a definable, extension-closed, complete and cocomplete preabelian subcategory with `D(t) cap mod A = 0`, admitting both a projective generator `H = S/uS` and an injective cogenerator `J = v(C_U)` for the inheritance exact structure. Under Herzog--Krause--Prest elementary duality, `(U(t)^{perp_0})^d = V(t^*)`, `V(t)^d = U(t^*)^{perp_0}`, and `D(t)^d = D(t^*)`, giving `O(Zg(D(t))) ~= O(Zg(D(t^*)))` (isomorphism of Ziegler open-set lattices / soberifications), `pp^1(D(t)) ~= pp^1(D(t^*))^{op}`, and `KG(D(t)) = KG(D(t^*))`.

Evidence:

- `notes/2026-11-25-000722-fiber-cores-elementary-duality-and-e-finiteness.md`
- `notes/2026-11-25-074130-mathematical-audit.md`
- `notes/2026-11-25-074446-audit-corrections-and-euclidean-reduction.md`

Dependencies: none

### 2. Cardinality, ordinal-chain, and symmetric pure-semisimplicity criteria for fibers

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over any field `k` and `t in tors(mod A)`. Then: (1) `|Fib(t)| = 1` iff `D(t) = 0` iff `t` is functorially finite; (2) `|Fib(t)| = 2` iff `D(t) != 0` and `Hom_A(X, Y) != 0` for all nonzero `X, Y in D(t)`; (3) every `T in Fib(t)` is singly generated iff `Ord` does not embed into `Fib(t)`, and singly cogenerated iff `Ord^{op}` does not embed into `Fib(t)`; (4) both `D(t)` and `D(t^*)` are pure-semisimple iff `pp^1(D(t))` has finite length iff `D(t) = Add(G_1 (+) ... (+) G_r)` for finitely many indecomposable endofinite modules `G_i` (forcing `|Fib(t)|, |Fib(t^*)| <= 2^r`); and (5) every infinite-dimensional brick `B in Mod A` belongs to `D(t_B)` for `t_B = {}^{perp_0} B cap mod A`.

Evidence:

- `notes/2026-11-25-000722-fiber-cores-elementary-duality-and-e-finiteness.md`

Dependencies: `large-torsion-fibers:1`, `lpac-implications:34`

### 3. All-field fiber-core characterization of E-finiteness

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over an arbitrary field `k`. The following are equivalent: (1) `A` is E-finite; (2) for every `t in tors(mod A)`, `D(t)` contains no nonzero endofinite module; (3) for every `t in tors(mod A)`, `D(t)` contains no nonzero Sigma-pure-injective module; and (4) for every `t in tors(mod A)`, `D(t)` contains no nonzero pure-injective module whose pp-subgroup lattice has no dense chain. In particular, for an E-finite algebra, every non-functorially finite `t in tors(mod A)` has non-pure-semisimple `D(t)` with `KG(D(t)) = infinity`.

Evidence:

- `notes/2026-11-25-000722-fiber-cores-elementary-duality-and-e-finiteness.md`

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:2`, `brick-semibrick-bicompact:9`, `brick-semibrick-bicompact:10`

### 4. Finite coherent axiomatizability of fiber cores characterizes bicompactness

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field. For a torsion pair (t,f) in mod A,
bicompactness, functorial finiteness, D(t) = 0, finite coherent axiomatizability
of D(t), and quasi-compactness of the complement of Zg(D(t)) in Zg(A) are
equivalent. Zg(D(t)) has empty interior, so is open only for D(t) = 0.

Evidence:

- `notes/2026-11-25-000722-fiber-cores-elementary-duality-and-e-finiteness.md`
- `notes/2026-11-25-074130-mathematical-audit.md`
- `notes/2026-11-25-074446-audit-corrections-and-euclidean-reduction.md`
- [Artin-algebra proof of Asai](../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md) (Lean-verified and audited in `asai-bicompact-formalization`, Palomar `ga1w29npc4wu` verifying; not owner-checked) and [earlier field proof](../asai-bicompact/notes/2026-12-14-110529-asai-bicompactness-over-every-field.md).

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:2`, `asai-bicompact:1`, `asai-bicompact:2`

### 5. All-characteristic lacunary embedding into torsion-free DVR modules

Status: proved/agent

Statement: Over any field `k` of arbitrary characteristic, let `R = k[t]_{(t)}`. There exist explicit rank-two pure `R`-submodules `M_alpha, M_beta subset k[[t]]` with `End_R(M_alpha) = End_R(M_beta) = R`, `Hom_R(M_alpha, M_beta) = Hom_R(M_beta, M_alpha) = 0`, and `K xi (+) K eta subset Ext^1_R(M_alpha, M_beta)`, yielding an exact `k`-linear functor `Psi : Mod k[z] -> Mod_tf(R)` with `Psi(X) = 0 <=> X = 0` and `Hom_{k[z]}(X, Y) = 0 => Hom_R(Psi(X), Psi(Y)) = 0`.

Evidence:

- `notes/2026-11-25-000722-kronecker-euclidean-and-wild-preinjective-fibers.md`
- `notes/2026-11-25-074130-mathematical-audit.md`
- `notes/2026-11-25-074446-audit-corrections-and-euclidean-reduction.md`

Dependencies: none

### 6. Complete fiber classification for Kronecker and Euclidean quivers

Status: proved/agent

Statement: Let `Q` be a connected acyclic Euclidean quiver (including the two-arrow Kronecker quiver `K`) over an algebraically closed field `k` of arbitrary characteristic, with regular subcategory `R`. Every `t in tors(mod kQ)` falls into one of three regimes: (1) `t` functorially finite (`|Fib(t)| = 1`); (2) `t` non-functorially finite with `t cap R` finite (`D(t)` pure-semisimple, `|Fib(t)| = 2^{|k|} + 1`, every member singly generated and singly cogenerated in ZFC; for `K`, solely `t = I`, with `V(I) = Gen(G)` completely join-irreducible in `Tors(Mod K)`); or (3) `t` non-functorially finite with `t cap R` infinite (including infinite proper sub-tube torsion classes; `Fib(t)` embeds `P(kappa)` via singly generated classes and `Ord^{op}` in ZFC, and single generation of all `T in Fib(t)` is equivalent to full VP).

Evidence:

- `notes/2026-11-25-000722-kronecker-euclidean-and-wild-preinjective-fibers.md`
- `notes/2026-11-25-074130-mathematical-audit.md`
- `notes/2026-11-25-074446-audit-corrections-and-euclidean-reduction.md`
- `notes/2026-11-25-075152-reaudit-of-the-euclidean-reduction.md`

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:5`, `lpac-implications:32`, `lpac-implications:33`, `lpac-implications:34`

### 7. Wild preinjective obstruction to generic-brick realization (ENO-021)

Status: proved/agent

Statement: For every `m`-arrow Kronecker algebra `K_m` (`m >= 3`) over any field `k`, the preinjective torsion class `I in tors(mod K_m)` is join-irreducible and not completely join-irreducible, yet neither `D(I)` nor `D(I union R)` contains any nonzero endofinite, Sigma-pure-injective, or scattered-pp pure-injective module (`KG = infinity`). In particular, no generic brick `G in Mod K_m` satisfies `{}^{perp_0} G cap mod K_m = I` or `I union R`.

Evidence:

- `notes/2026-11-25-000722-kronecker-euclidean-and-wild-preinjective-fibers.md`
- `notes/2026-11-25-074130-mathematical-audit.md`
- `notes/2026-11-25-074446-audit-corrections-and-euclidean-reduction.md`

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:2`

### 8. Wild-brick fiber explosion at stability walls

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over an algebraically closed field `k` and `theta` a real stability weight. If the `theta`-semistable category `W_theta` contains a `theta`-stable brick `B` with `dim_k Ext^1_A(B, B) >= 2` and `Ext^2_A(B, B) = 0`, then `Fib(T_theta)` embeds `P(kappa)` (via singly generated classes) and `Ord^{op}` in ZFC, and single generation of all `T in Fib(T_theta)` is equivalent to full VP.

Evidence:

- `notes/2026-11-25-000722-kronecker-euclidean-and-wild-preinjective-fibers.md`

Dependencies: `large-torsion-fibers:1`, `lpac-implications:34`

### 9. Bounded finite tests and specializations at a fixed torsion pair

Status: proved/agent

Statement: Let A be a basic finite-dimensional algebra over an algebraically closed field k and (t,f) a torsion pair in mod A. The supremum over T in t and F in f of the least dimension of a nonzero finite X with Hom(T,X)=0=Hom(X,F) equals the least dimension of a nonzero member of D(t) over a commuting extension field of k, allowing infinity. If this number is finite, a family of bricks in the minimum dimension gives |k| pairwise Hom-orthogonal objects of D(t) by specialization. The power set of k order-embeds both in Fib(t) by singly generated torsion classes and in the small torsion classes whose cores contain the same generic module. E-infinitude is equivalent to finiteness of this number for some t.

Evidence:

- `notes/2026-11-28-113539-bounded-finite-tests-and-specializations-in-a-torsion-fiber.md`

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:2`, `brick-semibrick-bicompact:12`

### 10. Torsion fibers and coefficient fields at every wild Kronecker slope

Status: proved/agent

Statement: Let k be algebraically closed and let t_s be the strict numerical torsion class of the m-arrow Kronecker quiver for the weight (s,−1), m ≥ 3. Outside the closed interval between the roots of s²−ms+1 the fiber is a singleton. Throughout that interval its strict interior contains a copy of the power set of every set by singly generated members, it contains a descending ordinal-indexed proper class in ZFC, and single generation of all members is equivalent to full VP. At the two endpoints these fiber conclusions hold over every field and there are no nonzero endofinite core members. At an interior slope there is an endofinite brick. The bound of Claim 9 is p+q at an interior rational s=q/p in lowest terms and infinity otherwise. At every irrational slope in the closed interval every individual finite Hom test has a finite brick witness.

Evidence:

- `notes/2026-11-28-113747-torsion-fibers-at-every-numerical-slope-of-a-wild-kronecker-quiver.md`

Dependencies: `large-torsion-fibers:2`, `large-torsion-fibers:7`, `large-torsion-fibers:8`, `large-torsion-fibers:9`, `brick-semibrick-bicompact:81`, `lpac-implications:34`

### 11. Projective support and the cost of lowering transcendence degree

Status: proved/agent

Statement: For the m-arrow Kronecker quiver over algebraically closed k, the loci of generic (1,1) modules belonging to a fixed torsion-pair core are exactly the generalization-closed subsets of the nonclosed points of projective (m−1)-space. For a positive-dimensional irreducible subvariety X, let t_X be the finite left Hom perpendicular of its generic module. If a nonzero member of D(t_X) has sink rank q over a commuting field of transcendence degree r, then q+r ≥ 1+dim X. When X is the whole projective space, the minimum total rank at each 1≤r≤m−1 is m−r+1, attained by a brick over a purely transcendental endomorphism field.

Evidence:

- `notes/2026-11-28-114518-projective-support-and-the-cost-of-fewer-parameters-in-a-torsion-core.md`

Dependencies: `large-torsion-fibers:9`

### 12. Local character of the profinite torsion lattice

Status: proved/agent

Statement: For a basic finite-dimensional algebra over algebraically closed k, fix d and restrict small torsion classes to all modules of dimension ≤d. At a pair t this restriction is locally constant in the finite-observation topology exactly when μ(t)>d. Otherwise every neighborhood has 2^{|k|} distinct such restrictions and contains a nonempty clopen subset with the same generic module in all its cores and with μ constantly μ(t). The local character is |k| when μ(t) is finite, and at most countable otherwise. Over uncountable k, E-finiteness is equivalent to first countability and to metrizability of the profinite torsion lattice.

Evidence:

- `notes/2026-11-28-120555-local-character-of-a-torsion-pair-and-bounded-brick-tests.md`

Dependencies: `large-torsion-fibers:9`, `ringel-brick-chain-filtrations:26`

### 13. Moving a torsion cut while preserving finite observations

Status: proved/agent

Statement: For a basic complex algebra and Hom(P,F)=0, the interval N=[tors(P),{}^⊥F] is finite exactly when P^⊥∩{}^⊥F contains finitely many bricks. The first total dimension with infinitely many such bricks equals min_{s∈N} μ(s), allowing infinity. A finite minimum gives a clopen subinterval with the same minimum-dimensional module in every core and a closed retract homeomorphic to {0,1}^ℂ. For hereditary, radical-square-zero and special biserial algebras every infinite N contains such a subinterval, and one can obtain a common core module over ℂ(t). The set of nonisolated pairs is then perfect whenever nonempty.

Evidence:

- `notes/2026-11-28-165512-changing-a-torsion-cut-while-preserving-finite-observations.md`

Dependencies: `large-torsion-fibers:9`, `large-torsion-fibers:12`, `brick-semibrick-bicompact:82`, Asai–Pfeifer wide-interval reduction.

### 14. Function fields of curves from the minimum rank in a torsion core

Status: proved/agent

Statement: For every smooth integral projective complex curve C of positive genus, a three-vertex algebra has a nonempty clopen interval of cuts on which the least right rank of a nonzero core module over any proper scalar division ring D containing ℂ centrally is three if ℂ(C) embeds in D over ℂ, and four otherwise. Rank-three bimodule bricks are classified by the embeddings up to conjugacy, with endomorphism rings their centralizers. In genus at least two the commutative coefficient fields attaining three determine C. The fixed Weyl division ring gives continuum many orthogonal rank-three bricks there for every elliptic C.

Evidence:

- `notes/2026-11-28-171617-plane-curve-function-fields-as-minimum-rank-coefficients.md`
- `notes/2026-11-28-172443-curve-bricks-over-division-rings-and-commuting-differential-operators.md`

Dependencies: `large-torsion-fibers:13`, `brick-semibrick-bicompact:77`; Beauville for plane-curve determinants, Mironov and Mironov–Zheglov for the Weyl-algebra applications.

### 15. Gonality and the minimum coefficient rank

Status: proved/agent

Statement: For any complex finite-dimensional algebra and fixed smooth integral projective base curve B, the least ℂ(B)-rank in a core after prescribed compatible finite observations equals min e·deg(Y→B) over families of absolutely brick modules of dimension e on smooth parameter curves Y passing the tests, with zero Hom between independent general members. At a fixed cut require its core to contain the generic module. For the intervals of Claim 14, the least rank of a brick over ℂ(t) with three-dimensional geometric summands is 3 gon(C), while the unrestricted minimum is four.

Evidence:

- `notes/2026-11-28-172755-gonality-and-the-rank-of-a-torsion-core-over-a-curve.md`

Dependencies: `large-torsion-fibers:13–14`, `brick-semibrick-bicompact:76`; Tsen's theorem.

### 16. A set-sized fiber without pure-semisimplicity

Status: proved/agent

Statement: Over any field, tensoring with a finite-dimensional local k-algebra with residue field k preserves the full restriction map up to order isomorphism. Tensoring with k[x,y]/(x,y)² makes every nonzero core fail pure-semisimplicity. For the preinjective class of the Kronecker algebra over algebraically closed k this gives a set-sized fiber with a core containing a non-pure-injective module.

Evidence:

- `notes/2026-12-31-182455-a-set-sized-torsion-fiber-with-a-non-pure-injective-core-module.md`

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:6`

### 17. Finite pp length forces a singleton

Status: proved/agent

Statement: Over every field a core has finite pp¹ length iff it is zero. Equivalently both the core and its elementary dual are pure-semisimple exactly at singleton fibers. No nonzero core is Add of finitely many endofinite modules.

Evidence:

- `notes/2026-12-31-183827-no-nonzero-torsion-core-has-finite-pp-length.md`

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:2`, `large-torsion-fibers:3`

### 18. Wide cores and two-element fibers

Status: proved/agent

Statement: Over every field a nonzero wide core contains a semibrick of size 2^ℵ₀ and its fiber contains a copy of the corresponding power set. A two-element fiber would have a brickless core, hence no nonzero endofinite, Σ-pure-injective or scattered-pp pure-injective module.

Evidence:

- `notes/2026-12-31-184503-wide-cores-and-the-obstruction-at-two-lifts.md`

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:2`, `large-torsion-fibers:3`, `large-torsion-fibers:17`, `brick-semibrick-bicompact:116`

### 19. Geometric tests over all fields

Status: proved/agent

Statement: Over every field the minimum rank of a nonzero core object over a commuting extension equals the supremum of the minimum witness dimensions for finite Hom tests after scalar extension to an algebraic closure. A finite minimum gives max(ℵ₀,|k|) pairwise Hom-orthogonal objects and a power set of lifts on that index set. Every finite fiber has both finite-module classes countably generated on their respective sides.

Evidence:

- `notes/2026-12-31-184726-geometric-finite-tests-and-specialization-over-arbitrary-fields.md`

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:9`

### 20. Finite Hom tests detecting zero

Status: proved/agent

Statement: For finite modules B,F over any finite-dimensional algebra, Hom(B,−) and Hom(−,F) jointly detect zero on all modules iff for some fixed m,n the m-fold iteration of intersection of kernels into F lies in the nth stage of the B-trace filtration on every module. In that case dimₖ M ≤ c (dimₖ Hom(B,M)+dimₖ Hom(M,F)) for a constant c and every finite M.

Evidence:

- `notes/2026-12-31-210020-maximal-incoming-tests-and-negative-labels.md`

Dependencies: none

### 21. Maximal incoming tests at a countable fiber

Status: proved/agent

Statement: Suppose D(t)≠0. Choose s⊇t maximal with D=s^⊥∩V(t) nonzero. Such s exist. The nonzero finite N∈s^⊥ with every proper quotient in s have unbounded dimension. If each such E embeds in such an N killing restrictions into any prescribed finite F∈f, countability of Fib(t) forces a generic brick in D and the fiber cannot have size two. If this embedding property fails, some fixed W∈s∩f satisfies dimₖ Hom(N,W) ≥ c dimₖ N for c>0 and every sufficiently large such N.

Evidence:

- `notes/2026-12-31-210020-maximal-incoming-tests-and-negative-labels.md`

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:18`, `large-torsion-fibers:19`, `large-torsion-fibers:20`, `brick-semibrick-bicompact:102`, `brick-semibrick-bicompact:105`, `brick-semibrick-bicompact:106`

### 22. Algebraicity forced by sublinear Hom growth

Status: proved/agent

Statement: With s,D,N as in Claim 21 assume dimₖ Hom(N,W)=o(dimₖ N) for each W∈s∩f. This holds if s=t. If Fib(t) is countable then D contains a generic brick whose endomorphism ring Δ is an infinite-dimensional finitely generated algebraic division k-algebra with degrees bounded on each finite-dimensional k-subspace. For s=t the same degree condition holds in every matrix ring over Δ. Thus under the growth hypothesis Fib(t) is uncountable over algebraically closed fields, real closed fields and algebraic extensions of finite fields.

Evidence:

- `notes/2026-12-31-210020-maximal-incoming-tests-and-negative-labels.md`

Dependencies: `large-torsion-fibers:19`, `large-torsion-fibers:21`

### 23. Finite submodules at a brickless core

Status: proved/agent

Statement: Suppose D(t) is nonzero and brickless. No nonzero X∈D(t) has X/E∈Gen t for a finite E. Among nonzero N∈f embedding in some core object and having all proper quotients in t, every N embeds into a maximal one. For this set Σ of maximal types every core embedding of a member has core cokernel. There is a nonzero core object in Σ^⊥. At a two-element fiber every nonzero core object admits a nonzero core quotient in Σ^⊥ with kernel transfinitely filtered by Σ.

Evidence:

- `notes/2026-12-31-210206-finite-submodules-at-a-brickless-core.md`

Dependencies: `large-torsion-fibers:1`, `large-torsion-fibers:2`, `large-torsion-fibers:18`, `brick-semibrick-bicompact:102`, `brick-semibrick-bicompact:105`
