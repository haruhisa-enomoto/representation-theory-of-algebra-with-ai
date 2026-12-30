Date: 2026-07-13 06:55 JST
Agent: codex
Type: handoff

# One branching mesh: exact packet reduction and the remaining normalized tensor identity

## 0. Verdict

I did not finish a proof of OP for every acyclic multiplicity-free translation
quiver having at most one branching mesh.  I also found no counterexample.
The useful result of the attack is an exact reduction of that class to one
finite decorated packet identity.  The reduction corrects an initially missed
dependency: an immediate successor of the branching mesh can be deleted only
when the branching endpoint itself is deleted.

The packet identity has passed exhaustive exact ladder tests through six
vertices and a separate symbolic check over the first nontrivial wall-status
families, but it remains a lemma to prove.  Therefore this note is a handoff,
not a class theorem.

## 1. Scope and notation

Let `Gamma` be a finite acyclic multiplicity-free marked translation quiver
with exact translation incidence.  Assume every nonprojective mesh is nonempty,
all but at most one mesh have singleton predecessor support, and write the
exceptional mesh as

```text
N = pred(b),        |N|>=2,        z=tau(b).
```

Let `P` and `I` be the old projective and injective walls.  For every
`y in N-I`, put

```text
x_y=tau^{-1}(y).
```

Translation incidence gives `b->x_y`, and uniqueness of the branching mesh
gives

```text
pred(x_y)={b}.                                             (1.1)
```

Acyclicity rules out all coincidences which would turn `(1.1)` into a loop or
a second branching mesh.

## 2. Exact exceptional coverage clause

Let `D` be the deleted set and put `T=N cap D`.  Define

```text
H_Q(T,D) :=
  [T cap P is nonempty]
  or
  [z in P cap D and |T-P|>=2].                              (2.1)
```

Then the factor ladder starting at `b` is covered exactly when `H_Q(T,D)`
holds.

Indeed, after the first layer `T`, every selected projective in `T` has already
hit the wall.  If none exists, every selected member of `T` is nonprojective,
its singleton predecessor is `z`, and the next positive-part layer is

```text
(|T|-1) z.
```

This reaches the wall exactly in the second alternative of `(2.1)`.  If `z`
is nonprojective, uniqueness of the branching mesh forces `|N-P|<=1`, so no
unlisted later layer can survive.

For an immediate successor `x_y`, the first layer is `b`.  Hence `x_y` can be
covered only if `b in D`; after that, its second layer is `T-{y}`.  Thus

```text
x_y is covered
iff b in D and H_Q(T-{y},D).                                (2.2)
```

The requirement `b in D` in `(2.2)` is load-bearing.  Omitting it gives a
false local polynomial even though the smallest profile tests may still look
plausible.

Every other singleton endpoint has the old rooted-star behavior:

```text
selected singleton endpoint
iff its unique predecessor is a selected old projective.   (2.3)
```

If the predecessor is nonprojective and is not `b`, the next singleton mesh
cancels the translation term and the ladder dies.  Thus `(2.1)`--`(2.3)` are
a complete Q-side characterization.  The S characterization is its reverse:

```text
H_S(T,D) :=
  [T cap I is nonempty]
  or
  [b in I cap D and |T-I|>=2],                              (2.4)
```

with immediate reverse successors indexed by `y in N-P`.

## 3. Conditional exceptional enumerator

First choose a state `D_0` of all ordinary singleton stars, excluding `b` and
the vertices `x_y`.  Put `T=N cap D_0` and

```text
s_Q(T,D_0)=#{y in N-I : H_Q(T-{y},D_0)}.
```

Conditioned on `D_0`, the complete contribution of `b` and its immediate
successors to the deleted-size polynomial is

```text
E_Q(T,D_0)
 = 1 + 1_(H_Q(T,D_0)) t (1+t)^(s_Q(T,D_0)).                 (3.1)
```

The term `1` means `b` is absent, which forces every `x_y` absent.  In the
second term `b` is present and each covered `x_y` is independently present or
absent.  This proves `(3.1)` without a strictness or realizability assumption.
The S packet is the literal dual of `(3.1)`, using `(2.4)` and `y in N-P`.

