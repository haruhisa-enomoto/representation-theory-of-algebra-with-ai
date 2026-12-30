# The fourteen affine planes give a nonzero seventh differential in extended cup homology

Date: 2026-12-16T18:35:50+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

This is a negative answer to the algebraic question of Lin and Miller Eismeier about integral cup homology. The example is an alternating three-form on a free group of rank 40. In the extended cup complex its seventh differential is nonzero over 𝔽₃ and integrally. Even the sum of the two parity dimensions of the homology after reduction modulo three drops. In particular the **integral** extended cup and cup homologies are not isomorphic as modules over the Laurent ring, even if the grading is forgotten.

The proof uses only exterior algebra and the points and planes of the affine space 𝔽₂³. It is independent of the Floer comparison and of all ARC results. It came from asking which higher operations survive in [the periodic cochains of the finite ARC sphere](2026-12-16-182844-the-ordinary-and-singular-cohomology-of-a-map-into-the-parameter-sphere.md). The relevant formal group laws in the proof are addition and multiplication of elements of the form 1+x with x²=0.

## 1. The two complexes

We use [Francesco Lin and Mike Miller Eismeier, Monopoles, twisted integral homology, and Hirsch algebras](https://arxiv.org/abs/2108.00984v3), Geom. Topol. 28 (2024), DOI [10.2140/gt.2024.28.3697](https://doi.org/10.2140/gt.2024.28.3697). Exact TeX source locators below are in `references/items/arxiv/2108.00984v3/source/`. See `introduction.tex` lines 32–54, 60–73 and `problems.tex` lines 4–8 for the complexes and the question, `torus-formulas.tex` lines 18–24, 35–52, 58–63 for insertion signs and powers.

Use the dual, cohomological calculation. Given an integral cubic a in an exterior algebra on degree-one generators, the ordinary differential is left multiplication by a. The extended differential is left multiplication by

    a + a^{∘2} + a^{∘3} + ⋯                                                  (1)

where the j-th summand has exterior degree 2j+1. This writes the two-periodic complex with the Laurent variable set to 1. To keep full cohomological degrees, multiply the j-th term by uʲ, |u|=−2. Either way use the decreasing filtration by exterior degree. The first possible differential is d₃ and the result after it is ordinary cup cohomology.

Here are the precise comparisons. In the homological version over the Laurent ring, choose one representative degree in each parity. Periodicity identifies the resulting two groups with the exterior terms of the two parities, and contraction with each term is exactly the transpose of left exterior multiplication with that term for the exterior pairing. Equivalently use cap satisfying ⟨b,a∩c⟩=⟨a∧b,c⟩. Duality reverses the finite filtration. Thus over a field the homology dimensions and the nonvanishing of the page differentials are the same in the two versions, with the arrows reversed. Integrally one can also use the exterior volume pairing to trade contraction for wedge, reversing exterior degrees. For instance the functional of η on β is the coefficient of the volume in η∧β. Contraction by an odd form takes it to the functional of that form wedged on the left of η times (−1)^deg η. This common sign on each parity has no effect on cycles, boundaries or the filtered calculation. All statements about pages below use the exterior filtration.

## 2. The three-form

Let G=𝔽₂³ and H=(h_{gi}) be its sign character table, with rows and columns both indexed by G:

    h_{gi} = (−1)^(g·i),               HᵗH = 8 I.

Use eight single generators y_g and sixteen disjoint ordered pairs of further generators. Denote the products in the first eight pairs by x_i and in the other eight by z_g. Thus the x,z are **even**, commute and square to zero. Order all y's first, followed by the consecutive pairs. Take

    L_g = Σ_i h_{gi} x_i,              b_g = z_g + L_g,
    a   = Σ_g y_g b_g.                                                        (2)

There are 8+2·16=40 generators in all. All nonzero coefficients of a in this basis are ±1.

The extended multiplier (1) is exactly

    Σ_g y_g B_g,              B_g = 1 − (1−z_g) ∏_i (1−h_{gi}x_i).            (3)

Indeed a collection of distinct monomials of (2) contributes to an insertion power when its graph of length-two paths, with equally labelled vertices identified, is a tree. Sharing an entire pair gives a repeated edge and is impossible. Without a repeated pair the paths can meet only at their y's. To be connected they must all have the same y, and in that case they form a tree. An insertion at y replaces that letter by the new triple with an overall minus sign. Moving the added pair past other pairs has positive sign. Thus a collection of j such terms contributes its product of coefficients times (−1)^{j−1}, once per unordered collection. This gives (3) without division in the ground ring.

The subspace on whole pairs, including the choice of the empty term in a pair, gives the complex on

    Λ(y_g) ⊗ R,        R = k[x_i,z_g : i,g∈G]/(x_i²,z_g²).

It is a filtered direct summand of both complexes. The exterior monomials are partitioned by specifying which pairs have exactly one member present and which member it is. Neither differential changes this datum on any nonzero term.

## 3. First possible correction at the prime three

Work over k=𝔽₃ or ℤ localized at 3. Give each x,z pair degree one for counting inside R, hence exterior degree two. In row g let E_{j,g} be the j-th elementary symmetric polynomial of the nine entries

    z_g,  h_{gi} x_i  (i∈G).

Thus E_{1,g}=b_g, E_{2,g}=b_g²/2 and B_g=b_g−E_{2,g}+E_{3,g}−⋯. Multiply B_g by the unit (1−b_g/2)⁻¹. This gives a filtered isomorphic complex by rescaling the exterior generator y_g by that unit, independently in every row. The change of basis induces the identity on associated graded terms. The result has differential given by

    Σ_g y_g ( b_g + E_{3,g} + terms of pair degree ≥4 ).                      (4)

There is no degree-five term. Consequently the page at the seventh differential is the cohomology of multiplication by a, and d₇ on it is induced by the degree-seven term of (4). This follows directly by taking a homogeneous representative killed by a and reading its differential in filtration seven higher.

## 4. A cycle made from the orthogonality of characters

Fix an order of G, let Y be the product of all the y's and choose Y_g by omitting y_g with the sign giving y_g Y_g=Y. In exterior degree nine take

    c = Σ_g Y_g (z_g−L_g).

It is an integral a-cycle, since

    a c = Y Σ_g (z_g²−L_g²) = −8 Y Σ_i x_i² = 0.

Its seventh differential has representative

    Y Σ_g (z_g−L_g) E_{3,g}.                                                 (5)

In top y-degree the cohomology of a in the whole-pair summand is Y times

    R/(b_g : g∈G) = k[x_i : i∈G]/(x_i², L_g² : i,g∈G).                        (6)

This is just elimination of the z_g. In particular we can test (5) by substituting z_g=−L_g. Let e_{j,g} denote the elementary symmetric polynomial on the eight signed x's in row g. Modulo (6) the coefficient in (5) becomes

    Σ_g (−2L_g) (e_{3,g}−L_g e_{2,g})
       = −8 Σ_g e_{4,g}
       = −64 Σ_{planes A⊂G} x_A,                    x_A = ∏_{i∈A} x_i.        (7)

The first equality uses L_g e_{3,g}=4e_{4,g}. For the second, summing the four signs over the rows gives eight precisely when the four distinct indices sum to zero, zero otherwise. Four distinct points in 𝔽₂³ sum to zero exactly when they constitute an affine plane.

## 5. Fourteen versus three

On square-free degree-four polynomials in the x's over 𝔽₃ define a functional ℓ by giving value 1 to each plane monomial and 0 to every other monomial.

For distinct i,j exactly three planes contain that pair. Indeed the other two points must be a pair differing by i+j, and the eight points are partitioned into four such pairs, one already used. In each of the three choices the two new characters multiply to the same h_{g,i+j}. Consequently

    ℓ(x_i x_j L_g²) = 2·3·h_{g,i+j} = 0 in 𝔽₃.

The case i=j is automatic. These are all the relations needed for (6) in pair degree four. There are fourteen planes, since counting incidences with unordered pairs gives 28·3/6. Thus the value on (7) is

    −64·14 = 1 in 𝔽₃.

This proves d₇[c]≠0. In particular c could not have been a boundary. The same functional by reduction modulo three proves nonvanishing over ℤ localized at 3. Since localization is flat and the filtration finite, the integral seventh differential is nonzero as well. This argument need not assume anything about integral earlier differentials at the prime two.

## 6. Consequences for homology

Over 𝔽₃ the sum of the two parity dimensions at the limit is strictly smaller than at the ordinary cup page. This follows just by taking the homology of a nonzero differential on a finite vector space. There can be no compensation in other summands or at later pages. It proves a difference in homology over the field, not just a difference of filtrations.

If the two integral homologies were isomorphic as Laurent modules, their quotients by U−1 would be isomorphic abelian groups. Each such quotient is the sum of the homologies in two successive degrees. Indeed U is invertible of degree −2 and each parity module is the Laurent extension of any one of its degree groups. For a two-periodic complex of finite free abelian groups with this sum of homology groups B, the sum of homology dimensions after reduction modulo three is

    dim_𝔽₃ (B/3B) + dim_𝔽₃ B[3],

by the exact sequence for multiplication by three. Hence this number must have agreed for the two complexes. This contradicts the preceding strict inequality.

The whole obstruction therefore uses the two counts 3 and 14. In particular no rank computation on a space of dimension 2⁴⁰ or appeal to heuristics about generic three-forms is involved.
