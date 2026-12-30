# Opposite-Algebra Reversal Test For Fable

Date: 2026-06-13

This report tests Fable's proposed reversal relation

```text
R_{A^op}(q) = q^N R_A(q^-1),   N = #ind(A),
```

equivalently, the coefficient list for `A^op` should be the reverse of the coefficient list for `A`.

Conventions:

- Right modules.
- Paths compose left-to-right.
- Closure is `cl(X)=ind Fac(add X)`, computed from trace-top reaches.
- The opposite config is built by reversing every arrow and reversing every monomial relation path.

## Executive Summary

Primary requested cases:

- `B`: arrow plus square-zero loop.
- `C`: loop-exit radical-cube algebra.
- `bowtie_cycle`: the old non-palindromic bowtie counterexample.

Extra robustness case:

- `bowtie_cross`: the sibling bowtie non-palindromic variant from the same old census.

The result is mixed, and the bowtie case is decisive:

- `B` and `C` satisfy the reversal prediction, but this is a weak test because both rank polynomials are already palindromic.
- The old non-palindromic bowtie fails the reversal prediction. Its opposite algebra has the same rank polynomial, not the reversed one.
- The sibling bowtie variant gives the same failure.

Thus the proposed reversal conjecture is false as stated for quotient-closed subcategories.

## Summary Table

| case | #ind A | R_A(q) | #ind A^op | R_Aop(q) | predicted reverse | reversal holds |
|---|---:|---|---:|---|---|---|
| `B` | 7 | `[1, 2, 3, 4, 4, 3, 2, 1]` | 7 | `[1, 2, 3, 4, 4, 3, 2, 1]` | `[1, 2, 3, 4, 4, 3, 2, 1]` | yes |
| `C` | 14 | `[1, 2, 3, 5, 7, 8, 9, 10, 9, 8, 7, 5, 3, 2, 1]` | 14 | `[1, 2, 3, 5, 7, 8, 9, 10, 9, 8, 7, 5, 3, 2, 1]` | `[1, 2, 3, 5, 7, 8, 9, 10, 9, 8, 7, 5, 3, 2, 1]` | yes |
| `bowtie_cycle` | 11 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | 11 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `[1, 3, 7, 12, 18, 21, 22, 18, 13, 7, 3, 1]` | no |
| `bowtie_cross` | 11 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | 11 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `[1, 3, 7, 12, 18, 21, 22, 18, 13, 7, 3, 1]` | no |

## Interpretation

- `B` is machine-verified again: 20 closed sets and rank polynomial `[1,2,3,4,4,3,2,1]`.
- `C` remains the log-concavity counterexample: `[1,2,3,5,7,8,9,10,9,8,7,5,3,2,1]`, symmetric and unimodal but not log-concave.
- The old bowtie example is the nontrivial test and it refutes the reversal conjecture: `R_A` is non-palindromic, but `R_Aop=R_A`, not the reversed polynomial.
- The sibling bowtie variant gives the same failure.
- In both bowtie cases, the opposite quiver with reversed relations is isomorphic to the original after swapping the two arrows on each arm. A self-opposite algebra with a non-palindromic rank polynomial cannot satisfy `R_Aop(q)=q^N R_A(q^-1)`.

## Case Details

## B

arrow plus square-zero loop

- Base quiver: `1->2:a,2->2:x`.
- Base relations: `KQ.x * KQ.x`.
- Opposite quiver: `2->1:a,2->2:x`.
- Opposite relations: `KQ.x * KQ.x`.
- Base closed sets: `20`.
- Opposite closed sets: `20`.
- Reversal prediction holds: `True`.
- Base rank symmetric/unimodal/log-concave: `True` / `True` / `True`.
- Opposite rank symmetric/unimodal/log-concave: `True` / `True` / `True`.
- Base Sperner/strong-Sperner/Peck: `True` / `True` / `True`.
- Opposite Sperner/strong-Sperner/Peck: `True` / `True` / `True`.

