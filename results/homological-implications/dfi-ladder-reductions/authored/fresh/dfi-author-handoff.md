# DFI boundary and image-height constructions: author handoff

Author `/root/fresh_candidates`, 2026-09-27. Evidence level: proved/agent,
using separately supplied ingredients with their constructing-author
provenance. No independent proof audit was requested or performed.

The full DFI conjecture is not declared settled by this handoff. At the
time of writing the odd W-only CN branch remains with
`/root/homological_candidates`. Root owns global assembly, the final
graph-to-global-dimension conversion, canonical recording, and commits.

## Frozen author files

All paths in this table are relative to this `fresh` directory.

| File | Exact contribution | SHA256 |
|---|---|---|
| `odd-boundary.md` | Odd-terminal unfolding with source and kernel signs preserved | `1cfe27e6f26c31e25761e5f309dfff9a3ff4c5e91fba9f3895acb7e03f0bd7ec` |
| `left-boundary.md` | Augmented left boundary, formal selected zero, and compatibility with odd unfolding | `8c764693a48a8458abde0465a4b8888b22dc6cf7fe4a679bb25c7fa2c15de853` |
| `even-fork-rank-patterns.md` | Complete rank-saturation conditions, with actual published sign pairing | `0005478cd8d232fe465c86fd2b5b10501f02b1bb0986a17fcf22c15fb5b33e85` |
| `unit-square-image-height.md` | Unit-square image height at most two; missing axes and empty tails allowed | `43e6bb171a4e9c90e0de65c88a745e4d8ace3995a696d927757a4abc6134accf` |
| `cn-both-free.md` | Local no-incoming coordinates, q-selected cycle, p-selected CN-to-CC conversion, initial D2 ray | `4d226243bc60c79f50a9b5e8be845352e137a09481d7048029062c82ac42c11d` |
| `cn-incoming-tail.md` | Complete incoming-D2 branch: odd cycle, even full-column cycle, exact composable core cap, and all-source Hom-pd bound | `e188f8871267ba7be8a1997ff221cb03ea78812e143d6cf6e61d3c73881d6b38` |
| `cn-even-w-additive-enlargement.md` | All-source extension of the even W-only cap using nonnegative polynomial recurrence solutions | `e9c4605741fa347cedfd5a572f4a301c93dee556e6d42b5ab17d3aee2adfdbb3` |
| `cn-odd-w-source-extension.md` | Conditional all-source odd extension from core≤3 and D2≤2 | `22d0983b6d01b0a4a897c4175ff6a9ef365c324a34a7d1affdc823c1959a45a7` |
| `cn-odd-w-c2-source.md` | Exact odd C2-source: kernel C1, middle a_h, Hom-pd≤1 | `31a58d122b516687c84a7e3bd7c18bb18d2b2b44ca695f7443101adb9dc115ad` |

The incoming-tail and even-W enlargement notes supply Hom-projective-dimension bounds for arbitrary
original tail/fork sources by enlarging add(M). They do not assert that
every original source's relative kernel graph has been individually
identified with a strip graph.

The older `cn-both-free.md` correctly states its own restricted ray scope.
Its then-unresolved incoming branch and opposite-end issue are extended
by `cn-incoming-tail.md`; the historical scope paragraph is not a new gap
in that later construction.

## Exact newly completed interfaces

For the incoming-D2 branch, let h be the last occupied column and d=L-h.
The supplied incoming criterion selects a_h when d is even and b_h when
d is odd. Acyclicity excludes odd d and excludes a full column h. In the
remaining case d is even, a_h is selected and b_h free. The induced
proper kernel graph on the entire core together with D2 equals root's
ordinary full-cap graph, with D2 identified with its b_(h+1). This
comparison permits an arbitrary opposite boundary. Root's cap bounds
give core Hom-pd≤3 and D2 Hom-pd≤2.

For any other original tail source, enlarge to T=M⊕b_h⊕D2. The authored
CD wall interface gives kernel in add(C1,D2) and middle in
add(a_h,b_h,C1,D2). Applying Hom(M,−) gives pd≤3. The CD author explicitly
confirmed all fork impulses and selected-kernel support; no scope
confirmation remains outstanding.

For the no-incoming even W-only branch, b_h is selected and a_h free.
Let E=a_(h+1). The other author's cap supplies core Hom-pd≤3 and
E Hom-pd≤2. Enlarge to T=M⊕a_h⊕E. My exact formal-series calculation for
every even d proves that all free coordinates have polynomial responses
with nonnegative coefficients. Thus no proper T-kernel occurs, and all
selected kernels lie in add(E,C1), with middle in
add(a_h,b_h,E,C1). Again applying Hom(M,−) gives pd≤3 for every original
tail or fork source.

The odd W-only source extension is conditional on the separate core≤3
and D2≤2 bounds. Once supplied, the same CD enlargement treats every
right-side source, independently of tail parity. The optional odd C2
note proves an unconditional local fact: its entire response is confined
to the tail, with kernel C1 and middle a_h, so its Hom module has
projective dimension at most one. This does not by itself solve the odd
core problem or remove cycles in an auxiliary CC unfolding.

## Supplied dependency locators

Paths below are relative to the campaign directory.

| Supplied author | File | SHA256 supplied or read for identity only |
|---|---|---|
| homological author | `homological/cn-incoming-d2.md` | `1c4d8664834f364ea137e4e674adf215cd26208e69a0dfb24f632547db785dca` |
| homological author | `homological/cn-endpoint-only-reduction.md` | `76e46aa8e27a019e6b4f330e8b9e6a50a8d79f8f90284e397d427de9439b6593` |
| root | `root/cn-even-cap-bridge.md` | `af68259cd139cf4a20a926441d91d2c60f6dd2686ea6a12423a99920f3e76409` |
| paper author | `papers/dfi-cd-wall-interface.md` | `e4197a31734e2b442b53aab10119cce9c1382711ee3f28eb120b5575d17c96a2` |
| homological author | `homological/cn-no-incoming-even-cap.md` | `38ad6474d3fe3eb2ec18ca34fb032c99a54da07c559e3978e441cc0a480209ef` |

The ordinary-strip height theorem and physical-left overring induction
remain separately authored ingredients recorded by root. This handoff
does not independently recheck them.

## Computation and repository state

These are symbolic recurrence and homological arguments. Small disposable
integer-recurrence probes were used during discovery, including
`width_one_probe.py`, but no bounded census is a proof dependency. No
algebra/module computation or QPA certificate is claimed or required for
these symbolic proofs. No `data/` output was created by this strand.

Only files in this scratch directory were authored. No canonical file,
manuscript, Git index, or commit was changed. These scratch files remain
uncommitted for root's selected preservation. No further construction is
being undertaken while the other author finishes the odd W-only branch.
