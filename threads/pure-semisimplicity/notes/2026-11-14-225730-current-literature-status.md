Date: 2026-11-14T22:57:30+09:00
Agent: Codex
Type: literature

# Pure semisimplicity: current literature and the reported counterexamples

## Scope and present answer

This account assumes basic module theory and finite representation type.
It concerns the classical ring-theoretic pure semisimplicity conjecture,
not a higher-cluster-tilting or triangulated-category analogue.

As of 2026-11-14, the literature contains explicit claimed counterexamples:
Junpeng Ren's paper first appeared on October 29 and was expanded on
November 12; A. I. Generalov and A. Tursunbaev posted a different construction
on November 6 and a related finite-type construction on November 8.
It would be out of date to report the unrestricted conjecture simply as open.

The precise assessment here is **reported refuted in current preprints**.
The new theorem statements, constructions, cited criteria, and declared
formalization scope have been read. This session did not independently audit
the full proofs or rebuild the Lean project. The new mathematical claims
therefore carry `unverified` in this thread, while the older source-matched
theorems below carry `proved/literature`. No owner check is implied.
No correction or withdrawal was found in the primary records and targeted
searches consulted; this is a search result, not a certification of acceptance.

## The conjecture and its scope

A ring R is **right pure semisimple** when every right R-module is a direct
sum of finitely generated right modules. Such a ring is right artinian,
so finitely generated can be replaced by finitely presented. The conjecture
asks whether R must have finite representation type. Equivalently, does
right pure semisimplicity imply left pure semisimplicity?

For clarity, finite representation type here means left and right artinian,
with finitely many isomorphism classes of finitely generated indecomposable
modules on each side. In the pure semisimple setting the usual formulations
agree. The equivalence with simultaneous left and right pure semisimplicity
is credited to Auslander, Ringel–Tachikawa, Fuller, and Fuller–Reiten; Ren v2,
source lines 57–59, gives the separate directions and references. The
Chase implication to one-sided artinianity is recalled at line 135.

An **Artin algebra** is finite as a module over a commutative artinian
base ring. A ring that is only right artinian need not be an Artin algebra
or even left artinian. The conjecture was already settled positively for
Artin algebras, hence for finite-dimensional algebras over any field.
The recent division-ring constructions lie outside that positive boundary.

## Established positive boundary

The following classical results remain in force:

| Class or hypothesis | Result and attribution |
|---|---|
| Commutative rings | Positive, Warfield (1972). |
| Artin algebras | Positive, Auslander (1976). |
| Polynomial-identity rings | Positive, Herzog (1994), Theorem 6.7, following earlier Simson results. |
| A left pure semisimple ring with Morita duality mod-R → R-mod | Finite representation type, Herzog (1994), Corollary 5.3. |

**Source check.** Herzog's *A test for finite representation type*,
J. Pure Appl. Algebra 95 (1994), 151–182, was read in the Benson original.
Corollary 5.3 is stated on p. 152 and Theorem 6.7 on p. 153. The statements
and handedness were visually checked on those pages against the reusable
text extraction. His `mod-R` and `R-mod` mean finitely presented modules,
as specified on p. 153. Taking opposite rings gives the right-handed versions.
These are exact matches for Claim 1; no additional finiteness assumptions
have been dropped. His p. 151 recalls Warfield and Auslander, and p. 152
explicitly includes Artin algebras in the self-duality case. The original
Warfield and Auslander articles were not separately reread here.

Herzog's Theorem 6.9, also stated on p. 153, says that if a left-sided
counterexample exists, one exists which is hereditary and not right artinian.
After passage to opposites this gives the corresponding right-sided
reduction. Theorem 6.5 reduces to a triangular ring over division rings.
These are reductions, not counterexample constructions.

Local derivative:
`references/derived/text/herzog-test-finite-representation-type-1994.txt`,
PDF pages 1–4 = printed pp. 151–154; source:
`[local literature archive: ha/herzog_i/a-test-for-finite-representation-type.pdf]`.

## The earlier construction program

Let H ⊆ T be division rings, and regard T as an H–T bimodule M.
For an A–B bimodule N its right dual is Hom_B(N,B), a B–A bimodule.
The **right dimension sequence** lists the dimensions on the right of
M and its successive right duals over their respective division rings.
Thus its first entry is dim(T_T)=1; its second is dim(T_H).

Simson's construction program asks for the infinite sequence `(1,2,2,…)`
together with dim(_H T)=∞. Such an extension gives a counterexample
`R = [[H,T],[0,T]]`. Merely making left and right dimensions unequal does
not establish the required infinite sequence. This distinguishes the
generalized Artin problem from the older asymmetric-dimension constructions
of Cohn and Schofield.

