# Correctness report on arXiv:2608.09777v1

## Verdict

**The paper is correct in substance and its main theorem passes audit.** I
found no fatal gap in Chen--Liu--Lu--Zhang, *A pre-triangulated category which
is not triangulated*, arXiv:2608.09777v1. The explicit module calculations that
drive the construction were independently reproduced in QPA over `F_2`, and
the Heller-comparison and four-by-four obstruction arguments are logically
sound.

Version 1 does contain one clear typographical error and two compressed
load-bearing passages that should be expanded. They do not change the verdict.

This report assumes familiarity with additive and triangulated categories and
basic stable-module theory, but no knowledge of this repository or any prior
discussion.

## What the paper actually settles

A pre-triangulated category in this paper means an additive category with a
suspension and distinguished triangles satisfying Verdier's axioms
`TR1--TR3`. A triangulated category must also satisfy the octahedral axiom
`TR4`.

There are two opposite formulations in circulation:

- The naive universal assertion says every pre-triangulated category is
  triangulated, or equivalently that `TR4` follows from `TR1--TR3`.
- Beligiannis's Conjecture 9.9, attributed to Keller and Neeman, predicts that
  a counterexample exists.

The paper **refutes the naive universal assertion** and **confirms
Beligiannis's existence conjecture**. This polarity is explicit in
Beligiannis's original text: failure of his conjecture would mean that every
Puppe/pre-triangulated category is Verdier triangulated.

## The construction

Let `Lambda=Pi(A_5)` be the 35-dimensional type-`A_5` preprojective algebra
over `F_2`. Its quiver has five vertices, arrows in both directions between
neighbors, and the usual preprojective relations. Let

```text
F = P(Lambda)
```

be the category of finitely generated projective right `Lambda`-modules. The
suspension `Sigma` twists modules by the graph reflection `i -> 6-i`.

The category `(F,Sigma)` already carries a genuine triangulation
`triangle_0`. One way to see it is to put `R=F_2[t]/(t^6)` and
`G=R/(t)+...+R/(t^5)`. The stable category of `R`-modules is additively
equivalent to `P(stable End_R(G))`, the stable endomorphism algebra is
`Pi(A_5)`, and cosyzygy reflects the five vertices.

Heller's theorem parametrizes pre-triangulations on `(F,Sigma)` by compatible
natural isomorphisms

```text
theta : Sigma -> Omega^(-3)
```

on the stable category of `Lambda`-modules. The genuine triangulation gives
one comparison `theta_0`.

The paper then constructs a period-two indecomposable module `M` with

```text
Omega(M) ~= M_nu,
Omega^2(M) ~= M,
stable End(M) ~= F_2[rho]/(rho^2),
stable Hom(M,Omega M)=0=stable Hom(Omega M,M).
```

The radical map `rho` is almost vanishing. Extending it over the two-object
suspension orbit gives a square-zero natural transformation `Delta` of the
identity. Hence `epsilon=Id+Delta` is a natural automorphism commuting with
suspension. Twisting the comparison,

```text
theta_epsilon = epsilon theta_0,
```

produces a second Heller pre-triangulation `triangle_epsilon`. By construction
it satisfies `TR1--TR3`.

## Why the octahedral axiom fails

The authors form two more modules. The first is the middle term `A` of the
Auslander--Reiten sequence

```text
0 -> M -> A -> Omega(M) -> 0,
```

and the second is the middle term `B` of the unique nonsplit extension

```text
0 -> A -> B -> M -> 0.
```

Complete horseshoe resolutions yield two distinguished rows for `A` and `B`
and two split distinguished columns. In a triangulated category, the
three-by-three lemma, hence `TR4`, would complete these data to a full
four-by-four diagram.

The key relative-filler lemma says that every possible third vertical arrow
can be normalized, by an automorphism of the `B` row, to the horseshoe
inclusion. Its third column is then the split cokernel triangle, and
commutativity forces the third row to be the original untwisted row `T_M`.

That is impossible. The row `T_M` has Heller comparison `theta_0,M`, while a
`triangle_epsilon`-distinguished row with first kernel `M` must have comparison

```text
(Id_M+rho) theta_0,M.
```

The two differ because `rho` is nonzero and `theta_0,M` is invertible.
Therefore the selected rows and columns have no four-by-four completion.
Since `TR4` would provide one, `triangle_epsilon` is not triangulated.

## Audit of the load-bearing points

| Point | Audit result |
|---|---|
| Heller parametrization and sign | Exact match with Geiss--Keller--Oppermann's `n=3` formulation. |
| Self-injectivity and third syzygy of `Pi(A_5)` | Matches Brenner--Butler--King; the characteristic-two graph-reflection twist is correct. |
| Stable-endomorphism realization from `F_2[t]/(t^6)` | Direct dimension and generator check gives the 35-dimensional preprojective algebra; cosyzygy gives graph reflection. |
| Module `M` and its two-periodicity | Reproduced exactly in QPA. |
| Stable Hom vanishings for `M`, `A`, and `B` | Reproduced exactly in QPA. |
| `stable End(A)` and `stable End(B)` | Reproduced as `F_2[x]/(x^2)` and `F_2[x,y]/(x^2,y^2)`. |
| Relative filler | Stable-Hom exactness and the almost-vanishing map give the claimed surjectivity; the projective-factor correction lifts because `Lambda` is self-injective. |
| `TR4` implies the required completion | Exact instance of May's three-by-three lemma. |

The complete computational manifest is
[`v1-module-data.md`](../../results/pretriangulated-counterexample-paper-review/v1-module-data.md),
and the line-by-line source and proof audit is
[`2026-08-11-145830-v1-proof-audit.md`](notes/2026-08-11-145830-v1-proof-audit.md).

## Problems in the presentation

The following are real defects in v1, but not counterexamples to its theorem.

1. At TeX line 746 the same Hom-space is printed twice. The second term should
   be `Hom(M,Omega(M))`. Both ordinary Hom-spaces have dimension one and both
   stable Hom-spaces vanish.
2. The multiplication calculation for `stable End(B)` at lines 899--905 is
   asserted rather than displayed. It is correct, but this is too terse for a
   central input. The independent computation supplies the missing basis
   check.
3. The complete-horseshoe stabilization at lines 941--955 is compressed into
   two sentences. Standard comparison of complete projective-injective
   resolutions, followed by adding contractible summands, gives exactly the
   stated degreewise split periodic sequence. This should be expanded in a
   revision.
4. Line 1093 should say explicitly that `T_M` lies in
   `triangle_epsilon` **under the assumed four-by-four completion**. That is
   how the argument uses it, so there is no circularity.

## Scope of the conclusion

The theorem is presently a v1 arXiv result and should be rechecked if the
authors revise the paper. Its verified scope is the field `F_2`, right modules,
the type-`A_5` preprojective algebra, and the specifically twisted Heller
pre-triangulation.

The underlying additive category is not intrinsically nontriangulable. In
fact, `(P(Lambda),Sigma)` supports both the genuine triangulation
`triangle_0` and the non-octahedral pre-triangulation `triangle_epsilon`. The
counterexample is therefore a counterexample about the chosen class of
distinguished triangles, exactly as the axioms require.

**Final assessment: correct, with minor typographical and expositional repairs
recommended.**
