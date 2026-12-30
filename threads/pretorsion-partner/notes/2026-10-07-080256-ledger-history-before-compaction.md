Date: 2026-10-07T08:02:56+09:00
Agent: claude (refactor helper)
Type: canonical record history

# pretorsion-partner ledger before the 2026-10-07 compaction

The 2026-10-07 refactor rewrote `LEDGER.md` as a present-facing overview and
renumbered `CLAIMS.md` (see `2026-10-07-080256-claim-catalog-curation.md`).
The complete previous ledger is copied verbatim below.  Claim numbers in it
are the pre-2026-10-07 coordinates; the curation note maps them.
This note changes no mathematical status and no owner direction.

## Verbatim previous LEDGER.md

````markdown
# Thread: pretorsion-partner

Status: active
Active mode: theory-development program
Last updated: 2026-10-03T03:52:59+09:00 by Codex
Claim catalog: CLAIMS.md
Active state: none
Scope: pretorsion-pair geometry and partner theory

## Owner direction

Develop the structural theory of pretorsion-pair geometry: the ambient
quotient/submodule boundary geometries, their interaction, the exact pair
criterion, image-closed middles and fixed-middle/half fibers, the global
lattice `PT(A)`, minimum partners, and its irreducibles and congruences.  The
program mandate is `2026-07-11-1548-claude-program-mandate.md`; its frontier
is a map rather than a queue.  The old identity `phi o psi o phi = phi` is
refuted (ID 14b).  Do not extend radical-square-zero enumeration merely for
evidence and do not revive the quiver-free CFY distributivity route.
Class-wide counting questions now belong to `enumeration`; structural
`L_I(A)` theory belongs to `image-closed`.

On 2026-07-21 the owner consolidated the complete closed `two-geometries`
catalog into this thread and made this the sole active routing target for that
mathematics.  Its 37 packages are now primary as IDs 84--126, with the six
legacy gaps preserved by the rule `new ID = old ID + 83`.  The old namespace
remains a deprecated compatibility archive only.  This migration does not
reopen the frozen Theorems A--J memo or the owner-declined
Auslander--Solberg, antimatroid-representability, and further
balance/probability directions; their inherited statuses remain binding.
Migration record: `2026-07-21-070940-two-geometries-consolidation.md`.

The 2026-07-20 full-resolution campaign on the `τ`-description of minimum
partners is resolved by claim 58; the surrounding theory-development program
has resumed.  The owner explicitly authorized using that theorem as a starting
point for further autonomous theory development.

On 2026-08-11 the owner created `type-a-pretorsion-combinatorics` for type-A
graded refinements, orientation spectra and species models, coefficientwise
extremality, and the now-proved minimum-middle `n!` theorem.  General partner and fiber
theory, AR formulas, irreducibles, congruences, and signed forcing remain here;
the claims imported by the new program remain primary in this catalog.

## Conventions

