# An indecomposable syzygy which is not τ-rigid

Date: 2026-09-27T14:24:06+09:00
Agent: /root, preserving the construction and proof of /root/fresh_candidates

Constructing agent: `/root/fresh_candidates`. Evidence: `proved/agent` and a
fixed-witness QPA calculation over F₃. No independent mathematical audit has
been performed. This argument concerns an individual module and does not use
the earlier counterexample about involution orbit sums.

## Statement and source scope

Schiffler–Serhiyenko, *A geometric model for syzygies over 2-Calabi–Yau tilted
algebras*, arXiv:2106.06496v3, Conjecture 8.3, asserts that the indecomposable
syzygies are τ-rigid when the algebra is 2-Calabi–Yau tilted and its quiver
satisfies their quiver definition. The exact conjecture is in the current source
`references/items/arxiv/2106.06496v3/source/SchSer.tex`, lines 2621–2623, with
definition label `def Q`. The three quiver conditions are: each arrow belongs
to a chordless cycle; the dual graph is a tree; and the boundary arrows form
a simple unoriented cycle. Section 8 additionally assumes that all chordless
cycles are triangles. The example below satisfies this additional condition.
The paper uses finitely generated right modules over an algebraically closed
field (line 349), which is also the convention here.

**Counterexample.** Over k = C, there is a 37-dimensional dimer tree algebra B
and an indecomposable module M = Ω³S₂ such that

    End_B(M) = k,    dim_k Hom_B(M, τ_B M) = 1.

Thus the individual-syzygy conjecture is false, even with all chordless cycles
triangular and with the boundary condition added in v3. The algebra and module
computations below actually work over any field; choosing C suffices for the
source's algebraically closed standing hypothesis.

## The algebra

Use traversal-order path multiplication and the following arrows:

| Arrow | Source → target | Arrow | Source → target |
|---|---|---|---|
| a | 1 → 2 | b | 2 → 3 |
| c | 3 → 1 | d | 1 → 4 |
| e | 4 → 3 | f | 3 → 5 |
| g | 5 → 2 | h | 5 → 6 |
| i | 6 → 3 | j | 2 → 7 |
| k | 7 → 1 | l | 3 → 8 |
| m | 8 → 4 | | |

Let B be the Jacobian algebra of the potential

    W = abc − cde − bfg + fhi − ajk + elm.

The cyclic derivatives give the relations

    bc = jk,    ca = fg,    ab = de,    cd = lm,    gb = hi,
    ec = bf = if = fh = ka = aj = me = el = 0.

Here the arrow named k is unrelated to the coefficient field notation.
The six chordless cycles are precisely abc, cde, bfg, fhi, ajk, elm.
One can obtain this quiver from abc by successively gluing a fresh triangle
along c, b, f, a, e, with a fresh vertex at every step. This also shows that
there are no other chordless cycles: at each gluing the new vertex has degree
two, and any cycle through it other than its new triangle has the glued edge
as a chord. Induction treats cycles avoiding the new vertex.

The cycle part of the dual graph has edges

    abc—cde,  abc—bfg,  abc—ajk,  bfg—fhi,  cde—elm.

It is a tree. Adding the boundary-arrow leaves preserves the tree property.
The boundary arrows are d, m, l, i, h, g, j, k. They form the simple unoriented
cycle

    1—4—8—3—6—5—2—7—1.

The signs in W alternate along the dual tree, as in the paper's definition of
a dimer tree algebra.

Put Pᵣ = eᵣB. The following table gives bases of these right projectives.
Each path in a row ends at a different vertex. The last column also specifies
a representation with one-dimensional spaces at these endpoints: all listed
arrow maps are the identity, and every other arrow map is zero.

| Projective | Path basis | Nonzero arrow maps in that representation |
|---|---|---|
| P₁ | e₁, a, d, ab | a, b, d, e |
| P₂ | e₂, b, j, bc, bl, bcd | b, c, d, j, k, l, m |
| P₃ | e₃, c, f, l, ca, cd | a, c, d, f, g, l, m |
| P₄ | e₄, e, ef | e, f |
| P₅ | e₅, g, h, gb, gj, gbc, gbl, gbcd | b, c, d, g, h, i, j, k, l, m |
| P₆ | e₆, i, ic, il, icd | c, d, i, l, m |
| P₇ | e₇, k, kd | d, k |
| P₈ | e₈, m | m |

