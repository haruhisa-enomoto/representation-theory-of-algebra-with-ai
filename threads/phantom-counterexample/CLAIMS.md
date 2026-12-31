# Durable claims: phantom-based counterexamples

This is the present-facing prerequisite catalog. It records the strongest
current results that a newcomer should know before new work. KLS- and
Krah-derived closures keep only their stated constructional scope; none
closes a named conjecture for unrelated constructions. Proofs, censuses,
witnesses, and route history are in the linked notes and results. The
former inline identifiers `P1`--`P63` are resolved in the
[catalog-creation crosswalk](notes/2026-10-07-075547-claim-catalog-creation.md).

Throughout, `A` is the exact Kong--Liu--Shen (KLS) algebra with
`D_sg(A) ~=_Morita Perf(P tensor U)`, `P` is Krah's universal phantom in the
blowup `X` of `P^2` at ten general points, `U=C[t,t^{-1}]` with `|t|=1`, and
`Gamma` is the 13-simple Krah tilting algebra of `X`.

## The exact KLS algebra

### 1. Tensor-stable additive invisibility

Status: proved/agent

Statement: For every additive Morita invariant `E` of small complex dg
categories, `E(D_sg(A))=0`, although `D_sg(A)!=0`.

Evidence:

- [Additive-invisibility note](notes/2026-08-04-205859-additive-invisibility-and-k-regularity.md#1-the-tensor-stable-phantom-lemma)

Dependencies: none

### 2. Spectrum-level Cartan equivalence

Status: proved/agent

Statement: For the KLS algebra, nonconnective `K(A) -> G(A)` is an
equivalence of spectra although `gldim(A)=infinity`.

Evidence:

- [Additive-invisibility note](notes/2026-08-04-205859-additive-invisibility-and-k-regularity.md#2-spectrum-level-cartan-equivalence)

Dependencies: 1

### 3. Radical and polynomial invisibility

Status: proved/agent

Statement: For the 26-simple basic representative `B` of the KLS algebra,
`B -> B/rad ~= C^26` is a mixed-complex quasi-isomorphism and a
`K_n`-isomorphism for every `n>=0`; moreover `B` is `K_n`-regular for every
`n>=0`.

Evidence:

- [Additive-invisibility note](notes/2026-08-04-205859-additive-invisibility-and-k-regularity.md#3-the-radical-quotient-and-polynomial-k-regularity)

Dependencies: 1; `tau-hochschild:6`

### 4. Finitistic and rigidity theorem for the KLS algebra

Status: proved/agent

Statement: Both little finitistic dimensions of the KLS algebra are finite,
the algebra is nonselfinjective, and its nonzero singularity category has no
nonzero presilting object. Consequently the KLS algebra satisfies the
finitistic dimension, Gorenstein symmetry, Nakayama, Auslander--Reiten,
generalized Nakayama (GPC), and first Tachikawa (TC1) conjectures.

Evidence:

- [Fold-endomorphism audit](notes/2026-08-05-000812-fold-endomorphism-finitistic-and-rigidity-audit.md)

Dependencies: none

### 5. Injective generation and big finitistic dimension

Status: proved/agent

Statement: For the KLS algebra `A`, injectives generate `D(Mod-A)` and
`D(Mod-A^op)`, and both big finitistic dimensions are finite.

Evidence:

- [Injective-generation audit](notes/2026-08-05-040458-kls-injective-generation-and-big-finitistic-dimension.md)

Dependencies: none

### 6. Exact eventual bimodule period and FAC

Status: proved/agent

Statement: The diagonal bimodule of the KLS algebra is `(r,2)`-eventually
periodic for a finite bimodule periodic dimension `r`, with exact eventual
period two. On both module sides every finite Ext pair is two-periodic above
`r`; hence `gAb`, `flAb`, `frAb`, big finitistic dimension, delooping level,
and derived delooping level are all at most `r`. In particular the KLS
algebra satisfies lFAC, rFAC, and DDLC.

Evidence:

- [Eventual-periodicity and FAC note](notes/2026-08-05-060157-kls-eventual-bimodule-periodicity-and-fac.md)

Dependencies: none

### 7. Singular Hochschild cohomology of the KLS algebra

Status: proved/agent

Statement: `dim HH_sg^n(A)=dim HH^n(D_sg(A))=1732` for every `n in Z`, and
Keller's singular-Hochschild conjecture holds for `A` at the graded-algebra
level. Its first unresolved test is whether the canonical preimages of the
Laurent Euler class and `t^2` have singular bracket `2t^2`.

Evidence:

- [Singular-Hochschild reduction](notes/2026-08-05-011729-singular-hochschild-cohomology-and-brace-boundary.md)

Dependencies: none

### 8. Selfinjective realization and trace obstructions

Status: proved/agent

Statement: The nonzero one-periodic KLS singularity category, whose
triangulated `K_0` is zero, is not the stable module category of any
finite-dimensional selfinjective algebra; the proper unperiodized Krah
phantom is not such a whole stable category either. Every current
finite-period generator-fold algebra is nonselfinjective, and every connected
nonsemisimple symmetric stable category has nonzero singular `HH_0` and
`HH_1`.

Evidence:

- [Selfinjective-realization audit](notes/2026-08-05-014231-selfinjective-realization-and-trace-obstructions.md)

Dependencies: none

### 9. Marked KLS enlargement: local quotient and canonical periodic object

Status: proved/agent

Statement: For the first marked KLS enlargement `A'` with local dg quotient
`Q`, `i^!(DA')=DQ`, and Laurent localization gives a nonzero
`W in (DQ)^perp`. On the ordinary side the `W`-local perpendicular is
`(DA' tensor_(A')^L W)^perp`, and for the canonical `W` one has
`RHom_(A')(DA',W)!=0`, so `W` is not an Injectives Generate witness. No
nonzero `W`-local object is bounded below. Whether injectives generate for
`A'` remains open.

Evidence:

- [Marked localization boundary](notes/2026-08-05-042440-marked-injective-generation-localization-boundary.md)
- [Costalk and gluing obstruction](notes/2026-08-05-051017-marked-relative-dualizing-costalk-obstruction.md)
- [Marked periodic-object theorem](notes/2026-08-05-080311-marked-periodic-object-is-not-an-injective-generation-witness.md)

Dependencies: 5

### 10. Krah--Kalck answers the presilting Rank Question

Status: proved/agent

Statement: There is a 13-simple finite-dimensional complex algebra `Gamma`
of finite global dimension and a basic presilting `S in K^b(proj Gamma)`
with `|S|=|Gamma|=13` which is not silting. This is an immediate
cross-identification of Krah's and Kalck's published construction, not a
new counterexample.

Evidence:

- [Rank-Question note](notes/2026-08-04-220418-krah-kalck-rank-question.md)

Dependencies: none

## Extension Conjecture

### 11. Exact folded-corner compiler

Status: proved/agent

Statement: Let `F_i=i^*O(E_i)` be Mattoo's projected exceptional line bundle
and `A_i=End_Lambda(M_0 direct-sum Fold(F_i))` the KLS generator algebra with
the fold of `F_i` appended. The ordinary quotient at the `F_i` vertex is the
finite local total self-Ext algebra of `F_i`; its vertex simple `S_i` has at
least 21 first self-extensions and is unprotected in Armenta's sense. The
derived quotient is
`Q_i ~= tau_{<=0}(RHom(F_i,F_i) tensor C[t,t^{-1}])`, and
`RHom_{A_i}(S_i,S_i)=Q_i^!`.

Evidence:

- [Extension-frontier note](notes/2026-08-04-231438-extension-categorical-pattern-and-realization-boundary.md#5-the-exact-folded-corner-compiler)

Dependencies: none

### 12. One-periodic Extension obstruction

Status: proved/agent

Statement: The vertex simple `S_i` of Claim 11 has nonzero self-extensions
in infinitely many positive degrees. Thus the one-periodic folded-corner
compiler satisfies the Extension Conjecture.

Evidence:

- [One-periodic obstruction](notes/2026-08-05-000617-one-periodic-extension-obstruction.md)

Dependencies: 11

### 13. Even-period compiler and low-amplitude bar obstruction

Status: proved/agent

Statement: `Gamma tensor I_2`, with `I_2` the radical-square-zero two-cycle,
realizes the `[2]` orbit by an ordinary finite-dimensional
Iwanaga--Gorenstein algebra. Folding Mattoo's projected skyscraper gives a
vertex simple with at least 92 loops whose self-Ext is nonzero in every
positive degree. More generally, for an input supported in self-Ext degrees
`0,...,4`, every pure period-`p` fold with `p>=2` either has no loop or has
an infinite self-Ext tail.

Evidence:

- [Even-period obstruction](notes/2026-08-05-004327-even-period-compiler-and-low-amplitude-bar-obstruction.md)

Dependencies: none

### 14. Marked-corner smoothness and Koszul-dual boundary

Status: proved/agent

Statement: For `R_i=RHom_P(F_i,F_i)`, `R_i` is proper and augmented but not
homologically smooth, and `R_i^!` has infinite-dimensional total cohomology.
The full generator algebra of `P` is smooth and proper but has no nonzero
semisimple augmentation.

Evidence:

- [Marked-corner boundary](notes/2026-08-05-032017-extension-marked-corner-smoothness-boundary.md)

Dependencies: none

### 15. Golod--Shafarevich formal-hull gate and the projected exceptional line bundles

Status: proved/agent

Statement: If `E` is a proper positive augmented minimal `A_infinity`
algebra and `H^0(E^!)` is finite-dimensional, then
`dim E^2>(dim E^1)^2/4`. Each `F_i=i^*O(E_i)` has no negative self-Homs and
exact self-Ext dimensions `(1,254,1735,1482)` in degrees `0,...,3`, so it
has the bounded categorical Extension pattern; but `1735<254^2/4`, so
`H^0(RHom_P(F_i,F_i)^!)` is infinite-dimensional and `F_i` cannot be
realized as an ordinary-simple Extension counterexample.

Evidence:

- [Extension-frontier note](notes/2026-08-04-231438-extension-categorical-pattern-and-realization-boundary.md)
- [Formal-hull obstruction](notes/2026-08-05-034135-formal-hull-golod-shafarevich-obstruction.md)

Dependencies: none

### 16. Complete explicit-object Extension closure

Status: proved/agent; finite rank subclaim verified-computationally

Statement: The remaining summands `i^*O(F)` and `i^*O(2F)` of Mattoo's
explicit strong generator have exact self-Ext vectors
`(1,10,216,387,180)` and `(1,55,1296,2322,1080)` but retain a
ten-dimensional unobstructed Picard family, hence have infinite formal hull.
Together with Claim 15 and Mattoo's deformation results, every object in
Mattoo's published explicit list is excluded as an unperiodized Extension
candidate, even as a vertex of a positive multi-object formal-hull
realization.

Evidence:

- [Explicit-candidate closure](notes/2026-08-05-040345-mattoo-extension-candidate-closure.md)
- [Fat-point rank record](../../results/phantom-counterexample/fat-point-jet-ranks.md)

Dependencies: 15

### 17. All `(-1)`-curve formal hulls are infinite

Status: proved/agent; finite degree subclaim verified-computationally

Statement: For every geometric `(-1)`-curve `C` on the ten-point blowup and
every `a in Z`, `G_a=P(j_*O_C(a))` is a nonzero brick with no negative
self-Homs and self-Ext only in degrees `0,...,4`, and
`4 dim Ext^2(G_a,G_a)<(dim Ext^1(G_a,G_a))^2`. Hence its completed
Maurer--Cartan algebra is infinite-dimensional.

Evidence:

- [All-`(-1)`-curve theorem](notes/2026-08-05-055038-all-minus-one-curves-fail-formal-finiteness.md)
- [Finite audit](../../results/phantom-counterexample/minus-one-curve-formal-hulls.md)
- [Original-divisor calculation](notes/2026-08-05-042629-all-exceptional-curve-projections-fail-formal-finiteness.md)

Dependencies: 15

### 18. Rational-curve and thickening formal-hull obstructions

Status: proved/agent

Statement: For every smooth rational curve `C` with `C^2>=-1`,
`P(O_C)~=P(O(-C))[1]` is a nonnegative brick with
`4 dim Ext^2<(dim Ext^1)^2`, so its completed Maurer--Cartan algebra is
infinite. For every `(-1)`-curve `C`, every block line bundle `L`, and every
`m>=2`, `P(L(-mC))` has at least `m(m+1)/2` degree-zero endomorphisms and is
not a brick.

Evidence:

- [Rational-curve and thickening note](notes/2026-08-05-061618-rational-curve-and-thickening-formal-hull-obstructions.md)

Dependencies: 15

### 19. Picard obstruction for relation-dense extension cones

Status: proved/agent

Statement: Let `Q=P(O(F))` and `R=P(O(2F))`. Every nonzero
`alpha in Ext^1(Q,R)` gives a nonnegative brick `E_alpha` of finite
self-Ext amplitude, but `E_alpha~=P(j_*V_alpha)[-1]` for a rank-two bundle
on the fixed integral arithmetic-genus-ten curve `C in |-3F|`, and every
such brick has infinite completed Maurer--Cartan algebra.

Evidence:

- [Extension-cone Picard obstruction](notes/2026-08-05-064604-picard-obstruction-for-extension-cones.md)

Dependencies: 16

### 20. Fourth-syzygy splitting in the Extension funnel

Status: proved/agent

Statement: For right modules over `kQ/(a^2-bc,p^2,cb,cab,abp)`, with
`a:x->x`, `b:x->y`, `c:y->x`, and `p:y->y`,
`Omega^4(S_x) ~= S_x direct-sum (pP_y)^3` and `Omega(pP_y)~=pP_y`. More
generally, the `S_x` summand survives every enlargement in which the
corresponding `ca` kernel vector remains socle and nonradical in the fourth
syzygy.

Evidence:

- [Fourth-syzygy splitting theorem](notes/2026-08-05-091801-extension-funnel-fourth-syzygy-splitting.md)

Dependencies: none

### 21. Pagoda finite-`H^0` gate and central-slice tail

Status: proved/agent; Pagoda input proved/literature; finite anchors
verified-computationally

Statement: Booth's Pagoda NCCR has a vertex simple with self-Ext Hilbert
series `1+t+t^2+t^3` and derived quotient `D` with
`H^0(D)=k[xi]/(xi^n)`. For every `n,N>=2` in characteristic not two, its
central slice by `(u,v,y^N)` is finite-dimensional and the same simple
satisfies `dim Ext^(2r)=dim Ext^(2r+1)=(r+1)^2` for every `r>=0`.

Evidence:

- [Pagoda central-slice theorem](notes/2026-08-05-091833-pagoda-finite-h0-central-slice-obstruction.md)
- [Finite anchors](../../results/phantom-counterexample/pagoda-central-slices.json)

Dependencies: none

### 22. Marked-theta and acyclic-unfolding returns

Status: proved/agent

Statement: For every `n,N>=2`, in both minimal nilpotent marked-theta
closures `a^n=bc, ab=bp, pc=ca, p^N=0` with `cb=p^n` or `cb=0`, the marked
simple has infinitely many nonzero self-extensions: the first has an
alternating minimal resolution and the second splits `S_x` from
`Omega^6(S_x)`. Replacing the auxiliary loop by the zero-pairing acyclic
`A_2` chain also fails for every nonzero bridge coefficient: the balanced
case has a three-matrix periodic resolution and the unbalanced case splits
`S_x` from `Omega^3(S_x)`.

Evidence:

- [Return theorems](notes/2026-08-05-101740-marked-theta-and-acyclic-return-theorems.md)

Dependencies: none

### 23. Drift-corner swallowing and coherent funnel closures

Status: swallowing lemma and coherence dichotomy proved/agent; stratum
outcomes verified-computationally

Statement: Over the quantum exterior corner `L_q` with `e_yAe_x` of full
width, `ann(u-lambda v)=(u+q lambda v)A`, so
`Z_lambda=P_y/(u-lambda v)A` satisfies `Omega(Z_lambda)~=Z_{-q lambda}`
with pure-`S_y` syzygy tops forever; any such algebra whose marked simple
has a syzygy in `add{Z_lambda}` is an Extension counterexample. The coherent
single-bridge funnel `A(t)` fails for every `t in GF(1009)^*`, and the
one-sided noncentral Pagoda slices `B(n,N)=Lambda/(bs,ta,l^N,m^N)` and the
`(bs,at)` variant fail by Betti growth for
`(n,N) in {(2,2),(2,3),(2,4),(3,4)}`.

Evidence:

- [Swallowing and closure note](notes/2026-08-05-122302-drift-corner-swallowing-and-funnel-closures.md)
- [Verification manifest](../../results/phantom-counterexample/drift-funnel-closures.json)

Dependencies: none

### 24. Parity obstruction and odd-`P_x` design closures

Status: parity lemma proved/agent; family closures verified-computationally

Statement: If every indecomposable projective has even dimension, every
syzygy of the one-dimensional `S_x` has odd dimension, so it never lands in
the even-dimensional pure-`y` category
`add{Z_lambda, uA, vA, P_y/uvA, P_y}`. The parity-fixed sparse-odd family
(`bu=bvc=0`, `dim P_x=5`) and twin two-bridge family
(`b1u=b2v=b1vc=b2uc=0`, `dim P_x=7`) both fail by Betti growth on the
closed strata recorded in the evidence.

Evidence:

- [Parity and odd-design note](notes/2026-08-05-132009-parity-obstruction-and-odd-corner-designs.md)
- [Verification manifest](../../results/phantom-counterexample/parity-and-odd-designs.json)

Dependencies: 23

### 25. Three-vertex routing and sink absorption

Status: diamond forcings and sink-absorption lemma proved/agent; coupled-sink
`t`-line verified-computationally; mirror, twisted, scatter, and split-sink
outcomes verified on exact pilot lists

Statement: Routing the return through a second corner (`x->y->z->x`, `L_q`
at `y`, `L_{q'}` at `z`) forces
`q'=(q-theta phi)/(1-theta phi q)`, `da=(tau1+tau2)d`,
`cdb=(1+q)uv`, and `dbc=(1+theta)(1+phi)(1+q')st`, with `dim P_x=13`; the
forced transport match makes the marked simple a bounded ladder with Betti
tops constantly `(1,1,0)`. A sink vertex absorbs kills and dissolves the
parity obstruction, but split and coupled sink attachments leave the funnel
core invariant: over all `1008` values of `t`, 1006 are period-four,
`t=1` is a bounded ladder, and `t=q^{-1}` grows.

Evidence:

- [Three-vertex routing note](notes/2026-08-05-134014-three-vertex-routing-and-sink-absorption.md)
- [Verification manifest](../../results/phantom-counterexample/three-vertex-routing.json)

Dependencies: 23, 24

## Serre orbits, GARC, periodicity, and Yamagata

### 26. Standard Periodicity-compiler closure

Status: proved/agent

Statement: No pure finite-period fold, tensor or skew-dual-number
realization, trivial extension, or standard repetitive completion currently
derived from Krah/KLS satisfies the all-simple-periodic antecedent of the
Periodicity Conjecture. The projected-skyscraper fold has exponentially
growing marked-simple self-Ext in every period, and the original exceptional
fold has eventually vanishing marked-simple self-Ext.

Evidence:

- [Periodicity audit](notes/2026-08-05-014330-periodicity-compiler-closure.md)

Dependencies: none

### 27. Extreme hyper-Ext GARC-tail obstruction

Status: proved/agent

Statement: Over `R=T(Gamma)`, every derived object on `X` whose bottom and
top cohomology sheaves both have positive rank has nonzero self-Ext in an
explicit infinite arithmetic progression. This includes each projected
exceptional line bundle, each projected skyscraper, and every object in
Mattoo's two-cohomology family.

Evidence:

- [Extreme-hyper-Ext audit](notes/2026-08-05-015239-extreme-hyperext-and-garc-tail-obstruction.md)

Dependencies: none

### 28. Complete internal phantom GARC-tail obstruction

Status: proved/agent

Statement: For every nonzero `E in P`, its module over the symmetric
trivial extension `T(Gamma)` has nonzero self-extensions in an infinite
arithmetic progression. Thus no internal phantom object gives eventual
self-Ext vanishing through the anti-canonical Happel compiler.

Evidence:

- [Complete GARC-tail obstruction](notes/2026-08-05-031933-complete-phantom-garc-tail-obstruction.md)

Dependencies: 27

### 29. Positive-twist and repetitive-orbit obstructions

Status: proved/agent

Statement: For every ample `L` and nonzero `E in Perf(X)`, every shifted
orbit under `- tensor L` has infinitely many positive self-Ext returns,
while the unshifted orbit is not Hom-finite. On the Krah surface no
admissible automorphism of the standard repetitive category induces this
ample orbit.

Evidence:

- [Positive-twist audit](notes/2026-08-05-023217-positive-twist-and-orbit-realization-obstructions.md)

Dependencies: none

### 30. Twisted-Kronecker GARC compiler and materiality boundary

Status: proved/agent

Statement: A 26-simple twisted trivial extension built from
`Gamma tensor Kronecker` has a nonprojective module with self-Ext dimensions
`(15,106,231,199,60)` in degrees `1,...,5` and zero thereafter, so it
violates numerical GARC and Auslander's Condition. Removing `Gamma` leaves
the known two-vertex Double Nakayama parameter-drift example, so the phantom
is not load-bearing and this is not a new counterexample.

Evidence:

- [Twisted-Kronecker audit](notes/2026-08-05-023217-twisted-kronecker-garc-compiler-and-materiality-boundary.md)

Dependencies: none

### 31. Krah-surface Serre-orbit return bound

Status: proved/agent

Statement: Let `R=T(Gamma)` and let `X_E` be the ungraded Happel lift of an
indecomposable coherent sheaf `E` on the Krah surface. Then the connected
nonselfinjective algebra `End_R(R direct-sum X_E)` has 14 simples and
dominant dimension at most 8. For every line bundle the dominant dimension
is exactly 8.

Evidence:

- [Trivial-extension return bound](notes/2026-08-05-005907-trivial-extension-return-time-bound.md)

Dependencies: none

### 32. Derived Yamagata trace and locality theorem

Status: proved/agent

Statement: Every nonzero-rank perfect complex on the Krah surface has a
forced `Ext_R^7` return after ungraded Happel lifting to `R=T(Gamma)`.
Every exceptional derived object's finite orbit endomorphism algebra is
local. In particular all ambient and internal Krah helices have return time
at most 7.

Evidence:

- [Derived Yamagata obstruction](notes/2026-08-05-044742-derived-yamagata-trace-and-internal-helix-obstructions.md)

Dependencies: none

### 33. Rank-zero cellwise scalar return

Status: proved/agent

Statement: For every nonzero object `Y` of Mattoo's thirteen-line-bundle
exceptional block and every line bundle `M`, scalar action injects `H^1(M)`
into `Ext^1(Y,Y tensor M)`. Hence every object of that block, including all
genuinely derived rank-zero internal helices, has a degree-seven return. The
rank-zero mutation `L_(O(-D_j))(O)` is not a sheaf shift and has exact first
return four.

Evidence:

- [Cellwise scalar-return note](notes/2026-08-05-052843-rankzero-cellwise-scalar-return.md)

Dependencies: 32

### 34. Uniform return for reflected rank-zero mutations

Status: proved/agent

Statement: If a geometric `(-1)`-curve `C` satisfies
`H^*(O(C-2K_X))=0`, then `Z_C=Cone(O(C-2K_X)[-2]->O)` is a genuinely derived
rank-zero exceptional object with exact first ungraded Happel return four,
and its 14-simple Mueller algebra has dominant dimension five. The
acyclicity hypothesis holds for every geometric `(-1)`-curve simultaneously
on a countable very-general Krah locus.

Evidence:

- [Reflected-mutation return theorem](notes/2026-08-05-064712-reflected-minus-one-mutations-return-in-degree-four.md)

Dependencies: none

### 35. Cyclic-cover nonsplit-descent cap

Status: proved/agent

Statement: For every semilinear quiver form of the recorded `Z_r` YamDom
cover, the vertex action is translational. If its translation subgroup is
`n Z_r`, the descended marked module has vanishing self-Ext exactly through
degree `2n-2` and nonzero `Ext^(2n-1)`; the associated Mueller algebra has
`n+1` simples and dominant dimension `2n`.

Evidence:

- [Nonsplit-descent theorem](notes/2026-08-05-091720-cyclic-cover-nonsplit-descent-cap.md)

Dependencies: none

## Boundedness, presilting, and minimal phantom objects

### 36. Derived-twist orbit obstructions for Krah's presilting object

Status: proved/agent

Statement: The basic Krah tilting algebra has finite Picard group, so every
pure automorphism or invertible-bimodule twisted shift restores a positive
identity after a finite power, and standard Nakayama-times-rigid repetitive
folding gives the `O_X` summand of Krah's 13-summand presilting object a
positive self-map. On a very-general Krah surface, for every autoequivalence
of `D^b(X)`, the direct-sum orbit of that object is either not presilting or
not Hom-finite.

Evidence:

- [Twisted-folding audit](notes/2026-08-05-001232-twisted-and-repetitive-folding-obstructions.md)
- [Full derived-twist obstruction](notes/2026-08-05-011201-full-derived-twist-obstruction.md)

Dependencies: none

### 37. Phantom-twisted Boundedness and width obstructions

Status: proved/agent

Statement: A fully rigid basic object with more than 13 summands on the
Krah surface has singular degree-zero Cartan matrix. Fully rigid sums of
shifted line bundles have at most 13 summands; Krah's presilting object has
`Hom(S,S[-2])!=0`; and the natural same-class projection lifts, mutation
triples, tensor powers, and finite-period folds do not yield Enomoto
Boundedness modules. A perfect object of standard width `w` with
`(rank,chi_self)!=(0,0)` returns in the trivial-extension Serre orbit by
degree `2w+8`.

Evidence:

- [Boundedness obstruction](notes/2026-08-05-041804-phantom-twisted-boundedness-obstructions.md)

Dependencies: none

### 38. Wakamatsu compactness and heart obstruction

Status: proved/agent

Statement: Krah's noncompletable presilting object cannot lie in any
transported module heart because of its negative self-Hom. Its large
silting completion is necessarily noncompact and retains that class, while
the ordinary algebra `H^0 RHom(P,P)` has finite global dimension and
discards it. Thus the direct Krah--Kalck route gives no WTC, PIC, MSOC, or
wMSOC counterexample.

Evidence:

- [Wakamatsu obstruction](notes/2026-08-05-042315-wakamatsu-and-large-completion-obstructions.md)

Dependencies: none

### 39. The v2 tilting wall and singular Boundedness near misses

Status: verified-computationally; perfect-summand wall proved/agent

Statement: Over `GF(2)`, the two v2 transport modules form a classical
tilting module over their rank-two host. A 21-dimensional one-socle stretch
adds a projective-injective and preserves their self- and cross-Ext through
degree two but fails in degree three. In the 23-dimensional balanced
rank-three gendo host, `P1 direct-sum P2 direct-sum tau^(-1)S3` is tilting,
and two universal-extension fourth letters pass degree one and fail degree
two.

Evidence:

- [Tilting and near-miss note](notes/2026-08-05-091923-boundedness-tilting-and-completion-near-misses.md)
- [Verification manifest](../../results/phantom-counterexample/boundedness-completion-near-misses.json)

Dependencies: none

### 40. Drift bi-orthogonality and the one-dimensional Boundedness wall

Status: adjacency law proved/agent; host and cubic profiles
verified-computationally; linear-part rigidity proved/agent; all-degree
separation open

Statement: Over the quantum-plane corner,
`Ext^i(Z_lambda,Z_mu)!=0` iff `(-q)^i lambda in {mu,-q mu}`, each nonzero
space being one-dimensional. Any `xi` with
`xi * r-ann(u-lambda v)=0` has linear part proportional to `u-lambda v`, so
every cyclic drift letter over a quantum-plane corner has a one-dimensional
diagonal `Ext^1`. Over the funnel host `A(2)` the letters
`{Z_1,Z_3,Z_9}` have diagonal Ext profile `[1,0,...,0]` and zero cross
profiles in the verified range.

Evidence:

- [Drift orthogonality note](notes/2026-08-05-135704-drift-orthogonality-and-the-one-dimensional-wall.md)
- [Verification manifest](../../results/phantom-counterexample/drift-orthogonality.json)

Dependencies: 23

### 41. Radical-square-zero cliques and the tangent wall

Status: socle-covering reduction and clique computations proved/agent and
verified-computationally; tangent wall proved/agent; branch-counting
inequality open

Statement: Over `kQ/rad^2`, all-degree self-orthogonality reduces to finite
socle-covering combinatorics. Star quivers with a loop at `1` and arrows
`b_i:i->1` carry `(k+1)`-cliques `P_1+N_2+...+N_{k+1}` of pairwise
all-degree orthogonal indecomposables with infinite-projective-dimension
letters `N_i` (verified to depth 12 for `k=1,2,3`), and the next letter is blocked by
`dim Ext^1(I_1,P_1)=k-1`. The diagonal `Ext^1` class of a letter in a
continuous family is its Kodaira--Spencer tangent, so continuous families
never furnish orthogonal letters.

Evidence:

- [Rad-square-zero clique note](notes/2026-08-05-143538-radical-square-zero-cliques-and-the-tangent-wall.md)
- [Verification manifest](../../results/phantom-counterexample/radical-square-zero-cliques.json)

Dependencies: none

### 42. Minimal phantom objects and same-class pairs

Status: proved/agent

Statement: Every nonzero phantom object has total self-Hom dimension at
least two, with equality precisely for one line in degree zero and one
in an odd degree. The specialization to degree −1 is an extra condition.
A single mutation `L_E U` with `chi(E,U)=0` and
`RHom(E,U)!=0` never gives a same-class pair. Same-class pairs `(U,V,f)`
with `End(U+V)` the radical-square-zero two-cycle correspond exactly to
minimal objects `X=fib(f)` with an adapted exceptional partner
(`RHom(X,U)=0`, `RHom(U,X)` one line each in degrees zero and one,
with the connecting product an isomorphism). Class zero excludes every
geometric pencil realization of the minimal self-Hom pattern, and
`thick(X)` is never admissible in a phantom.

Evidence:

- [Phantom extension note](notes/2026-08-05-144458-phantom-extensions-and-the-minimal-phantom-object.md)
- [Minimal-object equivalence note](notes/2026-08-05-145818-minimal-object-equivalence-and-the-class-zero-forcing.md)
- [Degree correction and the product condition](notes/2026-12-31-192912-class-zero-minimal-objects-in-both-signs.md)

Dependencies: 37

### 43. Two-term glue impossibility

Status: proved/agent

Statement: Over every finite-dimensional algebra, no class-zero two-term
complex `P -> P` realizes the minimal self-Hom pattern, in either
normalization.

Evidence:

- [Two-term impossibility note](notes/2026-08-05-150212-two-term-glue-impossibility.md)

Dependencies: 42

### 44. Three-term minimal objects exist exactly in degree +1

Status: existence and negative-sign exclusion proved/agent;
multiplicity-one dichotomy refuted; engine strata verified-computationally

Statement: Over a hereditary algebra no class-zero indecomposable object of
Dᵇ exists. A three-term class-zero minimal object in minimal projective
form must have disjoint outer terms and middle term isomorphic to their
sum. The degree −1 pattern is impossible with any multiplicities.
For every field and every m≥1 the degree +1 pattern occurs over a
split basic algebra of dimension 4(m+1) on m+1 vertices, with outer
terms R₁⊕⋯⊕R_m and Q^m for distinct projective types R_i and Q.
Already m=1 refutes the claimed splitting or extra-endomorphism
dichotomy.

Evidence:

- [Positive sign and multiplicity-one counterexample](notes/2026-12-31-195405-three-term-minimal-objects-in-positive-degree.md)
- [Engine note, hereditary and finite cases](notes/2026-08-05-151110-three-term-minimal-pattern-engine-and-first-strata.md)
- [Verification manifest](../../results/phantom-counterexample/three-term-minimal-patterns.json)
- [Three-term exclusion for degree −1](notes/2026-12-31-192912-class-zero-minimal-objects-in-both-signs.md)

Dependencies: 42, self-orthogonal-pathologies:60.

### 45. Class-zero presilting and the silting bridge

Status: proved/agent

Statement: A class-zero minimal object with nonidentity self-map in
degree −1 is presilting and cannot be a summand of a silting object.
Examples over every field occur in Claim 58. The degree +1 pattern
is never presilting, including after passing to an opposite category
or applying a triangulated duality.

Evidence:

- [Sign correction](notes/2026-12-31-192912-class-zero-minimal-objects-in-both-signs.md)
- [Silting-bridge note, Case A only](notes/2026-08-05-160216-class-zero-presilting-and-the-silting-bridge.md)
- [Status correction](notes/2026-08-06-011503-presilting-completion-status-correction.md)

Dependencies: 42, 44

### 46. Gentle band objects and the gentle exclusion

Status: identification and obstruction layers proved/agent; gentle exclusion
recorded as an agent sketch with exhaustive three-vertex corroboration

Statement: Over a gentle algebra, a simple closed curve with rank-one local
system has self-Homs `k+k[-1]`, and a minimal object exists iff some
gradable simple closed curve has vanishing signed vertex sum. Leveled
quivers and bipartite underlying graphs obstruct such curves. Gentle
exclusion: no class-zero minimal object exists over any gentle algebra.

Evidence:

- [Band-hunt note](notes/2026-08-05-161500-band-objects-and-the-class-zero-band-hunt.md)
- [Kalck cross-check](notes/2026-08-05-164500-phantom-rigidity-and-the-kalck-crosscheck.md)
- [nc manifest](../../results/phantom-counterexample/nc-host-search.json)

Dependencies: 42

### 47. Phantom rigidity

Status: proved/agent

Statement: A phantom contains no silting object, and hence admits no bounded
co-t-structure and no bounded t-structure with length heart.

Evidence:

- [Rigidity note](notes/2026-08-05-164500-phantom-rigidity-and-the-kalck-crosscheck.md)

Dependencies: none

### 48. Minimal objects are class-zero spherelike objects

Status: proved/agent

Statement: `RHom(X,X)` of a minimal object is intrinsically formal, so
`thick(X)` is the Holm--Jorgensen category `T_{+1}` or `T_{-1}`, unique up
to equivalence; a minimal object is exactly a class-zero `(+-1)`-spherelike
perfect complex. The cone of `theta` over a Case-A minimal object is again
indecomposable of class zero with `End=k` and self-Homs in degrees
`{0,-1,2,-3}`.

Evidence:

- [Spherelike note](notes/2026-08-05-171500-theta-cone-tower-and-the-spherelike-identification.md)

Dependencies: 42

### 49. Radical-square-zero exclusion

Status: proved/agent

Statement: Let `B` be a finite-dimensional algebra with `rad^2 B=0` whose
quiver has bipartite underlying graph. Then no indecomposable object of
`K^b(proj B)` has class zero in `K_0`; in particular `B` carries no minimal
object, class-zero presilting complex, or class-zero spherelike object. The
bipartite hypothesis is necessary.

Evidence:

- [Rad-square-zero note](notes/2026-08-05-194500-radical-square-zero-exclusion.md)

Dependencies: 42

### 50. Skew-gentle covering criterion

Status: proved/agent

Statement: A skew-gentle algebra is the `Z/2` skew-group algebra of a gentle
algebra on the branched double cover. A minimal object exists iff the cover
has an essential curve `c` with winding zero, `c` disjoint from `sigma c`
(`lambda^2!=1` if isotopic), zero crossings with branch-through arcs, and
anti-balanced crossings on swapped arc pairs; then
`End^*(Ind X)=k+k[-1]` and its class is zero. The simple circle around two
punctures has nonzero class, and the twice-punctured disk admits no minimal
object.

Evidence:

- [Covering note](notes/2026-08-05-210000-covering-criterion-and-p54-correction.md)
- [Orbifold stratum note](notes/2026-08-05-190000-skew-gentle-orbifold-stratum-opened.md)

Dependencies: 46

### 51. Torus-cover reduction and the bipartite wall

Status: proved/agent

Statement: The covering criterion of Claim 50 reduces to word conditions
over the gentle cover. Bipartite cover graphs never satisfy them; a
non-bipartite cover needs a downstairs odd arc-cycle enclosing one cone
point and an inner boundary. The 4-arc annulus, loop-arc, and 6-arc
triangle-cover hosts admit no minimal object.

Evidence:

- [Torus-cover note](notes/2026-08-05-223000-torus-cover-reduction-and-bipartite-wall.md)

Dependencies: 50

### 52. Skew-group band hunt: the sigma-intersection wall

Status: closed strata verified-computationally (agent engine);
orientation-reversal parity statement recorded as a theorem by the agent

Statement: Orientation-reversing isotopic curves
(`sigma w ~ rot(rev-inv w)`, `lambda^2!=1`) can never be anti-balanced, for
any host and any length. In the recorded twin-triangle and pentagon families
every brick found has `Hom^*(X,sigma X)!=0`; in the six deep-sweep families
all 1,220 bricks have `dim Hom^*(X,sigma X)=2`.

Evidence:

- [Band-hunt note](notes/2026-08-05-185700-skewgroup-band-hunt-pentagon-bricks.md)

Dependencies: 50

## Liu--Shen model and simultaneous design

### 53. Explicit Liu--Shen witness and deformation obstruction

Status: proved/agent; exact rational inputs verified-computationally

Statement: In characteristic zero, the projected thin module `H` of the
25-dimensional, three-simple, global-dimension-two Liu--Shen model has
self-Hom dimensions `(1,5,9,5)` in degrees `0,1,2,3`, no other self-Homs,
and a completed deformation hull surjecting onto `k[[s,t,u,v]]`. The
projected vertex simples and projectives have infinite-dimensional completed
deformation hulls.

Evidence:

- [Projection note](notes/2026-09-25-124915-liu-shen-projection-boundaries.md)
- [Certificate manifest](../../results/phantom-counterexample/liu-shen-projection-boundaries.md)

Dependencies: none

### 54. Liu--Shen projected-projective single-cone obstruction

Status: proved/agent

Statement: In the ungraded characteristic-zero Liu--Shen phantom, put
`Q=pi(P_1+P_2+P_3)`. For every integer `p`, `X,Y in add(Q)`, and map
`X->Y[p]`, no nonzero direct summand of its cone is presilting. Individual
internal shifts among the summands of `X` or `Y` are outside this statement.

Evidence:

- [Projection note](notes/2026-09-25-124915-liu-shen-projection-boundaries.md#all-homogeneous-single-cones-of-the-projected-projectives)

Dependencies: none

### 55. Persistent positive self-Homs under Liu--Shen regrading

Status: proved/agent

Statement: For every integer `m` in characteristic zero, the regraded
projections of `S_1,S_2,S_3` have degree-three self-Hom subspaces of
dimensions `20,52,11`, and the regraded projected `H` has a degree-one
self-Hom subspace of dimension 2. Its nonzero identity witnesses
nonvanishing of every phantom `P_m`.

Evidence:

- [Projection note](notes/2026-09-25-124915-liu-shen-projection-boundaries.md#nonvanishing-and-regrading)

Dependencies: 53

### 56. Weightwise Euler obstruction to regrading

Status: proved/agent

Statement: In the residual of a full-rank internally graded exceptional
sequence over a split directed algebra, every graded perfect object has zero
graded `K_0` class. Every nonzero such object without negative self-Homs has
positive odd weight-zero self-Hom and stays non-presilting under
`(p,w)->p+2mw`. A graded perfect class-zero object over a
finite-global-dimension bound-quiver algebra with exactly two self-Hom
dimensions has its nonidentity class in weight zero.

Evidence:

- [Graded Euler proof](notes/2026-09-25-132335-weightwise-euler-obstruction.md)

Dependencies: none

### 57. Class-zero objects with finite obstructed deformation hulls

Status: proved/agent; rational inputs for `n=2,...,6`
verified-computationally

Statement: In characteristic zero, for every `n>=2` an explicit algebra
`A_n` of dimension `2n+7` and global dimension two contains a class-zero
brick `X_n` with self-Hom dimensions `(1,1,1,1)` in degrees `0,...,3` and
zero otherwise. Its completed deformation dg algebra is `k<<t,u,v>>`, in
degrees `(0,-1,-2)`, with `du=t^n` and `dv=0`; its degree-zero hull is
`k[t]/(t^n)`. Ordinary-simple realization remains open.

Evidence:

- [Construction and proof](notes/2026-09-25-132335-fatpoint-projection.md)
- [Finite certificate](../../results/phantom-counterexample/fatpoint-projection.md)

Dependencies: none

### 58. Class-zero minimal objects in both degrees over every field

Status: proved/agent

Statement: For each field k and d in {−1,1} some split algebra with
seven simple types and global dimension at most four has a class-zero
perfect complex with precisely one self-Hom line in each of degrees
zero and d. It is the fibre of a nonzero map V→U between two
exceptional modules of equal class. For d=−1 the partner U satisfies
Claim 42 including its nonzero product condition. No membership in
a specified phantom is asserted.

Evidence: [Trace construction and ordinary realization](notes/2026-12-31-192912-class-zero-minimal-objects-in-both-signs.md)

Dependencies: 42, self-orthogonal-pathologies:1, self-orthogonal-pathologies:144.

### 59. Ordinary realizations of the fat-point model require exponential bridge Tor

Status: proved/agent

Statement: If an ordinary finite-dimensional algebra A has idempotent
derived quotient D as in Claim 57 at p=1−f, set B=A/AfA. In every
degree i≥1 the group Tor_i over fAf of pAf and fAp is free on either
side over B of rank (n^(i+2)+(−1)^(i+1))/(n+1), and contains a free
B-bimodule summand. Tor₃ over A of B with itself is the free bimodule
of rank one. No element z mapping to a nonzero radical element of B
satisfies za=σ(a)z for all a with an algebra endomorphism σ fixing f.
Ordinary-simple realization in general remains open.

Evidence: [Exact ranks, derived intersection and twisted lifts](notes/2026-12-31-194924-ordinary-realization-tests-for-the-fat-point-model.md)

Dependencies: 57, extension-conjecture-proof:1, extension-conjecture-proof:26, extension-conjecture-proof:27.
