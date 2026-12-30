# Ledger history before the 2026-10-07 compaction

Date: 2026-10-07T08:05:36+09:00
Agent: claude (refactor helper)
Type: historical handoff; no new mathematical evidence

The owner asked to refactor threads whose ledgers had grown too long. This
note preserves, verbatim, the former 838-line [LEDGER.md](../LEDGER.md) of
this thread as it stood before the compaction (last updated
2026-10-01T23:03:15+09:00). It is not current authorization or current
state: read the [ledger](../LEDGER.md) for owner direction and the
[claim catalog](../CLAIMS.md) for current mathematical state.

Claim numbers below are the former catalog coordinates. The
[catalog curation note](2026-10-07-075701-claim-catalog-curation.md)
resolves them to current numbers. Relative links below are as in the former
ledger, relative to the thread directory.

## Former ledger, verbatim

# Thread: Gorenstein symmetry proof

Status: active
Active mode: full-resolution campaign on self-injective dimension two (owner directed 2026-09-12)
Last updated: 2026-10-01T23:03:15+09:00 by /root (paper attribution only)
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Campaign contract: [CAMPAIGN.md](CAMPAIGN.md)

## Paper attribution — 1 October 2026

Li’s claimed general proof was withdrawn in arXiv:2607.28011v2. Shen’s arXiv:2608.15974v2 proves symmetry under the Auslander condition; the unrestricted self-injective-dimension-two target is not thereby settled.

