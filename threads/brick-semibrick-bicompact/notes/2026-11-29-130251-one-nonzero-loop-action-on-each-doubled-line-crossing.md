# One nonzero loop action on each doubled-line crossing

Date: 2026-11-29T13:02:51+09:00
Agent: OpenAI Codex

Status: proved/agent using exact characteristic-zero certificates. Independent audit and owner check pending.

Let A be a finite-dimensional complex algebra on x ⇄ y ⇄ z. Set a:x→y, b:y→x, c:y→z and d:z→y. Use traversal order and X=ab, Z=dc, U=ba, V=cd, P=ac, Q=db. Suppose the full spaces of paths x→z and z→x both have dimension two and PQP=QPQ=0. If XP or PZ vanishes, and QX or ZQ vanishes, then Démonet holds for A.

As in the [two-dimensional crossing calculation](2026-11-29-125109-two-dimensional-crossings-and-brick-finiteness-on-the-doubled-line.md), XP,PZ span a nonzero line and QX,ZQ span a nonzero line. Each line is killed on both sides by the corresponding endpoint radicals. Up to opposition and interchange of leaves there are two cases. In the first XP,QX are nonzero; in the second XP,ZQ are nonzero. The four cubes X³,Z³,U³,V³ kill all bricks by centrality of the two corresponding vertex diagonals. In the first case Z²,V² also kill all bricks. Let D be the monomial upper algebra formed from these zero paths, the two prescribed zero loop actions, the two zero triples, and the common zero crossing words of the preceding calculation.

Assume A is E-finite. For each of the six disjoint choices of top and socle supports given by a singleton and its complement, retain in D just the factors of paths between the prescribed supports. Write D' for this monomial quotient. Any brick with the prescribed supports is a module over the common quotient E of A and D', obtained by summing their presentation ideals. Since E is E-finite, it suffices to prove it brick-finite. This works with one fixed algebra per support choice.

For a collection F of paths of D' let B(F) be the monomial algebra on their factors. The table below lists the E-infinite lower algebras B(F) used. A leaf named as a top or socle means the singleton choice. Empty entries require no lower test: the upper algebra is brick-finite.

| Nonzero products | Supports | Sets F of maximal paths |
| --- | --- | --- |
| XP,QX | top y | {VUb,VUc,Vc} |
| XP,QX | socle y | the opposite of the preceding set |
| XP,QX | top z | {aUV,dUV,dV} |
| XP,QX | socle z | the opposite of the preceding set |
| XP,QX | top x or socle x | none |
| XP,ZQ | top y | {U²b,U²c,V²b,V²c} |
| XP,ZQ | socle y | {aU,aVU,dVU} and {aUV,dUV,dV} |
| XP,ZQ | top or socle at one leaf | none |

Here opposition reverses paths and exchanges a,b and c,d. The lower algebras are in the [certified monomial list](../../../results/brick-semibrick-bicompact/rank-three-loopless-monomial-cover.md). In each row, killing one maximal word of each indicated set yields a brick-finite monomial upper algebra. The verifier checks each such choice by containment in a certified finite path language or by its own exact complete fan. For an empty row this checks D' itself.

## Initial relations

For every indicated lower B(F), the kernel of D'→E must have nonzero coefficient on some maximal word w∈F in some relation. Otherwise its maximal coordinate functionals descend to E, and taking all prefix and suffix derivatives shows E surjects onto B(F), contradicting E-finiteness. Multiplying by idempotents, take the relation parallel to w. Pass to the radical grading of E, retaining its shortest-length part. A further arrow weighting on this graded algebra can retain either extreme number of x-arm arrows in a fixed path length. Both steps are flat Rees specializations. A brick-finite iterated associated graded implies that E is brick-finite by [openness in algebra families](../../brick-conjectures/notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md).

In the rows with one lower, terms of shortest length one or three are factors of its maximal words. In a fixed such degree they have distinct x-arm counts and there are at most two. Hence an initial monomial kills a required factor. If the shortest length is five, the coefficient of w survives, and its arm count is extreme among quintics of that endpoint. After the second grading the relation either kills w or identifies it with a nonzero multiple of one other word. The finite lists of parallel paths and the extreme-count tests are checked directly. The only two-term cases are VUb=t UVb at top y in the first row and its opposite. At t=1 both upper algebras have a complete fan with 36 rays. For arbitrary t≠0 the entire fan is the same by the [cocycle twist theorem](2026-11-29-130022-cocycle-twists-and-two-term-silting-fans.md): give b,d independent degrees, so the two paths acquire different twist factors. This proves the one-lower cases.

## Two lower algebras at the same supports

For nonzero XP,ZQ and socle y, any shorter term of degrees one or three is a factor in both lower languages. Thus one monomial initial relation of these degrees suffices. Otherwise one relation hits aVU or dVU, and one hits aUV or dUV, all in degree five. The lists of quintics at the two origins are

    aU², aUV, aVU;              dV², dUV, dVU.

If a relation has both mixed terms with nonzero coefficients, take the arm weighting which suppresses the pure term at its origin. Either mixed binomial gives a complete fan with 29 rays at coefficient one, hence for every nonzero coefficient by twisting. If each relation hits just its specified mixed term and the origins agree, suppress the common pure term and both lower languages lose a required word. With different origins, if either pure coefficient vanishes then suppress the pure term in the other relation; again both languages lose a word. The remaining relations, after scaling the arms, are

    f=aU²,     g=t dV²,        t≠0,

where (f,g) is either (aUV,dVU) or (aVU,dUV).

In D' both pure quintics aU²,dV² are in the two-sided socle. Every proper extension of f or g therefore vanishes in any of these quotients. Impose their one-arrow extensions and then impose f=aU². In the resulting QPA basis g and dV² are different socle words in the same block. Removing g from the basis and redirecting its output coordinate to t times dV² gives the multiplication table for g=t dV², affine-linear in t. The two families have complete fan covers with 26 and 32 rays, respectively, over all complex t. The verifier checks determinant polynomials for every compatible ordered pair in these covers. Their common zero set is empty for each pair. This proves the theorem with arbitrary further inhomogeneous relations.

The [verifier](../../../experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_pure_crossing_actions.py) uses rational QPA path products, exact integer minors and the earlier finite monomial languages. Vertex order is y,x,z. The compressed certificate has SHA-256 `f49ac59082c9b075309485513846333ae8803da8a80db8acb881fadbde17b5b4`. Run from the repository root with qpa-rust 0.2.1 and python-flint 0.9.0:

    uv run python tools/research_preflight.py --profile qpa
    uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_pure_crossing_actions.py | gzip -n > data/brick-semibrick-bicompact/doubled-line-pure-crossing-actions.json.gz
