# All doubled-line algebras with binary relations and radical sixth power zero

Date: 2026-11-27T19:14:48+09:00
Agent: OpenAI Codex, minimal-algebra discovery agent
Status: proved/agent for the reductions and verified-computationally for the stated finite tests. Independent audit and owner check pending.

Every split doubled-line algebra over F₂ with J⁶=0 satisfies Démonet. The same holds after extension of scalars to any field of characteristic two. Relations over F₂ may be arbitrary and inhomogeneous. The proof tests six obstructions on pairs of four-dimensional spaces of quintic coefficients and verifies 51 finite upper algebras.

Use traversal order on x ⇄ y ⇄ z with a:x→y, b:y→x, c:y→z, d:z→y and write U=ba, V=cd. For readability label y,x,z by 0,1,2. In a nonsimple brick the origins of the fifth paths acting nontrivially occur in the top and their termini occur in the socle. These two supports are disjoint. Since all fifth paths go between y and a leaf, no such brick detects paths in both directions. It is enough to quotient by all fifth paths in one direction at a time, then use opposition to assume the only nonzero fifth blocks are y→x and y→z. Both quotient algebras inherit E-finiteness.

## The coefficient subspaces and lower obstructions

For h=b,c let S_h be the subspace of F₂⁴ obtained by pulling linear functionals on the corresponding fifth block back to the four words

    U²h, UVh, VUh, V²h.

Represent a functional by the bitmask of its support in this order (1,2,4,8). The two vertex idempotents keep the terminal blocks independent. A quintic coordinate functional initially has a possible lower tail on h,Uh,Vh. As in the [one-block proof](rank-three-quintic-one-block.md), derivatives on either side of a functional factoring through the input algebra still factor through it. Degree-one arrow coordinates do so directly.

The following six configurations exclude E-finiteness over F₂. The needed cubic independence in the second pair is accounted for separately below.

* If 1,2 belong to S_c, the actual algebra has the monomial quotient with maximum words U²c, UVc. If 4,8 belong to S_b use the arm interchange. Derivatives recover every cubic and clear the two quintic tails. This is the [23-dimensional lower algebra](rank-three-quintic-one-block.md), with missing weight (−2,0,3) in the indicated orientation.
* If 2 belongs to S_b and S_c and Ub,Vb are independent modulo J⁵, the actual quotient on maximal words Ub,UVb,UVc has missing weight (−2,1,2). The [two-line proof](rank-three-quintic-two-lines.md) extracts its coordinates by path derivatives. Interchange the arms for 4 in both spaces, testing the independence of Vc,Uc. If 2 is present in both but Ub,Vb are dependent, write Ub=λVb modulo J⁵. The class of Vb is nonzero because UVb survives. Prepending U to this relation gives U²b=λUVb, which is evaluated by the coordinate functional 2 in S_b. Thus λ=0. The radical grading kills Ub. Likewise presence of 4 in both with dependent Vc,Uc forces the radical grading to kill Vc.
* If 1,8 belong to both S_b and S_c, the four monomial dual coordinates give the actual quotient on U²b,V²b,U²c,V²c. Indeed their U or V prefix derivatives recover every cubic at either endpoint, up to ordinary arrow coordinates. This is the [earlier lower algebra](rank-three-loopless-monomial-cover.md) with missing weight (−4,3,3).
* If 3,12 belong to both S_b and S_c, use the four linear terminal forms supported on the pairs iUh,iVh, taking value one on each, for i=U,V and h=b,c. Extend each to the endpoint block of the input algebra. For a fixed h, taking the suffix derivative by ah of the two extended forms gives (Ub)* and (Vb)* up to a multiple of b*, since only the first term ends in ah. The suffix derivative by dh gives (Uc)* and (Vc)* up to a multiple of c*. Thus all possible lower tails can be removed. The four pure terminal forms themselves factor through A.

