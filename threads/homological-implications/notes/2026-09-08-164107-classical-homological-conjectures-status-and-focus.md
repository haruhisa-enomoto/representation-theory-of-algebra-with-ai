# Classical homological conjectures: status and campaign focus

Date: 2026-09-08T16:41:07+09:00
Agent: codex
Evidence: dated literature synthesis and publication-status correction; no new mathematical resolution

This account assumes familiarity with finite-dimensional algebras, projective
and injective resolutions, Ext, and tilting modules. Let A be a
finite-dimensional algebra over a field k. Modules are finite-dimensional
left modules unless arbitrary modules are explicitly allowed. Write
DA=D(A_A), where D=Hom_k(−,k), and let
`0→A→I⁰→I¹→⋯` be the minimal injective resolution of the left regular
module. Here pd, id, and gldim mean projective, injective, and global dimension.
Let s(M) count the nonisomorphic indecomposable summands of M and let n(A)
count the isomorphism classes of simple A-modules. A module U is
self-orthogonal if Ext_A^i(U,U)=0 for every i>0.

The major classical conjectures below remain open in their general
finite-dimensional-algebra scopes, including the general complex-algebra
problem. Existing partial results and equivalent reformulations in this
repository do not constitute general resolutions. The literature check was
completed on September 8, 2026; this is a dated status assessment, not an
exhaustive certification that no other manuscript exists.

## The principal open problems

| Conjecture | Exact assertion | Present boundary |
|---|---|---|
| Little finitistic dimension (FDC) | The supremum of pd M over finite M of finite projective dimension is finite. | Open. Many substantial classes are known; finiteness is not known for arbitrary finite-dimensional algebras. |
| Big finitistic dimension | The same supremum, allowing arbitrary modules, is finite. | Open. It implies the little assertion for the same algebra. Equality of the two dimensions is already false. |
| Auslander–Reiten (ARC) | If Ext_A^i(M,M⊕A)=0 for every i>0, then M is projective. | Open, including the general self-injective case. |
| Gorenstein symmetry (GSC) | id_A A is finite if and only if id_Aop A is finite. | Open. If both are finite, their equality is classical; the missing step is finiteness on the other side. |
| Nakayama (NC) | If every Iⁱ is projective, then A is self-injective. | Open; equivalently, infinite dominant dimension forces self-injectivity. |
| Generalized Nakayama (GNC) | Every indecomposable injective occurs in some Iⁱ. | Open; equivalently, every simple S has Ext_A^i(S,A)≠0 for some i≥0. |
| Strong Nakayama (SNC) | Every nonzero finite M has Ext_A^i(M,A)≠0 for some i≥0. | Open. Degree zero is included. |
| Wakamatsu tilting (WTC) | Every Wakamatsu tilting module of finite projective dimension is tilting. | Open. The finite-projective-dimension hypothesis distinguishes it from stronger assertions that have counterexamples. |
| Boundedness (BC) | Every self-orthogonal module U satisfies s(U)≤n(A). | Open, including the general finite-projective-dimension restriction. Representation-finite algebras satisfy it. |
| Proj=Inj (PIC) | Every Wakamatsu tilting module T satisfies s(T)=n(A). | Open. Universally equivalent to equality of the numbers of relative projectives and injectives in the exact-category formulation below. Representation-finite algebras satisfy it. |
| Tachikawa I | Ext_A^i(DA,A)=0 for every i>0 implies that A is self-injective. | Open. |
| Tachikawa II | For self-injective A, Ext_A^i(M,M)=0 for every i>0 implies that M is projective. | Open; this is ARC restricted to self-injective algebras. |
| Auslander–Gorenstein (AGC) | If pd Iⁱ≤i for every i≥0, then both regular modules have finite injective dimension. | Open. The hypothesis is the Auslander condition; symmetry under this condition does not prove finiteness. |
| Cartan determinant | If gldim A is finite, then det C(A)=1, where C(A) records the composition multiplicities of indecomposable projectives. | Open in general; det C(A)=±1 is known. Enomoto's August 2026 preprint proves the representation-finite case over algebraically closed fields. |

