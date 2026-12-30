# Distinct target-contour rows have no correction cycle

Date: 2026-08-27T04:57:26+09:00
Agent: codex
Status: proved/agent

## Statement

Write products from left to right.  Fix an object `y`.  Suppose a cyclic
family of target-controlled nondeep contour rows can be represented as

```text
C_i:     a_i α_i  ∼  b_i α_(i+1),            i mod n,    (0.1)
```

where all `α_i` are terminal arrows ending at `y`, the two paths in each row
are noninterlaced and have one common nonzero ray `s_i`, and the rows `s_i`
are pairwise distinct primitive ray fibres.  Assume also that the terminal
arrow-port occurrences `α_i` are distinct; a repeated port is reserved for
the fold case.

Then no such cyclic family exists in a representation-finite algebra with a
zero-detecting presentation.

Equivalently, the incidence graph of distinct primitive target-contour rows
and distinct terminal correction ports is a forest.  The left--right dual
statement holds for source-controlled contours and their initial arrows.

This is an exact distinct-port compatibility theorem.  It does not cover a
cycle which changes orientation through a bitransit arrow or singular pair,
and it does not cover a port repeated inside one contour word.

## 1. Minimal cycle and the source comparisons

Assume a cycle exists and choose one with minimal `n`; subject to that,
minimize the sum of the radical depths of all prefix rays `a_i,b_i`.

At the source of `C_i`, the rays `a_i` and `b_i` are incomparable by
factorization.  For example, if

```text
a_i=b_i ξ,
```

then `(0.1)` gives

```text
b_i ξ α_i=b_i α_(i+1)≠0.
```

Claim 36 cancels `b_i` and gives

```text
ξ α_i=α_(i+1).
```

The two contour paths are then related by replacing the proper inner paths
`ξα_i` and `α_(i+1)` inside the common nonidentity prefix `b_i`.  They are
interlaced, a contradiction.  The reverse factorization is identical.

## 2. A sink factorization gives a shortcut

At the intermediate object which is the source of `α_i`, the two neighboring
prefix rays are

```text
b_(i-1):x_(i-1)→z_i,          a_i:x_i→z_i.               (2.1)
```

Suppose, for definiteness, that

```text
a_i=η b_(i-1).                                             (2.2)
```

The reverse factorization is dual.  If `η` is an identity, then

```text
s_i=a_iα_i=b_(i-1)α_i=s_(i-1),                            (2.3)
```

contrary to the assumption that the primitive ray rows are distinct.

Assume `η` is nonidentity.  The preceding contour gives

```text
a_(i-1)α_(i-1)=b_(i-1)α_i=s_(i-1).
```

Multiplication by `η` and `(2.2)` show that

```text
ηa_(i-1)α_(i-1)=a_iα_i=b_iα_(i+1)=s_i≠0.                 (2.4)
```

The first path in `(2.4)` is interlaced with `a_iα_i`: it is obtained by
whiskering the inner equality from `C_(i-1)` by the nonidentity context `η`.
It cannot also be interlaced with `b_iα_(i+1)`, because transitivity would
make the two paths of `C_i` interlaced.  Hence

```text
ηa_(i-1)α_(i-1)   ∼   b_iα_(i+1)                          (2.5)
```

is a new contour row with the same nondeep ray `s_i` and terminal arrows
`α_(i-1),α_(i+1)`.

Replacing the adjacent rows `C_(i-1),C_i` by `(2.5)` removes the port
`α_i` and gives a strictly shorter cycle.  It retains the row `s_i` and
deletes `s_(i-1)`, so its primitive ray rows remain distinct.  This
contradicts the minimal choice of `n`.

Therefore no neighboring sink rays in the minimal cycle factor through one
another.

## 3. The resulting closed chain

The alternating cyclic sequence

```text
z_i ←a_i— x_i —b_i→ z_(i+1)                              (3.1)
```

has no neighbor factorization at a source by Section 1 and none at a sink by
Section 2.  It is therefore a closed ray chain in the sense of Claim 42.
That claim excludes `(3.1)` in a representation-finite zero-detecting
algebra.  The original contour cycle cannot exist.

The dual proof reads paths from their initial arrows and proves the
source-oriented statement.

## Canonical implications

- All target-oriented distinct-port contour equations at one object form a
  forest and are solved exactly by Claim 41.
- The same holds dually for source-oriented equations.
- The only compatibility still unaccounted for comes from changing
  orientation through a shared bitransit or singular port, or from a literal
  repeated occurrence in one row.
