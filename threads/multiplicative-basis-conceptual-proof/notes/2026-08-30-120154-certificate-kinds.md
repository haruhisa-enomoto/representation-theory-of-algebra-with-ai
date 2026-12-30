Date: 2026-08-30T12:01:54+09:00
Agent: Claude
Type: theory

# Every certificate the linear proof touches is one of four hand-checkable kinds

## Scope

Classifies the parent's certificate cases that survive in the
reorganized proof (dependency-map note, updated by the separated-graph
and saturation notes).  Purpose: decide whether "no load-bearing finite
certificate" can be met by inlining, independently of the page count.

## Result

1. **Kind K1, template enumeration.**  Lemma 3.4(3)--(4) says naturality
   of coefficient projection for a tree source can fail only through a
   factorization `F(ν)=F(a)h` (or `hF(a)`) with `a,b` distinct arrows at
   one vertex and `ν` a maximal nonzero path starting (ending) with `b`.
   The alternatives of a source are therefore listed by hand: one per
   ordered pair of arrows at a branch vertex and maximal path.  Checked
   against the parent's lists: source 13 (four), 14 (five), 15 (four), 17
   (ten), 18 (four), 22 (four), 24 (five), 27 (ten, four after the
   relation and irreducibility).  The parent refutes each alternative by
   hand; the certificate only confirms the list.  For source 27, which has
   one commutative square and Hom-spaces of dimension at most one, the
   same rule applies once Lemma 3.4 is stated for Schurian sources (its
   minimal-bad-triple proof uses only that `ν` is the basis element of its
   Hom-space); this extension is a routine check, recorded as a task.
2. **Kind K2, one displayed vector.**  Representation-infiniteness of the
   hereditary sources is a Tits value zero at a displayed positive vector
   (parent Prop. "catalogue sources", 26 vectors); sources 27--28 use an
   orbit-dimension count (variety `≥36`, orbits `≤35`); `G02` is sixteen
   Tits values.  Each is a one-line substitution.
3. **Kind K3, crown adjacency.**  `C04`, `C06`--`C09` list the adjacent
   comparisons of a four-term crown and are refuted in the parent's table.
4. **Kind K4, separated graph.**  `G01` (any two of four extra edges
   between two `A_3` components close a cycle), `C10`, `D02`, `D05`,
   `D06` are Dynkin checks of small separated graphs.
5. **Genuinely computational remainder.**  `D01` (rewriting normal forms
   on the bounded diamond) and the 120 and 73 two-sided coefficient
   equations of sources 28--29 (non-tree naturality).  Both sit in
   Prop. 7.1 and are needed only for the residual fan-in/fan-out case
   named in the correction to the saturation note.  Prop. 4.3's `T04`
   orbit count is of kind K2.
6. **Conclusion.**  With the linear-proof architecture, the manuscript's
   certificate dependence reduces to kinds K1--K4, which are inlined as
   short hand enumerations, except the residual case in item 5.  The
   mandate's "no load-bearing certificate" condition is therefore
   attainable by inlining; the "substantially shorter" condition is the
   open one (estimate about 55--58 pages after removing Prop. 6.3(1),(3),(4),
   Prop. 7.1(1)--(2), sections 5.2, 7.3, 9 and the certificate appendix).

## Evidence

Template counts by applying the rule of item 1 to the displayed sources
(body.tex lines 2644--2760, 2820--2850, 2960--2990, 3260--3290,
3528--3570, 3841--3870) and comparing with the parent's enumerations.
Kind K2 from body.tex lines 5377--5441.  Kind K4 from lines 2905--2925,
3925--3935, 4035--4055, 4190--4230.

## Canonical implications

Ledger certificate audit: replace "kept certificates" by the kind table;
the campaign's black-box status becomes "none, after inlining", with the
residual fan-in/fan-out case as the only exception.