Consequently the one-branch problem is no longer a ladder-termination problem.
It is equality of two explicit weighted sums over disjoint ordinary stars.

## 4. The full-coverage normalization

For an actual module category, the full deleted set is good on both sides.
The preceding clauses then force

```text
N-P nonempty  => z in P,
N-I nonempty  => b in I,                                   (4.1)
H_Q(N-{y},V) for every y in N-I,
H_S(N-{y},V) for every y in N-P.                            (4.2)
```

These are much stronger than acyclicity alone and include the hereditary A3
fork.

Write the four wall types in `N` as

```text
C=N cap P cap I,       U=N cap (P-I),
V=N cap (I-P),         W=N-(P union I).                      (4.3)
```

For `c in C`, let

```text
w_c=t(1+t)^(d_c),
```

where `d_c` is the number of ordinary singleton leaves of the
projective-injective root `c` outside the exceptional packet.  Let `L_Q` be
the weighted sum of `(3.1)` over the central Q star variables

```text
{z if z in P} union (N cap P)
```

and their central leaves; define `L_S` dually.  The remaining candidate lemma
is the normalized packet identity

```text
 L_Q / (1+t)^( 1_(z in P)+|N cap P| )
 =
 L_S / (1+t)^( 1_(b in I)+|N cap I| ).                      (NT)
```

Here each `c in C` carries the same indeterminate `w_c` on both sides.  The
sigma-arrow strings outside the exceptional packet pair all positive ordinary
root degrees.  Equality `|P|=|I|` leaves exactly the powers of `(1+t)` shown in
`(NT)` for the unmatched degree-zero wall variables.  Thus `(NT)` would prove
the actual-AR/full-coverage one-branch theorem, including hereditary A3.

I checked `(NT)` by direct symbolic expansion after imposing `(4.1)`--`(4.2)`
for

```text
|C|,|U|,|V| <= 2,       |W| <= 4,
```

with independent symbols `w_c`; every defined case agrees.  The check is
diagnostic and remains in session scratch, not a permanent certificate.  A
proof should condition on whether a member of `C union U` is selected and then
on the number of selected members of `V union W`; `(4.2)` removes precisely the
small exceptional counts.  I did not complete that algebraic case split before
checkpoint.

## 5. Hostile checks and exact computational scope

A separate exact equality-orbit sweep checked every connected acyclic binary
translation-incidence presentation with nonempty meshes and at most one
branching mesh through six vertices.  The one-branch/singleton counts were

```text
n=2: 1,   n=3: 5,   n=4: 49,   n=5: 925,   n=6: 32790.
```

Every Q and S ladder was evaluated on every subset; no profile mismatch was
found.  This is diagnostic only and is not promoted as a permanent recorded
computation.

Three hand-built escaping-strand controls beyond that exhaustive bound also
matched:

```text
n=7:  [0,1,3,5,6,5,3,1],
n=8:  [0,0,1,3,5,6,5,3,1],
n=10: [0,0,1,4,9,14,16,14,9,4,1].
```

The leading zeros are allowed in pure synthetic TQ scope: those presentations
do not satisfy full-set coverage.  They show why a proof must retain free wall
vertices on the sigma strings; a packet using only `z,b,N` gives the wrong
polynomial even though the full profile still reverses correctly.

## 6. Precise next step

Prove `(NT)` under `(4.1)`--`(4.2)`.  This is a bounded elementary identity,
not an OP-strength reformulation: it concerns one exceptional mesh and four
wall-type counts, with arbitrary projective-injective decorations `w_c`.
Once `(NT)` is proved, combine it with the positive-degree sigma-string pairing
to obtain OP for every actual acyclic AR quiver with at most one decomposable
almost-split middle term (multiplicity-free), covering the hereditary A3
fork/line controls.

The broader pure-TQ theorem would additionally require tracking escaping
singleton tails when full-set coverage fails.  It remains supported by the
checks above but is not reduced by `(NT)` alone.

## Proposed ledger changes

None.  The local clauses `(2.1)`--`(3.1)` are proved, but the class theorem
still depends on the open normalized tensor identity `(NT)`.
