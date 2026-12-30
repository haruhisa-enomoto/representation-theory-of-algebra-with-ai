Date: 2026-07-15T10:26:55+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: signed-morse-matching, translation-quiver-realizability

# Source-toggle proof repair and the two-shore acyclic minus-one theorem

## 0. Outcome

The source-projective toggle theorem in
`2026-07-15-101603-codex-source-projective-toggle-forces-acyclic-terminal-kappa-vanishing.md`
is correct, but one sentence in its death-ladder argument is not sufficient:
an incoming summand can be canceled by the positive-part recurrence, so its
mere presence does not prove that the ladder has already hit the wall.  The
projection argument in Section 1 below repairs the proof without changing the
statement.

Exact translation incidence also transports the nonempty-mesh hypothesis to
the reversed translation quiver.  The repaired toggle theorem therefore
kills the terminal wall charge on both shores.  Combining this with the
established wall-free termwise reversal theorem proves the following scalar
OP theorem.

> **Two-shore acyclic minus-one theorem.**  Let `Gamma` be a nonempty finite
> acyclic loop-free exact translation-incidence quiver, and suppose every
> `x in dom(tau)` has a nonempty incoming middle.  Then
>
> ```text
> LP_Gamma(-1)=LP_(Gamma^op)(-1).                           (0.1)
> ```
>
> Both terminal wall charges vanish separately.  In particular, forward full
> coverage alone implies (0.1), as does the existence of a strictly positive
> right additive function.

Thus reverse full coverage is not an additional hypothesis for the dual
shore in the exact-incidence tier.  Exact incidence itself transfers the
needed nonempty-mesh condition.  This proves scalar OP at `q=-1` for the whole
finite acyclic exact forward-covered tier, hence for the acyclic A0--A4 and
A5-positive tiers.  It does not prove weak OP or graded OP.  The terminal
minus-one problem remains open only for cyclic translation quivers.

The empty quiver satisfies (0.1) trivially and is excluded only to use the
standard nonempty terminal formula without a separate convention.

## 1. Projection repair for death-ladder invariance

Fix a graph source `p` and write

```text
D=C-{p},                 D_tilde=D union {p}.
```

Let

```text
pi: Z^(D_tilde) -> Z^D
```

delete the `p` coordinate.  Denote the retained-middle and translate
operators for the two packets by `theta_D, tau_D` and
`theta_tilde, tau_tilde`.

The projection intertwines the middle operators:

```text
pi theta_tilde = theta_D pi.                              (1.1)
```

Indeed, `p` has no incoming arrows, so the `e_p` input contributes nothing.
The only extra incoming-middle summands caused by adjoining `p` come from
arrows `p->x`, and those summands lie in the deleted `p` output coordinate.

It also intertwines the retained translate operators:

```text
pi tau_tilde = tau_D pi.                                  (1.2)
```

For a tau-defined `x`, adjoining `p` cannot change whether the retained
incoming middle of `x` is empty: an arrow `p->x` would make `x` projective by
the source-target lemma.  If `tau x=p`, the enlarged packet has one extra
translate subtraction, but it lies entirely in the deleted `p` coordinate.
All other translate coordinates agree.  Coordinatewise positive part
commutes with `pi`.

Starting from any nonprojective `x in D`, equations (1.1)--(1.2) inductively
show that the projections of the two complete positive-part ladder
recurrences agree at every step.  It remains only to rule out an earlier hit
at the new wall coordinate `p`.  Translate subtraction can never create a
positive coordinate.  A positive `p` coordinate from a middle step would
require a positive current coordinate at some `q` with `p->q`; the
source-target lemma makes `q` projective.  The ladder has therefore already
hit the retained non-`p` wall at the preceding step.  Consequently a ladder
reaches a projective on one side exactly when it does on the other, and

```text
Dead(D)=Dead(D_tilde).                                    (1.3)
```

This replaces the insufficient incoming-summand sentence in Section 3 of the
parent note.  The rest of that proof is unchanged.  In particular, deleting
`p` preserves wall nonemptiness because terminality forces an internal arrow
`p->q`, and `q` is a second projective.  The arbitrary-order matching claim is
also unchanged: at every earlier projective coordinate, the valid matched
endpoint set is `p`-stable because toggles commute and the `p` toggle preserves
terminality and sink parity.  Hence the residual remains `p`-stable until the
`p` stage, where it is exhausted.

