# Tau-orbit branch balance and the cover-free block target

Date: 2026-08-30T12:38:33+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue in Claim 30's terminal category: `A` is basic and
representation-finite over an algebraically closed field, has no nonsimple
projective--injective indecomposable, and every almost-split sequence has at
most three indecomposable middle summands, counted with multiplicity.  For a
three-arm mesh ending at `X`, retain the type

```text
(p_X,q_X),
```

where `p_X` counts monic arms out of `tau X` and `q_X` counts monic arms into
`X`.

This note records a new cover-free proof target and its exact finite
diagnostics.  It does not prove the universal target.

## 1. A two-colour decomposition with no Hall graph

For the eight possible three-arm types, define

```text
m_X=+1  for (0,1),(0,2),(0,3),
    =-1  for (2,3),(3,3),
    = 0  otherwise,

e_X=+1  for (0,3),(1,3),(2,3),
    =-1  for (0,0),(0,1),
    = 0  otherwise.
```

If `n_pq` counts type `(p,q)`, the two balances are

```text
M=n_01+n_02+n_03-n_23-n_33,
E=n_03+n_13+n_23-n_00-n_01.
```

Their sum is exactly the terminal surplus:

```text
M+E
 =n_02+2n_03+n_13-n_00-n_33
 =sum_(alpha(X)=3)(q_X-p_X-1)
 =chi(A-mod)-rank(A).                                      (1)
```

Thus it is enough to prove the two type inequalities `M>=0` and `E>=0`.
This bypasses the critical-forest component inequality and the expanded Hall
graph entirely.

## 2. The orbit and block strengthening

Order a finite tau-orbit from its injective end toward its projective end.
The computationally suggested theorem is:

1. every prefix of the orbit has nonnegative `m`-balance;
2. dually, every suffix has nonnegative `e`-balance;
3. the three-arm meshes form one consecutive block; and
4. every nonempty block has strictly positive combined surplus.

For a cyclic orbit, a lower-valency mesh supplies the cut when one exists; if
the whole orbit consists of three-arm meshes, only the two total balances and
strict combined surplus are asserted.

Summing the first two assertions over tau-orbits proves `(1)`.  The strict
block assertion proves more: terminal surplus is positive whenever `E_3>0`.
That would settle both the terminal inequality and terminal equality without
the Butler--Ringel Hall theorem.

The statement is naturally a parenthesis or branching assertion.  A type
`(0,q)` with `q>0` opens one mono branch packet, while a type with `p>=2`
closes one; the dual convention gives the `e`-balance.  The prefix and suffix
forms assert that the packets can be matched in their actual tau order.

## 3. Exact diagnostics

The durable verifier is

```text
experiments/magnitude-module-categories/
  verify_tau_orbit_branch_balance_diagnostics.py
```

and the exact command is

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py \
  --output data/magnitude-module-categories/tau-orbit-branch-balance.json
```

The preflight identified the source-faithful QPA Rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99` and passed its smoke
computation.  The verifier uses the QPA Python binding, right modules over
`GF(2)`, left-to-right path composition, and uncapped knitting.

The exact scope comprises:

- 131 positive-definite incidence algebras of connected unlabelled five- and
  six-point posets;
- the earlier 75-algebra bound-path corpus;
- the 70 tested cyclic/monomial `S5` algebras; and
- the bipartite hereditary `E7` and `E8` algebras.

All 278 terminal states were exhausted.  They contain 1,411 tau-orbits, 49
of them cyclic, and 152 maximal three-arm blocks.  The verifier found:

```text
orbit balance failures                 0
finite mono-prefix failures            0
finite epi-suffix failures             0
multiple-block orbit failures          0
block mono-prefix failures             0
block epi-suffix failures              0
nonpositive nonempty block failures    0
```

The block lengths range from 2 to 14.  The minimum combined block surplus is
one.  The machine-readable result is

```text
data/magnitude-module-categories/tau-orbit-branch-balance.json.
```

This is `verified-computationally` only in the displayed finite scope.

## 4. Source-backed transition mechanisms

Two elementary cover-free source lemmas fit the new target.

First, Shiping Liu's thesis Lemma 2.1 considers the five-arrow chain

```text
tau X -> Y -> X -> tau^(-1)Y -> tau^(-1)X.
```

If its first arrow is mono and its last arrow is epi, then the almost-split
sequence ending at `X` has at most two noninjective middle terms and the one
starting at `X` has at most two nonprojective middle terms.  The proof is an
elementary composition-length contradiction.  In the ordinary module
category, this says that a particular epi-to-mono reversal between adjacent
three-arm levels requires a projective or injective boundary middle term.
The diagnostic arm-transport probe found no violation in the incidence and
bound-path corpora.

Locator: Shiping Liu, *Degrees of Irreducible Maps and Semi-Regular
Components of Auslander-Reiten Quivers*, PhD thesis, University of Liverpool,
1991, Lemma 2.1, thesis pages 54--55; local derivative
`references/derived/text/liu-1991-thesis-ar-components.txt`, PDF pages 58--59,
lines 89--126.

Second, Brenner's no-hook remark says directly for an arbitrary
finite-dimensional algebra that a sectional fork with one branch ending at a
projective and the other at an injective cannot occur.  Her proof uses the
ordinary composition-length function; no hammock classification is needed
for this remark.  This is the likely mechanism for proving that a tau-orbit
cannot leave a three-arm block and later enter a second one.

Locator: Sheila Brenner, *A combinatorial characterisation of finite
Auslander-Reiten quivers*, in *Representation Theory I: Finite Dimensional
Algebras*, LNM 1177 (1986), 13--49, DOI 10.1007/BFb0075256, Lemma 3.4 and the
following remark, printed page 29; local derivative
`references/derived/text/brenner-combinatorial-finite-ar-quivers.txt`, PDF
page 17, lines 900--985, checked against the rendered source image.

## 5. What the local lemmas do not prove

The adjacent transition rule is not the orbit inequality.  Boundary-free
transitions

```text
(2,3) -> (2,3),             (2,3) -> (3,3)
```

occur in the exact incidence diagnostics.  Therefore neither `p` nor `q` is
monotone along a three-arm block, and Liu's Lemma 2.1 cannot be iterated as a
coordinatewise inclusion.

The missing theorem is a whole-block statement.  Two plausible cover-free
ways to prove it are now sharply delimited:

1. construct the branching forest of sectional turns inside one tau block,
   use Brenner's no-hook argument to rule out a second boundary escape, and
   match every multi-output event to an earlier zero-input event; or
2. regard the left star of each three-arm mesh as an actual sectional `D4`
   subgraph and use the Bautista reflection/Coxeter recurrence for successive
   parallel sections, including its explicit projective correction vector.

The latter recurrence is source-checked in Bautista--Brenner, *On the number
of terms in the middle of an almost split sequence*, Proposition 1.  Its
later replication bound uses Riedtmann--Todorov and is not admissible here;
only the elementary sectional reflection recurrence is a candidate input.

Even after strict terminal block balance is proved, the campaign still needs
the equality lift through Drozd--Kirichenko rejection: numerical surplus is
preserved, but a rejected four-middle mesh can conceal the original
three-branch obstruction.

## Canonical implications

- Record the exact 278-state tau-orbit and block diagnostic as Claim 45.
- Make the tau-block parenthesis inequality the leading terminal target.
- Retain boundary-block Hall as a valid fallback, not the leading route.
- Keep the rejection equality lift as a separate open theorem.
