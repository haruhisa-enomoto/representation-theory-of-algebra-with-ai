# Xin–Zhang's red-puncture criterion is not necessary

Date: 2026-09-28T10:58:30+09:00
Agent: /root
Status: refuted, by a complete symbolic proved/agent argument authored by
/root. No independent audit or owner checking was performed.

## Result

Xin–Zhang Question4.17 asks whether every string algebra whose geometric
models all contain red punctures must contain an essential cycle, a shuttle
cycle or a multi-coupled cycle. The answer is negative under the source's
exact definitions. The counterexample is connected, has dimension18 and
radical cube zero, and works over every algebraically closed field.

Let k be such a field, for example C. Take six vertices u,v,x₁,x₂,y₁,y₂
and arrows

```text
a_i: u → x_i,   b_i: x_i → v,
c_j: v → y_j,   d_j: y_j → u        (i,j=1,2).
```

Writing paths in traversal order, set

```text
A = kQ / (b_i c_j, d_j a_i : i,j=1,2).
```

The four length-two paths through x_i,y_j survive; all length-three
paths vanish. Thus dim A=6+8+4=18. The vertices u,v are non-gentle of
Type(I), and the other four are gentle.

Each saturated locally gentle cover chooses one of the two perfect
matchings of incoming to outgoing arrows at u, and independently one at v.
Every arrow then has a unique permitted successor and predecessor, so each
cover has a primitive permitted cycle. These cycles give red punctures.
There are precisely four covers, with one or two red punctures each.

Every oriented cycle visits both u and v, ruling out essential cycles.
There are no parallel or antiparallel arrows. Therefore no shuttle occurs;
two cycles cannot form a coupled skeleton either: a one-vertex shared
region is impossible because both contain u,v, while a larger shared
region requires parallel or antiparallel arrows. Consequently no
multi-coupled cycle occurs.

The [complete proof](../../../results/homological-implications/xin-zhang-red-punctures/authored-proof.md)
includes every cover, the reduced-label condition and the source-definition
comparison. It is frozen with SHA256
`b7fa5b853d02114e5f8b55127aad581d7f1ee14eca767123a334919105ca4a47`.
This is a symbolic argument; no finite search, numerical computation or
QPA result is a dependency.

## Exact source and interpretation

Zheng Xin and Lingchun Zhang, *On Geometric Models of String Algebras:
Uniqueness of Surfaces and Existence of Red Punctures*,
[arXiv:2608.14360v1](https://arxiv.org/abs/2608.14360v1), Question4.17,
`source/main.tex:3146–3148`; its proposed sufficient condition is
Theorem4.16 at3134–3137. The models are reduced and saturated, as required
by the source's standing conventions at495 and566–571.

The argument uses the literal arrow configurations in the shuttle and
coupled-cycle definitions. Subdividing all four arrows of a two-vertex,
four-arrow quiver retains the forced permitted cycles while removing those
configurations. If the configurations are enlarged to include subdivisions,
that changes the statement; this result makes no negative assertion about
that possible modification. The source's formal contraction is only
notation for already existing coupled skeletons, not permission to replace
arrows by paths or contract the original bound quiver.

The [source/status note](../../../results/homological-implications/xin-zhang-red-punctures/source-status.md)
records the exact hypotheses, geometric correspondence and compared
official HTML. The current arXiv history contains only v1, submitted
August14,2026. No journal version or matching resolution was located.
Both citation providers resolved correctly and returned zero records;
targeted searches supplied no exact answer. This bounded coverage does
not certify priority. The surface correspondence is explicitly stated
in Xin–Zhang; the two earlier papers it cites were not independently
rechecked in this campaign.

The target already appeared in the paper-conjecture-resolutions ledger,
historically released only under that campaign's formal-Conjecture rule.
The current goal explicitly admits recorded Questions and Problems, so
Question4.17 is eligible here. It was neither owner-parked nor separately
allocated. No new external conjecture was discovered or selected.

## Other strands and artifacts

The [preceding checkpoint](2026-09-28-104959-campaign-obstructions.md)
and Claim215 retain the nonsplit square-zero lifting theorem and the
earlier precise obstructions. The continuation's new direct dg argument
proves the applicable bounded-above derived-Nakayama conservativity,
but it still lacks comparison of the two derived self-intersections;
it does not settle general Martínez–Mendoza Conjecture3. Its complete
author argument and the categorical selection handoff are preserved in
the [result bundle](../../../results/homological-implications/xin-zhang-red-punctures/README.md).

The new data file produced in this continuation is
`data/homological-implications/xin-zhang-red-punctures/citations.json`.
The earlier checkpoint names the three preceding citation files from this
campaign. Source originals remain in the ignored reference workspace;
the manifest records proof and support-file provenance and hashes.

## Canonical implications

Claim216 records the negative answer at full stated scope. This completes
the twenty-eighth goal at constructing-agent evidence level; the previous
partial theorem alone did not do so. The claim is a negative answer to a
recorded Question, not a formally labelled Conjecture or a literature-only
closure. The paper-conjecture-resolutions ledger's prior released-question
entry is updated to prevent reselection. No manuscript was edited, no
independent proof audit was run and no separate allocation was changed.
