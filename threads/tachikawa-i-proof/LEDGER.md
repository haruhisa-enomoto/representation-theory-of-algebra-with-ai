# Thread: proof of Tachikawa I

Status: resolved / legacy (target TC1 refuted over every field by `hexagon:2612.03817v1` / `PALOMAR-2026-12-24-000158`; historically parked by owner pivot 2026-09-14)
Active mode: none; proof campaign superseded by all-field refutation
Last updated: 2026-12-30 (all-field refutation sync; prior work 2026-10-09)
Claim catalog: CLAIMS.md
Active state: none
Implication map and inherited results: [homological-implications](../homological-implications/LEDGER.md)

## Current counterexample scope

**All-field refutation (December 2026):** `TC1` is now refuted over **every field `k` (including all finite fields)** by [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) Theorem C and its Lean 4 formalization [`PALOMAR-2026-12-24-000158`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000158&version=1) (`IntegralARC.Challenge.symmetricTachikawaRefutation` in `integral-arc-formalization`): over every field `k`, `Γ_k = End_{S_k}(S_k ⊕ M_k)^op` is non-self-injective of infinite dominant dimension with `Ext^{>0}(D_k Γ_k, Γ_k) = 0`. This rules out a universal proof of `TC1` under any field hypothesis.

*(Historical October 2026 intermediate steps retained below:)* Earlier constructions refuted `TC1` over fields with an infinite-order element (`proved/agent`, `auslander-reiten-counterexample` Oct 9 notes) and over `F₂(q,H₁,H₂)` and its extensions (`proved/literature`, [Oct 7 audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md)). The 2026-09-14 owner pivot provenance is preserved below.

## Paper attribution — 1 October 2026

Enomoto–Marczinzik v2 records the global equivalence of TC1 with ARC, GNC, NC and TC2 over a fixed commutative artinian base. It does not prove TC1 universally or change the parked campaign status.