For current statements and source context, see
[Giatagantzidis](https://doi.org/10.1112/blms.70222),
[Chen–Hu–Qin–Wang](https://arxiv.org/abs/2011.02729v1),
[Chen–Xi](https://arxiv.org/abs/2603.20643v2),
[Enomoto on Wakamatsu tilting](https://arxiv.org/abs/2301.13498v2), and
[Klász–Marczinzik](https://arxiv.org/abs/2508.19079v1).
Exact local source locators appear below. The last source calls AGC the
“Auslander–Reiten conjecture”; this account uses AGC to distinguish it from
the module assertion ARC in the table.

## What is known and what still blocks the general case

FDC is known for monomial algebras, radical-cube-zero algebras, and algebras
of representation dimension at most three, among other classes. Recent
radical-preservation results provide further reductions and positive
classes. These remain restrictions on the algebra, whereas a permitted
choice such as k=C still leaves the unrestricted conjecture difficult.
The distinction between little and big dimensions is substantive:
Huisgen-Zimmermann's monomial examples already refute their proposed equality.
See the [audited finitistic-dimension records](../CLAIMS.md) and
Giatagantzidis's introduction, lines 512–525 in the source listed below.

ARC is known for representation-finite algebras, torsionless-finite algebras,
radical-square-zero algebras, local radical-cube-zero algebras, and algebras
satisfying the usual cohomological finite-generation condition, among other
classes. Nevertheless it remains open for arbitrary self-injective algebras.
On such an algebra FDC is immediate, with little finitistic dimension zero,
but that does not resolve ARC: see Chen–Hu–Qin–Wang, lines 222–228.

Boundedness and Proj=Inj are explicitly included in the owner's requested
core. They are longstanding problems: Enomoto's Section 5 traces boundedness
to Happel's *Selforthogonal modules* (1995) and Happel–Unger (1998), and
Proj=Inj to Buan–Solberg (1998), with a relative-category version in
Auslander–Smalø (1980). The exact statements, attribution, and implications
are checked in [Enomoto's paper](https://arxiv.org/abs/2301.13498v2), lines
993–1082. The current [author question list](https://haruhisa-enomoto.github.io/questions/)
still lists both; no general resolution was located in the focused check.

The category formulation of PIC is as follows. Let C be an extension- and
summand-closed subcategory of mod A, with its inherited exact structure.
Assume C has an Ext-progenerator P and an Ext-injective cogenerator I:
it has enough relative projectives and injectives, and those classes are
add P and add I respectively, where add means finite sums and direct
summands. Then PIC predicts s(P)=s(I). Its equivalence to the Wakamatsu-module
statement is universal and may replace A by End_C(P). The conjecture concerns
the **numbers** of indecomposable projectives and injectives; it does not
assert that those two classes of objects coincide.

Both BC and PIC hold for representation-finite algebras; the finite count of
objects is a genuine hypothesis in that proof. In the repository,
[boundedness Claim 40](../../boundedness-counterexample/CLAIMS.md#40-boundedness-in-rank-at-most-two-and-global-dimension-at-most-two)
proves BC at proved/agent for Artin algebras with at most two simples and
global dimension at most two. The
[Proj=Inj record](../../proj-inj/CLAIMS.md#4-self-injective-projinj-is-the-second-tachikawa-conjecture)
identifies PIC with Tachikawa II on each self-injective algebra. BC has the
same equivalence there: BC applied to A⊕M forces a self-orthogonal M to be
projective, while Tachikawa II makes every self-orthogonal module projective
and hence bounds its summand count. Thus even this restriction contains a
classical hard problem. The recently refuted converse assertion that a
full-rank self-orthogonal module must be Wakamatsu tilting does not refute
either BC or PIC.

For GSC there are two publication details that affect the present status.

- Weiqing Li's *On a proof of the Gorenstein Symmetry Conjecture*,
  arXiv:2607.28011, was **withdrawn in v2 on July 31, 2026**. The author
  reports an error in the proof on the
  [arXiv record](https://arxiv.org/abs/2607.28011v2). The repository's
  [v1 audit](../../gorenstein-symmetry-paper-review/notes/2026-07-31-130459-false-filtration-corollary-breaks-the-proof.md)
  independently exhibits the false filtration corollary. The public
  withdrawal supplements that audit; neither is a counterexample to GSC.
- Dawei Shen's *Symmetry of self-injective dimensions under the Auslander
  condition*, [arXiv:2608.15974v2](https://arxiv.org/abs/2608.15974v2),
  revised September 1, proves symmetry for module-finite algebras over
  commutative Noetherian rings satisfying the Auslander condition. Its
  introduction explicitly credits Auslander–Reiten with the Artin-algebra
  case and Huang with the two-sided Artinian case. Thus its new scope extends
  the base ring; it does not resolve unrestricted GSC for Artin algebras or
  prove that the Auslander condition alone implies finite self-injective
  dimensions. The theorem's exact hypotheses and this attribution were
  checked in v2; this status report does not supply an independent proof audit.

For Cartan, the directly relevant project result is Haruhisa Enomoto's
[*The Cartan determinant conjecture for representation-finite algebras*](https://arxiv.org/abs/2608.23132v1),
submitted August 24, 2026. Theorem A covers every representation-finite
finite-dimensional algebra over an algebraically closed field. Theorem B
also covers suitable endomorphism algebras. This is a public preprint and a
proved/agent result in the [owning claim catalog](../../cartan-determinant-proof/CLAIMS.md);
the general Cartan conjecture remains open.

## Relations between the major conjectures

In the following display every node means validity **for every algebra** in
the chosen finite-dimensional-algebra scope. Opposite algebras are included.
These are implications or equivalent-strength formulations, not resolutions.

```text
FDC ⇒ WTC ⇒ GNC ⇔ ARC
       └──⇒ GSC

FDC ⇒ SNC ⇒ GNC ⇒ AGC ⇒ NC

BC ⇒ PIC ⇒ GNC ⇔ ARC
```

The [implication catalog](../CLAIMS.md) records the exact evidence and scope:
Claims 2–4, 7, 19, 24–25. Some arguments pass to the opposite algebra or to an
endomorphism algebra. In particular, the display does not assert
`FDC(A)⇒ARC(A)` for a fixed A. The self-injective example above illustrates
why replacing universal statements by fixed-algebra statements would be a
serious error. In the last line BC⇒PIC also uses an endomorphism algebra.
No implication from FDC to BC or PIC, and no new arrow to the Cartan
conjecture, is asserted here.

## Other established problems and resolved neighbors

The **Extension Conjecture**, also called the very strong no-loop conjecture,
remains open: a simple S with Ext¹(S,S)≠0 should have nonzero self-extensions
in infinitely many degrees. The **strong no-loop theorem**, proved by
Igusa–Liu–Paquette for finite-dimensional elementary algebras and hence over
algebraically closed fields, only says that such S has infinite projective
dimension. It does not ensure infinitely many self-extensions. See
[their source](https://arxiv.org/abs/1103.5361v1), lines 530 and 639–647, and
[Claim 36](../CLAIMS.md#36-extension-and-no-loop-branch).

The **Periodicity Conjecture** remains open over general fields, including C:
must every finite-dimensional twisted-periodic algebra be periodic? Over
algebraically closed fields this is equivalent to asking whether periodicity
of all simple modules implies bimodule periodicity. The
[existing proof thread](../../periodicity-conjecture-proof/LEDGER.md)
isolates the remaining finite-order question for the outer automorphism
arising from a bimodule syzygy. The locally finite field case is the
automatic finite-order case and is already excluded as a terminal result by
owner direction. A current source is Chan–Darpö–Iyama–Marczinzik,
[*Periodic trivial extension algebras and fractionally Calabi–Yau algebras*](https://arxiv.org/abs/2012.11927v4),
the question following the definition of twisted periodicity.

Two Hochschild-vanishing conjectures should be removed from a list of general
open targets. Happel's cohomological assertion was refuted by
[Buchweitz–Green–Madsen–Solberg](https://arxiv.org/abs/math/0407108v3).
Han's homological assertion is refuted by the 2026 preprint of
[Kong–Liu–Shen](https://arxiv.org/abs/2608.00177v1): their finite-dimensional
complex algebra has infinite global dimension and HH_n=0 for every n≥1.
The latter v1 construction has an
[existing repository proof audit](../../han-counterexample-paper-review/notes/2026-08-04-133846-v1-audit-and-conjecture-relations.md);
the public record still has v1 at this check. This is distinct from the
stronger tau-Hochschild questions. The owner's earlier pivot away from
tau-Hochschild special cases remains in force.

## Source versions and checkable locators

The catalog was checked before public discovery. Existing versioned sources
were used; Shen v2 was fetched with
`uv run python tools/fetch_arxiv.py 2608.15974v2 --source-only`, which also
updated its reference metadata. No PDF extraction or algebra computation was
needed. Public version and withdrawal records were checked on September 8.

| Source | Local TeX locator |
|---|---|
| O. Giatagantzidis, *Radical preservation and the finitistic dimension*, Bull. London Math. Soc. 58 (2026), e70222; arXiv:2412.10965v1 | `references/items/arxiv/2412.10965v1/source/Q-unif_Loewy_length.tex`, lines 512–525: FDC, big dimension, strict inequality, new class. |
| Y. Chen, W. Hu, Y. Qin, R. Wang, *Singular equivalences and Auslander–Reiten conjecture*, J. Algebra 623 (2023), 42–63; arXiv:2011.02729v1 | `references/items/arxiv/2011.02729v1/source/arxiv-source.tex`, lines 192–228: definitions, universal equivalence, self-injective boundary and positive ARC classes. Its unqualified same-side FDC→SNC sentence is not inherited; Claim 25 records the side correction. |
| Z. Chen, C. Xi, *Singular equivalences and homological conjectures*, arXiv:2603.20643v2 | `references/items/arxiv/2603.20643v2/source/arx-02606.tex`, lines 1147–1178: open Cartan/ARC assertions and positive centralizer-matrix class, including Tachikawa I and II. |
| H. Enomoto, *Maximal self-orthogonal modules and a new generalization of tilting modules*, arXiv:2301.13498v2 | `references/items/arxiv/2301.13498v2/source/arxiv-source.tex`, line 544: exact WTC statement; lines 917–923: Tachikawa II; lines 993–1082: BC, PIC, relative-category equivalence, historical attribution, finite-type case, and the algebra-changing implication. |
| V. Klász, R. Marczinzik, *A survey on Auslander-Gorenstein algebras*, arXiv:2508.19079v1 | `references/items/arxiv/2508.19079v1/source/main.tex`, lines 310–355: Auslander-condition symmetry, AGC, Nakayama family, and implications. |
| D. Shen, *Symmetry of self-injective dimensions under the Auslander condition*, arXiv:2608.15974v2 | `references/items/arxiv/2608.15974v2/source/selfinjective_dimension_symmetry_revised.tex`, lines 154–177: earlier Artin scope and exact new theorem. |
| H. Enomoto, *The Cartan determinant conjecture for representation-finite algebras*, arXiv:2608.23132v1 | `references/items/arxiv/2608.23132v1/source/main.tex`, lines 62–99: open general question and Theorems A–B. |
| K. Igusa, S. Liu, C. Paquette, *A proof of the strong no loop conjecture*, arXiv:1103.5361v1 | `references/items/arxiv/1103.5361v1/source/arxiv-source.tex`, lines 530, 639–647: proved field scope and distinct open Extension Conjecture. |

## Canonical implications

On September 8 the owner directed the union campaign to intentionally attack
difficult, famous homological conjectures, mainly classical ones, excluding
recent side questions from future target selection. The five source catalogs
remain available, but their auxiliary questions no longer provide substitute
targets. The owner then explicitly added Boundedness and Proj=Inj to this
core. The earlier substantive field permissions and explicit source
exclusions persist. This report designates no single conjecture as an
owner-selected priority and does not resume separately paused campaigns.

The union mandate and hosting ledgers record that direction. Present-facing
GSC dossiers are corrected from merely disputed to formally withdrawn claimed
proof, while GSC itself stays open. Existing proofs, refutations, and partial
results retain their precise scopes and evidence grades. No new allocation or
resolution is counted: the union remains at 38 allocations and 29 resolutions,
16 positive and 13 negative. No `data/` output was produced.
