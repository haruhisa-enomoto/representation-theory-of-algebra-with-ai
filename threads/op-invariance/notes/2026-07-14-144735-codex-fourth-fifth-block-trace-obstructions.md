Date: 2026-07-14T14:47:35+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: mechanism-guided realization/refutation
Related strands: factor-tau ladder death geometry

# Fourth and fifth block-trace obstructions

## 1. Statement

Retain the unvalued Igusa--Todorov matrices from
`2026-07-14-141031-codex-it-block-trace-obstruction-and-loop-correction.md`:

```text
D_(s,t)=1_[s->t],
R_(tau(v),v)=1,

M=[ D   I ] .
  [ -R  0 ]
```

Condition A is equivalent to nilpotence of `M`.  In addition to the first
three traces already recorded, direct block multiplication gives

```text
tr(M^4)=tr(D^4)-4 tr(RD^2)+2 tr(R^2),                 (1.1)
tr(M^5)=tr(D^5)-5 tr(RD^3)+5 tr(R^2D).                (1.2)
```

Consequently every finite unvalued condition-A translation quiver satisfies

```text
tr(D^4)+2 tr(R^2)=4 tr(RD^2),
tr(D^5)+5 tr(R^2D)=5 tr(RD^3).                        (1.3)
```

These are exact necessary conditions, not asymptotic or local estimates.

## 2. Block calculation

The already audited multiplication gives

```text
M^2=[ D^2-R    D  ],
    [ -RD     -R  ]

M^3=[ D^3-DR-RD   D^2-R ],
    [ -RD^2+R^2   -RD   ].                            (2.1)
```

Multiplying once more and taking the two diagonal block traces produces

```text
tr(M^4)
 =tr(D^4)-tr(DRD)-tr(RD^2)-tr(D^2R)-tr(RD^2)
   +2tr(R^2).
```

Cyclicity of trace identifies each of the four one-`R` terms with
`tr(RD^2)`, proving (1.1).  One further multiplication gives the cyclic
word sum

```text
tr(D^5)-5tr(RD^3)+5tr(R^2D),
```

which is (1.2).  No commutativity of `D` and `R` is used; only cyclicity of
ordinary matrix trace is used to collect the words.

Nilpotence of `M` now forces both traces to vanish and proves (1.3).

## 3. Walk interpretation

With the standing row-source/column-target convention,

```text
tr(D^j)    = number of closed directed walks of length j,
tr(RD^j)   = sum_v number of length-j directed walks v -> tau(v),
tr(R^2)    = #{v : tau^2(v)=v},
tr(R^2D)   = #{v : there is an arrow v -> tau^2(v)}.  (3.1)
```

The last two sums run only over vertices for which the displayed translates
are defined.  Fixed points are included in `tau^2(v)=v`.  Thus (1.3) can be
read as

```text
# closed 4-walks + 2 # tau^2-fixed vertices
  =4 # length-2 walks v -> tau(v),

# closed 5-walks + 5 # arrows v -> tau^2(v)
  =5 # length-3 walks v -> tau(v).                    (3.2)
```

Unlike the third-trace identity, the closed-walk terms in (3.2) include
backtracking through two-cycles and must not be replaced by counts of simple
oriented cycles.  Formulas (3.1)--(3.2), rather than a simple-cycle gloss,
are the safe implementation interface.

## 4. Campaign use and strength audit

The identities provide symbolic pruning before an optional-arrow cube is
enumerated.  A lower bound for the left side and an upper bound for the right
side gives a safe contradiction exactly as in the third-trace pruning of the
ten-vertex affine-D5 search.  The fourth trace can see forced two-step
returns and translation two-cycles; the fifth can see the first
`v->tau^2(v)` wall contacts.

The calculation is support-uniform as a realizability obstruction.  It does
not compare quotient- and submodule-closed coefficients and therefore does
not trigger general-OP escalation.  No claim is made here that (1.3) alone
excludes the affine-D5 packet at arbitrary size.

## Proposed ledger changes

- Extend the condition-A block-trace row by the exact fourth- and
  fifth-trace identities (1.1)--(1.3), with the walk interpretation and the
  warning that `tr(D^4),tr(D^5)` count all closed walks.
- Use these identities as safe symbolic front ends for future affine-wall
  realization/refutation searches; do not promote them to an OP current.
