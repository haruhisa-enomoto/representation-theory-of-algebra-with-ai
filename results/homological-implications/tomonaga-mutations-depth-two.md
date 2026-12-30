# Bounded mutation test for Tomonaga's d-silting conjecture

Date: 2026-09-11T15:00:47+09:00
Agent: /root
Status: verified-computationally in the exact finite scope below.

Starting with A=F₂K₂⊗F₂K₃, where K_m is the m-arrow Kronecker quiver,
the diagnostic checked four vertex mutations at each of 13 algebra
states reached by ordered mutation paths of length at most two. States
are counted with multiplicity; this is not an isomorphism census.

All 52 tests completed. Exactly 35 mutations were 2-silting; every one
of these satisfied the stronger source hypothesis pd S<2 and had an
injective approximation map. Thus none supplies a counterexample.
Every tested simple had zero second self-extension. None of the 13
algebra quivers had a loop or two-cycle, and their largest dimension
was 90. No claim is made about longer mutation paths, other starting
algebras, arbitrary silting objects, or other fields.

## Mathematical scope

The formal target is Ryu Tomonaga, *On silting mutations preserving
global dimension*, arXiv:2510.26206v2,
`source/On_silting_mutations_preserving_global_dimension.tex`,
lines 865–871: if A is d-representation infinite and T is d-silting,
then T is tilting and End(T) is d-representation infinite. It was
already recorded in the thread's
[September 10 note](../../threads/homological-implications/notes/2026-09-10-235938-higher-hereditary-silting-persistence-and-shift-rigidity.md),
before the owner's restriction to existing conjectures.

The starting tensor product is 2-representation infinite by
Herschend–Iyama–Oppermann, *n-representation infinite algebras*,
arXiv:1205.1272v1, `source/arxiv-source.tex`, lines 490–494 and
531–535. For an indecomposable projective P, with complement Q and
simple top S, Tomonaga's mutation criterion tests 2-silting by
Ext²(S,Q)=0. The stronger condition pd S<2 preserves tilting and
2-representation infiniteness; see the mutation results before the
conjecture, in particular source lines 855–862.

At each reached algebra the program tests all four left mutations.
Only vertices with pd S<2 and zero approximation kernel are followed
when forming the next layer. Consequently every followed mutation is
covered by the preservation theorem. At depth two the program tests
the next mutations but does not follow them. The scope includes all
ordered paths satisfying this rule through depth two.

The complete paths and algebra dimensions are:

| Path | Dimension |
| --- | ---: |
| empty | 20 |
| 1 | 40 |
| 2 | 32 |
| 3 | 20 |
| 1,0 | 90 |
| 1,2 | 40 |
| 1,3 | 20 |
| 2,0 | 44 |
| 2,1 | 40 |
| 2,3 | 20 |
| 3,1 | 32 |
| 3,2 | 40 |
| 3,3 | 40 |

Vertex indices are zero-based in each successive QPA presentation;
they are not preserved labels of vertices in the original tensor product.

## Reproduction and evidence

Engine: Rust QPA through its Python binding, package `qpa-rust` 0.1.0.
Field: F₂, with exact arithmetic. Modules are finite right modules;
paths are multiplied in traversal order. The projective left
approximation comes from the maintained
`lib/two_term_complexes_qpa.py`. Endomorphism presentations returned
with QPA's row-composition convention are replaced by their opposites
to obtain ordinary endomorphism composition.

The session's QPA preflight passed. The full run completed at
2026-09-11T14:47:04+09:00. It used the following command before the
unchanged computational body was promoted from scratch:

```bash
PYTHONPATH=. uv run python .research-scratch/homological-implications/2026-09-11-existing-pool/tomonaga_mutation_pilot.py --depth 2 > .research-scratch/homological-implications/2026-09-11-existing-pool/tomonaga_mutations_depth2.jsonl
```

The durable regeneration command is:

```bash
uv run python tools/research_preflight.py --profile qpa
PYTHONPATH=. uv run python experiments/homological-implications/tomonaga_mutation_pilot.py --depth 2 > data/homological-implications/tomonaga-mutations-depth-two.jsonl
```

The output records dimensions, quivers, simple projective dimensions,
Ext² to all projectives, self-Ext², and approximation kernel and
cokernel dimensions. Its terminal record must report completed depth
two and 13 states with multiplicity. The recorded rows were checked
against all counts and assertions above. No second implementation or
independent proof audit is claimed for this exploratory calculation.

## Renewed literature check

The command

```bash
uv run python tools/reference_citations.py arxiv:2510.26206v2 --json
```

returned partial coverage. Semantic Scholar resolved the correct target
and returned three entries, with complete pagination. OpenAlex's
exact-title lookup failed; its nearest matches were not accepted.
The output is preserved at
`data/homological-implications/tomonaga-existing-pool-forward-citations.json`.

The three returned primary sources were fetched and read:

- Kostas, *Global dimension of dg algebras via compact silting objects*,
  arXiv:2604.13698v2, `source/main__1_.tex`, lines 675–702: uses the
  simple-Ext computation to compare dg global dimensions.
- Karakikes–Kostas, *Homological Aspects of Separable Extensions of
  Triangulated Categories*, arXiv:2604.17996v1, `source/main.tex`,
  lines 1298–1310: uses dg global dimension in separable extensions.
- Dramburg–Gasanova, *2-representation infinite algebras from non-abelian
  subgroups of SL3. Part I*, arXiv:2505.10683v3, `source/main.tex`,
  around line 269: cites Tomonaga's example concerning two-cycles and
  distinguishes preprojective gradings from cuts.

These passages do not resolve the selected d-silting conjecture.
Provider coverage is incomplete and publication novelty is unassessed.
The full conjecture and the free campaign goal remain open.