Statement and version comparisons: [gorenstein](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#gorenstein). Proofs were not audited in this update.

## Owner direction

Prove the Gorenstein symmetry conjecture for all finite-dimensional algebras
over at least one field. The owner permits any genuine field assumption,
including `C`, characteristic zero, algebraically closed fields, or `F_2`.
The broader campaign was authorized on 2026-07-24 and renewed on
2026-07-29 and 2026-09-05. On 2026-09-12 the owner narrowed the active
full-resolution goal to the first open case: prove id(A_A)=2 from
id(_A A)=2 for every finite-dimensional algebra over at least one field,
or certify a counterexample. The opposite orientation follows by passing
to A^op. Settle this case first; its resolution alone would not settle
the broader conjecture. The initial attack concerns claim 113's canonical
relative-cover obstruction, with other methods available within this scope.

A theorem for a restricted algebra class or an equivalent-strength
reformulation is progress, not completion. Return conditions are those in
[CAMPAIGN.md](CAMPAIGN.md). The independent
[counterexample thread](../gorenstein-symmetry-counterexample/LEDGER.md)
retains its own owner direction.

## Conventions

`A` is a finite-dimensional algebra over a field `k`, and
`D=Hom_k(-,k)`. Each result states its field assumption; the general
canonical identities hold over every field, while the injective-Schur
branch below is stated over C.

```text
GSC(A): id(_A A)<infinity iff id(A_A)<infinity.
id(_A A)=pd(D(A)_A),     id(A_A)=pd(_A D(A)).
```

Every statement records its module side. Both finite self-injective
dimensions are equal. Morita reduction to a basic algebra is permitted;
a basic algebra over a general field need not be split.

## Current position

The [endomorphism-Tor comparison](notes/2026-09-12-210036-endomorphism-tor-and-all-relative-cover-obstructions.md)
identifies all subsequent obstructions to the canonical relative covers
(claim 114, proved/agent). Put E=End_left-A(V)^op and
W=Hom_left-A(V,Q). The derived evaluation defect has zeroth cohomology
O_Q, later negative cohomology Tor_i^E(V,W), and zero full left regular
dual. In particular O_Q=0 exactly when Tor_1^E(V,W) has zero regular
Hom. After O_Q and the earlier Tor groups vanish, the next Tor group
is the next cover kernel modulo its V-trace. This specifies the higher
kernels left open in claim 113. Neither the required Tor vanishings nor
an implication from their simultaneous vanishing to Q=0 is established;
the focused dimension-two goal remains open.

The same bimodule identity gives a two-step exact coresolution of E_E
by add(V_E), now included in claim 114. The [natural-module tests](notes/2026-09-12-213722-canonical-endomorphism-coresolution-and-tilting-test.md)
verify that V_E is tilting in four specified GF(2) examples. One has
basic E equal to the dual numbers: gl.dim E is infinite although V_E is
projective. Thus a general bound on gl.dim E is unavailable. A universal
tilting theorem for V_E is unproved and would still require arguments
for the particular Tor vanishings and then Q=0.

The [311-input monomial diagnostic](../../results/gorenstein-symmetry-proof/monomial-canonical-endomorphism-test.md)
is complete over GF(2): 263 natural endomorphism modules are projective,
and 48 have projective dimension one; all positive self-Ext vanish.
These inputs do not reach projective dimension two, and they do not
remove either general vanishing gap. Further extension of this census
has diminishing value; the remaining work requires the actual DA
coupling. The manifest also identifies the Hom-exactness requirement
in the quasi-generator literature, which the short coresolution alone
does not establish.

The [Strong Nakayama reduction](notes/2026-09-10-173625-strong-nakayama-brick-reduction-at-injective-dimension-two.md)
now proves that, at left self-injective dimension at most two, every
nonzero module with all regular Ext zero contains a brick with the
same vanishing and admits a finite filtration by such bricks (claim 111).
The proof works for Artin algebras without any right injective-dimension
bound. It also shows that the largest zero-regular-Hom submodule of a
semi-Gorenstein-projective module is fully regular-orthogonal. This
closes the arbitrary-length nilpotent-endomorphism descent; the remaining
brick case, its possible self-Ext, and general Gorenstein symmetry stay
open. No self-orthogonality or semibrick property is inferred.

The [universal top-Ext theorem](notes/2026-09-10-183117-canonical-top-ext-representability-and-grade-two-rigidity.md) identifies the defect of
ordinary evaluation on every second left syzygy with Hom(Q,H), for
the actual Q=Ext_right²(DA,A) tensor_A DA (claim 112). The functor
has square zero and its values are semi-Gorenstein-projective. Both
V=Ext_right²(DA,A) and Q have no Hom or first Ext into any such
target. The actual V is projective in the exact category of modules
with Hom(-,A)=Ext¹(-,A)=0, hence is rigid. Its second self-Ext is
exactly Hom(H¹U,V). The [six-dimensional canonical example](notes/2026-09-10-184136-canonical-rigidity-does-not-imply-full-self-orthogonality.md)
proves that this group can be nonzero over every field, even when
global dimension is two and R=Q=0. Thus universal full self-orthogonality
of V is false. The applicable [higher AR duality](notes/2026-09-10-184136-canonical-top-and-higher-auslander-reiten-duality.md) supplies a
rigid partner tau_2 V and two-fold almost-split extensions, with no
closure of add(V) under that translation.

The [evaluated localization](notes/2026-09-10-184136-canonical-evaluation-and-the-relative-cover-kernel.md) now identifies a finite
obstruction O_Q to repeating right add(V)-approximations inside the
V-generated part of the grade-two category (claim 113). It is a
canonical quotient of Q tensor_A C. For every such cover P→Q,
the kernel K belongs to that category and K/trace_V K=O_Q.
If O_Q is nonzero, the trace has nonzero first regular Ext, so
relative projectivity of V cannot be used on this sequence.
The [action comparison](notes/2026-09-10-191201-canonical-action-cokernel-and-the-relative-quotient.md) identifies the available balancing
coefficient as D Hom(H¹U,A), proves that its image J_E is Q-generated,
and splits the E-balanced counit as Q⊕O_Q. The quotient has no Hom
or first Ext into any semi-Gorenstein-projective target. None of these
statements proves O_Q=0. The [nine-dimensional example](notes/2026-09-10-191201-a-nine-dimensional-canonical-top-is-not-tau-rigid.md) refutes
universal tau-rigidity of the actual V, including the explicit vanishing
Ext¹(V,Fac V)=0. Thus the project's grade-two exact category cannot
be replaced by all quotients of sums of V. This example has R=Q=0;
the required vanishing of O_Q and control of later kernels remain open.

The [finite top-Ext realization](notes/2026-09-10-183117-finite-realization-of-top-regular-ext.md) preserves any prescribed
second regular Ext while removing Hom and first Ext, over every
Artin algebra with left injective dimension at most two. A nonzero
opposite regular dual forces the resulting module to have infinite
projective dimension. For the canonical defect this does not give a
fully regular-orthogonal module: the second Ext remains nonzero.
The [actual zero-Hom core](notes/2026-09-10-183117-canonical-zero-hom-core-and-the-pushout-obstruction.md) of the first-Ext module H is also
that of DC, and retains the full defect. When the defect is nonzero,
this core cannot embed into any semi-Gorenstein-projective module.
The specified torsionless pushouts and pullbacks instead have zero
t_A-cut. Quotienting H by fully regular-orthogonal submodules likewise
preserves the defect. These operations do not close GSC.

The [ordinary AR calculation](notes/2026-09-10-183117-ordinary-ar-constraints-of-the-orthogonal-transpose-chain.md) supplies the entire Ext matrices
and actual injective-envelope sequences for the transpose chain of
an orthogonal brick (claim 111). Descending-index composites eventually
vanish, but no nonzero descending AR path or common component is forced.
The [higher-translate calculation](notes/2026-09-10-191201-the-exact-cutoff-and-self-ext-of-all-higher-translates.md) now gives the exact
inverse-translation cutoff, the nonsplit two-cohomology DA-dual complex,
and the complete self-Ext profile. Every earlier self-Ext of the brick
survives, and the last degree has a separate ordinary-Hom defect.
Finite left injective dimension stabilizes only the source category;
its higher-AR images can remain properly nested. The possible bricks
and the full classical goal remain open.

The [canonical trace-quotient theorem](notes/2026-09-10-023442-reflexivity-and-the-canonical-trace-quotient.md)
now excludes the entire n=2 case in which the unit identifies H^0R
with A, under an injective regular Euler map (claim 108). Both full
regular duals make the canonical Ext bimodule reflexive on the right.
Its trace quotient is a finite left module with every regular Ext zero;
Strong Nakayama and the canonical dimension equality then close the case.
No negative-cohomology vanishing is assumed. For a general degree-zero
unit alpha:A->S=H^0R, the [ordinary bidual theorem](notes/2026-09-10-084326-the-general-unit-is-ordinary-bidual-scalar-extension.md)
now identifies V** with S tensor_A V and evaluation with scalar
extension, for V=Ext_right-A^2(DA,A). It also proves Tor_1(S,V)=0
(claim 109). Writing I=ker alpha and C=coker alpha, the remaining
bidual defects are IV, Tor_1(C,V), and C tensor_A V. The
[coinduction calculation](notes/2026-09-10-090305-coinduction-and-the-next-canonical-localization.md)
identifies the next actual localization: Q tensor_A^L R has highest
possible degree -1, with cohomology C tensor_A Q. A surjective unit
makes DQ left reflexive and Ext_right^1(V,A)=0; the next localization
then lies in degrees at most -2. The [conormal description](notes/2026-09-10-093246-the-epic-unit-conormal-and-the-full-dual-gap.md)
identifies H^(-2) with (I/I^2) tensor_S Q=Tor_1^A(S,Q), or
D Hom_right-S(I/I^2,DQ). Neither it nor the deeper cohomology is
proved zero. The full dual of this localization requires control of
J=ann_r(I): its exact value is RHom_left-A(R,J)[-2], and J has not
been shown perfect. Surjectivity of an actual exceptional localization
alone does not force I idempotent; the note gives an explicit example.
No general-unit contradiction has been proved. The
[first-Ext comparison](notes/2026-09-10-124306-first-regular-ext-and-the-two-localization-defects.md)
now identifies D(C tensor Q) with Hom_left(Q,H) and with the opposite
regular dual of Ext_left^2(H,A), for H=Ext_right^1(V,A) on its
target-left side (claim 109). Reflexivity of the second left syzygy
of H suffices to kill this defect; finite left Gorenstein-projective
dimension of H is a sufficient condition. Neither has been established
from the canonical data. Multiplication identifies both cokernel tensors
as direct summands of Tor_2(Q,Q) (claim 106). The opposite localization
R tensor^L Q has top possible degree -1 with cohomology Q tensor C;
localizing on both sides has top possible degree zero with cohomology
Q tensor C tensor Q and both full regular duals zero. Thus those
identities retain a further defect rather than eliminate it.
For n>=3, the
[finite cohomology-window theorem](notes/2026-09-10-021336-the-canonical-localization-forces-nearby-negative-cohomology.md)
retains its independent scope: the unit isomorphism and maximal positive
gap force even n and a surviving negative degree between -(n-2) and -1.
The [graded Euler theorem](notes/2026-09-10-020840-positive-grading-and-finite-injective-dimension-detect-all-modules.md)
supplies the Euler hypothesis for every positive grading with semisimple
degree zero, including nonsplit coefficients and singular ordinary Cartan
matrices. It also proves Strong Nakayama for all finite modules under
finite left injective dimension (claim 67). The
[filtered extension](../homological-implications/notes/2026-09-10-023442-filtered-euler-transfer-and-unbounded-rees-torsion.md)
also gives Euler injectivity when the radical associated graded algebra
has finite left injective dimension. None of these results resolves GSC.

The [relative Euler extension](notes/2026-09-10-111054-relative-euler-injectivity-over-radical-square-zero-degree-zero.md) now permits split self-injective
radical-square-zero degree zero when the whole algebra is projective
over it on both sides and has finite left injective dimension (claim 67).
Every bimodule over that degree-zero algebra admits an auxiliary grading;
simultaneous graded Cartan conjugacy gives the determinant comparison
without inverting a singular ordinary Cartan matrix. The resulting
Euler matrix detects all finite modules, including nongradable ones.
The general self-injective degree-zero comparison remains open.

Claim 97 now extracts a noninjective indecomposable direct summand W_i
whenever the nonzero canonical kernel W has hereditary stable
endomorphisms. It has pd at most two and Ext^{>0}(W,W_i)=0.
The [evaluation and coinduction proof](notes/2026-09-09-091240-hereditary-canonical-endomorphisms-force-a-rigid-summand.md)
works over every field, without surjectivity of the canonical action
A→S or splitness. An actual such W would therefore give finite-pd
Boundedness and left ARC witnesses. Its occurrence remains unproved.
The theorem forces an entire target row of Ext¹(W,W) to vanish;
in particular both diagonal corners cannot be positive for any split
parallel-arrow S, whatever the canonical image. The former proper-image
obstruction is subsumed by this impossibility of its canonical hypotheses.

The [Serre-coupling theorem](notes/2026-09-09-102017-canonical-serre-coupling-and-extraction-in-global-dimension-two.md)
extends claim 97 to gl.dim S≤2 when F*=Hom_A(DS,A) is nonzero.
This actual left S-module is projective, and coinduction contains its
nonzero injective image under the Serre functor. The same noninjective
summand W_i of pd at most two follows. When F*=0, the precise remaining
condition is E⊗_S^L G*≅G*[2], with E=Ext¹(W,W) and the nonzero
canonical G*=Hom_A(DE,A). No vanishing or occurrence is proved in this
branch. The derived splitting used in the proof is only over left S;
no splitting with the remaining right A-action is asserted.
An [explicit tensor-Kronecker bimodule](notes/2026-09-09-102418-a-derived-tensor-return-without-the-canonical-dual-coupling.md)
satisfies the return condition for a nonzero module, the grade and
injective-generation conditions, and the zeroth and first Tor and
Hochschild vanishings, while all four primitive diagonal corners are
nonzero. It fails the actual evaluation and A-dual identifications.
Thus the canonical G* and its full coupling remain essential.

The [bimodule cogeneration theorem](notes/2026-09-09-105935-canonical-bimodule-cogeneration-and-its-internal-limit.md)
now strengthens that residual branch: with X=G* and
J=Hom_A(S,A)=D Ext_S²(X,S), one has Ext_S^{>0}(X,E)=0 and an
actual S-bimodule epimorphism X⊗DJ→E. Both the left and right
generation conditions follow. A second explicit tensor-Kronecker
example satisfies these S-module identities and the evaluation map,
even with X injective and Schur, while all primitive diagonals remain
positive. It fails the original A-dual, torsionlessness and coinduction
conditions. Thus those original-algebra conditions remain the precise
missing input; the stronger identities over S alone do not extract a
rigid summand or resolve the remaining branch.

The [original-algebra source evaluation](notes/2026-09-09-113537-a-canonical-schur-ideal-and-the-smaller-corner-reduction.md)
now sharpens the injective-Schur case of that residual branch (claim 99).
If X is indecomposable injective and End_S(X)=C, its left A restriction
has ring dual C_χ in degree two and infinite projective dimension.
A canonical summand of DE is a two-sided Schur ideal I⊂A; both I
and A/I have zero positive Ext into A. If I is projective, a GSC
counterexample descends to a corner with fewer simple types and left
self-injective dimension at most two. A counterexample with the fewest
simple types in that at-most-two class must therefore have I²=0.
The square-zero branch and the occurrence of this canonical X remain open.

The [actual-dual factorization](notes/2026-09-09-124101-the-actual-dual-forces-schur-factorization-and-reflexivity.md)
now proves that K=C_χ, I=K* and N=DE are reflexive (claim 99).
It uses the original ring-dual realization of N, and forces the full
S-bimodule identities N=I⊗eS and E=X⊗DI. Consequently
E⊗_S^L E=E[2] and HH_n(S,E) is one-dimensional in degree two
and zero otherwise. The canonical coinduction is Hom_A(S,I).
The local module M=Aa/I is torsionless and its remaining evaluation
cokernel is Ext_right¹(K,A). The former kernel K*/I vanishes.
The [transpose and coinduction theorem](notes/2026-09-09-130826-the-transpose-obstruction-and-canonical-coinduction.md)
now identifies Ext_right¹(K,A) as the evaluation kernel of the
indecomposable left semi-Gorenstein-projective module Tr K, whose
stable endomorphism ring is C. The actual coinduced J is also
semi-Gorenstein-projective, as is its A-linear complement
Hom_A(S/im α,I). Its endomorphism algebra admits a character; Serre exceptionality
alone does not force it to be one-dimensional.
No right-Ext vanishing, finite injective dimension of these modules,
or nonzero canonical occurrence is proved.

The [Serre-line theorem](notes/2026-09-09-135431-the-canonical-serre-line-and-its-evaluation-transgression.md)
detects a nonzero degree-two class after restriction to A (claim 100).
Its survival in the derived source-coefficient trace is equivalent to
Ext¹_left-A(ker π,A)=0 for the actual source evaluation π:Δ→X.
Otherwise the transgression kills it. Neither alternative is forced;
the established degree-zero and degree-one vanishings give no contradiction.

Claim 91 identifies the full evaluation cokernel F of DW with
D({}_S S_α) as a left A–right S bimodule, with Ext_left¹(F,A)=0
and Ext_left²(F,A)≅G* as S–A bimodules. The first-Ext vanishing holds for the evaluation
cokernel of every finite left module whenever id(_A A)≤2.
This makes Hom_A(S,A) injective over hereditary S and supplies the
summand extraction. Surjectivity of DW→(DW)** is still equivalent to
W=0; the theorem does not establish that stronger vanishing.

Claim 98 retains the [exact source obstruction](notes/2026-09-09-084719-the-exact-source-obstruction-to-canonical-surjectivity.md)
to surjectivity of A→S: a four-term sequence from source Tor₂, Γ⊗T,
coker α and source Tor₁, with explicit evaluation transgression.
The [dual comparison](notes/2026-09-09-084719-the-full-canonical-evaluation-cokernel.md)
identifies D(coker α) inside F. Neither source Tor vanishing nor the
required transgression surjectivity is asserted. Claim 95 remains useful
for its abstract grade/generation theorem outside the canonical setup
and its tensor-vanishing countermodel.

Claim 93 proves HH_0(A,L)=HH_1(A,L)=0 for the actual evaluated defect,
and HH_0(Sbar,Ext¹(W,W))=0 for its stable endomorphism ring. Over an
algebraically closed field, W is zero or has at least two nonisomorphic
indecomposable types. If Sbar is semisimple and W is nonzero, every
indecomposable summand is rigid and gives the existing conditional
Boundedness and left Auslander–Reiten witnesses. The
[cyclic-trace proof](notes/2026-09-09-052002-canonical-hochschild-coinvariants-and-summand-obstructions.md)
uses the coupled source and target actions. The [exact degree-one
transfer](notes/2026-09-09-054733-first-hochschild-transfer-and-an-actual-ext-countermodel.md) identifies HH_1(Sbar,L) with the
relative-differential tensor L⊗_(Sbar^e)Ω¹_(Sbar/A). The right injective
approximation preserves the full endomorphism ring modulo injectives;
the unresolved map is the double-cosyzygy action itself.

The same new note realizes an actual pd-one module over a ten-dimensional
algebra of global dimension two whose entire endomorphism Hochschild
homology with first-Ext coefficients vanishes, while neither summand is
rigid. It fails orthogonality to D(A), which remains essential.

Claim 94 supplies a [direct cokernel construction](notes/2026-09-09-054733-a-cokernel-criterion-for-self-orthogonality.md) inside
D(A)^{perp>0}. Under explicit stable-map and Ext push/pull surjectivity
conditions it produces a noninjective self-orthogonal module, giving
conditional Boundedness and left Auslander–Reiten witnesses. The theorem
holds without a finite-pd hypothesis; in the canonical dimension-two
application its output has pd at most three. For a two-type triangular
stable endomorphism ring, trace vanishing gives a rigid cokernel whose
second self-Ext is exactly the reverse first-Ext group of the two types.
That reverse group is invisible to all ordinary Hochschild homology of
the stable endomorphism ring. Its vanishing remains unresolved. Claim 95
now bypasses it for direct summand extraction under the exact triangular
hypothesis; occurrence of that canonical pattern is still unproved.

Claim 13 identifies the canonical cosyzygy staircase with the actual
derived localization. Put n=pd(DA_A), let Z_j be the minimal right
cosyzygies of A, and let L be the cone of the counit FG(A)->A, where
F=- tensor_A^L DA and G=RHom_A(DA,-). The [inverse-limit proof](notes/2026-09-09-192536-canonical-localization-and-cosyzygy-self-extensions.md) gives
H^q(L)=Ext_A^q(Z_n,Z_n) for every q>0 over every field.
Right injective dimension is finite exactly when Z_n is self-orthogonal.
In a counterexample pd Z_j=j+c for all j>=n and sup H*(L)=c,
where 1<=c<=n-1. The [canonical tilting completion](notes/2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md)
excludes c<=0. No vanishing of the remaining positive cohomology is
proved. A low-pd proper summand alongside high-pd summands is still
possible conditionally.

The [bimodule and truncation proof](notes/2026-09-09-200507-canonical-dual-annihilation-and-the-truncation-window.md) now retains derived idempotence and the
canonical regular LEFT dual annihilation (claim 102). For every s,
RHom_left-A(tau^(>=s)L,A) is supported in [2-s,n-s]. The discarded
tail supplies this remaining dual; the window does not make it zero.
A nonzero such bounded-above orthogonal complex yields finite RIGHT
modules of every projective dimension, so the side matters. An actual
exceptional-module localization over a global-dimension-two algebra
has positive cohomology and derived idempotence, but lacks the canonical
regular dual annihilation. Neither test resolves that remaining condition.

The [canonical dual and bar proof](notes/2026-09-09-220658-canonical-dual-trace-and-the-infinite-bar-unit.md)
also proves RHom_left-A(DR,A)=0 for the actual dg localization R,
with a complementary finite-truncation window (claim 105).
The correctly directed identity D HH(A,DR)=HH^*(R) detects the unit
when R is nonzero. Its actual connecting map R->K[1] is nonzero,
although RHom_(A^e)(R,K_N)=0 for every finite perfect bar prefix K_N
of K=U tensor_A^L DA. Thus the canonical class requires unbounded
bar support; derived Hom does not preserve this colimit in the
hypothetical nonzero case. This does not establish unbounded
cohomology support of R or extract a finite Strong Nakayama witness.
The [full orthogonal and top-dual separation](notes/2026-09-09-224608-regular-orthogonality-and-separated-top-duals.md)
identify the entire left restriction image of D(R) with the regular
derived orthogonal (claim 105). Thus R and DR occupy the same
subcategory; neither gives closure under standard truncation.
For the genuine highest coefficient Q, the [actual unit argument](notes/2026-09-09-231446-the-localization-unit-and-the-first-nonzero-self-tor.md)
now forces both Q tensor_A Q=0 and Tor_1^A(Q,Q)=0 in every positive
top degree, including c=1<n-1 (claim 106). The corresponding Hom
and first Ext between Q and D(Q_A) vanish, so the complementary
regular-Ext windows cannot be joined on a common nonzero summand.
The next self-Tor is controlled by the adjacent cohomology; when c=1,
Tor_2(Q,Q) contains Q as an A-bimodule direct summand. More generally
an isolated positive degree c has its first nonzero self-Tor exactly
in degree c+1. A finite regular-orthogonal module remains unextracted.

The [full cohomology comparison](notes/2026-09-09-203857-the-full-localization-algebra-and-negative-cosyzygy-maps.md) identifies H^0(L) with
End(C_n) modulo injectives and its positive part with the actual
Yoneda algebra, including both canonical A-actions (claim 103).
Every negative degree is the injectively stable Hom from C_(n+r)
to the fixed C_n. Thus lower boundedness is exactly the eventual
vanishing of these backwards maps. The full algebra structure and
finite-stage formulas do not yet supply that vanishing or remove
positive self-Ext.

The [full canonical Hochschild trace](notes/2026-09-09-211643-the-canonical-hochschild-trace-in-every-dimension.md) has no positive cohomology (claim 104).
The [absolute trace proof](notes/2026-09-09-213938-absolute-hochschild-homology-and-the-silting-obstruction.md) realizes L by a dg homological epimorphism A->R and identifies
this trace with HH(R), retaining the multiplication and unit.
Its highest positive coefficient therefore has zero Hochschild
coinvariants, now in every finite left self-injective dimension.
Under splitness, every late right regular cosyzygy of a counterexample
must have at least two noninjective indecomposable types. The
first Hochschild group of the highest coefficient also vanishes
in every positive top degree: the unit-induced surjection on
degree-zero trace homology removes the remaining degree-one edge.
The [finite coextension theorem](../homological-implications/notes/2026-09-09-234817-acyclic-cosyzygy-extensions-and-gorenstein-symmetry.md)
now proves GSC when Ext_right-A^q(C_n,C_n)=0 for q>=2 and the full
Ext¹ graph of its noninjective types is acyclic, counting loops as
cycles, where n=id(_A A)<infinity (HI106). For n<=2 the higher-Ext
condition is automatic. This includes the earlier semisimple relative
endomorphism case and also allows nonsemisimple rings. An actual tilting
module containing DA gives the summand-count contradiction over every
field. The [cyclic-envelope obstruction](../homological-implications/notes/2026-09-10-001224-cyclic-coextensions-and-the-persistent-reverse-extension.md)
proves that finite extension envelopes retaining the whole cyclic sum
cannot yield a rigid replacement (HI106). Their projective dimensions
remain bounded, so dimension growth supplies no contradiction. The
[relative-cut theorem](../homological-implications/notes/2026-09-10-004232-relative-cuts-and-the-second-self-extension.md) now proves actual quotient/core preservation for monomorphisms in
add(C_n), since DA is injective, and gives an exact second-self-extension
quotient for both monic and epic cuts (HI110). A cut across a nonzero
top-Ext edge creates a persistent degree-two group. A useful cut must
avoid that obstruction and reduce the full Ext support; existence is
not proved. Cyclic full Ext¹ support and higher positive cohomology
remain open.

The [stronger actual localization](notes/2026-09-10-013400-a-unital-localization-passing-both-top-dual-windows.md)
has H^0R=S and only H^1R=Q nonzero above it, over a sixteen-dimensional
base of global dimension two (claim 107). It satisfies the exact
self-Tor return and low Hochschild vanishings, has every primitive
diagonal nonzero, and now passes BOTH top regular-dual windows.
The module D(Q_S) is even projective. Nevertheless the full regular
dual of R is concentrated in degree one of dimension 65; that of DR
also has a nonzero degree-two group. Thus the top windows do not
replace the full canonical DA conditions. This is not a regular-cosyzygy
realization or a GSC counterexample.

The [canonical approximation test](notes/2026-09-09-040318-one-canonical-bidual-embedding-and-the-next-kernel.md)
embeds V** in a fixed projective once and identifies G with the evaluation
kernel of E=DW, which has injective dimension at most two. The next
bidual map has kernel G**, and all later maps have the same image and
growing kernels. Repeating the approximation therefore supplies no
length bound. The exact obstruction is Ext¹(E/G,A)≅G*, with E/G
torsionless; no new vanishing or injective-dimension transfer is proved.
The inclusion G→E already factors through a projective, and the transpose
sequence retains its initial G*. Neither comparison removes the defect.

The [full first-Ext bimodule](notes/2026-09-09-045428-canonical-ext-actions-diagonal-corners-and-target-grade.md)
now identifies the actual projective-indexed blocks as e_jLe_i. Every
source-idempotent column has target-left grade at least two; its Ext into
A can occur only in degree two. Arbitrary source actions commute with this
left action, but need not be right A-linear. No zero diagonal is forced,
and surjectivity of the canonical map from A to the stable endomorphism
ring remains unproved. A nonzero canonical block with zero diagonal
would give a rigid finite-pd summand and the stated conditional Boundedness
witness; existence remains unresolved.

At n=2, vanishing of the evaluated defect below is equivalent to GSC,
as is rigidity of the whole canonical W. Neither vanishing nor a rigid
noninjective proper summand has been proved. The
[source-defect realization](notes/2026-09-09-025816-source-defect-biduality-and-the-extension-obstruction.md)
now identifies its k-dual G as the split complement of V=DZ₂ in V**,
and as Ext¹(C**,A) for C=Tr(ΩD(A_A)). The known Ext¹(C,A)=0 has
not supplied extensions across C of maps from the defect into A. A strict
bimodule coresolution supplies the full source action but leaves its
final Hom term uncontrolled. These are exact descriptions of the gap;
they give no additional vanishing.

Claim 91 identifies the canonical trace quotient as the top-Ext defect
evaluated through its source endomorphism action. At pd(DA)=2 it is
Ext¹(W,W), belongs to (DA)^{perp>0}, and is generated by injectives.
Trace iteration of W therefore reaches zero after at most two steps;
it cannot supply the proposed Strong Nakayama witness. The uniform
formula holds at every finite pd(DA)≥2 in the claim's stated range.
The evaluated defect has not been proved rigid or of finite pd, and
no noninjective rigid summand of W has been found.

Claims 30 and 40 now have their correct scope. The general trace
cokernel fits into an exact sequence with Ext¹(Z₁,M) and Ext¹(I⁰,M);
identifying it with Ext¹(Z₁,M) requires the last group to vanish.
The [hereditary counterexample and correction](notes/2026-09-09-014308-canonical-injective-trace-and-corrected-ext-scope.md)
show why injectivity in the first Ext variable does not suffice.
The restriction to (DA)^{perp>0} used in the Fac/GSC criterion is
valid, so that criterion and the trace-annihilation results remain.
The two injective traces agree for every target. The old census
program measures the trace deficit; its header is corrected without
rerunning it, and its absent output was not revalidated.

[Boundedness claim 89](../boundedness-counterexample/CLAIMS.md#89-every-rigid-module-over-a-dual-number-extension-is-induced)
proves that every rigid module over A⊗k[t]/(t²) is induced from A,
over every field, with no finite-pd assumption. Full ARC and
Boundedness are invariant under this operation, and so is Tachikawa II
for self-injective A. Claim 87 covers arbitrary local coefficient
algebras for finite-pd self-orthogonal modules; claim 90 gives forward
finite-pd descent for nonconstant central flat Artinian deformations.
These results close the respective parameter constructions. They
prove neither semisimplicity of the canonical stable endomorphism
algebra nor existence of a selected rigid summand. The high-dimensional
canonical cosyzygy alternative remains hypothetical.

Claim 90 now determines the mixed generator Λ⊕U_λ⊕S_1⊕S_2.
Its endomorphism algebra has dimension 49, six simples, both
self-injective dimensions infinite, and both little finitistic dimensions
three, over every field and all nonzero parameters. The
[terminal Ext argument](notes/2026-09-09-022227-mixed-markov-generators-have-infinite-self-injective-dimensions.md)
classifies all finite relative resolutions and coresolutions; it excludes
finite length at least two. This is an all-degree proof, independent of
the exploratory computation. Self-oppositeness still occurs exactly at
q=1. This family can no longer supply a GSC counterexample.

Claim 92 also closes the generator with two distinct parameter modules
and the same two simples. Its 56-dimensional endomorphism algebra has
both self-injective dimensions six, both little finitistic dimensions
six, and infinite global dimension. The [four minimal relative
resolutions](notes/2026-09-09-024235-two-distinct-parameters-give-gorenstein-dimension-six.md)
work over every field and every permitted parameter pair, independently
of their q-orbits. The present general comparison returns to the source
action on the canonical top-Ext defect and its evaluated quotient;
vanishing of that quotient remains unproved.

Claim 88 closes one construction proposed in the renewed classical
campaign: End_Λ(Λ⊕⊕_(λ∈F)U_λ) has both self-injective dimensions
exactly two for every finite nonempty parameter set in the twisted-periodic
example. The Nakayama functor cancels the second-syzygy parameter shift,
so every U_λ is τ-fixed. This is a proper-class result, not Gorenstein
symmetry in general. Claim 89 applies Chen–Koenig’s theorem to every
generator obtained by adjoining one more indecomposable, including a
simple, to this τ-stable base. Those endomorphism algebras satisfy GSC,
although their common finiteness and value are not determined in general.
Generators with several additional non-τ-fixed summands, beyond the
families of claims 90 and 92, and the canonical cosyzygy condition below
remain open.

Claim 67 uses C^T E=ΔC, with the division-ring dimensions in Δ.
Finite left injective dimension and nonsingular ordinary Cartan imply
left Strong Nakayama. A positive grading with semisimple degree zero
now gives an independent sufficient condition: its integral graded Euler
matrix is unimodular, even when the ordinary Cartan matrix is singular.
Ordinary Euler additivity then bounds every finite module's dimension by
the total dimension of its regular Ext groups. No module grading is
required. The [relative comparison](notes/2026-09-10-111054-relative-euler-injectivity-over-radical-square-zero-degree-zero.md) extends this conclusion to split
self-injective radical-square-zero degree zero with projectivity of the
whole algebra on both sides. More generally it suffices for the homogeneous
components to admit separate bimodule gradings over one positive grading
of degree zero. The split semisimple determinant mechanism also follows
from HI82; publication novelty of these consequences is not certified. Without these
sufficient hypotheses the Euler radical remains uncontrolled, and the
separate torsionlessness needed for GSC is not supplied.
Finite left injective dimension of gr_rad A now gives an exact filtered
transfer: the ordinary regular Euler matrices agree and id(_A A) is
at most id(_gr A gr A). Finite injective dimension of A alone does
not imply that of gr_rad A; the symmetric five-dimensional example in
HI111 has nonzero canonical Rees torsion in every positive degree.

Claim 87 closes universal self-extensions of the whole canonical
first-Ext-only kernel W. Division stable endomorphisms also exclude
noninjective summand extraction. Over C, the extension to orthogonal
stable bricks with vanishing second Ext has a surviving trace for
every occupied first-self-Ext loop. If every brick has such a loop,
the extension closure and all its nonzero summands remain nonrigid.
The checked enhanced model permits negative Hom. A seven-dimensional
hereditary example shows that a directed Ext cycle alone cannot
exclude rigid summands. The generic self-loop obstruction does not prove
canonical semisimplicity. Claim 93 now shows that canonical semisimplicity would
force the opposite diagonal conclusion and permit summand extraction.
Claim 94 also permits extraction by a cokernel under its exact map
hypotheses; it does not settle the general radical case.

Claim 86 gives a conditional connection with the other classical targets.
For j>=pd(DA), a noninjective indecomposable summand of Z_j whose
projective dimension is at most j would yield explicit Boundedness,
left Auslander--Reiten and left Proj=Inj counterexamples. No such summand
has been constructed. At pd(DA)=2, the alternative pd Z_2=3 gives a
minimal injective-approximation kernel of projective dimension two with
nonzero first self-Ext and no higher self-Ext. Stable cosyzygy transport
preserves this obstruction; essentiality alone does not force a drop.
The [proof and precise remaining dichotomy](notes/2026-09-08-185819-cosyzygy-summands-and-first-ext-obstruction.md)
do not assert ARC implies GSC.

The September 8 classical campaign added claim 85 without resolving GSC.
The canonical horseshoe epimorphism q_j has exact Hom(Omega M,-) defect
Ext^j(M,A). At pd(DA)=2 the critical q_2 therefore always fails to be a
right syzygy approximation, while every later q_j already is one.
Adjoining the missing maps repairs q_2, but the new kernel retains explicit
self-extension terms of Omega DA. The
[auxiliary comparison](notes/2026-09-08-173916-auxiliary-ext-comparison-and-total-acyclicity.md)
identifies the unknown dual-tail maps and upgrades claim 83's periodic
module to Gorenstein-projective. Even total acyclicity and finite original
projective dimension therefore do not replace the missing canonical
membership. The independent proof mandate and its full scope persist.

GSC is not proved over any field in this thread, and no counterexample has
been certified. The renewed run establishes the following checkpoint.

- **Canonical syzygy test (claim 24, proved/agent).** Put `T=D(A)_A`,
  `n=id(_A A)>=1`, and let `Z_j` be the minimal right cosyzygies of
  `A_A`. GSC is equivalent to
  `Omega^(n-1)Z_n` belonging to `add(Omega^(n-1)T)`, where `add`
  means summands of finite direct sums. A finite coresolution prefix
  constructs a projective `P` and an ordered filtration of
  `Z_1 direct-sum P`; its only uncontrolled layer is the displayed
  syzygy. Equivalently, GSC asks for such a filtration with at most
  `n` layers in `add(Omega^(n-1)T),...,add(T)`, from bottom to top.
  The required membership remains open.
- **Ordered Ext elimination (claim 1, proved/agent).** Let
  `id(_A A)=n>=1`. Split the right syzygies
  `D(A),Omega D(A),...,Omega^(n-1)D(A)` into indecomposable summands.
  Draw an edge `V->U` when `Ext^1(U,V)!=0`. If the vertices reachable
  from nonzero `Ext^1(U,A)` induce an acyclic graph, universal extensions
  construct the finite approximation and prove `id(A_A)=n`.
- **Finite Ext window (claim 1, proved/agent).** It suffices that the
  minimal left injective coresolution satisfies `Ext_A^q(I^j,A)=0`
  for `j<=n-2` and `j+2<=q<=n`. This weakens the earlier bounds
  `pd(I^j)<=j+1` and retains the consequence `domdim(A)>=n-1`.
- **Approximation criterion (claims 23--24, proved/agent).** Under
  `id(_A A)<infinity`, put `X={M:Ext_A^{>0}(M,A)=0}` in left modules.
  GSC is equivalent to existence of a finite right `X`-approximation of
  `_A D(A)`. If one exists, its projective cover already works. The
  corrected proof uses Auslander--Reiten Theorem 5.4 and works for every
  finite injective dimension. This is equivalent strength, not a solution.
- **Cosyzygy growth (claim 73, proved/agent).** Under `id(_A A)<infinity`,
  the dimensions of the minimal right cosyzygies of `A_A` either terminate
  at zero or tend to infinity. This holds over every field. Their
  projective dimensions are finite; claim 13 now shows that they exceed
  their indices in a counterexample. The growth proof uses the uniform
  bound on finite projective dimensions at fixed algebra and module dimensions.

Proofs and source checks:
[the canonical test and free-complement obstruction](notes/2026-09-05-155643-canonical-syzygy-test-and-free-complement-obstruction.md),
[the projective-stabilization certificate](notes/2026-09-05-153229-projectively-stabilized-ordered-filtration.md),
[ordered Ext elimination](notes/2026-09-05-145507-ordered-ext-elimination-and-summand-extraction.md),
[the cotilting repair](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md)
and [the field-independent growth argument](notes/2026-09-05-135327-cosyzygy-growth-over-arbitrary-fields.md).
None is claimed to be new in the literature.

The remaining general step is the canonical membership in claim 24.
At `n=2`, a pullback always supplies
`0->Omega Z_2->Z_1 direct-sum P(Z_2)->E(Z_1)->0`, with
`P(Z_2)` the projective cover. The complement and maps are thereby
specified without assuming termination of the coresolution. Proving
`Omega Z_2` belongs to `add(Omega T)` would finish this case; no such
general proof has been established.

The [auxiliary-approximation obstruction](notes/2026-09-05-163951-minimal-syzygy-and-periodic-approximation-obstruction.md)
(claim 83, proved/agent) shows that a presentation by
`add(A direct-sum Omega T)`, even with minimal-syzygy status and
projective dimension one, does not force membership in `add(Omega T)`.
A nine-dimensional algebra of global dimension two already gives a
nonprojective period-one module after applying `Hom(A direct-sum Omega T,-)`.
The September 8 check shows that this module is already Gorenstein-projective,
so a totally acyclic auxiliary resolution would also be insufficient.
Thus finite projective dimension need not survive this functor, and its
endomorphism algebra can have infinite global dimension. The actual
canonical module in that example does satisfy the required membership;
the special coresolution maps remain the relevant distinction.

The [canonical endomorphism realization](notes/2026-09-05-172522-canonical-syzygy-endomorphisms-and-comparison-defect.md)
(claim 84, proved/agent) shows that `End(Omega Z_2)`, even modulo
maps through projectives, can be Morita equivalent to any finite-dimensional
algebra while `A` has global dimension two. Canonical syzygy endomorphisms
need not lift even modulo the radical. The same note exhibits the
canonical horseshoe epimorphism's approximation failure, which claim 85
now proves for every algebra with pd(D(A)_A)=2;
in the nilpotent nine-dimensional example exactly three further copies
of `R=Omega I_1` correct it to a split epimorphism. These results leave
the identity factorization through `Omega T` open in general.

Claim 21 shows why the projective addition matters. For the specified
seven-dimensional algebra of global dimension two, no finite extension
recipe using only the original syzygy summands gives the approximation.
For a complement `P_1^u direct-sum P_2^v direct-sum P_3^w`, its `Z_1`
has an arbitrary finite syzygy filtration exactly when `u>=3`, and the
required two ordered layers exactly when `u-v>=3`. Thus no free
complement works, and adding an arbitrary projective can destroy the
ordered property. The minimum added dimension is nine, attained by
`P_1^3`, over every field. The new note also describes the monoid of
projective additions that preserve a two-layer certificate for any
algebra. Ext cycles alone do not signal a GSC counterexample.

The earlier finite-field argument also remains insufficient: counting
images in the target does not establish the factorization property.

The [finite-field orthogonal-witness theorem](notes/2026-09-09-185059-finite-field-k0-zero-complements-from-an-orthogonal-witness.md)
now excludes another arithmetic closing argument (claim 101). Over
some finite field, a finite-global-dimension algebra with 13 simples
has a nonfull exceptional sequence of length 13 and a nonzero
admissible complement with integral K0=0. The proof spreads out a
specific nonzero perfect orthogonal object; it does not assume
non-generation specializes. Full rank and finite-field arithmetic
therefore do not force generation. The [absolute Hochschild test](notes/2026-09-09-213938-absolute-hochschild-homology-and-the-silting-obstruction.md) strengthens this obstruction: that complement has no positive
Hochschild cohomological degrees and no silting object. Every classical
generator has positive self-Hom, even though a finite-dimensional dg
endomorphism model exists. Its regular derived dual is nonzero, so
canonical DA annihilation explicitly fails. It is not a GSC
counterexample. The all-field target remains open.

## Reliable reductions and known classes

- A counterexample with `id(_A A)=n<infinity` has finite left finitistic
  dimension at most `n`, but infinite right little finitistic dimension,
  witnessed by the right cosyzygies of `A_A` (claim 62).
- The left weak-Gorenstein condition is equivalent to GSC under finite
  left self-injective dimension (claim 47). The torsionless/reflexive
  forms are in claims 68 and 69. They remain equivalent-strength forms.
- A counterexample over any field specializes to one over a finite field
  (claim 72; re-audited at this checkpoint). This does not reduce the
  characteristic to two. Growth of the canonical cosyzygies is already
  available over `C`, so it is not a reason by itself to select finite
  fields.
- Existing known-class results cover finite global dimension, monomial,
  radical-cube-zero, representation-finite, local, and self-injective
  algebras, as well as algebras isomorphic to their opposites. Claims
  48 and 50 record the torsionless-finite, Auslander-type and ultimately
  closed classes with their exact source qualifications.
- The first unrestricted injective-dimension case is still `n=2`.
  Any counterexample there has dominant dimension zero. More generally
  a counterexample fails the finite Ext window and has a reachable
  cycle among the canonical syzygy summands. Neither failure alone is
  sufficient: the new note gives Gorenstein examples with both features.

## Corrections governing reuse

The old Lemma W0 in the
[one-triangle note](notes/2026-07-24-193422-one-triangle-form-and-first-step-calculus.md)
is false: it reverses standard t-structure orthogonality. The same error
occurs in the proof of Lemma AA1 in the
[approximation note](notes/2026-07-24-195742-approximation-form-and-the-dual-locked-simple.md).
The new cotilting note gives a small explicit refutation of W0 and replaces
the approximation, special-preenvelope and injective-envelope arguments.
Do not reuse the standalone AA1 truncation argument; its stronger isolated
statement is not certified by that proof.
The same note repairs the free-complex assertion in the earlier generator
reduction by proving closure of the decomposition class under direct summands.

The earlier assertion that the route census excluded every formal proof
or required a particular new bimodule invariant was unsupported. Claims
67 and 69 now record the precise Euler and adjunction identities.
Historical route discussions remain in notes and Git, not as exclusions on
future research.

Weiqing Li's arXiv:2607.28011v1 does not settle the target: its Corollary
2.5 is refuted over `k[t]/(t^3)`. The
[paper-review ledger](../gorenstein-symmetry-paper-review/LEDGER.md)
owns that audit. Current inspection of arXiv:2608.13898v2 and
arXiv:2609.03365v1 found conditional results, not a replacement proof.
The forward-citation provider check was incomplete; details are in the
cotilting checkpoint note.

## Computational frontier

Claim 82 now closes all 777 retained presentations of the specified
graded Loewy-four ideals over GF(2) on C2L and K2R. The graded Euler
criterion proves both self-injective dimensions infinite for 766;
terminating resolutions settle eight, and explicit opposite-isomorphisms
settle the remaining three. The [result and reproduction manifest](../../results/gorenstein-symmetry-proof/p80-p81-graded-euler-cubic-frontier-gf2.md)
records the exact finite scope and independent polynomial verification.
The general conjecture remains open. Other previous censuses remain in
the counterexample thread and historical notes.

The [filtered-ideal classification](notes/2026-09-10-145015-weighted-gradings-for-loewy-four-looped-two-cycles.md)
now treats arbitrary fields on both quivers (claim 110). Every C2L ideal
between J^4 and J^2 admits one of three actual positive weight gradings
or gives a symmetric algebra; every K2R ideal in this range is already
path homogeneous. Both classes satisfy Generalized Nakayama. Finite
injective dimension on one side implies all-module Strong Nakayama on
that side. For the remaining GSC attack, weighted Cartan polynomials can
be computed from the corresponding homogeneous presentation with those
same weights. This dimension identity does not transfer finite injective
dimension from A to its radical associated graded algebra; an explicit
eight-dimensional deformation changes both values from infinity to zero.

The current construction was verified on two fixed algebras over `GF(2)`
and `Q`; this is not an extension of the census. The
[computation record](../../results/gorenstein-symmetry-proof/ext-graph-approximation-examples.md)
records the exact commands and finite approximation maps. Local output:
`data/gorenstein-symmetry-proof/ext-graph-approximation-examples.json`.
The same four cases now also verify the ordered filtration certificates
obtained by pullback, including the projective complements and the
decompositions of `Z_1`. The sharp lower bound is proved separately.
For the seven-dimensional example, the output additionally checks the
Hom/Ext table and four explicit ordered certificates over each field.
The universal classification of complements is proved in the note.

A separate [fixed-algebra calculation](../../results/gorenstein-symmetry-proof/canonical-membership-obstruction.md)
checks claim 83's module construction and canonical syzygy over `GF(2)`
and `Q`. It also checks both self-injective dimensions of the two basic
auxiliary endomorphism algebras: all are two, despite their infinite
global dimension. Local output:
`data/gorenstein-symmetry-proof/canonical-membership-obstruction.json`.

The [canonical-map checks](../../results/gorenstein-symmetry-proof/canonical-syzygy-lifting.md)
cover four fixed matrix presentations over `GF(2)` and `Q`, eight cases.
They verify the canonical cosyzygies, endomorphism dimensions, nonliftable
idempotents and identity factorizations. In the nilpotent case they also
construct the horseshoe map, its Hom defect and the three correcting maps.
Local output: `data/gorenstein-symmetry-proof/canonical-syzygy-lifting.json`.

## Current opportunities

- Use the nonzero canonical localization to constrain the finite obstruction
  O_Q of claim 113 and the endomorphism Tor groups of claim 114.
  The first obstruction vanishes exactly when Tor_1^E(V,W) has zero
  regular Hom; later cover obstructions are the subsequent Tor groups.
  A proof that all these Tor modules are V-generated would eliminate
  the derived evaluation defect, but an additional argument would still
  be needed to deduce Q=0.
  Both universal self-orthogonality and tau-rigidity of the actual V
  are refuted in global dimension two (claims 112–113). The action
  coefficient and all-semi-GP target constraints give no exhaustion
  of J_E; an argument must use further canonical structure.
- Use the actual canonical coupling to exclude a full regular-orthogonal
  brick at left self-injective dimension two. Claim 111 supplies such
  a brick from any nonzero full regular-orthogonal module, but does not
  kill its self-Ext or make it an ordinary simple module.
- Analyze the nontrivial degree-zero unit A->H^0R. Under the Euler
  hypothesis, claim 108 excludes every n=2 unit-isomorphism case,
  including an arbitrary negative tail. Claim 109 now identifies
  ordinary biduality with scalar extension and proves Tor_1(S,V)=0.
  Its finite defects IV, Tor_1(C,V), and C tensor_A V remain possible.
  In the surjective-unit branch the next localization is controlled
  first by (I/I^2) tensor_S Q; test this exact conormal term using the
  full DA coupling and the annihilator J. The vanishing of IV itself
  is not a necessary conclusion, even in finite global dimension.
- In the canonical n=2 case with gl.dim S≤2, test nonvanishing of
  F*=Hom_A(DS,A), or use the full evaluation and A-dual coupling when
  F*=0. Even an actual unital localization permits every diagonal to
  survive while BOTH top regular-dual windows hold (claim 107). Its
  explicit whole-complex dual defect leaves the full DA coupling as
  the required extra input.
- Prove that the canonical module `Omega^(n-1)Z_n` belongs to
  `add(Omega^(n-1)D(A))` from `pd(D(A)_A)=n` alone. At `n=2`, the
  candidate is the known pullback kernel `Omega Z_2`; seek an identity
  factorization using maps to and from `Omega D(A)`. The canonical
  presenting epimorphism need not itself be a right approximation, and
  the endomorphism ring alone has no Morita invariant restriction
  beyond those of arbitrary finite-dimensional algebras (claim 84).
- Use Hom/Ext constraints and the projective-cover monoid to analyze
  proposed correcting constructions. Their sufficiency is proved only
  for the specified example. Free replacement and arbitrary projective
  enlargement are not automatic operations on ordered certificates.
- Seek finite replacement families whose Ext-orthogonal class is still
  `B` and whose relevant dependency graph is acyclic. No assertion that
  such families always exist has been established.
- Seek a dimension bound on the canonical cosyzygies. The growth theorem
  gives the consequence of a bound, not the bound itself.
- Use existing finite certificates for targeted tests of a proposed
  structural lemma. Extending a bounded resolution walk alone does not
  prove infinite projective dimension.
