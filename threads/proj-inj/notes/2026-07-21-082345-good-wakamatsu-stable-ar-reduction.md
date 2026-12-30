# Good Wakamatsu PIC reduces to the stable-equivalence AR conjecture

Date: 2026-07-21T08:23:45+09:00
Agent: codex

## Statement

Let `T_A` be a basic good Wakamatsu tilting module and put
`Gamma=End_A(T)`. The Auslander--Reiten conjecture on stable equivalences
implies

```text
|T|=|A|.
```

Here the stable-equivalence conjecture is the assertion that stably equivalent
Artin algebras have the same number of non-isomorphic nonprojective simple
modules. Thus PIC holds for all good Wakamatsu modules conditional on that
conjecture.

## Proof

For an Artin algebra `A`, write

```text
Triv(A)=A semidirect-product D(A)
```

for its trivial extension. A good Wakamatsu bimodule induces Wakamatsu's
triangle equivalence

```text
underline(mod Triv(A)) = underline(mod Triv(Gamma))              (1)
```

up to the harmless opposite-algebra convention. This is the ungraded
trivial-extension form of the repetitive equivalence used in `proj-inj:6`.

The square-zero ideal `D(A)` lies in the radical of `Triv(A)`, and the quotient
by it is `A`. Consequently

```text
number of simple Triv(A)-modules = |A|.                           (2)
```

Moreover `Triv(A)` is symmetric and has no semisimple direct block: on every
nonzero block the dual square-zero ideal is nonzero. A projective simple over
a self-injective Artin algebra would form a semisimple direct block. Hence all
simple `Triv(A)`-modules are nonprojective. The same assertions hold for
`Gamma`, and

```text
number of nonprojective simple Triv(Gamma)-modules
    = |Gamma| = |T|.                                              (3)
```

Applying the stable-equivalence Auslander--Reiten conjecture to (1), then
using (2) and (3), gives `|A|=|T|`.

## Boundary

Chen--Wei, *Wakamatsu's equivalence revisited*, arXiv:1610.09649v1,
TeX lines 419--441, proves the triangle equivalence for good Wakamatsu
bimodules and its graded/repetitive version. Xi--Zhang,
*New invariants of stable equivalences of algebras*,
arXiv:2207.10848v4, TeX lines 136--144, states the stable-equivalence
Auslander--Reiten conjecture, records several positive subclasses, and states
that it remains open in general.

The cited good-Wakamatsu equivalence has a graded, degree-shift-compatible
lift. No checked source here proves simple-count invariance merely from that
extra compatibility, nor is Wakamatsu's functor established here to be a
stable equivalence of Morita type. Therefore (1) is a precise hardness
reduction, not a proof of PIC for all good Wakamatsu modules.

## Canonical implications

- Add the stable-equivalence AR reduction as `proj-inj:8`, status
  `proved/agent`.
- Treat the full repetitive-category route as an instance of the stable
  simple-count problem unless the degree-shift compatibility is used in an
  essentially stronger way.
- Any positive class for the stable-equivalence AR conjecture applies to good
  Wakamatsu modules whose two trivial extensions lie in that class.
