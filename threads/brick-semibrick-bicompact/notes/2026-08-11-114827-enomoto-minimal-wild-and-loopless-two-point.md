# Enomoto for minimal-wild and loopless two-point algebras

Date: 2026-08-11T11:48:27+09:00

Agent: codex

Status: proved/agent

## Statement

Over an algebraically closed field, Enomoto's infinite-semibrick conjecture
holds for each of the following classes.

1. Every connected two-point algebra whose Gabriel quiver has no loops.
2. Every minimal wild two-point algebra in Han's complete Table W.
3. Every tame two-point model algebra in Han--Wang's Table T.

In every brick-infinite case in these three statements, the algebra has a
quotient which is either the Kronecker algebra or the representation-infinite
gentle algebra `Lambda_5` from Wang's Table Lambda.

## Proof

### Loopless two-point algebras

Wang proves that a connected loopless two-point algebra is tau-tilting finite
if and only if it is representation-finite. More importantly for the present
purpose, the proof observes that a loopless two-point quiver with no multiple
arrows supports only representation-finite finite-dimensional algebras.
Therefore a brick-infinite loopless two-point algebra must have multiple
arrows. Killing all other arrows and all paths of length at least two gives a
Kronecker quotient. The standard dimension-`(1,1)` affine-line semibrick of
the Kronecker algebra inflates to the original algebra.

The proposition and this argument occur in arXiv:1902.03737v5, source lines
1512--1519.

### Minimal wild algebras

Wang's Theorem `table-W` determines tau-tilting finiteness for the complete
Han list: precisely `W_1,W_2,W_3,W_5` are tau-tilting infinite; all other
entries are tau-tilting finite (source lines 80--104). In the proof, Wang
records that each of those four infinite entries has the Kronecker algebra
`Lambda_2` as a quotient (line 1324).

Thus a Table-W algebra is either brick-finite, making Enomoto's implication
vacuous, or has an inflated Kronecker semibrick.

### The tame Table-T models

Theorem `table-T` says that precisely `T_1,T_3,T_17` are tau-tilting infinite
among the Table-T models (source lines 108--114). Wang's proof identifies a
Kronecker quotient of `T_1` and a `Lambda_5` quotient of each of `T_3,T_17`
(line 1399). The algebra `Lambda_5` is representation-infinite gentle
(source lines 765--770), so claim 6 gives it an infinite semibrick. Again,
the remaining Table-T entries are brick-finite.

Full faithfulness of inflation along quotient maps completes all cases.

## Boundary

The Table-T assertion concerns the listed degeneration models themselves. It
does not extend automatically to every tame two-point algebra degenerating
to one of them: Wang explicitly notes that the relation between tau-tilting
finiteness and degeneration remains open (source line 106). No such transfer
is used here.

## Canonical implications

- A minimal Enomoto counterexample with two simple modules must have at least
  one loop and cannot itself be a minimal wild algebra.
- All brick-infinite entries of the complete minimal-wild two-point list have
  infinite semibricks inherited from a Kronecker quotient.
- All tau-tilting-infinite Han--Wang tame model entries have infinite
  semibricks inherited from a Kronecker or gentle quotient.

## References

- Qi Wang, *tau-tilting finiteness of two-point algebras I*,
  arXiv:1902.03737v5. Theorem `table-W` at source lines 80--104, the
  minimal-wild quotient observation at line 1324, Theorem `table-T` at lines
  108--114, its quotient observation at line 1399, and the loopless
  proposition at lines 1512--1519.
