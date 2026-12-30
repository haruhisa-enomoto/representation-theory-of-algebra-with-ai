Date: 2026-07-14T22:02:26+09:00
Agent: codex
Type: proof
Strand: marked-ideal-factors
Campaign: semisimple-shell-interaction
Related strands: cotilting-factors, factor-tau-ladders

# Shell charge: full-wall cardinality and family-equality addendum

This adds two consequences to
`2026-07-14-220043-codex-semisimple-coatom-shell-charge-theorem.md`.

## 1. Equality of the full projective and injective walls

Use the general two-sided closed notation from that note.  Thus `R` is both
submodule- and quotient-closed, `s=|ind R|`, `p_R` and `i_R` count the
indecomposable projectives and injectives lying in `R`, and

```text
e_R = |{X in ind R : X is nonprojective and tau X is in R}|.
```

Let `t` be the number of simple `A`-modules, equivalently the number of
indecomposable projectives and also of indecomposable injectives in `mod A`.
The old projective and injective walls surviving in the factor have sizes

```text
t-p_R,                 t-i_R,
```

respectively.  The new-shell theorem gives

```text
|Pnew(R)| = s-i_R-e_R,
|Inew(R)| = s-p_R-e_R.
```

The old/new unions are disjoint, so

```text
|ind P(E_R)|
  = (t-p_R)+(s-i_R-e_R)
  = t+s-p_R-i_R-e_R,

|ind I(E_R)|
  = (t-i_R)+(s-p_R-e_R)
  = t+s-p_R-i_R-e_R.                         (1.1)
```

Thus the full projective and injective walls always have the same number of
indecomposable isoclasses, although the old walls and the new shells can
have different cardinalities separately.  In the semisimple case,
`s=r`, and `p_R,i_R` are exactly the numbers of killed projective and
injective simple isoclasses.

Equation (1.1) is another form of the shell-charge identity:

```text
|Pnew(R)|-|Inew(R)| = p_R-i_R.
```

The mismatch in the surviving old walls is the opposite number, so the full
walls balance exactly.

## 2. Equality of the entire ambient and relative families

The shell criterion controls more than the coatom coefficient.  For the
canonical marked factor one has

```text
Qamb = Dfl = RR    as families   iff   Pnew(R) is empty,
Samb = Infl = LR   as families   iff   Inew(R) is empty.       (2.1)
```

For the forward direction, if `Pnew(R)` is nonempty, choose
`Q=tau^-Y` representing a genuine new projective and exclude `pi Q` while
retaining every other indecomposable of `E_R`.  This coatom is
deflation-closed, hence right rejective, because `pi Q` is exact-projective.
Its ambient lift omits the nonprojective module `Q`, so a projective cover of
`Q` proves that the lift is not quotient-closed.  Thus the ambient inclusion
is strict.  The injective argument is dual.

Conversely, if `Pnew(R)` is empty, then the full exact-projective wall and
the marked old projective wall coincide:

```text
add pi(A,tau^-R) = add pi A.
```

The marked radical-layer/projective-visibility criteria for relative
deflation closure and ambient quotient closure are therefore the same test
on every further ideal factor `E_R/[D]`.  Hence `Qamb=Dfl`; the established
`0`-kernel theorem gives `Dfl=RR`.  The injective statement follows from
the coincident old/full injective walls and the `0`-cokernel theorem.

In particular, equality of the rank-`m-1` coatom sets, vanishing of the top
correction coefficient, absence of the genuine shell, and equality of the
entire corresponding families are all equivalent.  This remains true with
internal `tau` cycles or loops: those translates vanish in the factor and
are not genuine shell objects.

## Proposed ledger changes

- Add the balanced full-wall cardinality formula (1.1) to the semisimple
  shell-charge package.
- Strengthen the coatom statement to the family-equality criterion (2.1):
  ambient and relative/exact-rejective families coincide exactly when the
  corresponding genuine shell is empty.