The most useful entry point is Jan Šaroch, *Pure semisimplicity conjecture
and Artin problem for dimension sequences*, J. Pure Appl. Algebra 225
(2021), no. 11, 106745, [arXiv:1909.13864v3](https://arxiv.org/abs/1909.13864v3),
[published DOI](https://doi.org/10.1016/j.jpaa.2021.106745).

**Source check.** In
`references/items/arxiv/1909.13864v3/source/arxiv-source.tex`:

- Lines 133–137 define the right dual, dimension sequence, and the
  counterexample criterion; Proposition 1.2, lines 173–180, relates the
  construction to an explicit first-order theory.
- Lemma 1.3, lines 185–188, identifies the finite representation-type
  conclusion and periodic completion of a prescribed finite sequence.
- Theorem 1.5, lines 211–215, uses compactness: the periodic sequences
  `(1,2,…,2,1,n)`, with n−1 twos, for infinitely many n ≥ 2 suffice for
  a counterexample. Its assumptions and conclusion match Claim 2 exactly.
- Theorem 2.1, beginning at line 226, relates these finite sequences to
  tight embeddings of division rings into matrix rings.

In 2021, n=3 was available from Schofield and n=4 from Šaroch; the prescribed
families for n≥5 were missing (line 217). This describes the historical
obstruction, not the November 2026 status. Šaroch's proposed stronger
adjunction Conjecture A was sufficient for his program. The new constructions
do not, by themselves, prove that stronger assertion.

## The October-November 2026 results

### Ren: quantum chains

[Ren, arXiv:2610.39883v2](https://arxiv.org/abs/2610.39883v2),
*Counterexamples to the pure semisimplicity conjecture and Coxeter type I₂(m)*,
is the revision of *A counterexample to the pure semisimplicity conjecture*.
The first version was submitted on 2026-10-29; v2 on 2026-11-12.

For a field k and q∈k× of multiplicative order ℓ≥2, possibly infinite,
Ren forms division rings of fractions of successive quantum Laurent
algebras with relations

`t_(i+1) t_i = q t_i t_(i+1)`, with nonadjacent generators commuting.

Their union is T. Compatible conjugations define embeddings κ_r:T→T and
division subrings H_r=κ_r(T), with H=H_1. The announced conclusion is
dim(T_H)=2 and dim(_H T)=ℓ, with complete control of the iterated duals.

- If q has infinite order, `[[H,T],[0,T]]` is right pure semisimple,
  not left pure semisimple, and of infinite representation type.
- If q has finite order ℓ, the right dimension sequence has period
  `(1,2,…,2,1,ℓ)` with ℓ−1 twos. The triangular ring is hereditary
  artinian, with exactly ℓ+2 indecomposable finitely generated modules
  on each side, of Coxeter type I₂(ℓ+2).
- Choosing primitive roots of unity realizes every finite ℓ≥2.
  The revision also claims pairwise Morita inequivalent counterexamples
  over Q for q=2,3,4,….

**Source check.** The exact construction and theorems are in
`references/items/arxiv/2610.39883v2/source/quantum_chains_pure_semisimplicity.tex`,
lines 73–123 (`thm:main`, `thm:inf`, `thm:fin`, `thm:inv`, `cor:many`).
The criterion and flag interface are explained at lines 61–71 and 254–280.
The statements match the claimed scope. This is not an independent check of
the quantum-chain proof. The finite-order theorem allows any field containing
the required root of unity; the explicit realization over Q(ζ_ℓ) is stated
at line 106.

### Generalov–Tursunbaev: Weyl chains and a shift

[Generalov–Tursunbaev, arXiv:2611.09749v1](https://arxiv.org/abs/2611.09749v1),
*Division ring extensions and a counterexample to the pure semisimplicity
conjecture*, submitted 2026-11-06, starts with the doubly infinite chain

`[x_(i+1),x_i]=1`, `[x_i,x_j]=0` for |i−j|>1.

Let D be its fraction division ring, β the shift x_i↦x_(i+1), and
E=D(s;β), so sa=β(a)s. Over Q put x=x_(-1) and
H=Div_Q(x,s²xs⁻¹), where Div denotes generation as a division ring,
allowing inverses. Theorem 1.1 claims that `[[H,E],[0,E]]` is right pure
semisimple and of infinite representation type. Both diagonal division
rings are generated by two elements as division rings over Q.

In characteristic p≥3 their Theorem 1.2 gives finite representation-type
rings of Coxeter type I₂(p+2). Their follow-up,
[arXiv:2611.11619v1](https://arxiv.org/abs/2611.11619v1), *Division ring
extensions and the realization of Coxeter diagrams I₂(n)*, submitted
2026-11-08, uses quantized Weyl chains over Q(ζ_(n−2)) and realizes all n≥5,
again with two-generated diagonal division rings.

**Source check.** For the first paper, `source/main.tex` lines 106–137
define the objects and main theorems; lines 328–337 give the application
of Šaroch's Proposition 1.2. For the second paper, `source/main.tex`
lines 97–128 state the exact dimensions, periodic sequence, and finite-type
conclusion. These paths are under the respective versioned arXiv item
directories. The statements and criterion applications were read; no
independent full proof audit was performed. The first paper cites Ren
at line 145, so this record does not assert independent discovery.

The finite constructions also supply the family needed by Šaroch's
compactness theorem. That is a consequence conditional on the new
constructions, not a separate verification of them.

## Formalization and review status

Ren v2, source lines 537–543, declares AI assistance, author review of the
results, and a Lean 4 formalization of the original case k=Q, q=1/2.
The [public project README](https://github.com/oasisss6666/pure-semisimplicity-lean/blob/main/README.md)
was read on 2026-11-14. It displays a theorem asserting existence of a ring
that is right pure semisimple and not of finite representation type, and
a main theorem including failure of left pure semisimplicity for the
actual triangular ring. Thus the advertised target goes beyond merely
constructing a division-ring dimension sequence.

The README reports an audit of 832 theorem declarations, using only
`propext`, `Classical.choice`, and `Quot.sound`, with Lean v4.34.0 and
Mathlib revision `5ed2965256430c3649e86755f9576b54eca72435`.
These are the author's reported checks. This session checked the declaration
and README, not the build or the semantic correspondence of all definitions.
The README explains that its proof of failure of left pure semisimplicity
avoids formalizing the general Chase theorem. No blanket claim that all
v2 theorems are formalized is justified by these sources.

## Further literature and suggested reading order

1. **Šaroch (2021), above:** the shortest route into the division-ring
   problem, the exact dimension sequences, and the compactness mechanism.
2. **Ren v2 and Generalov–Tursunbaev's two preprints, above:** the current
   constructions, with the stated verification limits.
3. **Herzog (1994), above:** positive results and hereditary/triangular
   reductions. This is also useful for the relation to model theory.
4. **Simson**, *A class of potential counter-examples to the pure
   semisimplicity conjecture*, in *Advances in Algebra and Model Theory*,
   Algebra Logic Appl. 9 (1997), 345–373: the earlier construction criterion,
   particularly Theorem 3.5 as cited by Ren. Bibliographic/dependency pointer;
   the original chapter was not reread here.
5. **García**, *Small potential counterexamples to the pure semisimplicity
   conjecture*, J. Algebra Appl. 17 (2018), no. 10, 1850183,
   [DOI](https://doi.org/10.1142/S0219498818501839): Section 6 is the
   immediate predecessor of Šaroch's criterion. Pointer, not a new source audit.
6. **Fazelpour–Nasr-Isfahani**, *Locally finitely presented Grothendieck
   categories and the pure semisimplicity conjecture*,
   [arXiv:2401.07008v1](https://arxiv.org/abs/2401.07008v1), published in
   Canadian J. Math. 78 (2026), 328–354,
   [DOI](https://doi.org/10.4153/S0008414X24000919): categorical correspondences
   and equivalent formulations, not a resolution. The checked source
   `source/arxiv-source.tex` lines 259–268 and the corollaries at
   lines 474–480 and 607–614 distinguish these roles. Its older statement
   that the conjecture is open is not current status evidence.

For the classical Artin-algebra theorem the original reference is Auslander,
*Large modules over Artin algebras*, in *Algebra, Topology and Category Theory*
(1976), 1–17. Warfield's commutative result is *Rings whose modules have nice
decompositions*, Math. Z. 125 (1972), 187–192. These identities were checked
against the cited bibliographies, not fresh readings of those originals.

## Search coverage and source provenance

The local catalog and thread records were searched before external discovery.
There was no dedicated thread. Šaroch v2 was already held locally;
v3, Ren v2, both Generalov–Tursunbaev papers, and Fazelpour–Nasr-Isfahani v1
were filed with `tools/fetch_arxiv.py --source-only`. Original source archives
and download hashes remain in the ignored reference workspace.

Forward-citation discovery with `tools/reference_citations.py` for Šaroch
returned the three recent preprints above (Semantic Scholar: 3 records;
OpenAlex: 1; three after deduplication). Both providers completed pagination
and resolved to the correct work. A corrected forward-citation run for Ren
resolved to arXiv:2610.39883 on both providers (Semantic Scholar: 0 records;
OpenAlex: 1, the November 6 Generalov–Tursunbaev paper). These graphs are
incomplete discovery tools; zero is not evidence of no follow-up.

The initial local metadata had mistaken bibliography DOI tokens for paper
identifiers. Relevant item records were corrected against official arXiv
records. In particular, Šaroch's DOI is **10.1016/j.jpaa.2021.106745**;
**10.1142/S0219498818501839** belongs to García's 2018 paper. An initial Ren
citation query consequently resolved the OpenAlex side to an unrelated
Köthe-problem paper; that output was discarded and the corrected run above
replaced it. Scratch query outputs are under
`.research-scratch/pure-semisimplicity/2026-11-14-status/`.

Targeted current-status, correction, and withdrawal searches were also made,
and official version histories were inspected. No full proof or independent
audit campaign was started. No `data/` files were produced.

## Canonical implications

Create the owner-authorized `pure-semisimplicity` thread and index entry.
Record established positive results and the compactness implication separately
from the reported 2026 constructions. Preserve the distinction between the
reported refutation, the author's Lean declaration, and verification actually
performed in this repository. The bounded literature overview is complete.
