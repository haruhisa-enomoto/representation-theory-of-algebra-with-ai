Date: 2026-12-15T21:03:48+09:00
Agent: Codex
Type: literature

# A fixed derived class with unbounded global dimension

**Verdict.** Theorems 1.1–1.3 of [hexagon:2612.02198v1](https://hexagonmath.org/2612.02198v1)
pass this proof audit. I found no gap. Over each field k there is a
finite-dimensional k-algebra Γ of finite global dimension d and a sequence
of finite-dimensional k-algebras Bₙ starting at Γ, all of finite global
dimension and all k-linearly derived equivalent to Γ. For some 0 ≤ c ≤ d,

    gldim Bₙ = n + c    for n ≥ d − c.

Taking n = g − c realizes every g ≥ d. This refutes
[FDA23-045](../status/FDA23-045.md) even over ℂ. The source proves an
existence statement for each field. Its choice of matrix minors may depend
on k. It gives no numerical value of d and makes no claim about gaps below d.

## Source and match

* Qiyue Tang is the listed contributor to *Unbounded global dimension in a
  fixed derived equivalence class*, Hexagon v1, 15 December 2026. The
  [record](https://hexagonmath.org/api/v1/works/2612.02198v1) declares
  `no-human-author-claimed`, human understanding `some`, primarily
  AI-generated text and assistance by GPT-6-Pro. The contributor disclaims
  priority. This is a mathematical audit, with no priority or formal
  verification claim.
* Lines below refer to `references/items/hexagon/2612.02198v1/source/FD04_standalone.tex`,
  SHA-256 `05925d42719214b930d24b3faeabf3bfdfd10769aadcb73a7cb39952100d4b2c`.
  The Hexagon helper matched the source and PDF to the published hashes.
  I checked the statements at 69–93, 121–170 and the proof at 176–2058.
* I checked the box on p. 247 of Schröer's *Atlas of Finite-Dimensional
  Algebras* (29 December 2023, `book:schroer-fd-atlas-2023`,
  `references/derived/pages/FD_Atlas_p247.png`). Question 13.41 asks for
  a bound depending only on the initial algebra on the absolute difference
  of global dimensions. The attribution to Kalck precedes the questions
  on p. 246. The paper works with left dg modules for the construction and
  right modules by precomposition over endomorphism rings. Field duality
  on both sides transfers the bounded equivalence to left modules.
  Both dimensions are finite throughout, so the absolute difference is
  unambiguous.

The decisive extra requirement beyond the Gorenstein symmetry construction
is to complete the marked object **together with its complement**. Here
`thick` means closure under shifts, triangles and direct summands. All
orthogonals test every shift. I write [X,Y] for derived Hom, D for field
duality, S for the relevant Serre functor and Λ for its inverse.

## The finite substitution (176–1089)

The source credits [Enomoto](https://hexagonmath.org/2612.01488v1)
and [Tang's variant](https://hexagonmath.org/2612.01633v2). Compare the
[earlier audit of the 40-step presentation](../../gorenstein-symmetry-counterexample/notes/2026-12-15-072115-audit-of-tang-v2-on-gorenstein-symmetry.md).
The input here must give full faithfulness on the unbounded derived
category and recognition on ordinary modules of arbitrary dimension.
I checked both in the standalone version.

1. **Presentation and recognition** (181–210, 587–829). Each of the five
   level contractions surjects onto the split vertex ring. Their tensor
   complex has homology only in degree five. The augmented bar shift
   gives full faithfulness on standard diagrams and vanishing in Ext
   degrees 1 through 3. Thus extensions split on the matrix category K.
   Incidences determine the constant actions and kill the extra blocks.
   The slides identify successive common actions. The commutants of
   the position matrix algebras and the specified projections leave
   precisely the old arrows in the scalar, row, column and step operators.
   The tests read every old relation, including each unnamed tag, with
   separate rows for separate line laws. This gives injectivity on
   assignments as well as reflection of the relations. Coordinate
   recovery uses no finite-length argument. With the line length fixed,
   O(m) names and O(m²) laws per interval fit in m³ tags. The short
   tables fix the long mask laws before the long tables are formed.
   The stack inverses enter the lists by name and the incidences by value
   only after the minors are chosen.
2. **Descent of assignments** (831–1080). Variations are derivatives of
   relations under changes of arrow maps. The degree-two bar vanishing
   removes the product errors. The outside factorizations and the two
   overlap comparisons give consistent changes on the input and output
   blocks. Once slides are normalized, padding can be reused at each
   rewrite. The commutation errors define a derivation on a full matrix
   algebra, killed by the displayed matrix-unit implementer. A support
   error vanishes between its two support projections, so subtracting
   it preserves the commutations. Refinement at both cuts handles
   interval splits. A diagonal mask gives V = 2εV with ε = 0 or 1 on
   each joint coordinate, forcing V = 0 also in characteristic two.
   For the inverse blocks, V = RVP and QVQ = 0 force zero by the selected
   minor. Empty support already gives zero.

   The important return to the old identities is at 969–1080. For the
   stacked tables the column of contextual errors satisfies V = QMV.
   Thus every row dependency, including a zero row, kills V. Selecting
   the outside word coordinates recovers each internal identity.
   Associating the encoded products at the outside levels recovers
   the unit and incidence identities. Splitting the first or last
   step handles extra inputs and outputs. For a common input of a short
   law, contraction of the auxiliary slot selects the coefficient row.
   The lengths of the selector, transfer, collapse, mask and creation
   terms sum to 3+6+6+9+3 = 27. Two context letters and nine padding
   places give 38 ≤ 40. Only the short tables require this expansion.
3. **Reduced diagonal** (216–411). Differences of consecutive cuts
   resolve the free dg path algebra. Filtering by arrow weight justifies
   derived reduction on both sides. The sign change by (−1)ʳ on an
   arrow of weight r cancels the cone sign since its differential has
   weight r−1. The derivative of the substituted matrix lifts evaluation
   on the diagonal. Two reductions detect its bounded-above cone by
   preservation of the highest nonzero cohomology degree.

   On the regular and dual regular modules the coefficient space is
   the dual of the enveloping algebra. The first two dual cohomologies
   compare by Hom and extension recovery. Injectivity modulo variations
   follows by lifting a structural extension, then using injectivity on
   assignments. Hence the map μ on degree-two cycles is onto.
   The split projective cone sequence supplies its projective kernel U
   and a retraction. Descent gives μ⁻¹(J₀) ⊆ I(J₀) for the initial
   identity space. Iterating μI stabilizes, giving I(J) = U ⊕ J.
   This argument uses the image of the tensor of J, avoiding any
   assumption of left exactness. The final discrepancy in lifting a
   degree −2 generator is a boundary before adding those generators.
   Its correction contains two negative letters and disappears in the
   reduced comparison.
4. **Realization of the two-term map** (413–585, 762–808). The exchange
   moves all extra positions to the selected line vertex and makes
   the terminal positions common. Unit paths then split the fixed
   inclusion and cover the required target, including the identity
   endpoint cases. Cancelling extra pairs and the common invertible
   block gives the Schur complement with sign minus. The count
   W₁ ≅ H₁ ⊕ U supplies its first isomorphism. No permutation match
   joins b to b, so the two feedback contributions are each copied
   once. The letter reading its own tag uses the old step arrow.
   Private chains realize the correction to the inverse, with the
   right path in reverse order. Proper subchains have an initial-copy
   endpoint and no complete chain connects two reserved matches.
   Thus the bottom block is unchanged. The demand beyond fixed terms
   is at most (1+1/2+1/3+1/h)N ≤ 7N/3, within the 3N matches after
   reserving finitely many for large divisible N. The projection
   removes exactly U on the old cycles. This proves the required
   quasi-isomorphism and hence full faithfulness.

## The marked pair (1095–1569)

**The complement.** In the directed three-layer algebra B, maps from
layer j to a link cone at i have cohomology in degree i−j. Taking a
link cone also in the source takes the fibre of a map to a complex
concentrated one degree lower. Its shift back in the fibre gives the
same degree i−j. Maps from link cones to layer two are zero for j = 0
and concentrated in degree one for j = 1. Thus shifting the cones by
their layer and layer two by two gives a tilting object A₀ = I₀ ⊕ V₀.
The triangles recover the representables. In particular V₀ really does
complete the kernel generator I₀ (1133–1163).

**The two localizations.** The path resolution with its weight cutoff
recovers the counit for restriction j, since removing the last arrow
stays under the cutoff. The two images to recognize are those of j and
of r = jf, where f is substitution. For r, the unit row and column at
each intermediate vertex have composite a direct sum of the endpoint
maps Jᵢ. The simultaneous matches at c recover both endpoint spaces as
well. In the combined three-term test (1238–1269) the middle slots at
p, intermediate vertices and t split respectively as

    a = (a−d) + d,    c′+d = (c′+a−b) + (d−a+b),    b = c′ + (b−c′)

with the local notation of that table. The fixed reservations fit for
large ν. Disjoint middle slots give zero composite and exactness on
standard diagrams. Reserving whole copies forces the individual tests
from middle exactness. No higher differential reaches or leaves the
middle column. Truncations, products and telescopes therefore give the
unbounded image criterion (1165–1325).

**The actual counit.** At 1272–1436, dualizing the right unit tests
right locality without a finite-dimensional biduality assumption.
The extra regular factor permits forgetting the commuting action for
the orthogonality test. Degreewise finiteness makes each evaluation
stage finite. Compactness then gives finite roofs and detection of the
perfect kernel. The p row gives L and the other rows give its vertex
summands by split cones. With extra coefficients the corners stay local
since the first residue is k. Lifting a projective cover at the top
reduces the total dimension after semisimple reduction. This proves
surjectivity on perfect objects without assuming the image closed under
summands.

In correcting X₀ the fibre N lies in thick(I₀ ⊠ L). Evaluation recovers
it from [I₀,N], which is perfect with the commuting action. The roof
only needs degreewise finiteness and an upper bound for the target
[I₀,X₀]. Its cone correction leaves πG ≅ σ and gives GFj ≅ j. Applying
π to the counit and composing with πj → 1 gives the counit for the
fully faithful r. Since both terms are j-local this verifies the actual
map.

**Strictness.** In per B let K₀ = thick(I₀) and R = K₀^⊥. The top
simple quotient of a nonzero perfect localization gives
`{}^⊥R = K₀`. Positive multiplicities exclude a restricted simple Y
from F(R) inside R. In the double gluing, the adjunctions H ⊣ G ⊣ F
identify precomposition with the unit with postcomposition by the
counit. Thus the unit cone lies in K₀. The transpose of projection to
FW in 1545–1556 sends x to bG(x)η. Factoring the resulting arrow through
tGH gives both cones in the marked subcategory. Together with G(K₀) ⊆ K₀
this proves ΛU ⊆ U for U = thick(u). The triple Z = (Y,GY,(0,1)) is
left orthogonal to U. Right orthogonality would imply GY ∈ R by testing
tI₀ and then Y ≅ FGY by testing all graph objects. This contradicts the
omitted simple. Finally the shift of G removes positive degrees in the
extra Hom terms, while the blocks into q = s(SV₀) have degree zero by
the tilting calculation for A₀ and Serre duality (1438–1569).

## From silting to one ordinary algebra (1575–1863)

* In the comparison lemma the object corresponding to ΛP is perfect
  over A = End(P) because ΛP lies in thick(P). Its projective dual is
  DA by the Serre trace. Evaluation and field duality hence identify
  [X,P] with the derived A-dual of [P,X]. The trace of the triple
  composite gives the composition map. Perfection is required of the
  object for ΛP, so [P,X] can be an arbitrary ordinary module in the
  vanishing application.
* In a source attachment let a ≥ 1 bound the negative self-Hom
  amplitude of u and put w = v[1]. The connecting map from the
  copies of k to Hom(w,X[1]) is a basis isomorphism. Its injectivity
  at degree zero is essential both for [w,E_q] = 0 and at the last
  step a = 1. Hence [c⁺,q⁺] stays ordinary. At the bottom degree −a
  the map on self-Hom sends f to (fgⱼ) for a basis of End(u).
  Its kernel vanishes since the identity is in the span. The marked
  amplitude decreases by at least one.
* The fibre v₋ of the map v → u representing the identity generates
  the left orthogonal of the old category. The comparison Λ⁺X → ΛX
  has cone there for old X, and Λ⁺v lies there too. Thus inverse Serre
  preserves the enlarged marked subcategory. The old witness still
  maps trivially to v and retains its nonzero incoming map. After
  finitely many steps P has no self-maps of nonzero degree. The comparison
  lemma kills negative degrees from Q to P, and silting kills positive
  ones. This gives a full tilting generator P ⊕ Q with strict inclusion
  Λ thick(P) ⊊ thick(P).
* I checked the generator and tensor criteria in Keller,
  [arXiv:math/0601185v5](https://arxiv.org/abs/math/0601185v5),
  `arxiv-source.tex` 844–864, 982–1018, and smoothness under Morita
  equivalence and triangular gluing in Lunts–Schnürer,
  [arXiv:1205.3132v3](https://arxiv.org/abs/1205.3132v3),
  `arxiv-source.tex` 2151–2208, 2283–2291, 2529–2536, 3025–3030,
  3483–3504. The enhanced generators give the tensor equivalences,
  using cofibrant models and the truncation zigzag. The gluing kernels
  are perfect and the base is a field. Smoothness of the ordinary
  endomorphism ring yields finite global dimension by tensoring its
  perfect diagonal with modules. The converse over imperfect fields
  is unnecessary.

## Mutations and the exact growth law (1865–2058)

Fix Γ = End(P ⊕ Q) now. Regard P ⊕ Q as the right regular module.
Take X₀ = Q and triangles Xₙ₊₁ → Pₙ → Xₙ → Xₙ₊₁[1] from right
add(P)-approximations. Surjectivity on Hom from P makes [P,Xₙ₊₁]
ordinary. The comparison lemma and the triangle give the reverse
vanishing. Every map Xₙ₊₁ → Xₙ factors through the first arrow by
rigidity of Xₙ, then through the second by approximation. This kills
the only remaining possible degree-one self-extension. The triangle
recovers Xₙ, so each Tₙ = P ⊕ Xₙ is tilting in the same category.
Consequently Bₙ = End(Tₙ) is ordinary, smooth and finite-dimensional,
and its perfect category is its bounded derived category.

Let R be a minimal projective resolution of SP over Γ. Some term lies
outside add(P), since SP ∈ thick(P) would give the reverse Serre
inclusion and force equality. Let c be the largest r with R⁻ʳ outside
add(P). Thus 0 ≤ c ≤ d. The complex for Xₙ ends in Q in degree n
and has only terms in add(P) in degrees 0 through n−1.

* Truncate R brutally to degrees ≥ −c. The last Hom term from this
  truncation to Xₙ occurs in degree n+c. A summand F of R⁻ᶜ outside
  add(P) can be chosen indecomposable and occurs in Q. Projection to
  F followed by inclusion in Q survives there. On the F-to-F block
  every boundary is radical, either by minimality of R or by factoring
  through add(P). The quotient of R by the truncation has maps to
  Xₙ[t] only for t ≤ d, by tilting against P. Lifting the surviving
  class requires vanishing at n+c+1, so the endpoint n+c = d works.
* The global dimension of Bₙ is the highest degree of [STₙ,Tₙ].
  Indeed STₙ corresponds to DBₙ, whose projective dimension equals
  the global dimension by regular injective dimension and duality.
  The last dual differential of a minimal resolution has nonzero
  cokernel. For the upper bound the factors of SXₙ in add(SP)[−i]
  test degrees t+i against Tₙ, already zero for t > n+c ≥ d. The final
  SQ[−n] tests degree t+n, above d+n since SQ has projective
  dimension at most d. This proves equality throughout the stated tail.

## Canonical implications

[Claim 87](../CLAIMS.md#87-unbounded-global-dimension-in-one-derived-class)
records the literature counterexample. It realizes the strict case of
the [earlier block mutation criterion](2026-11-21-065641-fixed-summand-tilting-completions.md)
in the right-mutation convention and sharpens the growth conclusion.
The earlier corank-one bound, the five-simple examples and the Serre
bounds under additional hypotheses retain their own scope and evidence.
[Interpolation](../status/FDA23-044.md) concerns a different quantifier.
The Atlas total rises from 42 to 43 of 70. This external result leaves
the historical union campaign tally unchanged.