The relations reduce every path starting at r to zero or one of the paths
listed for Pᵣ. For example, jk = bc, blm = bcd, hi = gb, gjk = gbc,
gblm = gbcd, and ilm = icd; any further extension of a terminal listed path
vanishes. Thus the displayed paths span. To see independence and nonvanishing,
the representation in each row satisfies every defining relation and is cyclic
at vertex r. The listed paths send its generator to the nonzero vectors at
their distinct endpoints. They are therefore linearly independent in eᵣB.
Consequently dim B = 4 + 6 + 6 + 3 + 8 + 5 + 3 + 2 = 37.

The ordinary and completed Jacobian quotients agree here: all sufficiently
long paths vanish. A finite-dimensional Jacobian algebra over C is
2-Calabi–Yau tilted by Amiot's generalized cluster-category construction,
as recalled in the source's §2.2 (SchSer.tex lines 357–361).
This establishes all the algebra hypotheses of the conjecture.

## The syzygy M

Consider the projective cover P₂ → S₂. Its radical has projective cover

    P₃ ⊕ P₇ → rad P₂,       (e₃,0) ↦ b,   (0,e₇) ↦ j.

Its kernel N = Ω²S₂ has the following basis, displayed by vertex:

    n₁ = (c,−k),    n₂ = (ca,0),
    n₄ = (cd,−kd),  n₅ = (f,0).

Indeed, the path-basis table shows that the only overlaps in the images of the
two summands are bc = jk and bcd = jkd. The additional kernel paths are ca
and f in P₃. The only nonzero arrow actions in N are

    n₁a = n₂,    n₁d = n₄,    n₅g = n₂.

In particular, top N = S₁ ⊕ S₅, and its projective cover is

    P₁ ⊕ P₅ → N,       (e₁,0) ↦ n₁,   (0,e₅) ↦ n₅.

The kernel M = Ω³S₂ has basis

| Vertex | Basis vectors inside P₁ ⊕ P₅ |
|---|---|
| 1 | r = (0,gbc) |
| 2 | x = (−a,g) |
| 3 | u = (−ab,0), v = (0,gb) |
| 4 | t = (0,gbcd) |
| 5 | none |
| 6 | z = (0,h) |
| 7 | q = (0,gj) |
| 8 | s = (0,gbl) |

Every vector displayed lies in the kernel by the defining relations. They
are independent by the path bases. The cover domain has dimension 12 and N
has dimension 4, so they form the entire eight-dimensional kernel.
The nonzero arrow actions are exactly

    xb = u + v,    zi = v,
    vc = r,        vl = s,
    xj = q,        qk = r,    rd = t,    sm = t.

All other composable actions on the listed basis vectors vanish.

Equivalently, its dimension vector is (1,1,2,1,0,1,1,1), and its nonzero arrow
matrices, acting on row vectors, are

    b = (1 1),    i = (0 1),    c = l = (0 1)ᵀ,
    d = j = k = m = (1).

This gives a direct description of M without dependence on a computer basis.

To check indecomposability, let F be an endomorphism. The identity maps
j, k, d, m force its scalar components at vertices 2, 7, 1, 4, 8 to agree;
write the common scalar α. The component at vertex 3 is a two-by-two matrix T.
Compatibility with c and l forces the second column of T to be (0,α)ᵀ.
Compatibility with i forces the second row of T to be (0,β), where β is the
scalar component at vertex 6. Hence β = α. Compatibility with b then makes
the first row (α,0). Thus T = αI and every component of F is scalar α.
Therefore End_B(M) = k, so M is indecomposable. Its top is S₂ ⊕ S₆.

## The obstruction to τ-rigidity

The projective cover of M is

    π : P₂ ⊕ P₆ → M,       (e₂,0) ↦ x,   (0,e₆) ↦ z.

The path bases and the displayed actions give a basis of ker π:

    t₁ = (bc,−ic),    t₈ = (bl,−il),    t₄ = (bcd,−icd).

Its only nonzero arrow actions are t₁d = t₄ and t₈m = t₄.
Thus its top is S₁ ⊕ S₈, and a minimal projective presentation of M is

    P₁ ⊕ P₈ --δ--> P₂ ⊕ P₆ --π--> M → 0,
    δ(e₁,0) = (bc,−ic),    δ(0,e₈) = (bl,−il).

Both projective maps come from projective covers, so this is a minimal
presentation. A homomorphism f : P₂ ⊕ P₆ → M is determined by

    f(e₂,0) = λx,    f(0,e₆) = μz.

Consequently

    fδ(e₁,0) = (λ−μ)r,    fδ(0,e₈) = (λ−μ)s.

Under the evaluation identifications Hom(P₂ ⊕ P₆,M) = k² and
Hom(P₁ ⊕ P₈,M) = k², the map induced by δ is therefore

    k² → k²,       (λ,μ) ↦ (λ−μ,λ−μ).

