# Periodic cyclic homology forgets the derived-quotient tail

Date: 2026-08-08T11:25:58+09:00
Agent: codex
Type: literature-grounded route obstruction

## Statement

Let `k` be a field of characteristic zero and let `Q` be a nonpositive
unital dg `k`-algebra.  If `H^0(Q)` is a finite-dimensional split local
algebra, then

```text
HP_*(Q) ~= HP_*(H^0(Q)) ~= HP_*(k).
```

Equivalently, with the usual two-periodic indexing,

```text
HP_even(Q) ~= k,              HP_odd(Q)=0.
```

In particular this applies to every local idempotent derived quotient

```text
Q=A /^L AeA,                 H^0(Q)=A/AeA
```

of a finite-dimensional split algebra, and also to Booth's Pagoda derived
quotient from claim 19.  Periodic cyclic homology therefore cannot detect
whether the negative cohomology of `Q` is bounded, whether its residue field
is perfect over `Q`, or whether the ordinary ambient algebra is
finite-dimensional.  It is not an Artinian-realization obstruction for the
Extension Conjecture.

## Proof

Change from the nonpositive cohomological convention to Goodwillie's
nonnegative chain convention by putting `Q_i=Q^(-i)`.  There is a canonical
chain-algebra map

```text
pi: Q -> H_0(Q)=H^0(Q)
```

which is the quotient in degree zero and zero in positive chain degrees.
It is one-connected in Goodwillie's terminology: it is an isomorphism on
`H_0`, and the map on `H_1` is surjective because its target is zero.
Goodwillie's Theorem IV.2.1 therefore gives

```text
HP_*(Q) ->~ HP_*(H^0(Q)).                         (1)
```

Now put `B=H^0(Q)`.  Since `B` is finite-dimensional and split local, its
Jacobson radical `J` is nilpotent and `B/J~=k`.  Goodwillie's Theorem
II.5.1, nilpotent invariance in characteristic zero, gives

```text
HP_*(B) ->~ HP_*(B/J)=HP_*(k).                    (2)
```

Combining (1) and (2) proves the assertion.  The computation of `HP_*(k)`
is immediate from the cyclic complex of the ground field.

## Exact literature locators

Thomas G. Goodwillie, *Cyclic homology, derivations, and the free
loopspace*, Topology 24 (1985), 187--215:

- Theorem II.5.1, printed p. 197, states nilpotent invariance for periodic
  cyclic homology over a characteristic-zero field.
- The definition of chain algebras and the dg extension appear at printed
  pp. 198--203; in particular Theorem III.5.1 treats positive-degree dg
  ideals.
- Theorem IV.2.1, printed p. 204, states that a one-connected map of chain
  algebras over a characteristic-zero field induces an isomorphism in
  periodic cyclic homology, and explicitly says that periodic homology
  depends only on `H_0`.

The checked public source is
<https://people.math.rochester.edu/faculty/doug/otherpapers/goodwillie-free.pdf>.

## Why the apparent Pagoda calculation was unnecessary

Booth's small Pagoda model

```text
k<xi,zeta>/(xi*zeta-zeta*xi),
|xi|=0, |zeta|=-1, d(zeta)=xi^n
```

has a positive auxiliary weight (`wt(xi)=1`, `wt(zeta)=n`), so the Euler
derivation also contracts every positive-weight periodic class.  That
direct calculation again leaves only the ground-field class.  The argument
above is stronger: it applies to every nonpositive dg algebra with the same
split local finite-dimensional `H^0`, without using a presentation, a
weight grading, properness, or the Pagoda ranks.

## Canonical implications

- Remove periodic cyclic homology from the list of candidate invariants for
  detecting the unbounded negative tail of a characteristic-zero local
  idempotent derived quotient.
- More generally, any characteristic-zero invariant governed by
  Goodwillie's one-connected invariance has already discarded exactly the
  higher derived information needed by claim 1.
- The live Extension route remains an ordinary Artinian-realization
  constraint: it must use data not determined by the connective dg quotient
  up to `H^0`-invariant periodic cyclic homology.
