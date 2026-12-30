# Two-simple shell interaction

Date: 2026-07-14

## Command

```text
uv run python experiments/op-invariance/two_simple_shell_interaction.py
```

## Conventions and scope

- Finite-dimensional right modules; exact Horn controls run over `GF(2)`.
- Quotient closure is `Fac(add C)`, including quotients of finite direct sums.
- For a fixed killed pair `R` and factor subcategory `D`, all prefix walls are
  compared in the common quotient `(mod A)/[R union D]`.
- The grading is the number of surviving factor indecomposables kept in `D`.
- Every two-simple packet was checked in hereditary `A3` line and fork,
  radical-square-zero `A3`, equioriented and mixed hereditary `A4`, and
  outward hereditary `D4`.  Every old-wall fiber was independently matched
  to the exact FAC Horn family.

## Outcome

Naively summing unrestricted one-simple corrections is already invalid in
hereditary `A2`.  For the AR sequence

```text
0 -> S -> P -> T -> 0
```

killing `S` alone has correction `q`, whereas killing `T` first has
correction zero.  Killing the final packet `S plus T` leaves the one-object
factor `add P`, whose old and full walls agree and whose correction is zero.
The first-stage shell `tau^-S=T` has been killed and must be retracted.

The corrected sequential state fixes the final packet `R`.  At a prefix
`R_i`, lift `D` to the `R_i`-factor by adjoining the not-yet-killed simples,
then test it against the prefix full projective wall.  Equivalently, push all
prefix walls into the common final quotient.  If the resulting families are
`F0,F1,F2,F12`, their indicator functions satisfy the exact cocycle

```text
(F1-F0) + (F12-F1) = (F2-F0) + (F12-F2) = F12-F0.
```

The interaction term

```text
I12 = F12-F1-F2+F0
```

measures context dependence of individual shell increments.  It is `+1` on
cooperative states requiring both shells, and `-1` on redundant states
accepted by either singleton shell but not by the old wall.

For fixed `D`, this interaction has an exact support-hypergraph description.
For each outsider `X` not detected by the old wall, put

```text
H_X(D) = {new shell Q : Hom(Q,X) is nonzero in (mod A)/[R union D]}.
```

A shell subset accepts `D` precisely when it hits every `H_X(D)`.  Thus the
multi-shell datum is a transversal Boolean function, not a sum of scalar
one-shell corrections.

The three `A3` controls have no interaction because no killed pair leaves two
new shells alive.  The first standard controls with two surviving shells are
type `A4`, and both tested orientations have a genuine cooperative term.
For the mixed orientation `1->2<-3->4`, kill simple indices `1,3`; their
shells are `8,9`.  The interaction profile is

```text
q + 4q^2 + 4q^3 + 4q^4 + 2q^5 + q^6.
```

Already `D={2}` is cooperative.  In the final quotient the old-undetected
shell-support hypergraph is

```text
H_6={8,9},  H_7={8},  H_9={9},
```

so both shells are necessary.  This gives profile-level and statewise
order-dependence of the individual increments, while the cocycle total is
order-independent.

For outward `D4`, killing any two of the three active leaf simples gives the
same interaction by arm symmetry.  For the pair `1,2`, shells `9,10`, the
interaction profile is

```text
q + 3q^2 + 6q^3 + 7q^4 + 6q^5 + 4q^6 + 2q^7 + q^8.
```

The rank-one cooperative state `D={11}` has the essential hyperedges
`H_5={10}` and `H_6={9}`.  No redundant states occur in the selected `A4`
and `D4` witnesses.  The interaction has zero coatom coefficient, as expected:
coatoms see individual surviving projective shells without multi-shell
cooperation.

## Artifacts

- Certificate: `data/op-invariance/two_simple_shell_interaction.json`
- Verifier: `experiments/op-invariance/two_simple_shell_interaction.py`
- Marked AR/Horn source: `data/op-invariance/ladder_law_full_verification_v1.json`