Here are details of the last exclusion. Take the algebra B with all paths of length at most four, with reverse quintic blocks zero, with J⁶=0, and with the relations iUh=iVh for i=U,V and h=b,c. It has dimension 37 and has a multiplicative integral path basis in every characteristic. Its mixed weight (−3,2,2) is missing: the integral transverse-pencil calculation has tangent target dimension 60 and corank one, with a five-point interpolation in the transverse variable. The verifier regenerates this missing-weight proof by the [published integral pencil method](rank-three-monomial-cocenter-one.md).

Let C be the quotient determined by the space of derivatives of those four pure terminal forms: concretely, quotient the truncated path algebra by the annihilator of their span under all pre- and postcomposition operators. This is a bimodule ideal and the derivative argument just given makes C a quotient of A. There is also a surjection B→C, since all defining relations of B annihilate that derivative space. Its two mixed Hom spaces y→x and y→z are unchanged, of dimension five each: the arrow, the two independent cubic coordinates and the two terminal coordinates are all present. On the signed presentation space for (−3,2,2), passage B→C leaves the entire vector space unchanged, and its change-of-basis action factors through C. In fact endomorphisms of the projective sums over C lift to B and their units lift across the nilpotent kernel. Thus the missing weight persists for C and E-finiteness of A is impossible. This obstruction also holds over any split field when the two sums in each block have the same prescribed nonzero ratio of coefficients in every terminal form. Rescaling the arrows on one arm reduces that common ratio to one.

## The upper algebra cover

After the lower tests take one of four lists of cubic cuts in the radical grading. These lists are empty, Ub, Vc, and both. Insert a cut precisely when the corresponding pair of coordinate quintic forms is present but the additional cubic is dependent as above. In the grading these cuts vanish exactly. Every surviving S_h is supported away from all fifth words containing one of the chosen cuts. The degree-five homogeneous relations are exactly the orthogonal complements of the two subspaces S_b,S_c.

List the subspaces of F₂⁴ by taking spans; there are 67. For each cut list retain pairs of subspaces supported by its allowed words, omit the forbidden configurations above, and omit the extra cubic test for an arm on which the cut was imposed. The admitted pairs are closed downwards under subspace containment. For a maximal admitted pair construct the universal homogeneous upper by retaining every path of length ≤4 compatible with the cubic cuts, imposing all undesired quintic monomials and the two endpoint relation subspaces, and killing every path of length six. If the terminal spaces of the input are contained in the specified spaces, its radical grading is a quotient of this upper. The counts before the leaf interchange are

| Cubic cuts | Admitted pairs | Maximal pairs |
| --- | ---: | ---: |
| none | 3,527 | 92 |
| Ub | 80 | 1 |
| Vc | 80 | 1 |
| both | 4 | 1 |

There are 51 maximal uppers up to the arm interchange. Each is brick-finite in characteristic two. QPA constructs each algebra directly in characteristic two and over the auxiliary prime used to discover its fan. The verifier checks the two normal path bases agree and the auxiliary multiplication tables reduce to the actual binary tables. It checks the 51 complete unimodular covers and all ordered degree-one tangent ranks on the binary tables. There are 3,366 chambers and 11,883 ordered tests; the records give nonzero full-rank specializations in F₄ by the same restriction-of-scalars calculation as the [loopless cover](rank-three-loopless-monomial-cover.md). Only this characteristic is needed for these 51 upper algebras. All their quotients are brick-finite. Openness under the Rees deformation returns brick-finiteness from the radical grading to A. Since the finite fans and missing weights transfer along split scalar extension, the result also holds over extensions for algebras presented over F₂.

## Replay

```sh
uv run python tools/research_preflight.py --profile qpa
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py binary-radical-six --workers 5
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py binary-radical-six --workers 5 --verify
```

The command generates and verifies all subspace coverage, the additional integral missing-weight pencil, the direct QPA characteristic-two tables and the complete finite fan tests. The saved quadratic-field points are given by deterministic evaluation indices; the largest is 21. The compact output is `data/brick-semibrick-bicompact/rank-three-binary-radical-six.json`, 76,809 bytes, SHA-256 f054f0d4a7753c54c06686bf17d7aa1cba37cc1118b1e56d984e25eacec8aca2. The reductions are proved/agent and the finite scope is verified-computationally.
