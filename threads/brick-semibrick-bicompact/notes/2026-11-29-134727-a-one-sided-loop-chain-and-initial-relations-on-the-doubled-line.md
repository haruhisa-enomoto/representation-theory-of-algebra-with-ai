# A one-sided loop chain and initial relations on the doubled line

Date: 2026-11-29T13:47:27+09:00
Agent: OpenAI Codex
Status: proved/agent with exact characteristic-zero certificates. Independent audit and owner check pending.

Let A be a finite-dimensional complex algebra on a:x→y, b:y→x, c:y→z, d:z→y, with arbitrary admissible relations. Read words in traversal order, and set P=ac, Q=db, X=ab, Z=dc, U=ba, V=cd. A brick is a finite-dimensional module with endomorphism ring ℂ. E-finiteness means that every integral projective class lies in the two-term silting fan.

**Theorem.** Suppose the whole x-to-z space is ℂP and that ZQ=QPQ=0. Then E-finiteness implies brick-finiteness, in every dimension of the z-to-x space. Opposition followed by interchange of the leaves gives the same conclusion with QX=QPQ=0.

Indeed XP=PZ=PQP=0 by nilpotence. The reverse space consists of Qℂ[X]. The full corner on x,z modulo P and Z therefore has a scalar vertex z and a cyclic spoke of length h=dim Qℂ[X] over ℂ[X] at x. There are no further paths through P or Z on this block. On two copies of the scalar-side projective and one on the other side the presentation space has dimension 2h, and the effective change-of-basis group has dimension at most 4+h−1. An open orbit forces h≤3. E-finiteness passes to corners and quotients. Dimensions at most two are [already covered](2026-11-29-131940-demonet-for-two-dimensional-path-spaces-between-both-leaves.md). For h=3 the [central arm truncations](2026-11-29-132900-one-dimensional-crossings-and-transport-of-the-leaf-loops.md) show that every brick factors through the common quotient with the 55-dimensional monomial algebra D defined by

    XP=PZ=PQP=QPQ=ZQ=Z²=V²=QX³=X⁴=U⁴=0.

## Passing from a relation to a monomial upper bound

Let D' be a finite-dimensional monomial path algebra and let E=D'/J. For a finite set F of nonzero paths let D(F) be the algebra on all their contiguous factors and the vertex idempotents, deleting unused arrows. If D(F) is E-infinite and E is E-finite, some relation in J has a nonzero coefficient on a word in F. Otherwise all the associated coordinate functionals would vanish on J. Prepending and appending the complementary parts of a word shows that every factor coordinate also vanishes on J, so E would surject onto D(F).

For a relation f with specified support, take every nonzero product l f r by two paths, allowing trivial paths. No two of its nonzero terms coincide. If one word w in a row divides every other term in that row as a contiguous factor, then w belongs to J. After rescaling the row has the form (1+T)w, where T is a sum of operators of left and right multiplication by paths of positive combined length. The operator T is nilpotent and preserves the two-sided ideal J, so (1+T)⁻¹ sends the row to w. Remove w and its multiples from all rows and repeat.

Give b and d independent degrees in ℤ² and a,c degree zero. On parallel words first take the largest weight i·#b+j·#d for integers i,j chosen to separate all distinct bidegrees in each block. Degenerating the subspaces of J by this arrow scaling gives an ideal homogeneous in the bidegree. Every surviving translated row gives a homogeneous initial relation. If several words remain tied, write ν(w) for the number of ordered pairs of positions in which d precedes b. The [cocycle twist](2026-11-29-130022-cocycle-twists-and-two-term-silting-fans.md) with factor t^(#d in the first word times #b in the second) replaces the coefficient of w by its product with t^(-ν(w)). The presentation of the twisted quotient is obtained by evaluating the words in the twisted product. Its defining subspaces in the fixed monomial path algebra are exactly these rescaled subspaces. They have a limit at zero or infinity in the product of their Grassmannians, and the condition of being an ideal is closed. Thus either extremum of ν can be used, with one common sign for all the relations. The tautological quotients are flat, all nonzero twist parameters have the same fan, and [brick-finiteness is open](../../brick-conjectures/notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md). If the resulting monomial relations give a brick-finite upper algebra, E is brick-finite.

## The five support choices

A nonsimple brick has disjoint top and socle supports. For a prescribed top support S and socle support T use the fixed quotient D' retaining the factors of paths from S to T. The common quotient of D' and A is E-finite and supports every such brick. Write

    F = {VUb,VUc,Vc},     G = {VU²b},     H = {dU³}.

The quotients D(F) and D(G) have dimensions 23 and 25 and miss the integral classes (−2,2,1) and (−1,2,−1) in order y,x,z. The y,z corner of D(H) has a scalar z, y-corner ℂ[U]/U⁴, and four independent paths d,dU,dU²,dU³. The same orbit count as above excludes an open orbit.

| Specified support | Dimension of D' | E-infinite quotients used | Relation supports checked |
| --- | ---: | --- | ---: |
| top y | 47 | F, G | 780 |
| socle y | 45 | G, H | 64 |
| top x | 39 | G, H | 40 |
| socle x | 43 | G | 512 |
| top z | 31 | H | 32 |

At socle z the reverse space is zero or at most two-dimensional, or an arrow is lost, as recorded in the certificate. Arrow deletion is covered by the loopless three-vertex reduction. In each displayed row, omitting a maximal word from each listed set gives a brick-finite monomial quotient of D'. This is checked by containment in a previously certified finite language or by an exact fan cover. For each required set choose one relation whose support contains a maximal word. The verifier enumerates every possible nonzero support in its endpoint block. It forms the contextual rows, removes forced zero words, and checks that one common pair of weight and twist sign makes some factor from every required set vanish. These checks depend only on supports. Thus they cover arbitrary complex coefficients and inhomogeneous relations.

For the independent-action 55-dimensional algebra in the [preceding reduction](2026-11-29-132900-one-dimensional-crossings-and-transport-of-the-leaf-loops.md), the identical test handles socle x using the two maximal paths VUb,V²b. Its monomial lower has dimension 23 and misses (−2,3,0). Opposition combined with leaf exchange handles top z. The other leaf supports have smaller crossing dimensions already. For the shifted-action algebra both outstanding supports are at y by the same preceding reduction and the complete fans for the two leaf supports included in this certificate. Until both remaining algebras are excluded, the dimension-(1,3) case stays open.

The [verifier](../../../experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_crossing_initial_relations.py) uses exact rational QPA tables and characteristic-zero fan and pencil certificates. Reproduce the data from the repository root after the QPA preflight with

    uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_crossing_initial_relations.py | gzip -n > data/brick-semibrick-bicompact/doubled-line-initial-relations.json.gz

The compressed certificate has SHA-256 `dd7fac0d3358eaa8a0cdc6f00b990dff9e9ac547fdf54414cd6adf16fb6f4f48`.
