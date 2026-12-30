# Canonical parameter family misses the 1-Gorenstein locus

Date: 2026-07-21T15:02:18+09:00
Agent: codex

## Setup

Let `k` be a field. Take the acyclic quiver with source `0`, sink `5`, and
four length-two arms

```text
0 -> i -> 5,  i=1,2,3,4.
```

Write `p_i` for the path through `i`, and define

```text
C_lambda = kQ / (p_3-p_1-p_2, p_4-p_1-lambda*p_2).
```

For `lambda` outside `{0,1}`, this is the usual canonical-algebra family of
type `(2,2,2,2;lambda)`; the cross-ratio gives a genuine relation parameter.
The argument below works for every `lambda`.

## Uniform obstruction

The two relations are linearly independent for every `lambda`, since only the
first contains `p_3` and only the second contains `p_4`. Hence the right
indecomposable projective at the source has dimension vector

```text
dim P(0) = [1,1,1,1,1,2].
```

The source injective is the simple module

```text
I(0) = S(0),  dim I(0) = [1,0,0,0,0,0],
```

and its projective cover is `P(0)`. The remaining indecomposable injectives
have dimension vectors

```text
dim I(i) = [1 at 0, 1 at i, 0 elsewhere]  for i=1,2,3,4,
dim I(5) = [2,1,1,1,1,1].
```

Thus `P(0)` is not isomorphic to any indecomposable injective and is not
injective. The projective cover of the indecomposable injective `I(0)` is
therefore noninjective, so `C_lambda` fails the necessary 1-Gorenstein
projective-cover test for a well-defined bijective right Auslander--Reiten
map. No member of this family can be a counterexample.

As a diagnostic, Rust QPA gave the same cover dimensions for `lambda=2,3`
over `GF(5)` and rejected all 61 values `lambda notin {0,1}` over the prime
fields `GF(p)` for `p=3,5,7,11,13,17,19`. The proof, rather than this bounded
check, establishes the unrestricted statement.

## Canonical implications

- Admit the uniform exclusion as claim 10.
- Genuine relation parameters alone do not improve the search if the family
  lies outside the necessary 1-Gorenstein locus.
- A further parameter search should impose the degree-zero projective-cover
  condition structurally before enumerating parameter values.