- A finite-dimensional, representation-finite unless stated; computations in QPA over GF(2).
- L_Q(A) = quotient-closed additive subcategories (= CFY's pretorsion-class lattice L_t(A)); L_S(A) = submodule-closed ones. T ranges over L_Q, F over L_S. t = t_T trace preradical; r = r_F reject radical; f(X) = X/r(X) the F-reflection; Z = T ∩ F (trivial objects).
- Pretorsion theory = FFG/CFY sense (Hom(T,F) trivial + Z-exact sequence T_X → X → F_X for every X). Torsion pair = pretorsion with Z = 0.
- Residual operators (project-internal): partial(C) = add{X/t_C(X)}, nabla dual. φ(T) is the least pretorsion partner in L_S; ψ(F) is dual.
- ORT coordinates: L_Q(linear kA_n) ↔ S_{n+1}; the F-side uses the OPPOSITE linear orientation. Bell numbers B_2=2,...,B_6=203. Interval modules written M[i,j]; S_i simple.
- CFY = Campanini–Fedele–Yildirim, "Lattices of pretorsion classes" (arXiv:2511.19223), references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/source/CampaniniFedeleYildirim.tex. FFG = Facchini–Finocchiaro–Gran axioms cited therein.
- DATE/NUMBERING WARNING: date prefixes are opaque IDs — 2026-07-12-pretorsion-partner-theorem.md is chronologically EARLIER than the 2026-07-10-22xx/23xx memos that correct it (its correction banner is authoritative). CODEX.md milestones fork: "memo 324" (second fork) = the partner memo; 327/328 = rigidity/handoff memos; first-fork 324 is an unrelated rad2-copoints memo.

## Current theory map

The former two-geometry program is now the boundary and foundational strand
of this theory (IDs 84--126).  It supplies the convex geometries `L_Q(A)` and
`L_S(A)`, their simultaneous meet/join and closure interaction, splitting
torsion pairs, circuit and dependency structure, congruence forcing,
canonical joins, copoints, trace-top meet-irreducibles, QH shellings, and the
general antimatroid tools developed around them.  Fixed-`T` and fixed-`F`
partner lattices are constrained fibers of these ambient half-geometries,
while image-closed middles mediate their compatibility.  Thus independent
old results remain independent claims, but they now live inside one active
pretorsion-pair geometry program rather than a separate research thread.

The trace/reject criterion (ID 1) closes the pair-existence problem and makes
the canonical three-step flag functorial.  Pretorsion middles are exactly
image-closed subcategories; fixed-middle fibers are complete concept lattices,
completely semidistributive, and congruence-uniform in finite type, while
fixed-half fibers are contracted convex geometries.  Globally `PT(A)` is a
complete lattice whose irreducibles lie on the boundary spine and the
`φ`/`ψ` sections.  Minimum partners have an intrinsic forcing calculus,
and quotient restriction is functorial.  For equioriented `A_n`, faithful
deletion gives the two faithful congruence kernels explicitly, all signed
labels are distinct, and `PT(kA_n)` is congruence-uniform for every `n`.
All four hereditary `D_4` signed forcing orders are also decoded over
`GF(2)`, with no collisions.  The central unsettled structure is now the
global congruence/forcing order beyond these scopes, especially
equal-annihilator collisions and a module-theoretic explanation of branch
forcing; linear-`A`, Nakayama, `D_4`, and Coxeter coordinates are models for
that theory.

Minimum partners now have a direct AR-theoretic description.  If `M` is the
basic split-projective generator of `T=Gen M`, then
`T∩φ(T)=T∩Cogen(τM)` and
`φ(T)={X:t_M(X)∈Cogen(τM)}` (ID 58), without
representation-finiteness or a restriction on the field.

The global lattice-property boundary is exact in finite representation type
over an algebraically closed field (52): meet-semidistributivity is equivalent
to simple tops for all indecomposables, and join-semidistributivity to simple
socles. Both laws hold exactly for Nakayama algebras. Distributivity,
gradedness, and being a finite convex-geometry closed-set lattice are
equivalent for `PT(A)` and hold exactly for products of local uniserial
algebras up to Morita equivalence; the factors `k[t]/(t^r)` contribute chains
with `2r+1` elements. These are global restrictions, not restrictions on the
always semidistributive fixed-middle or convex-geometric fixed-half lattices.
The older CFY caveat is resolved for the simple-top equivalence in this
algebraically closed scope; no arbitrary-field converse is inferred.

The whole fixed-half lattice now has a one-step AR seed calculus (ID 59).
For `W_T=t_M(τM)`, partners of `T` are exactly the trace-saturated
submodule-closed classes containing `W_T`, and the least partner containing a
seed `C` is obtained from `Cogen(W_T⊕t_M(C))`.  In finite type, one-module
hulls indexed by `ind(T\Z₀(T))` are exactly the natural fixed-`T`
join-irreducibles, and split injectives of the middle give canonical join
representations.  The full Kronecker preprojective partner shows that finite
seeds and extreme bases fail in infinite type.

In finite type, the AR seed closure has an exact local circuit dictionary
(ID 60).  For `X∈ind(T\Z₀)`, rooted circuits are the minimal families whose
reject kernels have zero intersection inside `soc r_{W_T}(X)`.  This gives a
module-theoretic seed order, a necessary-and-sufficient distributivity test,
an order-ideal model in the distributive case, and relative-socle bounds on
junction arity; the fixed-second-half dual uses relative tops.  Simple
relative reject socles are sufficient, while distributivity forces them to be
isotypic (ID 61).  Simplicity is not necessary over arbitrary fields: a
nonsplit `F₄/F₂` species gives a four-indecomposable counterexample in which
two quotient coordinates have one seed type.  The split-field refinement
remains open and agrees with simplicity in all 2,108 stored fixed halves.

The intrinsic seed theory no longer requires finite representation type or
even a finite generator for the fixed half (IDs 62--63).  For arbitrary
quotient-closed `T`, the automatic base is `Z₀=T∩φ(T)`, and adjoining trace
seeds over `Z₀` is a finitary closure.  Therefore the natural fixed-`T`
partner lattice is algebraic; its compact elements are exactly the
one-module hulls, equivalently the middles finitely based over `Z₀`.
Ambient fixed-`T` order reverses this to coalgebraicity and cocompactness.
Each target also carries a semisimple-block representable separation
polymatroid: hull membership is its full-rank threshold, and every attained
rank `q` compresses to at most `q` supplied seeds, even from an infinite seed
class.  The fixed-second-half statements are exactly dual.  When `T=Gen M`,
the AR defect `W_T=t_T(τM)` is simply a finite cogenerating representative of
the intrinsic base.

The infinitary irreducible theory is now exact at the compact level (ID 64).
The intrinsic relative closure is anti-exchange for every fixed half, so the
completely join-irreducible natural fixed-`T` partners are precisely the point
hulls indexed by one indecomposable, without a representation-finiteness or
`Gen`-finiteness hypothesis.  Every partner is a possibly infinite join of
these hulls.  Compact middles have unique finite canonical bases given by
their relative split injectives; the fixed-second-half statement uses relative
split projectives.  The Kronecker full-preprojective partner sharply separates
ordinary from complete irreducibility: it is binary join-irreducible but
noncompact and not completely join-irreducible.

The same abstract theorem applies to the three global module closures (ID
65).  For arbitrary `A`, `L_Q(A)`, `L_S(A)`, and `L_I(A)` are algebraic and
spatial, their completely join-irreducibles are `Gen X`, `Cogen X`, and
`icl(add X)`, and compact elements have the familiar canonical bases of
relative split projectives, split injectives, or their union.  Thus the shared
split-extreme dictionary survives infinitarily exactly at the compact and
completely irreducible level.

The opposite fixed-half boundary is now exact as well (IDs 66--67).  Every
finitary closure lattice is co-spatial, and fixed-`T` copoints rooted at `X`
are parameterized by minimal nonzero attained rejects `r_{Z₀∪C}(X)`;
fixed-`F` copoints are dually parameterized by maximal proper attained traces.
Although finitary anti-exchange alone need not be co-algebraic, a
simple-kernel/simple-quotient induction on module length makes every such
module-theoretic copoint cocompact.  Hence every natural fixed-half lattice is
bialgebraic over every field and in arbitrary representation type.  Combined
with IDs 47 and 65, this also gives explicit reject/trace labels for every
global completely join- and meet-irreducible of `PT(A)` (ID 69).

For the algebraically closed Kronecker algebra, the whole `L_S` boundary has
an explicit coordinate model (ID 68).  Its copoints are preinjective tails,
effective divisors on `P¹` rooted at preprojectives, single-tube cuts, and the
isolated `I₀` cut.  The full preprojective class is neither compact nor
cocompact, but is an infinite meet of cocompact tube copoints; thus it is a
limit element inside a bialgebraic lattice, not a counterexample to
co-algebraicity.

The fixed-half result extends all the way to the global lattice (ID 70).
Directed joins in `PT(A)` are componentwise directed unions/intersections,
because traces and rejects stabilize pointwise on finite-length modules.
Fixed-half copoints reconstruct to global copoints, which makes the Claim 69
irreducibles spatially generate every pair; a root-transfer argument makes
all of them compact.  Hence `PT(A)` is algebraic and, by module duality,
co-algebraic for every `A` and field.  Its compact elements are exactly finite
joins of global CJIs, and its cocompacts are finite meets of global CMIs.  This
does not classify ordinary noncompact binary irreducibles.

Ordinary global irreducibility nevertheless has an exact reduction (ID 71):
Claim 47 remains valid verbatim after replacing complete irreducibility by
binary irreducibility.  Thus every ordinary global JI/MI comes from an
ordinary boundary irreducible through the same boundary or section maps; no
new mixed family appears.  In the algebraically closed Kronecker case the
coordinate model gives the full answer.  The only noncomplete `L_S`
join-irreducibles are the full preprojective class and its one-complete-tube
extensions, while the only noncomplete meet-irreducible is the class of all
preprojectives, all regulars, and `I₀`.  Self-duality gives the quotient-side
classes, and their global section partners simplify to the full
preinjective/full-preprojective classes.  This completely classifies the
Kronecker ordinary global limit irreducibles.  Claim 74 subsequently
classifies all Kronecker fixed-half limits; IDs 82--83 below give the
algebra-independent structural classification for arbitrary fixed halves.

The first proper infinite fixed halves are now equally explicit (ID 72).
Whenever a minimum pretorsion pair covers every indecomposable between its
two halves, all closed enlargements of the minimum partner remain partners,
so the fixed-half lattice is an ordinary interval in `L_S` or `L_Q`.  The
Kronecker limit halves `T_∞` and `F_∞` satisfy this criterion.  Their partner
lattices are the intervals `[P,mod A]` and `[I,mod A]`, with an unrestricted
product of tube-height chains, a reverse-`ω` tail, and one Boolean coordinate.
Their complete and ordinary irreducibles and all compact/cocompact elements
are now classified.  The central pair `(T_∞,F_∞)` is a binary JI in one
fixed-half fiber and a binary MI in the dual fiber, yet it is reducible in
both senses globally.  All proper-fiber limit families relocate transversely
to the global boundary or sections exactly as ID 71 predicts.

The coverage hypothesis itself now has an intrinsic trace/reject dichotomy
(ID 73): for `F₀=φ(T)` and `Z₀=T∩F₀`, coverage holds exactly when every
indecomposable has full `T`-trace or trace in `Z₀`; for `T=Gen M` this is the
one-line condition `t_M(X)=X` or `t_M(X)∈Cogen(τM)`.  This separates the
general mechanism from any particular algebra or orientation.

For the algebraically closed Kronecker algebra, every infinite fixed half
satisfies that dichotomy (ID 74).  Exact formulas for `φ` on all infinite
quotient coordinates make every such partner lattice an explicit upper
interval.  Their only ordinary noncomplete irreducibles are one-tube
completion limits and the product/tail junction, with all compactness edge
cases classified.  Every remaining Kronecker half is finite, so although
some finite fibers are genuinely non-interval, they contribute no limit
irreducibles.  Thus the ordinary noncomplete irreducibles are now classified
in every Kronecker fixed-half fiber and their exact global survival is known.

Every fixed half now has an algebra-independent defect-quotient model
(IDs 75--76).  The least-partner completion from the upper interval
`[F₀,mod A]` is the one-step Horn closure
`G↦add(G∪{X∈D(T):t_T(X)∈G})`; it preserves arbitrary meets and joins,
and two inputs have the same image exactly when they agree off `D(T)`.  Thus
the whole partner lattice is the closure lattice of nondefect shadows.  For
`T=Gen M`, both `F₀` and `D(T)` are explicit from `t_M` and `Cogen(τM)`, so
`M` describes every available partner, not only the minimum one.  Congruence
fibers are exact intervals whose bottoms transfer all ordinary and complete
JIs and compactness; MIs and cocompactness transfer literally.  Arbitrary
defect sets have an exact deletion-and-cogeneration survival criterion, while
finite defects preserve the entire noncompact JI family up to finite shifts.
Coverage itself is precisely objectwise splitness of the pointed torsion
theory in the stable quotient, and becomes `Ext¹(πF,πT)=0` when that quotient
is abelian (ID 77).

An image-closed middle does not automatically give the additive ideal
quotient an extriangulated structure preserving all ordinary short exact
sequences. The identity-arrow subcategory in the arrow category of
k[e]/(e^2)-modules is wide, functorially finite, and closed under projective
covers and injective envelopes, but a mixed nonsplit extension obstructs
such a structure. The explicit agent proof and a general mixed-Ext
criterion proof candidate are in
[the ideal-quotient obstruction note](notes/2026-10-03-034330-ideal-quotient-mixed-extension-obstruction.md).
The [short source comparison](notes/2026-10-03-035259-ideal-quotient-short-source-comparison.md) supports the criterion
as an agent-proved corollary of standard relative exact structures. The
exact published equivalence and novelty were not established. Retain the
explanation and stop this route; no new campaign or catalog claim is begun.

The quotient now has an exact local geometry (ID 78).  Its lower-shadow
section and completion form `b_T⊣c_T⊣inclusion`, so lower shadows preserve
all partner joins.  Every cover of the upper `Cogen` interval has one root:
defect roots are exactly the contracted directions, while roots in `T\Z₀`
survive.  A partner cover is therefore one middle-root mutation together
with its explicitly trace-determined defect halo; no finiteness of that halo
is assumed.  Inside each congruence class, the optional defects themselves
form a finitary anti-exchange geometry, with point CJIs and finite
split-injective bases for its compact elements.  This is valid in arbitrary
representation type and dualizes to fixed second halves.

Infinite-defect survival now has a finite-approximation criterion (ID 79).
For an upper-interval element `q`, its nondefect shadow is the directed join
of the compact subcategories below `q` whose finite relative split-injective
bases contain no defect root.  Thus `q=Cogen(ind q\D(T))` exactly when these
shadow-clean compacts are cofinal among all compact approximations to `q`;
equivalently, every defect in `q` has a finite monomorphism witness from
`F₀` and `T∩q`.  A noncompact binary JI that fails the condition is a
directed join of strict finite-stage enlargements of its smaller shadow, so
the obstruction is genuinely infinitary.  Everything dualizes to finite
epimorphism witnesses and relative split-projective bases for fixed second
halves.

The one-ended part first acquires its local prime label in IDs 80--81.  A
point hull is prime exactly when its attained rejects have a persistent least
nonzero kernel, equivalently when it has one rooted copoint.  Ordinary
uniform modules cannot produce a noncompact ray because their lengths are
bounded.  Abstract finitary convex geometries can have collective binary-JI
limits with no prime point, but ID 82 now rules out that behavior for module
`Cogen` and `Gen` intervals.  Every module point hull has a finite resolution
by persistent prime roots, using iterated proper quotients on the `Cogen`
side and proper submodules on the `Gen` side, with at most
`2^(length X−1)` leaves.  Consequently the prime roots join every interval
top, which is a binary JI exactly when they are directed and is noncompact
exactly when that directed family has no greatest member.

For every distributive principal `Cogen` interval, persistent kernels occur
at all roots and the interval is the downset lattice of the relative module-
cogeneration poset (ID 81).  In these coordinates defect completion simply
deletes defect roots:

```text
[F₀,c_T(q)]_Partners(T)≅Down(M_q),
M_q=ind((T∩q)\Z₀).
```

Hence the completed partner is a noncompact binary JI exactly when `M_q`
is directed without a greatest element, while `q` is its own lower shadow
exactly when `M_q` is cofinal in the full root poset.  This classifies every
limit JI with distributive lower shadow and recovers all natural Kronecker
fixed-half limits.  The dual uses greatest proper attained traces and
relative split-projective roots.

The distributivity hypothesis is no longer needed for the irreducible-top
classification (ID 83).  For arbitrary `q∈[F₀,mod A]`, the lower shadow is
the join of precisely the persistent prime point hulls rooted in
`T\Z₀`.  Thus a fixed-`T` partner `P`, with canonical lower shadow
`q=b_T(P)`, is a binary JI exactly when these middle prime roots are directed,
and it is a noncompact binary JI exactly when they are directed and have no
greatest member.  This is a non-distributive prime-deletion theorem; ID 81
remains the stronger result
that identifies the whole principal partner interval as a downset lattice
when all roots are prime.  The fixed-`F` dual uses middle persistent-trace
roots.

The middle-size polynomial `H_A(q)=Σ q^{|T∩F|}` now has a parity theorem
(ID 127).  Restriction to `mod(A/AeA)` always has a canonical section, and
two reduction moves change `H_A` only by `(1+q)` times a nonnegative
polynomial: deleting a vertex whose simple module is projective or
injective, and factoring out the socle of a projective-injective.  Every
algebra that these moves reduce to zero, including every
representation-finite triangular or Nakayama algebra, has
`H_A=1+(1+q)G_A` with `G_A∈N[q]`.  So even middles outnumber odd middles by
exactly one, and `|PT(A)|` is odd, generalizing the oddness of Genocchi
numbers.  Outside this class the identity fails (ID 128).  The
radical-square-zero doubled `A_3` algebra and `Π(A_3)` give `H(-1)=0`, and
three-vertex radical-square-zero algebras give `-6,-7,-8`.

## Durable claims

Exact statements, statuses, and evidence for stable claim IDs through 126 are in
[`CLAIMS.md`](CLAIMS.md). Historical references to a ledger row mean the
claim with that ID in the catalog.  IDs 84--126 inherit the former
`two-geometries` catalog; the intentional gaps 87, 92, 98, 99, 119, and 123
preserve its historical numbering.

## Current opportunities

| ID | Question | Current leverage | Exact obstruction | Best next discriminator |
|---|---|---|---|---|
| O1 | What is the global signed forcing order and when are all `theta_{s,M}` distinct? | IDs 47, 50, 53, 56--57 reduce covers to signed modules, impose annihilator monotonicity, and settle full injection for equioriented `A_n` and hereditary `D_4`. | Equal-annihilator labels outside those scopes can still collide; no class-wide separation invariant is known. | Seek the first collision in a small non-Dynkin/non-Nakayama equal-annihilator class, or prove a deletion-kernel criterion beyond the unique-longest-module case. |
| O2 | What is the exact shoulder/dependency order of the congruence-uniform lattice `PT(kA_n)`? | ID 56 proves congruence-uniformity for every `n` and gives explicit faithful deletion kernels; IDs 46 and 51 give the Genocchi model and the shoulder pattern through `n<=4`. | The full forcing covers have no structural derivation from interval coordinates. | Derive the two shoulder cover families from the alpha/beta pair criterion and show they generate every dependency. |
| O3 | What intrinsically characterizes `im φ` inside `L_S`? | IDs 21, 30--31 give the linear Bell model; ID 48 gives forcing, and IDs 58--59 give the direct and seeded formulas from the split-projective generator. | The formulas still quantify over `M` (equivalently `T`); `W_T` alone cannot recover `φ(T)`, since it vanishes for every torsion class.  Naive idempotence is false by ID 14b. | Translate the AR seed closure into a closure/circuit axiom internal to `L_S`, or certify that no proposed local axiom distinguishes the relevant candidates. |
| O4 | How do partner convex geometries look outside equioriented `A`? | IDs 42, 48, 59--60 give the contracted geometry, AR base, seed order, circuits, and distributivity obstruction; ID 78 now gives the algebra-independent two-color cover geometry, canonical middle-root lifts, defect halos, and vertical fiber geometries.  IDs 30--31 give the sharp linear model. | The general kernel and halo rules still have no type-D/root-coordinate compression, and no analogue of the linear stopper/product-box coordinates is known. | Translate the ID 60 circuit kernels and ID 78 cover halos for one hereditary `D_4` orientation into a root- or branch-local rule without launching a new broad census. |
| O5 | Which relative bricks occur as fixed-middle cover labels? | ID 49 proves uniqueness in the labeling direction and supplies exact counterexamples to the naive converse. | Stable bricks outside the fiber bottom need not survive the closure polarity. | Express survival in terms of the `c_Z` lift/lower-cover kernel and test it on the stored D4 witnesses. |
| O6 | How can persistent prime-root systems be recognized directly from representation-theoretic or AR data? | IDs 80 and 82 characterize a prime root by a least nonzero attained reject (dually a greatest proper attained trace), prove finite prime resolutions, and show that every binary JI is exactly a directed prime-root system.  ID 83 expresses every lower shadow using only middle prime roots and classifies every fixed-half limit JI by their directedness, without distributivity; Claim 74 supplies the complete Kronecker model. | The criterion still scans all closed subcategories below the chosen endpoint, and the finite resolution is existential: no local AR recipe computes the persistent kernel or the directed root order in a general component. | Express the least attained reject through relative socle/radical or irreducible-map data along one structurally chosen infinite AR component, and test whether its prime-root order is directed; avoid a broad algebra census. |
| O7 | Can the Coxeter/root dictionary explain branch forcing? | ID 57 gives the complete four-orientation `D_4` forcing orders, strict root-height monotonicity, and the highest-root/equal-annihilator discriminator; ID 55 supplies the provisional root dictionary. | No representation-theoretic rule explains the 103/109 relations or the orientation-dependent highest-root arrows; the ORT/Gabriel source legs still need exact audit. | Extract a local branch/highest-root circuit rule from the `0`-in and `1`-in transitive reductions, then test it without a new broad census. |
| O8 | When does fixed-half distributivity force simple, rather than merely isotypic, relative socles? | IDs 60--61 give the exact common-kernel criterion, cone restriction, the isotypicity theorem, squarefree equivalence, and a nonsplit `F₄/F₂` counterexample to unrestricted necessity.  Simplicity still agrees with distributivity in all 2,108 stored split `GF(2)` fixed halves. | Repeated copies of one shorter quotient seed can separate an isotypic socle `S^m` while remaining a cone.  It is unknown whether split representation-finite algebras, in particular over an algebraically closed field, can realize this mechanism. | Use multiplicity spaces of the restricted maps `Hom(X,Y)|_{soc r_W(X)}` to rule out or construct the repeated-one-seed mechanism in the split case; do not repeat a broad census. |
| O9 | For which representation-finite algebras is `Σ(-1)^{|T∩F|}=1`, and what computes this sum otherwise? | ID 127 proves the value 1 for the reduction class; ID 128 gives value 1 exactly on that class throughout its computed scope, but values `0,-6,-7,-8` outside it. | No reduction move is known for algebras without simple projectives, simple injectives, or projective-injectives.  Simple toggles alone do not match the pairs in `PT(A)` (doubled `A_3`). | Find a restriction or recollement under which `H(-1)` changes by an explicit local term, test it on the doubled `A_3` algebra (value 0) and the `-6` three-vertex case, and decide whether `H(-1)≠1` for every algebra outside the class. |

## Corrections and durable obstructions

- The migration of IDs 84--126 changed ownership and routing only.  It did
  not upgrade any mathematical status, discharge the TG2 caveat, reactivate
  the closed balance axis, or authorize work on the frozen Theorems A--J
  memo.  Historical `two-geometries:*` citations remain valid aliases.
- Finer antitone `L_Q`/`L_S` pairings beyond torsion/torsion-free collapse or
  leak (ID 100).  Canonical meet representations fail outside the
  distributive case (IDs 120--121); the correct representation-theoretic
  meet-side object is the trace-top fringe presentation of ID 122.
- The inherited refutations remain active guardrails: IDs 89, 101, 110, 113,
  and 117 are false statements, while ID 90 retains only its proved forward
  implication.  Do not reconstruct these routes from the frozen memo.

- Claim 1's trace/reject criterion retains its stated conditionality and
  source boundary; repeated computation does not make the unchecked CFY
  implications literature-certified.
- The identities `phi psi phi=phi`, principal partner up-sets, and
  `psi(phi(T))` as a largest torsion class are refuted (claims 14b, 17, and
  20).  Only the explicitly retained one-way inequalities may be used.
- Candidatewise quotient tests and componentwise formulas are unsafe.  Use
  the full `Gen` criterion of claim 22; componentwise meet/join of `PT(A)`,
  the naive radical-sum formula, antitonicity, and unconditional upward
  transfer all have small certified counterexamples.
- Claim 49 is a one-way relative-brick labeling theorem, not a bijection.
  Stable bricks outside the fiber bottom need not survive the closure
  polarity, and one surviving class can contain several relative bricks.
- A class-wide signed-congruence classification must still prove injectivity
  outside equioriented `A_n` and hereditary `D_4`.  Faithful opposite signs
  are separated in linear type by claim 56, but equal-annihilator collisions
  remain possible in general.  General shoulder forcing is false outside the
  linear controls, and claim 53 gives only weak Loewy-length monotonicity.
- `PT(A)` is not `Con(L_Q) x Con(L_S)`; cross-sign forcing is essential.
  Nakayama tables and recurrences retain only their recorded scopes.
- In infinite type, do not infer a finite seed, an extreme-point basis, or
  one-point covers for an individual fixed-half partner.  The Kronecker
  preprojective partner in claim 59 refutes all three.  Claims 62--63 instead
  make every partner a directed join of compact finite-seed hulls and give
  bounded witnesses only one target at a time; algebraicity is not a finite
  basis theorem.  Claim 64 does give point hulls as all **completely**
  join-irreducibles and gives unique finite extreme bases for compact partners,
  but it must not be read as a classification of ordinary join-irreducibles:
  the same Kronecker partner is ordinary join-irreducible while noncompact and
  not completely join-irreducible.
- Claim 71 classifies all ordinary binary irreducibles of the full Kronecker
  boundary and transfers arbitrary global binary irreducibility exactly
  through the boundary/section decomposition.  Claim 74 adds every
  Kronecker fixed-half fiber.  Claims 75--76 give an exact quotient and
  survival reduction for every algebra, including the full finite-defect
  answer, but they do not themselves classify ordinary noncompact JIs of an
  arbitrary principal filter in `L_S` or `L_Q`.
- Fixed-half irreducibility does not imply global irreducibility, even for
  noncompact limits.  Claim 72's `(T_∞,F_∞)` is irreducible in opposite
  senses in its two fixed-half fibers but has strict join and meet
  decompositions in `PT(A)`; the surviving global classes occur at different
  boundary/section placements.
- Finitary anti-exchange alone does not imply co-algebraicity: integer
  order-convex closure is a sharp counterexample.  Fixed-half
  co-algebraicity in claim 67 uses finite module length through the
  simple-kernel/simple-quotient descent.  Conversely, an individual element
  of a bialgebraic lattice need be neither compact nor cocompact, as the
  Kronecker full-preprojective class shows.
- Simple ordinary socles outside `Z₀` are only a sufficient condition for
  fixed-half distributivity.  Claim 60's alternating-`A₄` witness shows they
  are not necessary.  For relative socles `soc r_{W_T}(X)`, unrestricted
  necessity is refuted by claim 61's nonsplit `B₂` species; distributivity
  forces only isotypicity.  Necessity in the split representation-finite case
  remains unresolved.
- Do not resume radical-square-zero enumeration or the quiver-free CFY
  distributivity route.  Structural `L_I` work belongs to `image-closed` and
  class-wide counts to `enumeration`.  The nonexistent legacy
  `pretorsion2.py` is replaced by
  `experiments/pretorsion-partner/pretorsion_residual_qpa.py`.
````