## C

loop-exit radical-cube algebra

- Base quiver: `1->1:eps,1->2:mu`.
- Base relations: `KQ.eps * KQ.eps * KQ.eps,KQ.eps * KQ.eps * KQ.mu`.
- Opposite quiver: `1->1:eps,2->1:mu`.
- Opposite relations: `KQ.eps * KQ.eps * KQ.eps,KQ.mu * KQ.eps * KQ.eps`.
- Base closed sets: `80`.
- Opposite closed sets: `80`.
- Reversal prediction holds: `True`.
- Base rank symmetric/unimodal/log-concave: `True` / `True` / `False`.
- Opposite rank symmetric/unimodal/log-concave: `True` / `True` / `False`.
- Base Sperner/strong-Sperner/Peck: `True` / `True` / `True`.
- Opposite Sperner/strong-Sperner/Peck: `True` / `True` / `True`.

## bowtie_cycle

old non-palindromic bowtie counterexample

- Base quiver: `1->2:a1,1->3:a2,2->1:a3,3->1:a4`.
- Base relations: `KQ.a1 * KQ.a3,KQ.a2 * KQ.a4,KQ.a3 * KQ.a1,KQ.a4 * KQ.a2`.
- Opposite quiver: `2->1:a1,3->1:a2,1->2:a3,1->3:a4`.
- Opposite relations: `KQ.a3 * KQ.a1,KQ.a4 * KQ.a2,KQ.a1 * KQ.a3,KQ.a2 * KQ.a4`.
- Base closed sets: `126`.
- Opposite closed sets: `126`.
- Reversal prediction holds: `False`.
- Base rank symmetric/unimodal/log-concave: `False` / `True` / `True`.
- Opposite rank symmetric/unimodal/log-concave: `False` / `True` / `True`.
- Base Sperner/strong-Sperner/Peck: `True` / `None` / `False`.
- Opposite Sperner/strong-Sperner/Peck: `True` / `None` / `False`.

## bowtie_cross

sibling non-palindromic bowtie variant

- Base quiver: `1->2:a1,1->3:a2,2->1:a3,3->1:a4`.
- Base relations: `KQ.a1 * KQ.a3,KQ.a2 * KQ.a4,KQ.a3 * KQ.a2,KQ.a4 * KQ.a1`.
- Opposite quiver: `2->1:a1,3->1:a2,1->2:a3,1->3:a4`.
- Opposite relations: `KQ.a3 * KQ.a1,KQ.a4 * KQ.a2,KQ.a2 * KQ.a3,KQ.a1 * KQ.a4`.
- Base closed sets: `126`.
- Opposite closed sets: `126`.
- Reversal prediction holds: `False`.
- Base rank symmetric/unimodal/log-concave: `False` / `True` / `True`.
- Opposite rank symmetric/unimodal/log-concave: `False` / `True` / `True`.
- Base Sperner/strong-Sperner/Peck: `True` / `None` / `False`.
- Opposite Sperner/strong-Sperner/Peck: `True` / `None` / `False`.


## Message To Fable

> I ran the proposed opposite-algebra reversal test on `B`, `C`, and the old non-palindromic bowtie counterexample, with a sibling bowtie variant as an extra check. `B` and `C` pass, but only weakly because their rank polynomials are already palindromic. The decisive test is the bowtie: `R_A=[1,3,7,13,18,22,21,18,12,7,3,1]`, and the exact computation gives `R_Aop=[1,3,7,13,18,22,21,18,12,7,3,1]`, whereas the reversal prediction would require `[1,3,7,12,18,21,22,18,13,7,3,1]`. So the reversal conjecture is false as stated. The likely structural reason is that the bowtie is self-opposite up to arrow relabeling, while its rank polynomial is not palindromic. `C` remains the rank-symmetric unimodal Peck but non-log-concave example.
