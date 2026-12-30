# A type-A3 counterexample to Enomoto's root-sum exact-sequence conjecture

Date: 2026-09-06T17:47:26+09:00
Agent: codex
Status: proved/agent; the source conjecture is refuted.

## Statement and source

Haruhisa Enomoto, *Bruhat inversions in Weyl groups and torsion-free
classes over preprojective algebras*, [arXiv:2002.09205v2](https://arxiv.org/abs/2002.09205v2),
Conjecture 4.18, asks the following. Let Π be a preprojective algebra of
simply-laced Dynkin type, w a Weyl-group element, and B_1,...,B_l a brick
sequence of F(w). If

    dim B_m = dim B_i + dim B_j,     i < m < j,

must there be an exact sequence

    0 → B_i → B_m → B_j → 0?

The exact source is `arxiv-source.tex`, label `binv:conj1`, lines
1452–1459 in the versioned local source.
The paper appeared in *Communications in Algebra* 49 (2021), no. 5,
2156–2189, DOI [10.1080/00927872.2020.1866592](https://doi.org/10.1080/00927872.2020.1866592).
All mathematical locators here refer to arXiv v2, not published pagination.

**Result.** The conjecture fails for the preprojective algebra of type A3
over every field. One can take w=w_0, the reduced word
`s_2 s_1 s_2 s_3 s_2 s_1`, and `(i,m,j)=(2,4,6)`.
Every map B_2→B_4 kills a nonzero simple submodule of B_2. In this example
B_4 is an indecomposable projective module.

## The algebra and conventions

Let k be any field. Work with finite-dimensional right modules, matching
the source at line 752, and multiply paths from left to right. Put

    a:1→2,   b:2→1,   c:2→3,   d:3→2,
    Π = kQ/(ab, ba-cd, dc),    t=ba=cd.

This is the preprojective algebra of the orientation `1→2→3` by the
source definition at lines 1074–1080. A k-basis is

    e_1, e_2, e_3, a, b, c, d, ac, t, db.

Indeed, the three quadratic relations leave ac,t,db as a degree-two
basis. All degree-three paths vanish: those containing ab or dc vanish
immediately, while acd=aba, bac=cdc, cdb=bab and dba=dcd also vanish.
Homogeneity of the relations shows that there are no further relations
in degrees zero, one, or two. Thus dim_k Π=10 in every characteristic.

For i=1,2,3, let I_i=Π(1-e_i)Π. Its basis consists of every displayed
basis element except e_i. All positive-length paths pass through a vertex
different from i, whereas Π/I_i=k e_i.

## The ideal chain and the brick labels

For a reduced word `s_{u_1}...s_{u_l}`, the source defines

    J_m = I_{u_m} ... I_{u_1},       J_0=Π,
    F(s_{u_1}...s_{u_m}) = Sub(Π/J_m).

Here Sub denotes submodules of finite direct sums. Its conventions use the
reverse order of ideal multiplication. The right-module brick labels are
`B_m=J_{m-1}/J_m`. These are the checked source results at lines
1098–1129; no change of module side or reversal of the brick sequence is
being made.

The word `(2,1,2,3,2,1)` is reduced and represents w_0. Right multiplication
by the corresponding adjacent transpositions gives

    1234 → 1324 → 3124 → 3214 → 3241 → 3421 → 4321.

Each step increases inversion number by one. Its root sequence is

    α_2, α_1+α_2, α_1, α_1+α_2+α_3, α_2+α_3, α_3.

The actual ideal products, not just their dimensions, are as follows.
Each entry lists a k-basis of the indicated left-idempotent part.

| m | New factor on the left | e_1 J_m | e_2 J_m | e_3 J_m |
|---|---|---|---|---|
| 0 | — | e_1,a,ac | e_2,b,c,t | e_3,d,db |
| 1 | I_2 | e_1,a,ac | b,c,t | e_3,d,db |
| 2 | I_1 | ac | b,c,t | e_3,d,db |
| 3 | I_2 | ac | c,t | e_3,d,db |
| 4 | I_3 | ac | c,t | 0 |
| 5 | I_2 | ac | 0 | 0 |
| 6 | I_1 | 0 | 0 | 0 |

Here is a direct way to verify each row. For a two-sided ideal J,
multiplication by I_i leaves e_hJ unchanged for h≠i and replaces e_iJ
by the sum of `α(e_hJ)` over arrows α:i→h. This follows from the basis
description of I_i and from ΠJ=J. Apply this rule using ab=dc=0,
ba=cd=t and the vanishing of all paths of length three. For instance,
the second row change replaces `⟨e_1,a,ac⟩` by
`a⟨b,c,t⟩=⟨ac⟩`; the fourth replaces `⟨e_3,d,db⟩` by
`d⟨c,t⟩=0`. The other replacements follow from the same products.

Consequently the successive right-module quotients have the following
description. A listed arrow acts by the scalar 1 between one-dimensional
vertex spaces; every unlisted arrow acts by zero.

| Label | Quotient basis | Dimension vector | Nonzero arrow actions |
|---|---|---|---|
| B_1 | e_2 | (0,1,0) | none |
| B_2 | e_1,a | (1,1,0) | a:1→2 |
| B_3 | b | (1,0,0) | none |
| B_4 | e_3,d,db | (1,1,1) | d:3→2, b:2→1 |
| B_5 | c,t | (0,1,1) | d:3→2 |
| B_6 | ac | (0,0,1) | none |

All six are bricks: an endomorphism is a scalar at each supported vertex,
and the connected nonzero arrow actions force those scalars to coincide.
The checked labeling theorem identifies them as the brick sequence of the
specified reduced word. The source's lattice isomorphism sends the
greatest element w_0 to mod Π, so this is a brick sequence of the whole
module category.

## Failure of the required monomorphism

Write U=B_2, M=B_4=e_3Π, and V=B_6=S_3. Then

    dim M=(1,1,1)=(1,1,0)+(0,0,1)=dim U+dim V,

and the label positions satisfy 2<4<6, exactly as required.

A homomorphism f:U→M has scalar components f_1 and f_2 at vertices 1
and 2. Compatibility with a:1→2 forces f_2=0, since a acts as 1 on U
and as 0 on M. The arrow b imposes the same condition, and the other
arrows add none. Thus

    Hom_Π(U,M) = k·(U ↠ S_1 ↪ M).

Every nonzero such map has kernel S_2=rad U and image S_1=soc M. The
zero map is also noninjective. Hence no monomorphism U→M exists, and the
conjectured short exact sequence is impossible. This argument is valid
over every field, including F_2 and C.

The actual projective-top sequence makes the failure concrete:

    0 → K → P_3 → S_3 → 0,

where K has dimension (1,1,0) but its nonzero arrow is b:2→1, whereas
U has nonzero arrow a:1→2. Thus K and U have equal dimension vectors
but are not isomorphic. The pair {K,S_3} is a semibrick, since its two
members have disjoint vertex supports. This example therefore does not
refute the neighboring Conjecture 4.19, which allows a different pair.
The paper's root criterion for simple objects is also unaffected.

## Exact verification and proof audit

The [QPA verifier](../../../experiments/brick-conjectures/verify_preprojective_a3_root_sum_counterexample.py)
checks this fixed witness over Q and F_2. It constructs Π, identifies the
right regular module, checks each I_i and each product I_{u_m}J_{m-1}
as actual vector subspaces, constructs all six quotient modules, and
compares them with the stated arrow representations. It verifies
one-dimensional endomorphism spaces and every later-to-earlier Hom
vanishing. Finally, it computes Hom(B_2,B_4), the kernel of its nonzero
basis map, and the kernel of B_4→B_6.

The certificate is
`data/brick-conjectures/preprojective-a3-root-sum-counterexample.json`.
Regenerate it from the repository root with

    uv run python experiments/brick-conjectures/verify_preprojective_a3_root_sum_counterexample.py --output data/brick-conjectures/preprojective-a3-root-sum-counterexample.json

The matching [computation record](../../../results/brick-conjectures/preprojective-a3-root-sum-counterexample.md)
gives the engine version, exact scope, verification command and expected
invariants. Both generation and certificate verification passed. These are
finite checks by the same engine; the argument above supplies the all-field
proof. The authoring agent separately checked the source's module side,
ideal-product order, reduced-word order, label identities, and all-field
monomorphism obstruction. No independent-agent or owner proof check is claimed.

## Literature boundary

The local catalog and settled-conjecture index were checked before target
allocation; no matching resolution was recorded. The arXiv history still
ended at v2 on 2026-09-06. Focused searches using the exact title,
Conjecture 4.18, and counterexample/correction terms found no matching
closure. The identifier-based forward-citation command

    uv run python tools/reference_citations.py 2002.09205 --json

was incomplete: Semantic Scholar returned HTTP 429; OpenAlex completed
its single page of eight records, with seven merged records after
deduplication. This is a coverage limitation, not evidence of absence.

The most directly relevant returned paper was Eric J. Hanson and Xinrui
You, *Morphisms and extensions between bricks over preprojective algebras
of type A*, [arXiv:2303.11513v2](https://arxiv.org/abs/2303.11513v2).
Its source
at lines 81 and 152 places its arc formulas for Hom and Ext among earlier
brick classifications. The source was screened for this conjecture and
contains no explicit Conjecture 4.18 resolution. Its established formulas
provide substantial prior machinery from which this small example can
also be checked. Publication novelty is not certified.

## Canonical implications

- Add brick-conjectures Claim 6: Conjecture 4.18 is refuted by an agent
  proof already in type A3 over every field.
- Record the owner's pivot away from tau-Hochschild special cases. That
  universal question remains unresolved and is no longer the live union
  target.
- This is the thirteenth allocated target and the twelfth resolution of
  the four-source union campaign: eight positive and four negative results.
  The Asai–Enomoto campaign remains owner-paused.
