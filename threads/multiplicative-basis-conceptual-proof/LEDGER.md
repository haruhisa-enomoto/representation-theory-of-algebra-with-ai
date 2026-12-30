# Conceptual multiplicative bases and mesh deformations

Status: dormant (owner status audit 2026-12-30; last work 2026-11-28); finite-representation-type basis paper published as [`hexagon:2610.00505v1`](https://hexagonmath.org/2610.00505v1) (Palomar `PALOMAR-2026-10-23-000004`); intrinsic categorical recognition unresolved
Last updated: 2026-11-26T01:01:33+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Program and completion conditions: [categorical recognition](CATEGORICAL-PROGRAM.md) and [campaign contract](CATEGORICAL-CAMPAIGN.md)
Finite-type proof and no-gap program: [proof inputs and scope](PROGRAM.md)

## Owner direction

Owner direction (2026-11-01, clarifying the categorical recognition question):

> Maybe I mean "categorical" or "homological", e.g. a kind of "A has normed multiplicative basis if and only if mod A has this property as category" etc.

Owner direction (2026-11-01, after the first special-case result):

> Good. And your previous goal is too small: it stopped after your small finding. I want a complete characterization, not just one turn small probe. So set goal by yourself and continue

Interpretation (agent): seek a structural criterion on the k-linear abelian category of finite-dimensional right modules over every finite-dimensional algebra over an algebraically closed field. The [program](CATEGORICAL-PROGRAM.md) records the authorization and scope. Manuscript decisions are recorded in the paper’s writing state.

## The finite-type theorem

A normed multiplicative basis contains a complete system of primitive identities, meets each radical power in a basis, and has every product of two elements equal to zero or to one basis element with coefficient one. Over an algebraically closed field every finite-dimensional representation-finite algebra has such a basis, including nonbasic algebras with their original matrix sizes. For a basic algebra outside characteristic two, the representatives of the nonzero rays also identify the algebra with the linearization of its ray category. [Claims 1–2](CLAIMS.md) · [Unified proof](SIMPLIFIED-PROOF.md)

The proof starts from the categorical radical of the indecomposable module category and takes the corner on the original projectives. Its graded companion admits scalar normalization. In characteristic two, some periodic mesh corrections survive. Integral lifting supplies enough independent zero-product corrections to realize the marking of the original algebra. The resulting basis respects ordinary radical powers even when the ordinary radical filtration does not split. The family is attached to a graded category already realized by modules. [Characteristic-two proof](CHARACTERISTIC-TWO-PROOF.md) · [Filtration counterexample](notes/2026-09-07-095230-radical-filtration-does-not-split.md)

This is a deformation proof of a classical theorem. BGRS already give the stem product and characteristic-two marked forms. Identifying the indicator parameters with classical contour parameters remains open. The argument assumes finite representation type throughout. The earlier proofs and the simplified assembly have separate audit records. [Attribution comparison](notes/2026-10-03-222556-targeted-comparisons-and-terminology.md) · [Replacement audit and scope](notes/2026-09-20-094329-correctness-audit-of-elementary-replacements.md)

## Field and length results

Over a perfect field of characteristic different from two, every representation-finite algebra is standard for its full modulated Auslander–Reiten species. For imperfect fields of characteristic different from two, that universal statement fails. Over an arbitrary commutative Artin base, the graded companion gives composition-vector shortening: for each nonsimple indecomposable there is an indecomposable whose composition vector differs by one simple. This equality of composition vectors leaves open whether the shorter module occurs as a submodule or quotient of the given one. Under the stronger perfect-field standardness hypotheses away from characteristic two, accessibility gives precisely that conclusion. The representation-infinite no-gap investigation has its own thread. [Claims 10–16](CLAIMS.md) · [No-gap ledger](../no-gap-indecomposable-lengths/LEDGER.md)

## Recognition in arbitrary representation type

There is an exact equivalence using an auxiliary biexact symmetric product on the module category. Its induced multiplication on first extensions of simples detects the required coefficient decomposition. Constructing such a product intrinsically is the open step. The earlier assessment that tensor reconstruction completed the program was withdrawn. [Claim 17](CLAIMS.md#17-first-extension-and-homological-tensor-criteria-for-normed-bases) · [Assessment correction](notes/2026-11-01-092647-diagonal-coalgebras-and-reconstruction-assessment.md)

Two results constrain a possible solution. First, a derived equivalence can change basis existence, and in characteristic zero even the ordinary Yoneda algebra together with arbitrary *uniformly bounded* module lengths and higher Ext arities can miss it. Second, every split-basic input reduces to a one-point extension of a hereditary algebra by a brick. At fixed corner dimensions the ordinary Yoneda algebra of the reduction is fixed, while the ternary multiplication in a minimal higher Ext model retains the input’s radical multiplication. Recognizing which such attachments admit a normed basis is already the full problem. [Claims 23–26](CLAIMS.md)

## Current opportunities

Can the cubic operation in the one-brick reduction detect normedness independently of its chosen coordinates? For lifting through a radical layer, can one recognize the allowable extension classes intrinsically as the quotient generators vary? Exact answers are available for particular composition-line and uniserial-corner classes. The [categorical program](CATEGORICAL-PROGRAM.md) gives their hypotheses and the remaining obstacles.

## Conventions

Use right modules and left-to-right composition, with A(x,y)=eₓAeᵧ, unless a result specifies left modules. A ray is an orbit under units at its endpoints. The middle-radical rule defines ray multiplication: a zero ray product can correspond to a nonzero vector product in a marked form.
