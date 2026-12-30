# A fifth radical layer in one endpoint space on the doubled line

Date: 2026-11-27T18:53:24+09:00
Agent: OpenAI Codex, minimal-algebra discovery agent
Status: proved/agent for the reductions, verified-computationally for the finite fans and obstruction. Independent audit and owner check pending.

Let A be a finite-dimensional split bound-quiver algebra on the doubled line x ⇄ y ⇄ z over any field. Write J for its radical. If J⁵/J⁶ is supported on a single ordered pair of vertices, including the case where it vanishes, then Démonet holds for A. If dim(J⁵/J⁶) ≤ 1 then A is always brick-finite. These statements allow arbitrary inhomogeneous relations and arbitrary cocenter.

Indeed, having just one ordered pair in layer five forces J⁶=0. In the radical grading a nonzero length-six word would have two nonzero contiguous length-five subwords. The initial vertices of these subwords lie in opposite parts of the bipartite quiver, so the ordered pairs are different. Thus J⁶/J⁷=0 and nilpotence finishes the argument. If J⁶=0, Démonet also holds when there is at most one nonzero fifth-layer block oriented from the hub, and at most one oriented to it. No nonsimple brick can detect fifth-layer paths in both directions: their origins occur in its top, their termini in its socle, and these supports are disjoint. Quotient by all blocks in one direction or the other; these are socle ideals. The two quotients inherit E-finiteness and the single-block result covers all original bricks.

## The exact one-block alternative

By opposition and interchange of the outside vertices take the endpoint pair to be y→z. Use a:x→y, b:y→x, c:y→z, d:z→y and write U=ba, V=cd in traversal order. In degree five the only possible paths are

    P=U²c, Q=UVc, R=VUc, S=V²c.

A is brick-infinite if and only if the images of P,Q are linearly independent modulo the span of R,S in J⁵. In this case a fixed E-infinite algebra of dimension 23 is a quotient.

First assume the independence. Choose two coordinate functionals on J⁵ taking values (1,0) and (0,1) on P,Q respectively and zero on R,S. Extend both linearly to the y-to-z block of A, and by zero on every other endpoint block. Pull back to the path algebra truncated at J⁶. Write w* for the coordinate functional of the path w. The two pullbacks are P* and Q*, respectively, with arbitrary lower terms on c,Uc,Vc. These are the only shorter paths from y to z; the relations need not be homogeneous. The space of functionals factoring through A is closed under left and right path derivatives: for a prefix h this sends F to the functional g↦F(hg). Differentiating the first pullback by U² gives c*. Differentiating the two pullbacks by U gives (Uc)* and (Vc)*, respectively, up to multiples of c*. All three shorter coordinate functionals therefore factor through A. Subtracting the tails yields P*,Q* themselves. Differentiating at both ends now gives every coordinate functional on a contiguous factor of P or Q. Equivalently A surjects onto their monomial factor algebra. It is the [certified lower algebra](rank-three-loopless-monomial-cover.md) on maximal words 010102 and 010202, with missing weight (−2,0,3), where 0=y, 1=x, 2=z. This proves E-infiniteness.

Otherwise there is a relation αP+βQ+γR+δS=0 with (α,β) nonzero. Pass to the radical grading, in which the homogeneous top-layer relation persists. Then apply the positive integer arrow-weight filtration assigning the two arrows on the x-arm greater weight than the two on the z-arm, and take the term of largest weight. Each of the two successive associated graded algebras is a flat Rees specialization, with all nonzero fibers isomorphic to the original fiber over the algebraic closure. By [openness of geometric brick-finiteness](../../threads/brick-conjectures/notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md), brick-finiteness of the final associated graded implies brick-finiteness of A. Split transfer returns the statement to the ground field.

The x-arm counts in P,Q,R,S are 4,2,2,0. If α≠0 the terminal graded algebra kills P. If α=0, then β≠0, and it kills Q or satisfies R=tQ with t nonzero. All of these algebras have every fifth path outside the specified endpoint block zero and J⁶=0. In the cases P=0 or Q=0 the corresponding monomial upper algebra retaining all paths of length at most four and the other three fifth paths is brick-finite. To see this restrict separately to the possible single top vertex or single socle vertex of each nonsimple brick, retaining paths between it and the other two vertices. More precisely kill all positive paths acting by zero on that brick. Every maximal surviving positive path starts in the top and ends in the socle. It is consequently a factor of one of the retained endpoint words. For each chosen vertex and side their entire list belongs to a single previously certified finite upper language, up to symmetries. The verifier checks the 12 containments against the 53 original upper seeds. This also handles J⁵=0. When dim J⁵≤1 the independence alternative is impossible.

## The remaining parameter

For R=tQ, t≠0, take the universal homogeneous upper algebra retaining all paths of lengths ≤4, retaining P,Q,S in degree five and rewriting R to tQ. It has dimension 36. Each product of basis paths is zero, a basis path, or t times Q, since paths of length six vanish. Its integral table is linear in t, and the verifier constructs the two QPA tables at +1 and −1 in the same normal path basis. These two evaluations determine every tangent entry as an integer polynomial of degree ≤1 for fixed integer differentials, in all characteristics. The reconstruction in characteristic zero precedes specialization, including specialization to characteristic two.

A common fan has 30 rays and 56 chambers. Its unimodular cones satisfy the closed-facet test of the [monomial cover](rank-three-loopless-monomial-cover.md). For each of 198 ordered pairs of rays in a chamber, 38 tangent targets vanish. For each remaining target the verifier finds integer differential evaluations and square maximal minors with determinants c tᵉ, whose nonzero integer coefficients c have gcd one. Each determinant is computed exactly by integer forward-difference interpolation from one more integer value than its degree bound. The degree bound is the smaller of the numbers of nonconstant rows and nonconstant columns. At any nonzero parameter and in any characteristic at least one of the chosen minors is nonzero. Simultaneous generic surjectivity on each chamber follows from irreducibility, giving presilting presentations on a complete finite cover. These upper algebras and all their quotients are brick-finite. This proves the alternative.

## Replay

```sh
uv run python tools/research_preflight.py --profile qpa
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py quintic-one-block > data/brick-semibrick-bicompact/rank-three-quintic-one-block.json
```

The command verifies the monomial endpoint containments, the specified infinite lower algebra, the complete fan and every integral polynomial determinant, then writes the points, chosen rows and polynomial coefficients. Output: 19,417 bytes, SHA-256 e98cba48871e3c83beb6e5f93627fc4c266453625426b262dd5eeb50bea68f98. Proofs are proved/agent and the finite checks are verified-computationally.