Statement and version comparisons: [equivalences](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#equivalences). Proofs were not audited in this update.

## Owner direction

On 2026-09-14 the owner requested a pivot to a more feasible problem
from the FD Atlas, brick-related, Auslander, and ARS pools. The
Tachikawa I campaign is parked without a proof or counterexample.
Its results and original completion criterion remain preserved;
the new request authorizes target selection, not a replacement
claim of success for this campaign.

On 2026-09-13 the owner pivoted from the Boundedness counterexample
campaign to proving universal Tachikawa I, explicitly requested a goal
and immediate work, and then authorized a separate dedicated thread.
This thread owns the new attack and all its future mathematical notes.
The Boundedness hunt is parked, not resolved. The implication search and
the earlier C proof campaign are not resumed by this assignment.

The exact target is a proof that, for every finite-dimensional k-algebra
A in a stated permitted field scope,

    Ext_A^i(DA,A)=0 for every i>0  implies  A is self-injective.

Existing substantive field permissions remain available, but any field
restriction in a theorem must be explicit. Restricted algebra classes,
equivalent-strength reformulations, finite Ext calculations, or finding
an existing literature resolution do not complete the goal.

Work alone, with no token budget. Literature research, scratch proofs,
and targeted diagnostic computations are authorized. No manuscript
editing, external correspondence, additional thread, or change of
conjecture is authorized. Follow docs/CAMPAIGN-CONTRACT.md; return on
resolution, an owner dependency, or a precise obstruction with
diminishing expected value. Separate thread assignments persist.

## Conventions

A is a finite-dimensional algebra over a stated field k, D=Hom_k(-,k),
and modules are finite left modules unless a side is displayed. DA has
its canonical bimodule actions. Do not assume a grading, finite global
dimension, self-injectivity, or weak/virtual Gorensteinness of A.
Finite duality identifies the vanishing hypothesis with
Tor_i^A(DA,DA)=0 for all i>0 and with the opposite-side Ext hypothesis.

## Current theory map

The unrestricted universal conjecture is refuted in the field scope above. [Claim 1](CLAIMS.md) identifies the
ordinary evaluation kernel of DA with the Tor obstruction created by
tensoring a monic diagonal projective approximation. Without monicity,
it gives an exact sequence relating the two kernels and Tor in degrees
one and two. The full Tachikawa hypothesis makes the monic
approximation's cokernel semi-Gorenstein-projective over A^e, but does
not yet eliminate that Tor group. The
[proof and diagnostic](notes/2026-09-13-191531-diagonal-approximations-and-the-canonical-tor-kernel.md)
have proved/agent status, not owner checking or novelty certification.

[Claim 2](CLAIMS.md#2-canonical-rigid-cosyzygies-and-their-exact-mixed-ext-boundary)
uses the full hypothesis without a diagonal embedding: the canonical
injective cosyzygies of A are individually self-orthogonal, and their
last mixed Ext groups recover the same nonzero trace quotient in any
hypothetical counterexample. Their dimensions, and the dimensions of
the syzygies of DA, must then tend to infinity on that fixed algebra.
This is a proved/agent necessary condition, not an exclusion of the
counterexample or a novelty certification.

[Claim 3](CLAIMS.md#3-dual-syzygy-prefixes-and-the-delayed-evaluation-defect)
constructs finite right modules whose first nonzero regular Ext is
the evaluation kernel in degree m, whose self-Ext also vanishes below
m, and whose minimal Betti prefixes run backwards along the
resolution of DA. It gives a sufficient syzygy-summand criterion for
Tachikawa I over any field, not a property established for arbitrary
algebras or a novelty-certified theorem.

[Claim 14](CLAIMS.md#14-alternating-dual-length-defects-and-the-reflexivity-boundary)
gives an exact alternating dual-length identity for local canonical
syzygies under full vanishing. It also rules out obtaining the needed
sign inequality from reflexivity alone: an all-field commutative
family has reflexive modules with smaller regular duals, first
regular Ext zero, and explicitly nonzero second regular Ext.
The family does not have the required all-degree or canonical
injective-module hypotheses and is not a Tachikawa counterexample.

[Claim 4](CLAIMS.md#4-derived-trace-duality-and-finite-pd-reduction)
controls the extra assumption that the right canonical trace has
finite projective dimension. It then equals the projective-injective
trace, and its dual quotient K has finite injective dimension and
all regular Ext zero, including Hom. Its [two-sided refinement](notes/2026-09-13-224623-both-traces-and-the-supported-dual-resolution.md)
also makes the left trace idempotent and puts every term of the
left resolution of E=Hom_A(DA,A) in add(Ae), with e indexing
right projective-injectives. The [corner comparison](notes/2026-09-13-230805-the-two-corners-and-the-remaining-derived-defect.md)
also supports its right resolution on fA and identifies the two
mixed derived products with the derived corner ideals. Thus the
remaining mixed Tor groups are exactly the higher Tor defects
of those corner multiplication maps. This controls the projective
types, not the resolution length or equality of the two traces.
The finite-pd assumption itself remains
unproved. These are proved/agent conditional statements, not a
universal vanishing theorem.

Its [derived refinement](notes/2026-09-13-221037-derived-splitting-of-the-evaluation-defect.md)
shows that the regular dual of DA/K contains RHom_A(K,A)[-1]
as a direct summand. Full regular orthogonality of K, including
Hom, is equivalent to positive Ext vanishing from the right DA
to its trace ideal. Trace generation alone does not supply this
membership, and the splitting does not make its summand vanish.
The [two-sided trace calculation](notes/2026-09-14-012244-the-two-sided-trace-tensor-and-its-first-tor.md)
splits Hom_A(DA,A) off RHom_A(D(tau_R),tau_L) in the
bimodule-derived category under the full hypothesis. Its
positive-degree part is not removed: without any Ext
hypothesis, two independent Hom groups inject into its first
Ext. For every local non-self-injective algebra both groups
are nonzero. These are proved/agent constraints, not trace
idempotence or vanishing of the evaluation kernel.
The [comparison square](notes/2026-09-14-014106-the-trace-comparison-square-and-its-double-boundary.md)
identifies the whole positive summand and its connecting maps.
Already under first-Ext vanishing, the first mixed Ext is a
fiber product of ordinary Hom spaces; maps between the two
trace defects modulo projective and injective factorizations
inject into the second mixed Ext. These trace classes do not
automatically survive as classes in Ext_A^{>0}(DA,A).

[Claim 10](CLAIMS.md#10-socle-deletion-preserves-the-mixed-trace-obstruction)
does give a quotient descent for this particular obstruction:
deleting the socle of a projective-injective summand preserves
the Hom space modulo projective and injective factorizations.
Under first-Ext vanishing its detected second extensions survive
in the quotient as well. This proved/agent transfer concerns
the inherited trace modules, not the new algebra's canonical
ones; it does not transfer the full Tachikawa hypothesis.
An [all-field counterfamily](notes/2026-09-14-021038-socle-replacements-can-create-canonical-ext.md)
now shows why: a commutative Frobenius source can acquire
nonzero canonical Ext in every positive degree after socle
deletion. The quotient can also acquire a new canonical trace
obstruction while the inherited one remains zero.

[Claim 6](CLAIMS.md#6-trace-quotient-projectives-and-the-first-regular-ext)
extracts a minimal projective complex over the trace quotient Q
directly from Hom_A(K,-) applied to the injective resolution of A.
If fin.dim(Q)=f is finite and domdim(A)=d is finite, the first
nonzero Ext_A^j(K,A), including Hom, occurs in [d,d+f]. Under
finite fin.dim(Q), full orthogonality of K is equivalent to infinite
dominant dimension of A. Thus that orthogonality alone would still
leave the Nakayama step, not supply a proof of self-injectivity.
The [ordinary-quotient and almost-split refinement](notes/2026-09-14-033145-auslander-reiten-middle-terms-and-the-grade-of-the-trace-quotient.md)
gives grade_A Q=domdim A without a finitistic-dimension
assumption; that equality does not extend automatically to DQ.
Under full Tachikawa vanishing, the middle terms of the
almost-split sequences starting at right projectives have
torsion-free defects equal to shifted regular Ext groups
of the corresponding simple Q-modules. Thus the proposed
extension-closure step recovers exactly the unproved
dominant-dimension condition. The aggregate criterion is
already in Cruz--Marczinzik, not a new implication.

[Claim 11](CLAIMS.md#11-the-regular-dual-unit-and-the-orthogonal-quotient-cone)
obtains regular orthogonality for every module over the trace
quotient if Hom_A(DA,A) is additionally the regular bimodule.
This needs no finitistic-dimension assumption. That extra condition
is the known gendo-symmetric case, where the resulting infinite
dominant dimension is already a literature consequence, not a
new implication or a resolution. The direct cone calculation
also gives derived tensor idempotents, but their canonical
triangle has a connecting map corresponding to 1 in the trace
quotient. It cannot be declared split while that quotient is
nonzero. The unit assumption is not established universally.

[Claim 13](CLAIMS.md#13-derived-transport-of-the-canonical-regular-dual)
tracks RHom_A(DA,A) through a standard derived equivalence.
If A satisfies full Tachikawa vanishing, the new algebra's
canonical Ext vanishes above the width of the tilting complex,
but its remaining positive degrees are not automatically zero.
The stronger regular-bimodule unit hypothesis of Claim 11 is
preserved, together with full vanishing. Thus tilting keeps that
subclass intact; no reduction to self-injectivity or general
preservation of full vanishing has been obtained.

[Claim 7](CLAIMS.md#7-the-canonical-acyclic-complex-and-its-stable-endomorphisms)
uses only the full Tachikawa hypothesis to construct an acyclic
complex T of finite injectives with no positive homotopy self-Hom
and endomorphism ring equal to the canonical stable quotient Q^op.
It is noncontractible exactly in a counterexample. Its total
acyclicity, however, would already force the original kernel to
vanish. Its [duality refinement](notes/2026-09-13-234929-the-brown-dual-and-the-compactness-gap.md)
identifies T as the Brown dual of the compact singularity object
represented by DA. It is endofinite and right orthogonal to all
totally acyclic injective complexes. Compactness of T in the
ambient homotopy category would already imply self-injectivity;
compactness of the singularity object does not supply that property.
Under the extra regular-bimodule unit assumption of Claim 11,
the [new identification](notes/2026-09-14-040621-the-unit-case-brown-dual-is-a-compact-shift.md)
is T=C[-1], with C the compact singularity object. Thus T is
compact among acyclic injective complexes in this branch, and
C has objectwise right (-1)-Serre duality. Neither conclusion
gives ambient compactness or contractibility; a two-dimensional
dg algebra realizes the same nonzero abstract duality pattern.
These are proved/agent results, not a resolution of the conjecture.

[Claim 8](CLAIMS.md#8-complete-injective-resolutions-and-ambient-compactness)
constructs a different object: the complete injective resolution
G of A/rad A, which is a compact generator among totally acyclic
injective complexes. Under the Tachikawa hypothesis, G is compact
among all acyclic injective complexes exactly when A is
self-injective. Its [finite-approximation refinement](notes/2026-09-14-001303-the-finite-special-approximation-gap.md)
shows that in a counterexample Z^0(G) has no finite representative
even modulo injectives. A finite special Gorenstein-injective
approximation of A/rad A would suffice to finish. These are
proved/agent criteria, not existence of that approximation or
the missing ambient compactness.

[Claim 9](CLAIMS.md#9-finite-range-corrections-and-the-all-degree-factorization-gap)
clears any prescribed finite range of Ext from DA by descending
universal extensions, with finite cokernel in the required thick
class. A nested sequence gives an all-degree approximation H
of A/rad A in arbitrary modules. Under the Tachikawa hypothesis,
its embedding factors through a finite module with all-degree
vanishing exactly when A is self-injective. In a counterexample
H is countably infinite-dimensional and is not a filtered colimit
of finite modules with that vanishing. These are proved/agent
constructions and a finiteness criterion, not the missing finite
factorization or a resolution.
Its [dual refinement](notes/2026-09-14-005445-dual-approximations-purity-and-the-cover-kernel.md)
is a special right approximation of D(A/rad A) by a possibly
infinite module with all regular Ext zero. Its middle term is
pure-injective, but factoring its map through any finite module
with that vanishing is again equivalent to self-injectivity.
The comparison applies to ordinary module maps, not merely
continuous maps out of the inverse limit.
The [minimal-cover test](notes/2026-09-14-010706-minimal-covers-and-the-eventual-regular-ext-class.md)
shows that the actual cover of a finite right module N by
the all-module regular-Ext perpendicular is finite exactly
when Ext_Aop^r(N,A) eventually vanishes. Its domain and
kernel are pure-injective. Minimality therefore retains the
same finiteness condition at N=D(A/rad A).

The initial proof approach exploits the fact that DA is the full
injective cogenerator, not an arbitrary self-orthogonal module. An
embedding DA into a finite projective module would split and settle the
conjecture. Establishing such an embedding from the all-degree
hypothesis is the unresolved step, not an additional premise we may use.

Inherited prerequisite claims retain their original ownership and
evidence grades. Consult only those needed for the chosen argument:

- [classical-conjecture-campaign:28](../classical-conjecture-campaign/CLAIMS.md#28-the-injective-cogenerator-kernel-is-its-stable-endomorphism-quotient),
  proved/agent: the evaluation kernel of DA is D(A/tau_R), where tau_R
  is the trace of the right module DA in A. Its endomorphism ring is
  the stable endomorphism quotient of DA. The associated quotient
  persists under syzygies under the full Tachikawa hypothesis.
- [classical-conjecture-campaign:25](../classical-conjecture-campaign/CLAIMS.md#25-evaluation-kernels-and-projective-approximation-of-arc-candidates),
  proved/agent: exact defects of projective approximation for modules
  satisfying the ARC vanishing hypotheses. DA is such a module under
  the Tachikawa hypothesis because its self-Ext vanishes by injectivity.
- [classical-conjecture-campaign:47](../classical-conjecture-campaign/CLAIMS.md#47-actual-derived-dual-powers-and-the-third-regular-ext-obstruction),
  proved/agent: the derived square of DA is ordinary under the
  hypothesis, but the third power requires additional regular Ext
  vanishing for DA tensor_A DA. That propagation is unproved.

Historical proofs stay at their cited locations. Do not copy them into
this claim catalog or move them merely to change their directory.

## Current opportunities

Try to obtain the projective embedding using the canonical injective
structure together with all positive Ext degrees. A useful new step
must control the nonzero evaluation kernel or give an independent
projectivity argument; persistence of its stable endomorphism ring
alone is not a contradiction.

The canonical cosyzygy sequence now provides an alternative object on
which to use the hypothesis. Adjacent terms have a nonzero first Ext
group when A is not self-injective, even though each term is
self-orthogonal. Consequently their direct sums do not give an
arbitrary-summand self-orthogonality contradiction. Finiteness of rigid
orbits in each fixed dimension also does not bound the whole sequence.

The dual-syzygy growth route needs a uniform estimate for its
canonical modules, not a separate eventual growth threshold for each
module. A hypothetical counterexample forces arbitrarily late Betti
decreases while the initial regular and self-Ext vanishing ranges
grow. The [reverse-prefix note](notes/2026-09-13-201200-reversed-betti-prefixes-and-the-delayed-evaluation-defect.md)
shows that uniform eventual growth fails for rigid modules in general,
even over a symmetric algebra. The growing self-orthogonality range
of the canonical family is extra information not used by that
countertest; no argument exploiting it to obtain a bound is proved.
The [boundary calculation](notes/2026-09-13-203216-the-boundary-self-extension-and-the-perfect-truncation.md)
identifies the next self-Ext with maps from the corresponding syzygy
of DA into K. The actual finite perfect truncation has a larger
positive self-map group, of dimension equal to that syzygy's
dimension. It is therefore not presilting in a hypothetical
counterexample; the growing vanishing range of the module does not
justify applying presilting-completion results to its truncation.
The [follow-up criterion](notes/2026-09-13-205744-projective-injective-terms-and-the-dual-closure-gap.md)
identifies vanishing of this boundary self-Ext with injectivity of
the next dual projective term, not with vanishing of K. The same
note checks Ringel–Zhang's dual-closure characterization: it needs
first regular Ext vanishing for the dual of every
semi-Gorenstein-projective module. Its application to Omega^2 DA
requires exactly K=0. No such closure has been proved from the
Tachikawa hypothesis.

The [mixed-Ext calculation](notes/2026-09-13-211504-mixed-extensions-and-persistent-transition-classes.md)
tracks the canonical extensions between successive dual syzygies.
Their splices act as the identity on K under dimension shifting;
the resulting directed system does not lose K. Ordinary maps in
the other direction satisfy a Loewy-length nilpotence bound, but
that bound is not a bound on these Yoneda products. The remaining
mixed groups recover stable maps into higher syzygies, including
Tor_i(DA*,DA), whose vanishing is not the Tachikawa hypothesis.

The [Nakayama-unit analysis](notes/2026-09-13-222653-the-nakayama-unit-and-the-finite-id-square-obstruction.md)
identifies the entire delayed regular-Ext tail of these modules.
If the square DA tensor_A DA has finite left injective dimension
in a hypothetical counterexample, the canonical right modules X_m
have finite projective dimensions at least m; hence the right little
finitistic dimension is infinite. Finite injective dimension of the
square has not been proved. Applying Nakayama termwise to the
resolution of DA produces a homotopy-self-orthogonal complex of
injectives with ordinary cohomology, but its K-injectivity is itself
equivalent to the desired self-injectivity. Shaul's source-checked
exactness criterion imposes finite big finitistic dimension; it
does not supply this missing property unconditionally.

The [acyclic splice](notes/2026-09-13-233031-the-canonical-acyclic-complex-and-its-stable-endomorphisms.md)
isolates that failure as an actual acyclic complex T. Its zeroth
Hom_A(DA,-) cohomology is K, so it cannot be treated as totally
acyclic while K remains nonzero. Rickard's source-checked
derived-orthogonal criterion does not directly test its
contractibility: T is already zero in the ordinary derived
category, while the obstruction survives in the homotopy category.
The duality refinement separates the compact stabilized object
from its Brown dual T. The unit-case refinement now identifies
T with C[-1] under the extra bimodule assumption,
but does not make T compact in the ambient homotopy category.
Moreover the existing Xi--Zhang singularity
counterexample is [exceptional with endomorphism ring the field](notes/2026-09-13-234929-the-brown-dual-and-the-compactness-gap.md#4-a-countertest-for-abstract-singularity-category-vanishing).
Thus abstract compact presilting, even with all nonzero self-Hom
degrees vanishing, does not force zero in this generality. That
positive-characteristic countertest fails ordinary regular Ext
vanishing and is not a Tachikawa counterexample. A further
argument must retain the canonical injective module structure
or its ordinary Ext hypothesis.

[Claim 12](CLAIMS.md#12-finite-pd-regular-duals-and-all-canonical-tensor-powers)
does close the higher-power gap if E=Hom_A(DA,A) has finite
right projective dimension d: every derived power of DA is
ordinary, with left injective dimension at most (m-1)d in
power m, and its regular dual is the corresponding power
of E. The [endomorphism-tower refinement](notes/2026-09-14-032106-finite-pd-duals-persist-through-the-endomorphism-tower.md)
carries full Tachikawa vanishing and the same finite-pd bound
through every successive canonical endomorphism algebra.
The unchanged bound across different algebras supplies no
termination argument. The [annihilator calculation](notes/2026-09-14-042602-the-endomorphism-tower-retains-both-dual-annihilators.md)
now shows that every new regular dual in a non-self-injective
canonical tower is nonfaithful on both sides. Its annihilators
retain the original projective reject and injective trace
quotient. Thus this construction cannot reach the regular-
bimodule unit case, even if it started there; an alternative
reduction would be needed. This is conditional propagation,
not the missing finiteness theorem. For left Kasch algebras,
including local algebras, finite right pd of E already forces
self-injectivity without an Ext hypothesis. Projectivity of
E alone also does not justify the common-quotient and generator
conditions needed by Claim 11's quotient-amplitude argument.

[Claim 17](CLAIMS.md#17-projectivity-reflection-and-tensor-nilpotence-in-the-canonical-tower)
now rules out a projectivity improvement in that construction
without any Ext assumption: the new regular dual is right
projective exactly when the original one is, and likewise on
the specified left sides. When E is right projective, its
tensor-nilpotency index increases by exactly one per stage.
Thus a hypothetical E=0 base leads to nonzero duals of indices
2,3,4,...; it does not disappear. Finitely many injective types
on each individual algebra give no contradiction across the
changing tower. No finiteness or projectivity of E has been
obtained from the universal hypothesis.

[Claim 15](CLAIMS.md#15-finite-id-regular-duals-and-the-self-injective-direct-factor)
gives a different reduction: under full vanishing, finite
injective dimension of E on either side makes E injective
and splits A into a self-injective factor and a factor C
with Ext_C^i(DC,C)=0 for all i>=0, including Hom. Finite id
has not been obtained, and the remaining factor has not
been excluded. For connected counterexamples with E nonzero,
both injective dimensions of E must be infinite. Moreover,
whenever a canonical endomorphism algebra has full vanishing,
its new regular dual has infinite injective dimension on
both sides unless the original algebra was self-injective.
Thus Claim 12's finite-pd tower cannot supply a finite-id
improvement. These are proved/agent structural statements,
not a universal proof or novelty certification.

[Claim 16](CLAIMS.md#16-complete-resolution-obstruction-in-the-zero-dual-branch)
tests that remaining zero-dual factor against tensor-ring descent.
Conditionally, its dual W has derived tensor square zero and is
admissible on both sides, but a complete projective resolution over
the symmetric extension A semidirect W acquires homology W and A
in adjacent degrees after ordinary tensoring with W. Every term
still has positive Tor zero. This explicitly fails the additional
complete-resolution preservation hypothesis in Chen--Lu; the
finite-pd hypothesis in the injective-generation descent theorem
is unavailable as well. No nonzero zero-dual factor has been
constructed or excluded by this route. The unrestricted universal TC1
assertion is now refuted by the external counterexample recorded above.

The [complete-resolution argument](notes/2026-09-14-000405-the-complete-resolution-of-the-semisimple-module.md)
does retain those inputs: it identifies positive singular maps
from DA to every finite module with ordinary Ext. If complete
injective resolutions preserved ambient compactness, applying
this comparison to A/rad A would terminate the projective
resolution of DA. That preservation is unproved. Unlike T,
the new object G genuinely belongs to the totally acyclic
category; its intrinsic compactness must not be substituted
for compactness in the larger category. The finite-special-
approximation criterion requires its finite cokernel to be
Ext-orthogonal to all Gorenstein-injective modules, including
infinite ones. Factoring a map from A/rad A through a finite
submodule of a large approximation does not establish either
Gorenstein injectivity or this cokernel condition.
The [ascending universal-extension calculation](notes/2026-09-14-002504-universal-extensions-and-the-trace-quotient-syzygy.md)
identifies lower-degree defects over Q, but those defects do
not obstruct finite-range corrections: [descending order](notes/2026-09-14-004052-descending-ext-corrections-and-the-finite-factorization-gap.md)
clears every prescribed finite range without additional
Q-projectivity or V_s-vanishing assumptions. The resulting
union has all-degree vanishing and a special approximation
property against every module with that vanishing. What is
missing is finite factorization of the constructed embedding.
Closure of the perpendicular class under filtered colimits
does not imply generation by its finite members; Claim 9
identifies the latter assertion with the self-injectivity
conclusion under the Tachikawa hypothesis.
The dual refinement also checks Holm--Jorgensen's covering
theorem: both relevant duality classes are covering in all
modules, but this supplies neither finite covers nor heredity
of the cotorsion pair whose left class is DA^perp. A precover
X->A/rad A from that class has kernel with first Ext from DA
zero and higher Ext equal to the original groups shifted by
one. Thus changing from an embedding to a cover does not
remove the all-degree obstruction.
Passing to the minimal cover likewise supplies no independent
finiteness argument: Claim 9 identifies its size condition
exactly, even after the pure-injective summand reduction.
An additional existence or minimality refinement is not the
missing step; an independent finiteness input is still needed.

For the diagonal route, distinguish injectivity of A->P as a bimodule
map from injectivity after tensoring with DA. Claim 1 reduces the latter
to the original kernel K, even though a monic approximation has a
cokernel of finite projective dimension on both sides. A further step
must exploit the full vanishing to control that canonical Tor group;
finite projective dimension on the sides alone does not do so.

The [follow-up reduction audit](notes/2026-09-13-192855-where-the-diagonal-and-trace-reductions-stop.md)
identifies the actual cancellation: with U=C tensor_A DA and
K=Tor_1^A(C,DA), full vanishing gives
Ext_A^(p+2)(U,A)=Ext_A^p(K,A) for p>=0, not vanishing of either side.
More importantly, for a local algebra a monic diagonal approximation
already forces self-injectivity without an Ext assumption. Thus the
nonmonic branch cannot be omitted from a universal attack. The
commutative trace sources inspected there do not supply the missing
embedding or Ext descent to the trace quotient.
The two-sided trace tensor gives a further guard: although
D(tau_L) tensor_A D(tau_R) recovers the ordinary square
DA tensor_A DA, its first Tor is necessarily nonzero for
a local non-self-injective algebra. The bimodule-derived
splitting isolates the ordinary square from this negative
part; it does not justify discarding that part.
The comparison square now gives the exact higher-degree
cancellation sequence. A nonzero mixed trace group is not
itself a contradiction: its neighbors involve regular Ext
of the evaluation kernel and Ext with the trace quotient.
Controlling those groups or their restriction and quotient
maps requires an additional argument.
Socle deletion preserves the specific double-boundary subspace,
but the quotient's regular module and injective cogenerator gain
the replacements P/soc P and rad P. Their positive Ext groups
can be nonzero even when the source satisfies full Tachikawa
vanishing, as Claim 10's Frobenius counterfamily shows.
Consequently unconditional inheritance cannot reduce the proof
to algebras without projective-injective summands. A descent
specific to connected minimal counterexamples is not ruled out,
but has not been established.

The [finite-pd trace analysis](notes/2026-09-13-213915-finite-projective-dimension-of-the-canonical-trace.md)
shows why finite projective dimension cannot be used as a routine
quotient reduction: for left Kasch algebras, including every local
algebra, finite pd of this right trace quotient already forces
self-injectivity without the Tachikawa hypothesis. In general the
conditional idempotence result supplies Tor_1(Q,Q)=0, not the higher
Tor vanishing needed for a homological quotient.
The corner comparison makes that gap explicit. If the right trace
were also stratifying, its finite-pd assumption would make it
projective-injective, and a counterexample would give right modules
of projective dimension exactly m for every m>=1. Neither
stratification nor an unconditional exclusion of infinite finitistic
dimension has been obtained.

The [canonical endomorphism-host audit](notes/2026-09-13-195402-the-canonical-endomorphism-host-retains-the-third-power.md)
checks Gamma=End_A(A direct_sum DA)^op against Chen--Xi's general
comparison. Under the hypothesis, Gamma has infinite dominant
dimension, but its own positive regular Ext groups are
Ext_A^i(DA tensor_A DA,A). Their vanishing is precisely the unresolved
third-power condition, not an automatic consequence. Relative
projectivity after adjoining A and DA, and closure under filtered
colimits, do not supply the missing ordinary embedding or the required
finite-approximation property.

The virtually Gorenstein branch of Tachikawa I is now supported
by the [finite-special-approximation argument](notes/2026-09-14-001303-the-finite-special-approximation-gap.md),
using the source-checked Beligiannis--Krause approximation
theorem. No virtual Gorensteinness has been deduced from the
universal hypothesis. This branch needs no reliance on the
full weak-Gorenstein theorem claimed in Weiqing Li's
arXiv:2608.10049v3. The inspected portions of that paper also
retain virtual Gorensteinness in their finite-approximation
lemma; its full proof has not been certified here. No novelty
claim is made for this conditional conclusion.

## Durable obstructions

The inherited [injective-cogenerator audit](../homological-implications/notes/2026-09-09-211643-the-injective-cogenerator-and-its-stable-quotient.md)
rules out the recorded finite trace shortcuts. Proper trace ideals,
arbitrarily long initial Ext vanishing, and a persistent stable quotient
are not by themselves contradictions. Idempotence does not make a
quotient homological. Termwise Tor vanishing does not make an unrelated
tensor complex exact. None of these obstructions resolves Tachikawa I.

[Claim 5](CLAIMS.md#5-tensor-square-annihilators-and-stationary-ordinary-powers)
identifies the annihilators of the ordinary square DA tensor_A DA.
Without projective-injective modules its one-sided Loewy lengths
drop, but this is not an iterative descent: in the existing
four-dimensional fixture every ordinary power from the square on
is the same nonzero bimodule, while the higher Tor obstruction
is nonzero in every positive degree. That fixture fails Tachikawa
vanishing. A proof using the full hypothesis must still provide
new homological propagation, not infer it from ordinary stabilization.

The [cyclic socle-quotient family](notes/2026-09-14-023239-idempotent-traces-and-arbitrarily-late-canonical-ext.md)
strengthens that boundary: both traces are equal and idempotent,
Hom_A(DA,A) is the regular bimodule, and DA tensor_A DA is DA,
yet the first positive canonical Ext occurs in degree 2n-3.
Thus it can escape any fixed initial range. The trace action
on Hom_A(DA,A) still has a nonzero quotient: having image in
the projective-injective trace is not factorization through a
projective-injective module. This proved/agent family also shows
that the new canonical Ext created by socle deletion need not
appear in low degrees. It does not satisfy full Tachikawa
vanishing or exclude an argument genuinely using all degrees.

## Durable claims

[CLAIMS.md](CLAIMS.md) contains the reusable results of this campaign.
The inherited prerequisites above remain in their original catalog.
