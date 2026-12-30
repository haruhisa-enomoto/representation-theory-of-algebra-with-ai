# JHP forces elementary relative-simple transitions

Date: 2026-08-20T09:20:41+09:00
Agent: Codex (GPT-5)

## Status and purpose

Status: proved/agent for the proposition below.  Gorsky--Williams Conjecture
3.26 remains open.

Let `Lambda` be an Artin algebra.  For a torsion class `T`, write `S(T)` for
the set of isomorphism classes of relative simple objects.  If `T` is
functorially finite, write `p(T)` for the number of indecomposable relative
projectives.  Gorsky and Williams recall the brick labelling of covers and the
identification of relative projectives with the summands of the corresponding
support tau-tilting module in arXiv:2301.08681v3, source
`2023-04-25.tex`, lines 371--391 and 432--475.  Enomoto's JHP criterion is
arXiv:1908.05446v3, source `arxiv-source.tex`, lines 1392--1400.

The proposition gives the exact change in relative simples along a cover when
the two torsion classes satisfy JHP.  It also corrects a false exploratory
diagnostic: relative simples are not counted by lower Hasse covers.

## Proposition

Let

```text
T  --B-->  U
```

be a cover of functorially finite torsion classes, labelled by the brick `B`,
with `T` strictly containing `U`.  Then

```text
S(T) \ {B}  is a subset of  S(U).
```

If both `T` and `U` satisfy JHP, exactly one of the following occurs:

1. `p(U)=p(T)-1` and `S(U)=S(T)\{B}`;
2. `p(U)=p(T)` and there is a unique brick `C` not in `S(T)` such that
   `S(U)=(S(T)\{B}) union {C}`.

Consequently, along a maximal green sequence all old relative simples other
than the current brick label persist.  A step either deletes the label and
introduces nothing, or replaces it by one new relative simple.  Every brick
label is present as a relative simple from the step at which it first appears
until the step which carries that label.

## Proof

The cover-labelling theorem gives

```text
T intersect U^perp = Filt(B),
```

and `B` is a relative simple of `T`.  In particular `B` does not belong to
`U`.

Take `S` in `S(T)` with `S` not isomorphic to `B`.  Suppose first that `S`
does not belong to `U`.  Let `t_U(S)` be the maximal `U`-submodule of `S`.
Because `U` is contained in `T`, a nonzero proper `t_U(S)` would be a nonzero
proper `T`-submodule of the relative simple `S`.  Hence `t_U(S)=0`.  The image
of every map from an object of `U` to `S` is again an object of `U`, so it is
contained in `t_U(S)`.  Thus `S` belongs to `U^perp`, and therefore
`S` belongs to `Filt(B)`.

If a `B`-filtration of `S` had more than one factor, its penultimate term
would be a nonzero proper submodule belonging to `Filt(B)`, hence to `T`.
Relative simplicity of `S` rules this out.  Thus `S` is isomorphic to `B`, a
contradiction.  We have proved that `S` belongs to `U`.  Any nonzero proper
`U`-submodule of `S` would also be a nonzero proper `T`-submodule, so `S` is a
relative simple of `U`.  This proves
`S(T)\{B} subset S(U)`.

After Morita reduction, let `M_T` and `M_U` be the basic support tau-tilting
modules corresponding to `T` and `U`.  A cover is a mutation of support
tau-tilting pairs, so the numbers of module summands differ by at most one.
Since `U` is contained in `T`, its support cannot be larger.  Hence

```text
p(U)=|M_U| is either p(T)=|M_T| or p(T)-1.
```

By Enomoto's criterion, JHP gives `|S(T)|=p(T)` and `|S(U)|=p(U)`.  The
already proved inclusion, together with the disappearance of `B`, now gives

```text
|S(U) \ S(T)| = p(U)-p(T)+1,
```

which is respectively zero or one in the two cases.  This proves the stated
dichotomy.

For the maximal-green-sequence consequence, apply the proposition at every
cover.  A label is absent below its own cover, while every other old relative
simple persists.  Gorsky--Williams' relative-simple/brick-label theorem says
that every label occurs as a relative simple at some vertex of the chain, so
its occurrences form precisely one interval ending at its labelled step.
QED.

## Remaining obstruction

The proposition turns a JHP maximal green sequence into a finite
delete-or-replace process on relative simples.  It does not by itself prove
that two processes with the same total brick set differ only by commuting
steps: a relative simple can persist while not yet label a functorially finite
lower cover.  The smallest loop-active examples exhibit exactly this delay.

The extension route from Claim 13 remains sharper.  For adjacent
Hom-orthogonal bricks whose order is reversed in a second sequence, a
nonzero extension has a brick middle term.  If that middle term is uniserial,
Claim 13 inserts it into the second sequence and obtains a contradiction.
The unresolved bridge is therefore to show, from the global JHP premise and
the common finite brick set, that this particular extension brick is
uniserial (or otherwise produces a JHP failure in a functorially finite
torsion class).  Merely knowing that the endpoint bricks are left finite does
not currently show that their extension brick is left finite.

## Canonical implications

- Along a cover between JHP functorially finite torsion classes, relative
  simples change by deletion or one-for-one replacement as stated above.
- Counting lower Hasse covers is not a valid JHP test; JHP must be checked by
  relative simples or an equivalent Enomoto criterion.
- The active Gorsky--Williams conjecture remains reduced to controlling the
  non-uniserial extension brick at the loop-active boundary.