Its cokernel has dimension one over every field. For a minimal projective
presentation P₁′ → P₀′ → M, the definition τM = DTr M and the standard
projective duality give

    Hom_B(M,τM) ≅ D coker[Hom_B(P₀′,M) → Hom_B(P₁′,M)].

For completeness, apply the Nakayama functor to the presentation to obtain
0 → τM → νP₁′ → νP₀′. Applying Hom(M,−), and then the natural
identifications Hom(M,νP) ≅ D Hom(P,M) for projective P, gives precisely this
formula. The calculation above now yields dim Hom_B(M,τM) = 1.
The indecomposable syzygy M is therefore not τ-rigid, as asserted.

## Fixed computational certificate

The finite-field calculation uses source-faithful Python QPA, package
`qpa-rust` 0.1.0, with right modules and traversal-order path multiplication.
Its scope is the displayed fixed algebra and module over F₃. The proof above,
not scalar-extension inference from the computation, supplies the result
over C and over other fields for the algebra/module statements.

The owned certificate program is
`experiments/homological-implications/dimer_individual_syzygy_counterexample.py`.
The local data file is
`data/homological-implications/dimer-individual-syzygy-counterexample.json`.
Regenerate and check it with

```sh
uv run python experiments/homological-implications/dimer_individual_syzygy_counterexample.py --write data/homological-implications/dimer-individual-syzygy-counterexample.json
uv run python experiments/homological-implications/dimer_individual_syzygy_counterexample.py data/homological-implications/dimer-individual-syzygy-counterexample.json
```

It checks dimension 37; End(M) dimension 1; the exact isomorphism M ≅ Ω³S₂
without discarding any projective summands; the projective terms of the
minimal presentation; the first syzygy of M; and dim Hom(M,τM) = 1.
It also records Ext¹(M,M) = 0 over F₃, consistent with the paper's weaker
rigidity result. This last calculation is not needed for the refutation.

## Source eligibility: individual syzygies

Root checked the target independently as a literature/eligibility task, without
checking the constructing agent's mathematical argument. Schiffler–Serhiyenko,
*A geometric model for syzygies over 2-Calabi-Yau tilted algebras*,
arXiv:2106.06496v3 (5 August 2026), retains the formal conjecture in
`source/SchSer.tex:2621–2623`. Definition 3.3 is at lines 573–580;
(Q3), newly added in v3, requires the boundary arrows to form a simple
unoriented cycle. The source works with finite right modules over an
algebraically closed field. The exact claim concerns individual syzygies,
not the separate orbit-sum conjecture recorded in Claim 192.

The official current-version page is https://arxiv.org/abs/2106.06496v3.
The original preprint and its sequel arXiv:2110.09976 are distinct. In
particular DOI 10.1093/imrn/rnad078 belongs to the sequel, as confirmed by
the publisher and the coauthor's bibliography
https://www.ms.uky.edu/~kse246/CVcite.html.

Forward-citation discovery on 27 September 2026 is preserved in
`data/homological-implications/dimer-individual-syzygy/`:
`citations-arxiv.json`, `citations-title.json`, and
`citations-openalex-exact.json`. Both the arXiv and exact-title queries
completed pagination, but Semantic Scholar resolved the wrong work, the
sequel (record ac8b022002f2360caa28fc78ddc629304df30aa6), with three citing
records. This is an identity limitation, not complete coverage of the
original. OpenAlex resolved the exact original W4394665070 and returned
zero citations; the independent arXiv-DOI query reproduced that outcome.
The zero count does not establish absence of later literature.

The returned mathematical follow-ups were examined in current primary
sources. Schiffler–Serhiyenko arXiv:2211.14580v2, TeX line 1645, expressly
continues to refer to the individual-syzygy assertion as a conjecture;
its lines 1659–1661 formulate the different orbit-sum conjecture.
Their arXiv:2510.07405v2 (20 June 2026) concerns reductions and finiteness
of stable syzygy categories and contains no tau-rigidity settlement.
The third returned record is metadata for the Isaac Newton Institute's
2022 *Cluster Algebra and Representation Theory Programme*, not an
identified later theorem; its Semantic Scholar page could not be opened.
Focused public searches located no exact prior resolution. This source
screening supports selection, but does not certify publication priority or
complete citation coverage.


## Canonical implications

Claim 193 records a refutation of the individual-syzygy conjecture, distinct
from the orbit-sum result in Claim 192. The eighth campaign has a complete
constructing-agent counterexample over C. The claim catalog, map, ledger and
settled-conjecture index are updated in the same checkpoint. The symbolic
proof has not been independently audited, rechecked by the lead, or checked
by the owner. The F_3 certificate has only its stated finite scope.
