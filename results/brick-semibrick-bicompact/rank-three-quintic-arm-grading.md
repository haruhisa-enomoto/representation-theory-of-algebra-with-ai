# Fifth radical layers graded by arm counts on the doubled line

Date: 2026-11-27T19:34:42+09:00
Agent: OpenAI Codex, minimal-algebra discovery agent
Status: proved/agent for the reduction, verified-computationally for the stated fans. Independent audit and owner check pending.

Let A be a split bound-quiver algebra on the doubled line x ⇄ y ⇄ z with radical J and J⁶=0. Consider each of the four ordered endpoint blocks in degree five. Suppose its space of quintic relations splits into its parts of separate x-arm counts. Then E-finiteness implies brick-finiteness, over every field. The hypothesis concerns only the vector space of quintic relations. Shorter relations can be arbitrary and inhomogeneous.

For example, take the forward y→h blocks with final arrow h=b or c, writing U=ba, V=cd with a:x→y, b:y→x, c:y→z, d:z→y in traversal order. The four quintic words have prefixes P=U², Q=UV, R=VU and S=V², with relative x-arm counts 4,2,2,0 before the final arrow. Thus identifications between UVh and VUh can have unrelated coefficients in the two endpoint blocks. If a nonzero proper relation between just these two words occurs in both blocks and their surviving images are nonzero, the precise answer in this orientation is the following: all four pure words surviving gives an actual E-infinite quotient, and killing any one of them gives a brick-finite algebra. Reverse quintic blocks, if present, are treated separately.

## Which parameters remain

By the top-socle argument for J⁶=0, every brick is killed by all quintic blocks in one orientation. Quotient by those blocks and take the opposite if necessary. Denote by H_b and H_c the dual coefficient spaces of the two forward blocks in coordinates P,Q,R,S, as in the [binary radical-six theorem](rank-three-binary-radical-six.md). In a space satisfying the splitting hypothesis the P and S coordinate lines are each present or absent. The middle component is zero, the Q line, the R line, the full plane, or a line with both coefficients nonzero. In the latter case write D, allowing a different ratio at each endpoint. Thus there are 20 combinatorial possibilities per block. For purposes of upper containment, zero lies below all choices, each of the three kinds of lines lies below the full plane, and inclusion of two D lines at the same endpoint uses the identical slope. All models admit arbitrary nonzero values of the slopes they retain.

Rescaling the original arrows scales P,Q,R,S proportionally to u²,uv,uv,v², with the common last-arrow factor in each block. Here u and v are the scalings of U and V. Hence only the single relative ratio u/v has an effective action. It fixes the mixed slope in each endpoint separately. Two D components really carry two independently variable parameters, even over the algebraic closure and up to the finite leaf symmetries.

Use the five coordinate lower obstructions from the [binary theorem](rank-three-binary-radical-six.md); their inverse-system arguments work over all fields. Specifically, if (R,S) are both coordinate functionals at x or (P,Q) at z, there is a one-endpoint missing quotient. If Q occurs at both endpoints, the missing quotient also uses Ub; either it exists or Ub vanishes in the radical grading. The R/R case is its leaf interchange, with the cut Vc. If P and S occur at both endpoints, the four pure quintics give the missing quotient of weight (−4,3,3). A D line in this discussion contains neither individual coordinate functional Q nor R.

Keep only models avoiding the appropriate obstructions after making the forced cubic cuts. For the empty cut list, the 400 ordered combinatorial pairs contain 203 admissible pairs. Up to leaf interchange, eight are maximal. Three have only coordinate lines. In the five families with slopes the maximal pairs of dual spaces are as follows. Concatenated letters in an entry indicate their linear span.

| H_b | H_c | Free slopes | Upper dimension | Chambers |
| --- | --- | ---: | ---: | ---: |
| PQR | PDS | 1 | 39 | 74 |
| DS | PDS | 2 | 38 | 72 |
| PD | PRS | 1 | 38 | 68 |
| QS | PDS | 1 | 38 | 72 |
| DS | PRS | 1 | 38 | 72 |

A single cubic cut gives 40 admissible pairs with one maximal type. The two-cut case gives four admitted pairs with one maximal type. These maxima have only coordinate lines. All purely coordinate maxima, including the three in the empty-cut stratum, give brick-finite monomial uppers: every possible singleton-top or singleton-socle endpoint language is contained in a symmetric copy of one of the previous 53 finite upper languages. The verifier checks every such containment.

For each row of the table, take the graded upper keeping every path through length four, the displayed fifth blocks, and no reverse quintics. A D relation has the form R h=t Q h with t nonzero. Each fifth path can undergo at most one such rewriting, so the integral path-basis product is zero, a basis path, or one slope times a basis path. In the two-slope model the three QPA evaluations at (1,1), (−1,1), (1,−1) therefore determine all integer multiplication polynomials, including their specializations in characteristic two.

For each family the supplied finite unimodular fan covers the whole real weight space. For each ordered pair of rays in a chamber, its degree-one tangent matrix at the selected integer differential is affine-linear in the two slope variables. The verifier supplies maximal minors c tⁱsʲ, with the gcd of the nonzero c equal to one. To verify a proposed monomial, bound the degree in each variable by the smaller of the numbers of its nonconstant rows and columns. Exact integer determinants on a rectangular grid with one more point than each degree bound then determine the polynomial. At any nonzero pair of slope values in any characteristic, at least one certified minor remains nonzero. The simultaneous nonvanishing argument for each chamber proves brick-finiteness. The five families together have 358 chambers and 1,263 ordered tangent tests. Passing from the upper to the quotient radical grading and lifting through its Rees deformation conclude the proof.

## Limitation of arm-weight initial algebras

If one of the two arm-weight initial algebras of a general input is brick-finite, it still proves brick-finiteness of the input. An E-infinite initial algebra need not provide an actual missing quotient. For example, over F₂ keep every path through length four and all forward quintics, modulo Rb=0 and Qc+Sc=0, with reverse quintics and J⁶ zero. This is one of the 51 binary finite upper algebras. In one arm order the second relation kills Qc, leaving all four pure forward quintics independent, which gives the four-word missing quotient. The opposite order kills Sc, leaving the single-endpoint missing quotient on Pc and Qc. Thus both arm-weight initial algebras are E-infinite although this input is brick-finite. The all-field result above concerns the genuinely split quintic relation spaces; the two initial tests can also be applied as sufficient conditions to nonsplit inputs.

## Replay

```sh
uv run python tools/research_preflight.py --profile qpa
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py quintic-arm-grading --workers 4
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py quintic-arm-grading --workers 4 --verify
```

The output is `data/brick-semibrick-bicompact/rank-three-quintic-arm-grading.json.gz`, 64,275 bytes, SHA-256 70a72022574e1eb98dbc48f0696e380ec9fa566eff34458d373088ea0d72a16b. The coverage and parameter tests are verified-computationally with the indicated finite scope. The mathematical reductions are proved/agent.