An independent adversarial audit confirmed (1.1)--(1.3), the second-projective
argument, and the arbitrary-order residual argument.

## 2. Exact incidence transports nonempty meshes under reversal

Let `Gamma^op` have reversed arrows and translation

```text
tau^op(tau x)=x.
```

Every vertex in `dom(tau^op)` is uniquely of the form `y=tau x`.  For every
vertex `z`, exact incidence gives the multiplicity identity

```text
mult_(Gamma^op)(z->y)
 =mult_Gamma(y->z)
 =mult_Gamma(z->x)
 =mult_(Gamma^op)(x->z).                                  (2.1)
```

The first and last equalities reverse arrows, and the middle equality is
exact incidence at `x`.  Equation (2.1) proves both that `Gamma^op` again has
exact translation incidence and that, as multisets,

```text
In_(Gamma^op)(tau x)=Out_Gamma(tau x)=In_Gamma(x).        (2.2)
```

Thus a nonempty incoming middle at every tau-defined vertex of `Gamma`
implies the same condition for `Gamma^op`.  Acyclicity and loop-freeness are
also preserved by reversing all arrows.  The source-projective toggle theorem
therefore applies independently to both shores and yields

```text
chi_wall(Gamma)=0=chi_wall(Gamma^op).                      (2.3)
```

This also corrects the overly restrictive suggestion that forward and reverse
coverage are both needed absent positivity.  Forward coverage gives nonempty
meshes on `Gamma`; equation (2.2), not a separate reverse-coverage axiom,
supplies them on `Gamma^op`.

## 3. Scalar minus-one conclusion

For a nonempty `n`-vertex translation quiver, the corrected kept-size
terminal formula is

```text
LP_Gamma(-1)
 =(-1)^n sum_({C: zone(C)=V}) mu(C)(-1)^|C|.              (3.1)
```

The established wall-free theorem pairs every wall-free full-zone term under

```text
C -> tau C
```

and preserves `mu`, packet size, and zone size.  The remaining summand is the
terminal wall charge.  Equation (2.3) makes that charge zero on each shore.
Finally, reversal preserves `n`, so the kept/deleted grading factor `(-1)^n`
in (3.1) is common to the two sides.  This proves (0.1).

Positive right additivity implies the nonempty-mesh hypothesis through

```text
sum_(y->x) h(y)=h(x)+h(tau x)>0.
```

Forward full coverage implies it because an empty first middle makes the
full-packet ladder die immediately.  These implications require no binary
arrow hypothesis, reverse coverage, no-transitive-triangle condition, or
CBHR assumption.

## 4. Status

- `proved/agent`, independently reproved: the repaired projection proof of
  source-toggle death-ladder invariance, including the `tau x=p` case.
- `proved/agent`, independently reproved: exact incidence transports nonempty
  meshes to the reversed quiver.
- `proved/agent`, independently reproved: scalar OP at `q=-1` for every finite
  acyclic exact nonempty-mesh translation quiver, hence for the acyclic
  forward-covered and positive-additive tiers.
- `open`: cyclic terminal wall-charge balance, scalar OP at `q=-1` in the
  cyclic tier, weak OP, and graded OP.

No new computation is needed.  The parent theorem's targeted regression
certificate remains

```text
experiments/op-invariance/terminal_source_projective_toggle.py
data/op-invariance/terminal_source_projective_toggle.json
results/op-invariance/terminal_source_projective_toggle.md.
```

## Proposed ledger changes

- Record the projection argument as the canonical proof of source-toggle
  death-ladder invariance, superseding only the insufficient sentence in the
  parent note while retaining its theorem.
- Upgrade the acyclic nonempty-mesh terminal package to a scalar theorem:
  both wall charges vanish and
  `LP_Gamma(-1)=LP_(Gamma^op)(-1)` at `proved/agent`, independently reproved by
  codex on 2026-07-15.
- Record that forward full coverage alone transfers through exact incidence
  to the hypothesis needed on both shores; reverse full coverage is not
  separately required.  The same conclusion holds in the positive-additive
  tier.
- Restrict the live terminal wall-charge and scalar `q=-1` problem to cyclic
  translation quivers.  Keep weak OP and graded OP open.
