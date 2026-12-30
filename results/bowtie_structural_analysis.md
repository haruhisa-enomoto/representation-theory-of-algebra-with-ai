# Bowtie Structural Analysis

This analysis explains the rank-symmetry failure in the two bowtie counterexamples by reducing the exact trace-top closure rule to a small implication model.

For a simple-top indecomposable target `N`, any nonzero trace-top image already spans `top N`, so the closure rule is a singleton implication `M => N`.
The only nonsimple-top target has a 2-dimensional top. It is forced exactly when traces from two line classes are both present.

## Common Abstract Model

For both bowtie examples, after relabeling, the closure system splits into two independent components.

Component A has 7 elements with singleton implications

```text
u => x => a
v => y => b
t => a
t => b
```

and one nonlinear implication

```text
{x, y} => t
```

Component B has 4 elements with singleton implications

```text
r => p => c
r => q => c
```

Thus the total rank polynomial is the product of the two component rank polynomials.

## Component Polynomials

| component nodes in first case | closed sets | rank polynomial | singleton-only rank polynomial | forbidden rank polynomial |
|---|---:|---|---|---|
| `[1, 2, 4, 6, 8, 9, 10]` | 21 | `[1, 2, 3, 5, 4, 3, 2, 1]` | `[1, 2, 3, 5, 5, 5, 3, 1]` | `[0, 0, 0, 0, 1, 2, 1, 0]` |
| `[3, 5, 7, 11]` | 6 | `[1, 1, 2, 1, 1]` | `[1, 1, 2, 1, 1]` | `[0, 0, 0, 0, 0]` |

The asymmetry is created in Component A. Before the nonlinear trace-top implication, Component A has `25` singleton-implication ideals with rank polynomial

```text
[1, 2, 3, 5, 5, 5, 3, 1]
```

The implication `{x, y} => t` removes exactly the singleton-implication ideals containing `x` and `y` but not `t`, with rank polynomial

```text
[0, 0, 0, 0, 1, 2, 1, 0]
```

So Component A contributes

```text
[1, 2, 3, 5, 4, 3, 2, 1]
```

and this non-palindromic component is responsible for the global failure.

Multiplying the two component polynomials gives

```text
[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]
```

i.e.

```text
1 + 3q + 7q^2 + 13q^3 + 18q^4 + 22q^5 + 21q^6 + 18q^7 + 12q^8 + 7q^9 + 3q^10 + q^11
```

This polynomial is not palindromic: the middle ranks have sizes `22` and `21`, and ranks 3 and 8 have sizes `13` and `12`.
Therefore these lattices are not Peck for the elementary reason that rank symmetry fails.

## Case Details

### bowtie_cycle_rank_fail

#### Indecomposables

| index | dimension vector | top vector |
|---:|---|---|
| 1 | `[0, 0, 1]` | `[0, 0, 1]` |
| 2 | `[0, 1, 0]` | `[0, 1, 0]` |
| 3 | `[1, 0, 0]` | `[1, 0, 0]` |
| 4 | `[1, 0, 1]` | `[0, 0, 1]` |
| 5 | `[1, 0, 1]` | `[1, 0, 0]` |
| 6 | `[1, 1, 0]` | `[0, 1, 0]` |
| 7 | `[1, 1, 0]` | `[1, 0, 0]` |
| 8 | `[1, 1, 1]` | `[0, 0, 1]` |
| 9 | `[1, 1, 1]` | `[0, 1, 0]` |
| 10 | `[1, 1, 1]` | `[0, 1, 1]` |
| 11 | `[1, 1, 1]` | `[1, 0, 0]` |

#### Singleton Implications

These are the transitive-reduction implications `source => target` coming from simple-top targets.

| source | target |
|---:|---:|
| 4 | 1 |
| 5 | 3 |
| 6 | 2 |
| 7 | 3 |
| 8 | 4 |
| 9 | 6 |
| 10 | 1 |
| 10 | 2 |
| 11 | 5 |
| 11 | 7 |

#### Nonlinear Trace-Top Implication

| antecedent | consequent | line source groups |
|---|---:|---|
| `[4, 6]` | 10 | `{'3': [6, 9], '5': [4, 8]}` |

### bowtie_cross_rank_fail

#### Indecomposables

| index | dimension vector | top vector |
|---:|---|---|
| 1 | `[0, 0, 1]` | `[0, 0, 1]` |
| 2 | `[0, 1, 0]` | `[0, 1, 0]` |
| 3 | `[1, 0, 0]` | `[1, 0, 0]` |
| 4 | `[1, 0, 1]` | `[0, 0, 1]` |
| 5 | `[1, 0, 1]` | `[1, 0, 0]` |
| 6 | `[1, 0, 2]` | `[0, 0, 1]` |
| 7 | `[1, 1, 0]` | `[0, 1, 0]` |
| 8 | `[1, 1, 0]` | `[1, 0, 0]` |
| 9 | `[1, 1, 1]` | `[0, 1, 1]` |
| 10 | `[1, 1, 1]` | `[1, 0, 0]` |
| 11 | `[1, 2, 0]` | `[0, 1, 0]` |

#### Singleton Implications

These are the transitive-reduction implications `source => target` coming from simple-top targets.

| source | target |
|---:|---:|
| 4 | 1 |
| 5 | 3 |
| 6 | 4 |
| 7 | 2 |
| 8 | 3 |
| 9 | 1 |
| 9 | 2 |
| 10 | 5 |
| 10 | 8 |
| 11 | 7 |

#### Nonlinear Trace-Top Implication

| antecedent | consequent | line source groups |
|---|---:|---|
| `[4, 7]` | 9 | `{'3': [7, 11], '5': [4, 6]}` |


## Verification

For each case, the script verifies that:

- the implication model reproduces exactly all stored closed sets;
- the product of component polynomials reproduces exactly the stored rank polynomial.
