Date: 2026-08-15T12:28:27+09:00
Agent: Codex
Type: proof simplification and audit
Strand: representation-directed graded OP
Campaign: representation-directed proof simplification

# A common mesh-basis lemma removes two repeated K₀ arguments

## Outcome

The first end-to-end audit of the representation-directed proof found a
categorical argument repeated in two different forms.  Both the converse
mixed-coordinate criterion and reduced word-mesh positivity pass from exact
mesh resolutions to a basis of the split Grothendieck group and then identify
an additive function by its mesh defects.  One elementary mesh-basis lemma
now supplies both passages.

This is a genuine conceptual simplification but does not change the theorem,
its dependencies, or its evidence status.  Claim 14 remains
`proved/agent; independently reproved by agent`.

## The common lemma

Let `B` be a finite `k`-linear additive category equivalent to the category
of projective modules over a finite-dimensional algebra.  Assume
`End_B(X)=k` for every indecomposable `X`, and suppose that the mesh at every
indecomposable gives an exact sequence

```text
0 -> B(-,tau X) -> B(-,theta X) -> B(-,X) -> S_X -> 0,
```

where the first term may be zero.  Put

```text
kappa_X=[X]_sp-[theta X]_sp+[tau X]_sp.
```

Then the `kappa_X` form a basis of `K_0^sp(B)`, and

```text
[M]_sp = sum_X dim_k B(X,M) kappa_X.                       (1)
```

Consequently, every additive function `f` satisfies

```text
f(M) = sum_X dim_k B(X,M) f(kappa_X).                      (2)
```

Indeed, the Cartan homomorphism sends `kappa_X` to the simple class `[S_X]`.
The simple classes form a basis, so the mesh classes do as well.  Evaluation
at `X` is exact and `S_Y(X)` is `k` for `X=Y` and zero otherwise.  Thus the
simple-class expansion of `B(-,M)` has coefficient `dim_k B(X,M)` at
`[S_X]`; applying the inverse Cartan homomorphism proves (1), and (2) follows
by applying `f`.

## Application to mixed-coordinate effectivity

For the factor category

```text
B=(mod A)/[C_D],
```

the nonnegative mixed coordinates first produce a positive additive function
`lambda`.  The existing argument computes its factor-mesh defects as

```text
lambda(kappa_X)=1  if X is an omitted original projective,
lambda(kappa_X)=0  otherwise.
```

Iyama's theorem makes the factor category strict, hence supplies the exact
mesh resolutions in the common lemma.  Its endomorphism hypothesis holds:
`End_A(X)=k`, and the identity of a surviving indecomposable cannot factor
through `C_D`, so `End_B(X)=k`.  Formula (2) now gives directly

```text
lambda(Y)
 = sum_(P omitted original projective) dim_k B(P,Y)
 = dim_k B(Pi_D,Y).
```

This replaces the separate factor Cartan isomorphism, mesh-basis argument,
evaluation of the Hom function on meshes, and final comparison of two
functions.  Positivity of `lambda(Y)` then excludes every omitted `Y` as a
quotient exactly as before.

## Application to reduced word meshes

For an interval-alternating reduced word `Q`, inversion-root heights give a
positive right additive function.  Iyama's strictness theorem supplies exact
mesh resolutions in the word-mesh category `M_Q`.  All arrows increase word
position, so `End_(M_Q)(x)=k`.  Formula (1) is therefore exactly

```text
[x]_sp = sum_a dim_k M_Q(a,x) kappa_a^Q,
```

which proves nonnegativity of the inverse mesh coefficients.  The former
second Cartan-basis calculation is unnecessary.

## Dependency audit

The complete live proof currently has the following load-bearing chain.

```text
directed functor calculus
  -> mixed-coordinate closure criterion
  -> terminal-rotation two-orbit geometry
  -> AR word dictionary and coordinate recurrence
  -> segment splitting and reduced word-mesh positivity
  -> Armstrong suffix recognition and first cancellation
  -> quotient classification
  -> duality, Bruhat inversion, and the common rank polynomial.
```

The coordinate recurrence, row transport, standard Coxeter inputs, and final
assembly are already short.  The remaining credible simplification targets
are:

1. combine the three parts of the AR word dictionary through the single
   fixed-offset two-label picture;
2. test whether terminal rotation shortens the segment-window and separated-
   edge arguments without hiding the necessary split-label folding; and
3. replace the operator telescope in first cancellation by a direct
   discrepancy induction, provided the output reset and old-label folding
   terms remain explicit.

The segment labels cannot simply be discarded: gaps in one old translation
orbit create distinct mesh labels, and after non-arrow edges are deleted the
map back to the old Coxeter graph need not be a Coxeter-group homomorphism.
Likewise, selected principal positivity alone cannot replace first
cancellation; the recorded `{3,8}` example has a negative omitted row which
the selected principal inverse does not see.

## Source changes and verification

- `paper/op_conjecture/directed-technical.tex` now states the common
  mesh-basis lemma and invokes it in the two applications above.
- `representation-directed-graded-op-categorical-proof.tex` now uses the
  terminal-rotation proof of the two-orbit geometry instead of the former
  height and endpoint calculation.
- Two `pdflatex` passes compiled the live manuscript to 58 pages with all
  references and citations resolved.  Its only layout warning remains the
  inherited underfull keyword line.
- Two `pdflatex` passes compiled the standalone proof to 26 pages, down from
  28.  Its existing small overfull boxes are unchanged in location and no
  references or citations are unresolved.
- `git diff --check` passes.

## Canonical implications

- Add this note to the evidence for `op-invariance:14`.
- Keep claim 14 and its dependencies unchanged in status and scope.
- Treat the common mesh-basis formula as the preferred explanation of both
  strict-category calculations.
- Continue the approved simplification campaign with the word dictionary,
  segment splitting, and first-cancellation proof.
