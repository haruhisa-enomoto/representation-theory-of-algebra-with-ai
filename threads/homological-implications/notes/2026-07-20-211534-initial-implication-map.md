# Initial source-checked implication map

> **Corrected 2026-07-20:** this note originally identified Happel's
> `Ext_A^i(D(A_A),S)` condition with the standard left injective-resolution
> GNC.  It is the opposite-side condition.  Section 1 below is superseded by
> [`2026-07-21-040114-expanded-map-and-source-audit.md`](2026-07-21-040114-expanded-map-and-source-audit.md).

> **Corrected 2026-07-21:** this note also treated the source's two-sided
> `(WT)` conjecture as the repository's one-sided `WTC_L(A)`. The fixed
> conclusions are cross-side; Section 3 below now records the corrected
> statement.

## Scope

This package establishes the first durable implication graph among major
homological conjectures for finite-dimensional and Artin algebras. It checks
only the edges listed below. It does not claim that the graph is complete, and
it does not select a conjecture for a proof or counterexample campaign.

The default module convention is finitely generated left modules. Exact source
scope is retained: Happel's chain assumes a finite-dimensional algebra over an
algebraically closed field, while the other checked results are stated for
Artin algebras. Right-module formulations are transported through the opposite
algebra only where indicated.

Two edge types are kept separate:

- `P(A) => Q(A)` is an algebra-by-algebra implication for a fixed algebra.
- `P_all => Q_all` concerns universal validity and may change the algebra in
  the construction. It supplies no fixed-algebra arrow without another
  argument.

## Result

The source-checked graph is:

```text
fixed algebra

FDC_L => VC_D => NuC_D => GNC_R => NC
   |
   `=> WTC_L => GNC_R

WTC_L => [id(A_A)<infinity => id(_A A)<infinity]
(WTC_L and WTC_R) => GSC

GARC => ARC

universal validity only

