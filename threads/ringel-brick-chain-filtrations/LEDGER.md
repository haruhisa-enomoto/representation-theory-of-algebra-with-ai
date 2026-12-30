# Thread: Ringel brick chain filtrations

Status: dormant (owner status audit 2026-12-30; last work 2026-11-18; paper [`arXiv:2609.10217v2`](https://arxiv.org/abs/2609.10217v2))
Active mode: none (dormant)
Last updated: 2026-11-18T18:27:58+09:00 by Codex (stable dependent semibricks characterize failure of finite-observation density)
Claim catalog: [CLAIMS.md](CLAIMS.md)
Manuscript: Finiteness and growth of brick chain filtrations
Writing state: WRITING-STATE.md
Transfer and earlier claim coordinates: [handoff](notes/2026-09-06-213005-ringel-thread-transfer.md)

## Fixed-module solid parts: current owner priority

**Research question. Which module-theoretic conditions make the finite
poset Sol(M) a lattice?** Here A is a finite-dimensional algebra, M is a
finite right A-module, and

    Sol(M) = {U <= M : Hom_A(U,M/U)=0} = {t_T(M) : T in tors A},

ordered by inclusion of ACTUAL submodules. The target is this intrinsic
poset for the given M. Categorical detection and its tau-rigid follow-up
are stopped; completion results remain secondary background below.

**Owner correction (2026-10-03): the main problem is GENERAL
finite-dimensional algebras.** Hereditary/type-A results are retained
examples, not the programme. Further hereditary-only geometry and
special-case development are stopped. Do not replace them by artificial
Ext-vanishing hypotheses or by a renaming of compatibility.

**General foothold:** the fixed-module Hom characterization, finite
torsion-part poset, and interval fibers are established by Pavon and
Enomoto. If every solid submodule lies in add(M), Claim 34 identifies
Sol(M) with a lattice of torsion shadows; the quotient condition is dual.
Projectivity/rigidity and even distributivity of Sub(M) do not suffice
in general (Claim 33). Atoms have the general brick-type description
of Claim 36. Finite completion is background, not the objective.
[Source-checked reorientation and exact general scope](notes/2026-10-03-145353-return-to-general-fixed-module-solid-lattices.md).
No justified new general criterion is proposed at this checkpoint.

**Regular modules: even symmetry does not suffice.** For B=A/I,
Hom_A(I,B)=Hom_B(I/I^2,B)=Ext^1_A(B,B). Solidity tests only the regular
quotient B; idempotence requires I/I^2=0, equivalently testing all
B-modules, as in classical Auslander--Platzeck--Todorov/Jans theory.
Self-injectivity of A also makes I rigid, but does not make B a cogenerator.
The six-dimensional symmetric algebra k(1->2->1)/(paths of length 3)
has two square-zero solid socle ideals with no join; two projective-trace
ideals have no meet. Thus a projective-injective generator can already fail.
[Claim 43: full mechanism, classical scope and one all-field witness](notes/2026-10-03-150822-regular-solid-ideals-conormal-detection-and-symmetric-obstruction.md).
This is proved/agent, with an eight-ideal QQ QPA check; novelty unverified.
It is a boundary and explanation, not a new criterion hierarchy.

**Lattice flexibility: M3 does occur, already in a known example.**
For any finite-dimensional algebra, two nonisomorphic nonsplit length-two
extensions X,Y with the same distinct simple top and socle give
Sol(X direct-sum Y)={0,X,Y,soc(X direct-sum Y),X direct-sum Y}=M3.
The explicit two-regular-simple realization is a direct translation of
Ringel 2606.27879v1, Section 5.2, not a new construction.
[Claim 44: complete general proof and source attribution](notes/2026-10-03-152004-m3-solid-lattice-from-two-distinct-extensions.md).
Hom-orthogonal summands can still have their torsion parts coupled by
shared socle/top types; their solid poset need not be a product.
This answers the requested diamond test, not general finite-lattice
realizability. No special-family classification or census follows.

**Natural direct-sum assembly (already known):** cuts U_i on summands
assemble exactly when all Hom(U_i,M_j/U_j) vanish. Their interval fibers
in tors A have a common point iff they intersect pairwise; there is no
higher-order obstruction for a prescribed tuple. This does not decide
latticehood: permitted cuts on another summand can be nonconvex even
though the fibers upstairs are intervals. The same two three-element
factor chains assemble into M3 or the existing nonlattice example.
Adding an object already in add(M) cannot change Sol(M) up to order
isomorphism, so multiplicities cannot repair a failed join.
[Claim 6's existing formula, full scope and assessment](notes/2026-10-03-153036-direct-sum-solid-parts-pairwise-fibers-and-limits.md).
Useful organizational structure, not a new theorem or a general criterion;
no further decomposition/poset campaign is started.

### Retained hereditary and type-A examples; further development stopped

**Special-case positive mechanism:** hereditary plus rigid M gives a finite
solid lattice because every nested solid pair is compatible. Covers have
rigid brick-power quotients.
[Claim 37 and full proof](notes/2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md).

**Internal interval interpretation:** for solid U<=V in hereditary rigid M,
put C=V/U and Q=M/V. The Hom/Ext perpendicular category
W=U^{perp(0,1)} intersect ^{perp(0,1)}Q is wide, C is rigid there,
and L |-> L/U identifies [U,V] with Sol_W(C), using subobjects AND
quotients inside W. The ambient Sol(C) is generally too large.
[Claim 42, complete check and source comparison](notes/2026-10-03-144312-rigid-solid-intervals-in-two-sided-perpendicular-categories.md).
This modest proposition was proposed by a research partner through dot
and independently checked here; no novelty claim is made.
Geigle--Lenzing supplies wide exactness. Asai--Pfeifer and the user's
interval-heart work concern torsion-class intervals; they connect to
this result through evaluation at C, not by identifying the entire
torsion lattice of W with this fixed-module interval.

**Exact answer in equioriented type A:** Sol(M) is a lattice iff add(M)
is image-closed. The unique least summand-support repair adjoins precisely
the missing nonempty interval intersections. This holds over every field,
independently of multiplicities, and has the bounded independent check
reported by dot; see Claim 38 and the full proof links below.

**Orientation boundary inside type A: full image closure is neither necessary nor sufficient.**
For 1->2<-3->4, the five-summand example has a solid lattice but
add(M) is not image-closed; all indecomposable-summand images are present.
[Claim 40 and all-field proof](notes/2026-10-03-133252-alternating-a4-solid-lattice-without-image-closure.md).
Dot reports a bounded independent no-gap check of this example and its
separate rank minimality, not formal verification or novelty certification.

Conversely, for 1->2<-3<-4, M=[1,4] direct-sum [2,3] has image-closed
add(M) for arbitrary matrices, yet has incompatible nested solid cuts
and an explicit missing join and meet. The supports are even nested.
[Claim 41: two-summand all-field obstruction](notes/2026-10-03-140037-nested-a4-image-closure-does-not-imply-solid-compatibility.md).
This new argument is proved/agent, not independently reviewed.
It refutes the proposed indecomposable-image-closure sufficient
criterion; the necessary direction is not pursued. The obstruction
comes from removing different Hom-forcing boundaries in a submodule
and a quotient, not from a missing image between the original summands.
Both type-A failures first occur at rank four. The reviewed
equioriented criterion and its least-repair scope remain intact.

[Consolidation and research assessment](notes/2026-10-03-141717-two-a4-boundaries-and-the-role-of-solid-compatibility.md) separates image
closure from the submodule-to-quotient extension obstruction. Actual-cut
compatibility gives universal joins and simultaneous brick-filtration
refinement, but renaming it would not provide a structural classification.
No further closure hierarchy or small-example search is launched.
The suggested hereditary extension-degeneration/local-incidence route
was stopped on the owner's scope correction. No geometric theorem or
preservation claim from that interrupted investigation is promoted.

**Structural boundary: generating source framing preserves the problem.**
For every finite M over a finite acyclic quiver, standard source framing
gives a hereditary brick E with End(E)=k and image-closed add(E), while
Sol(E) is exactly Sol(M) with one new greatest element. This includes
M=0 and preserves both lattice existence and nested-cut compatibility.
The length-five example is just the framed A3 obstruction; further framed
counterexamples add no new mechanism.
[Claim 39: elementary transfer and exact scope](notes/2026-10-03-115352-source-framing-transfer-and-solid-lattice-boundary.md);
[explicit small witness](notes/2026-10-03-114844-image-closure-fails-for-a-hereditary-brick.md).
The transfer is proved/agent and not independently reviewed; it is not
advertised as a new construction. Brickness, indecomposability and image
closure alone are insufficient; no general necessity assertion follows.

**Converse route stopped after the requested bounded attempts; question unresolved.**
For finite-dimensional hereditary A, it remains unknown here whether Sol(M)
being a lattice forces Hom(U,M/V)=0 for all nested solid U<=V.
The AR attempt explicitly formed joins using the lattice hypothesis, but
could not show that joins of annihilated solid cuts remain in the
detector's kernel. That kernel-preservation step fails even in a Boolean
solid lattice; the special nonzero-extension case remains unproved.
[AR argument, exact stopping point, and research assessment](notes/2026-10-03-123238-ar-duality-lattice-attempt-and-research-assessment.md).

The previous [sink-deletion attempt](notes/2026-10-03-121952-minimal-incompatible-cuts-and-sink-deletion-obstruction.md)
and [hereditary tube boundary](notes/2026-10-03-121114-solid-lattice-converse-and-the-ambient-submodule-obstacle.md)
remain method obstructions, not finite-dimensional counterexamples.
Claims 37--39 and their evidence levels are unchanged.

**Fixed-module HN realization: primary comparison and finite criterion.**
For rigid kQ-modules, individual solid cuts are already numerically
visible: their dimensions are precisely the submodule-polytope vertices,
by Fei's theorem and the rigid Hom/Ext criterion. One central charge
Z=a+i b (a real, b arbitrary strictly positive on the original simples)
must realize the WHOLE prescribed chain with semistable factors and
strictly decreasing phases. Neither Li--Liu's whole-category completeness
hypothesis nor Macri's shifted exceptional heart is automatic here.
[Exact sources, explicit Euler exposing weight, and a finite criterion on dimension-labelled Sol(M)](notes/2026-10-03-125128-rigid-solid-chains-and-hn-realization-source-comparison.md).

For fixed b the criterion is a finite linear feasibility problem in a;
failure for b=1 is not failure for all central charges. The exceptional
labels alone make the phase-order inequalities feasible, but do not
dispose of the remaining submodule-support inequalities. Universal
realization of rigid maximal chains is unresolved in this investigation,
and novelty is unverified. The intrinsic solid lattice remains the object
being tested; no detached stability programme is started.

The [bounded rigid A3 fork calculation](notes/2026-10-03-130352-hn-realization-of-the-rigid-a3-fork.md) realizes all four
maximal chains already with b=(1,1,1), and in fact for every prescribed
b>0. The necessary and sufficient conditions reduce to simple-slope
orders; nonsimple-factor stability is forced by those orders. Thus its
nonsemidistributive lattice supplies no numerical obstruction, and this
routine illustration does not advance the general realization question.
The requested concrete check is complete; no example census is started.

### The obstruction and the natural positive cases

**A regular module can already fail.** For
A=k(1 --a--> 2 --b--> 3)/(ab), with successive-path convention, put
P_i=e_iA and M=A. The solid submodules

    U=ka,  V=kb+ke_3,  L=P_1+V,  R=U+P_2+P_3

satisfy U+V=L intersect R, but this common submodule is not solid.
Any join of U,V or meet of L,R would have to equal it. Thus neither
exists, over any field. Sol(A) has nine elements. This also shows that
rigidity of M alone is insufficient, since M is projective. The opposite
algebra gives the injective-cogenerator obstruction. See
[Claim 33: explicit modules and Hom checks](notes/2026-10-03-090955-fixed-module-solid-posets-and-standard-generators.md).

**Hereditaryness alone also fails.** Over unbound 1->2->3,
M=[1,2] direct-sum [2,3] has solid U=S_2, V=S_3 and competing
solid upper bounds L=[1,2] direct-sum S_3, R=S_2 direct-sum [2,3].
Their intersection U+V is nonsolid. This already-recorded example has
minimal possible composition length four. For U<=L the missing
compatibility is exactly the nonzero class
Ext^1(S_2,S_3)=k: the connecting map sends id_{S_2} to the nonsplit
extension [2,3]. [Exact obstruction, failed operation formulas, and provenance](notes/2026-10-03-110524-hereditary-a3-obstruction-and-the-failed-cut-extension.md).
Thus rigidity cannot be deleted from the hereditary theorem, although
it is not necessary for every individual lattice example.

| Module-theoretic hypothesis | Intrinsic lattice and operations | Atoms and cover information |
| --- | --- | --- |
| M is semisimple | Boolean lattice on the simple types occurring in M | Atoms are the full isotypic summands; their homogeneous brick labels are the corresponding simples. |
| M is composition-multiplicity-free | Sol(M)=Sub(M), a distributive lattice; sum and intersection | Atoms are simple socle summands. Join-irreducibles are local submodules; their intrinsic lower-cover labels are their simple tops. |
| Every solid part of M belongs to add(M); in particular, add(M) is submodule-closed | Sol(M) is the lattice of torsion shadows T intersect add(M); evaluation preserves meets | Every cover U<V has V/U in Filt(B) for a unique brick B; every maximal chain is a brick chain filtration. |
| Every solid quotient M/U belongs to add(M); in particular, add(M) is quotient-closed | Dual shadow criterion; evaluation preserves joins | The preceding cover statement has its dual. |
| A=k(1->...->n), arbitrary M | Lattice iff interval summand support is closed under nonempty intersections, equivalently add(M) is image-closed; multiplicities do not matter | Every nested solid pair is compatible; torsion generation supplies join and the dual supplies meet. |
| A is hereditary and M is rigid, over any field | Finite lattice; join and meet are given by generated torsion/torsion-free classes, not necessarily ambient sum/intersection | Every cover quotient is a power of a rigid brick; for kQ the brick is exceptional with End(B)=k. Every maximal chain has forward Hom/Ext-orthogonal labels. |
| A is hereditary and M=P is projective, or M=E is injective | Solid parts of P are projective traces, with join given by sum; dually, solid parts of E have meet given by intersection | For basic A and P=A, the lattice is Boolean with atoms Ae_iA of homogeneous projective-brick type e_iA; the injective cogenerator has the dual Boolean description. |

The shadow hypotheses and hereditary trace argument are **sufficient**,
not necessary. Even in a submodule-closed shadow case the lattice need not
be join-semidistributive. A meet in Sol(M) need not be the ambient
intersection. Intrinsic lattice existence and preservation of both
operations by T -> t_T(M) are different questions.
[Claim 34: lattice proofs and operation boundaries](notes/2026-10-03-092309-when-solid-parts-form-a-lattice-prior-art-and-criteria.md).

For arbitrary M, every atom has a unique homogeneous brick type, although
the atom need not itself be a brick. In the shadow case join-irreducibles
are detected by observed indecomposable generators modulo torsion
generation; a generator can be nonbrick and its cover brick can lie
outside add(M). Neither labels nor shadow structure imply the usual
brick/join-irreducible correspondence for the full torsion lattice.
[Claim 36: atoms, labels, generators, and counterexamples](notes/2026-10-03-100216-atoms-cover-bricks-and-generators-of-solid-lattices.md);
[explicit chain refinement and strict-shadow argument](notes/2026-10-03-100740-cover-refinement-and-strict-principal-shadow-check.md).

### Exact criteria in restricted classes, and the general gap

**Claim 38; equioriented type A, proved/agent with reported bounded independent check.** For any field and
M over k(1->...->n), Sol(M) is a lattice exactly when its interval
summand types are closed under nonempty intersections. Equivalently,

    add(M) = Fac(M) intersect Sub(M),

so the relevant operation is closure under images of maps. A crossing
pair [a,b],[c,d] with a<c<=b<d obstructs the lattice precisely when
[c,b] is absent; arbitrary other summands cannot repair that missing
image. Adjoining all missing pairwise intersections is the unique
smallest repair up to additive equivalence. Without assuming closure,
Fac(M) intersect Sub(M) is the additive category of all nonempty pairwise
intersections from the original support; copies are immaterial.
[Proof and repair mechanism](notes/2026-10-03-111939-equioriented-type-a-solid-lattices-image-closure-and-repair.md);
self-contained proof packet.

Thus adding S_2 repairs [1,2] direct-sum [2,3], but adding only
S_1,S_3 or [1,3] does not. Over A4 even adding ALL simples to
[1,3] direct-sum [2,4] fails until [2,3] is added. This exact
classification and least repair received a separate bounded independent
no-gap check reported by dot, including necessity against arbitrary other
summands and the sufficiency boundary cases. The primary interval inputs
and image-closure vocabulary are known. The bounded IE/ICE, shadow and
interval-completion comparison found no exact predecessor; novelty remains
unverified. Neither owner checking nor formal verification is asserted.
[Exact review scope and literature boundary](notes/2026-10-03-114100-type-a-solid-lattice-review-and-bounded-prior-art.md).
This is an intrinsic lattice result, not a blanket lattice-homomorphism
assertion about evaluation. IE/ICE results require extra extension closure;
shadow lattices concern different objects, even for a single interval.

**Claim 35.** Assume A is split basic with rad(A)^2=0, and both top(M)
and rad(M) are composition-multiplicity-free, sharing exactly one simple
S. Write xi_{j,i} in Ext^1_A(T_i,R_j) for the components of the defining
extension, where T_i and R_j are the top and radical simple summands.
Then Sol(M) is a lattice if and only if

    all xi_{j,S}=0 for R_j != S, OR all xi_{S,i}=0 for T_i != S.

The first alternative gives joins by sum; the second gives meets by
intersection. The self component xi_{S,S} may vanish. For fixed top and
radical the solid poset depends only on off-diagonal nonvanishing.
A four-dimensional indecomposable family has constant Sol(M) while
Sub(M) gains an affine family at zero self component.
[Full criterion, proof, and parameter comparison](notes/2026-10-03-094220-zero-self-extension-and-single-repeated-simple-classification.md).

Claim 35 isolates an incoming/outgoing extension obstruction in a precise
small class. That criterion does not classify general modules, repeated top/radical
multiplicities, or higher Loewy length. The projective/injective identities

    U solid in P iff U fully invariant and Ext^1(P/U,P/U)=0;
    U solid in E iff U fully invariant and Ext^1(U,U)=0

characterize individual cuts, not the existence of joins and meets among
them. No general module-theoretic lattice criterion was found in the
sources checked; the limited search does not establish its absence.

### Evidence and prior art

- **Established literature.** Pavon, [arXiv:2312.04384v1](https://arxiv.org/abs/2312.04384v1),
  gives the fixed-object Hom criterion, endomorphism invariance, and the
  two-element case. Enomoto, [arXiv:2609.10217v2](https://arxiv.org/abs/2609.10217v2),
  Proposition 2.3 and Theorem 2.5(2), gives the actual-part formulation and
  finiteness. Musson, [arXiv:1310.4083v1](https://arxiv.org/abs/1310.4083v1),
  supplies the multiplicity-free submodule-lattice structure. Ringel,
  [arXiv:2411.18427v4](https://arxiv.org/abs/2411.18427v4),
  Sections 9.7 and 11.1--11.2, supplies homogeneous-type uniqueness and
  brick-chain refinement inputs. Exact local source coordinates are in
  the linked proof notes.
- **Elementary propositions, proved/agent; bounded check reported by dot.**
  The regular-module obstruction, both shadow criteria, and the
  projective/injective rigidity identities received the reported independent
  check. Its [preserved scope and GMM source caveat](notes/2026-10-03-093640-single-repeated-simple-lattice-criterion-and-review-scope.md#6-incorporating-the-reported-independent-review)
  exclude formal verification, owner checking, and novelty certification.
- **Further constructing-agent claims, not independently audited.**
  The hereditary trace argument, Claims 35--36 and 39, and the other examples
  retain proved/agent status only. Their proofs use the known inputs above;
  no novelty claim follows from their presence in this ledger.

### Rigid hereditary case: positive answer, proved/agent

**Claim 37. Over any field, every finite rigid module M over a
finite-dimensional hereditary algebra has a finite lattice Sol(M).**
For solid U<=V, rigidity of V kills Ext^1(U,V/U); the quotient exact
sequence then gives Hom(U,M/V)=0. This compatibility controls every
solid upper/lower bound and gives

    U join V = t_{T(U direct-sum V)}(M),
    U meet V = t_{ ^perp_0 F((M/U) direct-sum (M/V)) }(M),

where T and F mean generated torsion and torsion-free classes.
[Full proof, exact sources, and limits](notes/2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md).

Every maximal chain is a brick chain filtration, and every cover quotient
is a power of a rigid brick. For kQ these bricks are exceptional
(End(B)=k), even without algebraic closure. The result connects the
intrinsic order to hereditary perpendicular-category vanishing.
The rigid A3 module [1->2] direct-sum [1->3] still gives a nonmodular,
non-join-semidistributive seven-element lattice; sums of solid parts
and join preservation by evaluation can fail. The dual gives the
intersection and meet-semidistributivity failures.

The earlier [rigid-hereditary note](notes/2026-09-06-180926-rigid-hereditary-brick-chain-filtrations.md)
incorrectly said containment need not imply compatibility under its own
hypotheses. The follow-up explicitly corrects that one sentence; its
other results are unaffected. Dot now reports a bounded independent
check of Claim 37's core, formulas, cut retention, rigid covers and A3
example; this is not formal verification, owner checking or novelty
assessment. [Exact review scope and primary-source comparison](notes/2026-10-03-105539-rigid-solid-lattice-review-and-prior-art-boundary.md).

The result is best viewed as an overlooked elementary consequence of
hereditary Ext-vanishing and torsion generation. The September note already
gave exceptional brick-chain factors; the additional point is that all
nested solid cuts are compatible, so the intrinsic poset is a lattice and
every cover/maximal chain has that structure. The exact lattice statement
was not located in the bounded published-source check; priority remains
unestablished. The general module-theoretic classification remains open.

## Completed finite torsion observations: retained map

For finite-dimensional A, a torsion class T selects an actual submodule
t_T(M) of each finite module M. The results below concern preserving this
data by finite **complete lattice quotients**, not only finite sets.
The numbered claims carry exact hypotheses. Detailed route history and
all earlier links remain in the [evidence navigation](notes/2026-10-03-054810-finite-observation-handoff-and-evidence-navigation.md).

1. **Finite adaptive completion — Claim 26.** Over any field, finitely many
   brick summands can be added to M so that T -> t_T(N), with actual
   submodule inclusion order, is a finite complete lattice quotient.
   These quotients separate torsion classes, recover tors A as an inverse
   limit, and are cofinal among its finite complete quotients.
   **Proved/agent.** Dot reports a bounded independent no-gap check of
   the [existential core and inverse limit](notes/2026-10-03-020536-core-finite-completion-proof.md).
   The [brick-only refinement](notes/2026-10-03-035259-brick-only-completion-source-check.md)
   and [cofinality proof](notes/2026-10-03-043844-global-fiber-endpoints-and-simultaneous-realization-gap.md)
   retain constructing-agent evidence. Abstract cofinality and inverse-limit
   recovery are known from Barkley's dissertation (Lemma 2.4.8, Proposition
   2.4.11); his Lemma 4.4.6 already proves finite-field profiniteness.
   The [precise prior-theorem comparison](notes/2026-10-03-065951-profinite-torsion-lattices-prior-theorem-comparison.md)
   also removes the finite-bounded-brick case from possible novelty:
   completion there follows directly from known restriction theory.
   The remaining candidate is adaptive actual-module realization for arbitrary
   M without bounded-brick finiteness. Its inputs include the owner's
   solid-cut finiteness, Ringel's filtrations and Hom-orthogonal restriction.

2. **Exact realization fails for arbitrary finite quotients — Claim 27.**
   An eight-dimensional bound-quiver algebra has an eight-element
   complete quotient which no finite-module evaluation realizes.
   Compatibility forces Nx=0 and thereby collapses a retained brick cover.
   **Proved/agent, central argument bounded independently checked as
   reported by dot:** [self-contained proof](notes/2026-10-03-045508-eight-element-nonrealizability-self-contained-proof.md).
   The check covers arbitrary fields and arbitrary finite N; it does not
   cover trimness, the length-minimality assertion, later examples,
   formal verification, or novelty. Existing QPA certificates have their
   separately stated finite scope.

3. **Canonical minimal quotients — Claims 28--30; realization OPEN.**
   Q(M)=tors A/sigma_M, where sigma_M is the greatest lattice congruence
   contained in equality of M's actual torsion parts. This is the known
   syntactic-congruence construction; completion makes Q(M) finite and
   complete. [Construction and forcing description](notes/2026-10-02-234127-canonical-minimal-torsion-observations.md),
   with the latter's field scope in Claim 28.
   It is OPEN whether M plus finitely many compatible summands always
   realizes exactly Q(M). Each fiber separately, and both extreme fibers
   together, have finite witnesses; the issue is their simultaneous
   realization. **Proved/agent examples** show that
   [non-brick tests can be essential](notes/2026-10-03-005256-canonical-quotients-can-require-nonbrick-tests.md)
   and [full/zero generator tests on both sides can fail even when exact
   realization exists](notes/2026-10-03-015236-two-sided-compatible-generators-can-fail.md).
   These are obstructions to methods, not counterexamples to the open claim.

4. **Trimness is not the realization criterion.** The eight-element
   nonrealizable quotient is trim; its realizable nine-element source is
   not. These trim computations remain **proved/agent**, outside the
   independent central-negative check. The brick-finite all-bricks
   evaluation is **known theory**, credited to Asai--Iyama--Mousavand--Paquette
   Proposition 5.9 and its predecessors. [Comparison](notes/2026-10-02-214940-trim-lattices-and-torsion-observations.md).
   A separate [seven-element Kronecker observation](notes/2026-10-03-021958-finite-observations-need-not-be-torsion-lattices.md)
   illustrates the known Hasse-regularity obstruction to being tors B.

5. **Isolated points: a known-theory interpretation.** In the exact
   finite-observation topology, the basic fiber is
   [tors(U),left-perp(M/U)]. A point T is isolated iff
   T=tors(X)=left-perp(Y), equivalently T is lattice-bicompact.
   **Proved/agent corollary** of the fiber identity, completion, and
   DIRRT's compactness characterization. The converse to
   “functorially finite implies isolated” is Asai's existing bicompact
   conjecture, not a new solution. [Proof and boundary](notes/2026-10-03-051341-isolated-finite-observations-are-bicompact.md).
   Topological compactness of the whole space is a different notion.

6. **Density — Claim 31; precise external dependencies.** Over any
   algebraically closed field, including countable ones, ftors A is
   dense iff [X]=[Y]!=0 always implies Hom(X,Y)!=0. This forbids
   ONE-sided Hom-zero pairs. **Proved/agent; dot reports a bounded
   independent no-gap check of the dependencies and their use.**
   [Exact proof](notes/2026-10-03-053900-density-converse-explicit-proof-and-source-check.md):
   MP Theorem A / Corollary C supplies rational-fan coverage; Asai
   Proposition 2.9 gives functorial finiteness even on presilting faces;
   finite cone separation recovers all actual prescribed submodules.
   This is not an audit of the cited papers or novelty.
   [Kronecker non-density](notes/2026-10-03-052050-kronecker-finite-observations-exclude-tau-tilting-approximation.md)
   is a direct known-classification corollary.
   Over an algebraically closed field, density is also equivalent to
   functorial finiteness of every wide subcategory and to independence
   of the classes of every finite semibrick. [Stable dependent subquotients
   from a failure of density](../brick-semibrick-bicompact/notes/2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md). Whether density forces
   tau-tilting finiteness is the all-wide conjecture in the brick network.
   [Finite-module equivalence](../brick-semibrick-bicompact/notes/2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md).

**Core theorem and proof outline.** Let k be any field, A a finite-dimensional
unital k-algebra, and M a finite right A-module. There is a finite N=M+G
such that q_N(T)=t_T(N), valued in actual submodules ordered by inclusion,
is a finite surjective complete lattice map, including empty operations.
Each added summand can have length at most length(M). The core does not
require brick summands; that refinement has the separate evidence above.

The input is Enomoto's solid-cut finiteness (arXiv:2609.10217v2,
Theorem 2.5(2)): each X has finitely many U<=X with Hom(U,X/U)=0.
Starting with M and zero, recursively include representatives of every
such U and X/U. Finite branching and strict length descent give a finite
family E. Its sum N contains M. For each torsion pair (T,F), its restrictions
to E are mutual Hom orthogonals, because E contains the endpoints of every
torsion decomposition of each member. These restrictions determine all actual
torsion parts; full-summand tests recover T intersect E. Intersections on the
torsion and torsion-free sides prove compatibility with arbitrary meets and
joins. Actual inclusion agrees with the quotient order, and every solid U
occurs using tors(U). The target is the finite poset Sol(N) with its intrinsic
lattice operations. A module in the difference of two torsion classes then
gives finite complete separation. [Full core and review scope](notes/2026-10-03-020536-core-finite-completion-proof.md).

**Literature boundary.** The bounded primary-source and forward-citation
check located no arbitrary-field general finite-forcing-neighborhood theorem.
That is not a novelty certification; the thesis citation lookup is partly
incomplete. Relative to the verified sources, the core extends the
finite-dimensional-algebra case of Barkley's finite-field result and gives
the stronger prescribed-M realization. His affine-preprojective case already
uses selective finite brick sets. Abstract inverse limits and cofinality are
known; global bounded-length quotients can remain infinite.
[Search scope, exact statements, hypotheses and attribution](notes/2026-10-03-075438-finite-forcing-neighborhood-priority-check.md).

**Kronecker diagnostic.** Over an infinite field, pairwise Hom-orthogonal
length-two regular bricks R_lambda make tors_2 A infinite. Nevertheless,
for M=R_0+R_inf, adding the two simples gives the existing seven-element
complete evaluation quotient. M alone fails meet compatibility, so completion
has a concrete role. [Symbolic diagnostic](notes/2026-10-03-071305-infinite-field-profiniteness-gap-and-kronecker-diagnostic.md).
No finite complete quotient refining this seven-element observation can be
tors B for a finite-dimensional B. The [explicit check of factor maps, atom
preservation and the target hypotheses](notes/2026-10-03-081209-a-brick-invisible-to-finite-categorical-torsion-quotients.md#5-check-of-the-preceding-two-arrow-refinement-obstruction)
retains **proved/agent** evidence. Hasse regularity is used only when the
finite target is a whole tors B, never for arbitrary finite quotients.

**Evidence and novelty boundary.** “Bounded independently checked” above
means a specific no-gap report relayed by dot; it is not owner checking
or review of the whole claim package. Proposed novelty of adaptive
completion and the realization results remains **unverified**. Syntactic
congruences, trim comparisons, and topology consequences are not promoted
as new theories. The [claim catalog](CLAIMS.md) and linked proofs retain
their more precise evidence qualifiers.

**Single-brick categorical detection fails — Claim 32.** Over every field,
the three-arrow Kronecker algebra has a dimension-(2,2) brick E whose cover
is collapsed by every finite complete quotient isomorphic to tors B for a
finite-dimensional algebra B, even over another field. Its two Hom-orthogonal
constituents R,S are separately detectable by pentagon quotients, but their
nonsplit brick extension E is not. Retaining E forces R,S and both simple
atoms to survive; the resulting incomparable elements above a nonzero atom
contradict the rank-two regularity of a finite tors B.
[Repaired consolidated proof and review scope](notes/2026-10-03-084252-arbitrary-field-image-condition-repair-and-reviewed-boundary.md).
**Proved/agent; dot reports a bounded independent check after the explicit
arbitrary-field image-condition repair, checked on incorporation.**
The earlier unrestricted appeal to Barkley Proposition 4.4.4 had a field-scope
gap. Division-ring bricks, RST Theorem 8.6 and the supplied minimum-length
lemma repair it. This is not owner checking, formal verification or novelty
certification.
This resolves the proposed three-arrow test negatively. A [bounded primary
comparison](notes/2026-10-03-082508-categorical-nondetection-bounded-literature-check.md) located no exact predecessor,
but did not certify novelty: nonregular quotients and the narrower
algebraic-quotient obstruction are already consequences of known theory.
Finite adaptive completion remains a retained result: it detects every brick
cover by general finite complete evaluation quotients, including E, while
finite whole tors B targets cannot detect this E.

**Stopped tau-rigid follow-up (owner direction, 2026-10-03).** The retained question concerns a
brick D that is itself tau-rigid. The stronger associated-brick version
assumes T(D) is functorially finite; these are not identified.
The [Euler check and reduction comparison](notes/2026-10-03-085319-tau-rigid-bricks-and-the-global-reduction-gap.md)
show that E belongs to neither class: dim Ext^1(E,E)=5 and T(E) is not
functorially finite. Both detection questions remain unresolved here.
Jasso reduction gives an interval, and even the A2 pentagon has a two-element
reduction interval whose labelled cover cannot survive any lattice
homomorphism from the whole lattice to that two-element target. This blocks the direct
globalization route, not detection by a different finite tors B target.
These new checks are **proved/agent**, with no independent review.
No new catalog claim, further examples or classification campaign is added.

## Paper attribution — 1 October 2026

Enomoto’s arXiv:2609.10217v2 provides the public paper attribution for the Ringel/Pavón finiteness answers, the dimension bound, and the factorial-growth counterexample. Existing local evidence remains primary for its recorded proofs.

Statement and version comparisons: [brickchain](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#brickchain). Proofs were not audited in this update.

## Owner direction

On 2026-10-03, dot relayed the owner's explicit correction: hereditary-specific
cases are not of much interest. Prioritize general finite-dimensional
algebras and intrinsic Sol(M) latticehood. Stop further hereditary/type-A
and hereditary-only geometric development; retain their results as examples.
No artificial vanishing condition or renamed compatibility is a substitute.


On 2026-09-06 the owner created this dedicated thread and authorized
transfer of the Ringel brick-chain-filtration claims and notes from
`paper-conjecture-resolutions`. The owner is working on the manuscript
with another agent. This thread continues the already authorized Ringel
research strand and supplies its mathematical evidence; manuscript work
continues under that writing session's directions.

The existing research direction includes structural theory, homogeneous
categories Filt(B), assembly and comparison of filtrations, and
applications of torsion-part finiteness, especially to Pavón's questions.
Applications should guide the use of simplicial complexes. The owner
accepted finite-dimensional algebras over algebraically closed fields
as the default development scope; individual proved results retain
their stronger field or Artin scopes. Extension to non-field Artin bases
was not a designated objective of the transferred development strand.
The freely selectable union campaign subsequently resolved the full
Artin-base finiteness question as research; this does not change the
manuscript's scope or edit authority.

The four-source union campaign remains governed by its
[common mandate](../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md).
It owns selection and campaign accounting; this thread owns the Ringel
results. Its uniform homogeneous-label question and finite-type
factorial question are resolved here. Creating this thread does not
change the umbrella's separate conjecture-selection assignment or
resume the paused Asai–Enomoto campaign.

## Conventions

A brick has a division endomorphism ring. Write Filt(B), also E(B), for
the modules filtered by a brick B. A brick chain filtration is a strict
flag 0=M_0<...<M_t=M with nonzero factors M_i/M_{i-1} in Filt(B_i)
and Hom(B_i,B_j)=0 for i<j. Counts refer to actual submodule flags.

A submodule U of M is solid if Hom(U,M/U)=0, equivalently if it is
the torsion part t_T(M) for some torsion class T. Sol(M) is the set of
these submodules. K(M) is the simplicial complex of compatible proper
nonzero solid cuts, as in Claim 3. B(M) is the finite set of bricks
occurring in the filtration types of M. Finiteness of B(M) for each M
does not assert finiteness of all bricks of A.

Most notes use left modules; right-module constructions are explicitly
labelled in their statements. Keep composition length separate from
dimension over k, and retain the field assumptions in each claim. The
shared transport conventions apply.

## Current theory map

| Topic | Strongest recorded position | Evidence |
|---|---|---|
| Pointwise finiteness and uniform bounds | Solid submodules, brick chain filtrations, and their brick labels are finite over every Artin algebra. The numerical bound b(M)<=2^((dim_k M)^2) retains its field scope | [Claim 1](CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels) |
| Torsion-simple modules of arbitrary cardinality | Over every semiprimary ring, exactly the nonzero modules whose simple subquotients have one isomorphism type; this answers Pavón's Artinian-ring converse | [Claim 25](CLAIMS.md#25-torsion-simple-modules-over-semiprimary-rings) |
| Ringel's unrestricted factorial question | Affirmative: complex Kronecker bricks can have more than m! filtrations; uniform growth has quadratic exponential order | [Claim 18](CLAIMS.md#18-generic-kronecker-filtration-counts-and-failure-of-the-factorial-bound) |
| Finite-type factorial refinement | Over every field and every tau-tilting-finite algebra, b(M)<=m!/product_i(d_i!), where d_i are simple multiplicities. Over algebraically closed fields, the sharp bound for nonsemisimple modules is m!/2+(m-1)! | [Claim 23](CLAIMS.md#23-tau-tilting-finite-algebras-satisfy-a-multinomial-filtration-bound) |
| Finite-type structure and equality | First bricks are extreme rays of the submodule cone and span simple support; support two gives exactly two filtrations. Over algebraically closed fields and length at least three, factorial equality characterizes multiplicity-free semisimple modules | [Claim 24](CLAIMS.md#24-first-bricks-are-the-extreme-rays-of-the-submodule-cone) and [Claim 23](CLAIMS.md#23-tau-tilting-finite-algebras-satisfy-a-multinomial-filtration-bound) |
| Distributive modules and direct sums | Weighted foundation bound, factorial bound, and exact assembly criterion | [Claims 2](CLAIMS.md#2-distributive-modules-satisfy-the-weighted-foundation-and-factorial-bounds) and [6](CLAIMS.md#6-direct-sum-assembly-reduces-the-factorial-conjecture-to-indecomposables) |
| Refinement and topology | Pairwise compatibility, extension obstruction, delayed refinement, torsion-class models, Nakayama and multiplicity-free descriptions; general purity fails | [Claims 3–12](CLAIMS.md#3-pairwise-compatibility-characterizes-simultaneous-filtration-terms) |
| Pavón and HRS applications | Finite brick tests, a radical-square-zero classification, infinite admissible-mutation obstructions, and a nonzero Ext-three obstruction | [Claims 13–16](CLAIMS.md#13-finite-brick-tests-detect-torsion-parts-and-hrs-derived-equivalence) |
| Homogeneous categories | Finite ambient label sets are equivalent to a finite test object; a functorially finite homogeneous category can expose every ambient brick | [Claims 17](CLAIMS.md#17-uniform-ambient-brick-finiteness-is-equivalent-to-a-finite-test-for-a-category) and [19](CLAIMS.md#19-a-homogeneous-wide-category-can-expose-every-ambient-brick) |
| Rigid hereditary modules | Exceptional factors, support-length control, and polynomial bounds | [Claim 20](CLAIMS.md#20-rigid-hereditary-modules-have-exceptional-brick-chains-and-polynomial-filtration-bounds) |
| Families and global counts | Finite étale parameterizations after stratification; the global supremum of b(M) equals the number of complete brick chains | [Claims 21](CLAIMS.md#21-brick-chain-filtrations-vary-in-finite-étale-covers-after-stratification) and [22](CLAIMS.md#22-global-filtration-counts-detect-the-number-of-complete-brick-chains) |

These mathematical results are `proved/agent` at their recorded scopes.
Linked computations and independent audits retain their own provenance;
this organizational transfer is not another proof audit.

[Claim 25](CLAIMS.md#25-torsion-simple-modules-over-semiprimary-rings)
answers the question after Proposition 3.6 of Pavón's
*Torsion-simple objects in abelian categories*, arXiv:2312.04384v1.
The [proof](notes/2026-09-07-090917-torsion-simple-modules-over-semiprimary-rings.md)
uses simple quotients and socles to handle modules of arbitrary
cardinality over all Artinian rings, and more generally semiprimary
rings. It gives the same torsion type as the unique simple factor.
This is the twenty-fourth union allocation and nineteenth resolution;
publication novelty is not certified. Manuscript scope is unchanged.

The [full Artin-base proof](notes/2026-09-06-235604-torsion-part-finiteness-over-artin-bases.md)
answers Pavón's torsion-part question and Ringel's filtration and label
questions without field assumptions. Faithfully flat residue-field
extension and Cohen structure reduce the problem to truncated Witt modules;
explicit parameter spaces and a p-torsion Hom test prove finiteness there.
This extension has an authoring-agent audit only. The independent audit of
the earlier field theorem does not cover it.

For every Artin algebra of global dimension at most two, the same proof
and Pavón's checked interval theorem show that the torsion pairs giving
HRS derived equivalence form a finite union of intervals. This does not
imply finiteness of the whole torsion lattice. The proof and corollary are
recorded separately from the live manuscript.

## Manuscript connection

The owner submitted the paper as arXiv:2609.10217v1 (10 September 2026).
Its source is identical to the local `main.tex` at 530939b39.

The live paper is paper/brick-chain-filtrations.
Its writing state
owns the current revision, section boundaries, field formulations, and
review instructions. The latest recorded writing checkpoint is the
22-page revision of 2026-09-09, incorporating Claim 23 and the
filtration-edge part of Claim 24, with the owner-approved R12 exposition repairs and all six subsequent
writer-audit referent repairs. The latter state the nonsemisimple numerical
target, distinguish simple isomorphism classes from composition factors,
restore case hypotheses and the introductory Hom condition, and identify
the parameterized family and the location of its partition precisely.
The subsequent owner-approved style revision compresses Proposition 4.11's
one-line reduction and removes colons after numbered proof-part and implication
labels throughout the manuscript. The latest owner-approved cuts remove the
standalone decomposability and three-arrow observations and the vague promise
of a Kronecker comparison, and state the lower-bound inequality directly after
Theorem 5.4. These edits have writer validation only.
Imported results now cite Demonet's published proof directly, explain the
reducedness deduction, and state Fei's nonadjacent-factor obstruction.
Counting notation is collected in conventions, and repeated examples and
ambiguous local pointers are shortened. The latest abstract revision credits Ringel for the concept and states both
answers before attributing them to his questions; it is exactly 150 words.
The introduction now identifies that answer by Question 1(2). The latest
owner-approved revision replaces informal shorthand for assertions with
formulas or numbered references, including the Section 4 and Section 5.5
headings. Example 4.5 evaluates torsion chains by Lemma 4.3 and separately
uses Proposition 4.4 to exclude further filtrations; the generic-open-subset
step and the distinction between simple factors and isomorphism classes are
explicit. The abstract and theorem claims are unchanged. The R12 source report on 7f70e27a states Necessity PASS,
Referential-precision PASS and Overall editorial PASS. The subsequent repairs
have writer checks only; independent review remains with the owner's session.
Earlier drafting and source-check
notes have moved here, preserving their dates and authors.

The owner-approved new Section 4 includes the multinomial theorem as
Theorem B, the sharp nonsemisimple bound and factorial equality cases,
and the exact two-simple count as a short corollary. At the owner's
direction, the foundation-brick cone subsection and its mentions elsewhere
have been removed; its results remain in the research notes and Claim 24. The Kronecker section is now Section 5 and its growth theorem
is Theorem C. The abstract has 150 words, emphasizes the general positive results, and
retains Ringel, Pavón and brief descriptions of the methods. Ringel's imported
chain results and their evaluation on a module are now separate numbered
statements. The homogeneous-quotient assertion is collected with the other
Ringel inputs, and the Schubert argument states the single-arrow class and
generic intersection product separately. The R10 source verdicts remain
`Necessity audit: PASS`, `Referential-precision audit: FAIL`, and
`Overall editorial verdict: FAIL`. The R11 first-reader report on manuscript
5ba680f6 states `Continuous-reader verdict: FAIL`; the subsequent repairs have
writer checks only under the owner's instruction against subagents.

The [independent mathematical audit](notes/2026-09-06-215011-multinomial-bound-independent-audit.md)
checks the original multinomial proof and literature inputs.
The [structural note](notes/2026-09-06-221318-filtration-edges-first-bricks-and-equality.md)
proves the edge, cone and support assertions. The paper uses the
[shorter proofs](notes/2026-09-06-225324-simplified-path-counting-and-nonsemisimple-bound.md):
a supporting functional encodes edges by coordinate steps, complete
torsion chains give the filtration-edge correspondence, and arrow
deletion gives the sharp nonsemisimple bound. Mathematical evidence
remains `proved/agent`; publication novelty is not certified.
The revised paper passed writer-side build, reference and vocabulary
checks. Independent manuscript reviewing remains with the owner's
separate reviewer; no new review agent was launched.

The other session's pending correctness-audit note
remains at its existing path. The earlier short finiteness manuscript
is at paper/brick-chain-filtration-finiteness,
with its separate review thread.

## Current opportunities

- Continue manuscript coordination under the writing session's authority;
  the finite-type additions are incorporated and available for the owner's
  separate review.
- Determine whether bounded filtration counts across all modules force
  tau-tilting finiteness; Claim 22 reduces this to finiteness of complete
  brick chains, without resolving that implication.
- Classify positive finite-test embeddings of homogeneous categories
  beyond brick-finite ambient algebras, subject to Claim 19's counterexample.
- Develop categorical applications of the finite brick tests and the
  limits imposed by the Ext-three obstruction.

## Evidence locations

Proofs, literature notes, and completed writing notes are in [notes](notes/).
Computation records remain under [results/paper-conjecture-resolutions](../../results/paper-conjecture-resolutions/),
and their programs and outputs retain their original paths. The
[transfer note](notes/2026-09-06-213005-ringel-thread-transfer.md) records
the claim crosswalk and the main computation entry points. Earlier
dated notes may use the old umbrella claim numbers; their dated
assertions and provenance have been preserved.