GNC_all  <=>  ARC_all
GARC_all  =>   WTC_all
```

The BIREP handout also proposes the chain
`FDC => CC => GNC => KMC => NC` and a family of relative analogues. Those are
discovery leads only at this checkpoint: their load-bearing primary statements
have not yet been audited here.

## Evidence

### 1. Happel's classical chain

Research claim: for a fixed finite-dimensional algebra `A` over an
algebraically closed field, in Happel's left-module conventions,

```text
FDC(A) => VC(A) => NuC(A) => GNC(A) => NC(A).
```

Bibliographic identity: Dieter Happel, *Homological Conjectures in
Representation Theory of Finite-Dimensional Algebras*, expanded Sherbrooke
lecture notes, Bielefeld-hosted 12-page PDF (catalog identity
`paper:happel-homological-conjectures`).

Checkable locator: page 1 gives the assumptions and definitions (2)--(6).
Page 2, first section, states that (2) implies (3), (3) implies (4), (4)
implies (5), and (5) implies (6). Local extraction:
`references/derived/text/happel-homological-conjectures.txt`.

Match audit: exact for the displayed chain and the stated algebraically closed
finite-dimensional scope. `NuC` is Happel's Nunke condition, also called the
strong Nakayama conjecture in the BIREP handout. The source page image was
visually checked at
`references/derived/pages/happel-homological-conjectures/paper_p2.png`.

Verdict: exact match.

### 2. FDC implies WTC

Research claim: for a fixed Artin algebra `A`, finite little finitistic
dimension implies that every Wakamatsu tilting module of finite projective
dimension is tilting.

Bibliographic identity: Francesca Mantese and Idun Reiten, *Wakamatsu Tilting
Modules*, Journal of Algebra 278 (2004), 532--552,
doi:10.1016/j.jalgebra.2004.03.023 (catalog identity
`paper:mantese-reiten-wakamatsu-tilting-2004`).

Checkable locator: Proposition 4.4(i), journal page 547. The paper fixes an
Artin algebra and finitely generated left modules on page 533. Local extraction:
`references/derived/text/mantese-reiten-wakamatsu-tilting-2004.txt`.

Match audit: exact and algebra-by-algebra. Proposition 4.4 assumes the
Wakamatsu tilting module already has finite projective dimension, exactly as in
WTC. The statement and formula were visually checked at
`references/derived/pages/mantese-reiten-wakamatsu-tilting-2004/paper_p16.png`.

Verdict: exact match.

### 3. One-sided WTC has cross-side consequences

Research claim: for a fixed Artin algebra, with module sides displayed,

```text
WTC_L(A) => GNC_R(A),
WTC_R(A) => GNC_L(A),
WTC_L(A) => [id(A_A)<infinity => id(_A A)<infinity],
WTC_R(A) => [id(_A A)<infinity => id(A_A)<infinity].
```

Hence the conjunction of the two WTC sides implies full Gorenstein symmetry.
At universal level, `WTC_all=>GNC_all,GSC_all`, because applying the chosen
side to every algebra includes applying it to every opposite algebra.

Bibliographic identity: Apostolos Beligiannis and Idun Reiten, *Homological and
Homotopical Aspects of Torsion Theories*, Memoirs of the AMS 188, no. 883
(2007), ISBN 978-0-8218-3996-6 (catalog identity
`book:beligiannis-reiten-torsion-theories`).

Checkable locator: Chapter IV, section 3, pages 71--72, especially Proposition
3.1 and its proof. The section fixes an Artin `R`-algebra and uses finitely
generated right modules. Local extraction:
`references/derived/text/beligiannis-reiten-torsion-theories.txt`.

Match audit: the source works with right modules and defines its `(WT)`
conjecture by writing both the tilting and cotilting halves together. The GNC
proof uses the cotilting half for right modules, which dualizes to
`WTC_L(A)` and concludes `GNC_R(A)`. The Gorenstein-symmetry proof uses the
tilting half for right modules and proves only the displayed oriented
implication. Applying the statement to `A^op` supplies the other orientations.
Pages 71--72 were visually checked under
`references/derived/pages/beligiannis-reiten-torsion-theories/` because the
module-side subscripts are load-bearing.

Verdict: the original same-side/full-symmetry reading was too strong; the
displayed cross-side and oriented statements are the exact fixed consequences.

### 4. Universal GNC is equivalent to universal ARC

Research claim: GNC holds for every Artin algebra if and only if ARC holds for
every Artin algebra; no fixed-algebra equivalence is asserted.

Bibliographic identity: Maurice Auslander and Idun Reiten, *On a Generalized
Version of the Nakayama Conjecture*, Proceedings of the American Mathematical
Society 52 (1975), 69--74,
doi:10.1090/S0002-9939-1975-0389977-6 (catalog identity
`paper:auslander-reiten-generalized-nakayama-1975`).

Checkable locator: page 70 states the generator formulation; Theorem 1.1 on
pages 71--72 sends a counterexample on one Artin algebra to a counterexample on
an endomorphism algebra in either direction. Local extraction:
`references/derived/text/auslander-reiten-generalized-nakayama-1975.txt`.

Match audit: the original generator formulation is formally equivalent to the
modern ARC formulation. If `M` satisfies
`Ext_A^i(M,M ⊕ A)=0`, then `M ⊕ A` is a generator with no
positive self-extensions. Conversely, for a generator `M`, `A` belongs to
`add(M)`, so vanishing of `Ext_A^i(M,M)` also gives vanishing of
`Ext_A^i(M,A)`. Crucially, Theorem 1.1 changes the algebra. Pages 69--72 were
visually checked under
`references/derived/pages/auslander-reiten-generalized-nakayama-1975/`.

Verdict: exact match at universal-conjecture level; not a local equivalence.

### 5. GARC implies ARC locally, but WTC only universally

Research claims: `GARC(A) => ARC(A)` for a fixed Artin algebra, and
`GARC_all => WTC_all` over all Artin algebras.

Bibliographic identity: Kamran Divaani-Aazar, Ali Mahin Fallah, and Massoud
Tousi, *On the Wakamatsu Tilting Conjecture*, arXiv:2407.06353v3 (2025), exact
versioned TeX and PDF in catalog item `arxiv:2407.06353v3`.

Checkable locator: introduction definitions and diagram in source lines
298--365; Theorem 1.1 in source lines 337--339. The theorem states that for a
Wakamatsu tilting bimodule `_S T_R` with `pd(T_R) < ∞`, GARC for `S`
implies that `T_R` is tilting.

Match audit: the local implication GARC to ARC is the `n=0` case of the stated
definition and is therefore proved directly. The WTC implication is universal
only because `S`, normally `End_R(T)`, need not be `R`. The paper explicitly
distinguishes its ordinary algebra-by-algebra arrow from its doubled universal
arrow before assigning these two edges.

Verdict: exact match for the theorem and edge scopes; the trivial local
GARC-to-ARC edge is recorded at `proved/agent` rather than outsourcing it to a
citation.

### 6. Role of the BIREP handout

The unattributed four-page BIREP handout *Homological Conjectures*, dated
November 13, 2019 (catalog identity
`paper:relative-homological-conjectures-handout`), was used as a discovery map.
Its page 3 displays both classical implication chains and pages 1--2 define the
classical and relative nodes. Because it is a compact secondary handout and
does not identify an author, edges not independently checked above remain
uncertified leads.

## Canonical implications

- Create the active `homological-implications` thread.
- Record claims 1--6 with their exact local or universal scope.
- Preserve the BIREP complement/Kvamme--Marczinzik chain and relative diagram
  as current literature-audit opportunities, not as established claims.
- Keep ARC distinct from Happel's differently named Auslander conjecture.

Date: 2026-07-20T21:15:34+09:00
Agent: codex
Type: literature
