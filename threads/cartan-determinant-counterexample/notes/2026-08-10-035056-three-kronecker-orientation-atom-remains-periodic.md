# The three-Kronecker orientation atom remains periodic

Date: 2026-08-10T03:50:56+09:00

Agent: codex

## Status

The uniform Hom-matrix calculation is proved/agent.  The exact `GF(5)`
endomorphism presentation and syzygy-doubling recurrence are
verified-computationally with QPA.  This gives a singular-host construction
whose Cartan determinant is exactly `-1`, but proves that its first relative
Auslander completion has infinite global dimension.  No counterexample is
obtained.

## 1. A negative singular orientation atom

Let `H_r` be the path algebra of the `r`-arrow Kronecker quiver and let

```text
T_r=T(H_r)
```

be its trivial extension.  Its two-by-two Cartan matrix is

```text
[2 r]
[r 2],
```

with determinant `4-r^2`.  Thus `T_3` is a ten-dimensional symmetric
singular algebra carrying a genuinely negative Cartan orientation, with
determinant `-5`.

Use right modules.  Let `P_2` be the inflated simple projective at the sink
of `H_r`, and let `X` be the inflated `(1,1)` brick on which one forward
arrow is the identity and the remaining arrows vanish.  Set

```text
M_r=T_r direct_sum P_2 direct_sum X direct_sum Omega_(T_r)(X).
```

After splitting the regular summand `T_r` into its two indecomposable
projectives, a direct map calculation gives

```text
C(End_(T_r)(M_r))=
[2 r   0   1   1  ]
[r 2   1   1   r-1]
[0 1   1   1   0  ]
[1 1   0   1   1  ]
[1 r-1 r-1 r-1 1  ].                                  (1)
```

Fraction-free expansion of (1) gives

```text
det C(End_(T_r)(M_r))=2-r.                            (2)
```

The three-arrow case therefore lands exactly on determinant `-1`, rather
than merely supplying a host of some other negative determinant.

## 2. Exact three-arrow obstruction

Over `GF(5)`, QPA constructs the algebra

```text
A_3=End_(T_3)(M_3).
```

It has dimension `31`, five simples, and Cartan matrix

```text
[2 3 0 1 1]
[3 2 1 1 2]
[0 1 1 1 0]
[1 1 0 1 1]
[1 2 2 2 1].                                         (3)
```

The endomorphism conversion returns a complete quiver presentation with
twelve arrows and 21 minimal relations.  For the simple at the first
`T_3`-projective vertex, the exact QPA modules satisfy

```text
Omega^4(S) isomorphic_to (Omega^2(S))^2,
dimvec Omega^2(S)=(6,2,2,2,4).                        (4)
```

The module in (4) is nonzero.  Iterating the isomorphism proves
`pd(S)=infinity`, so `A_3` is not a Cartan counterexample.

The same discovery calculation reproduced (3)--(4) over `GF(2)`, `GF(3)`,
and `GF(7)`, but the canonical computational claim here uses only the
recorded `GF(5)` run.

Evidence:

- [`three-kronecker-orientation-atom-gf5.md`](../../results/cartan-determinant-counterexample/three-kronecker-orientation-atom-gf5.md)
- [`three-kronecker-orientation-atom-qpa.py`](../../experiments/cartan-determinant-counterexample/three-kronecker-orientation-atom-qpa.py)
- ignored machine output:
  `data/cartan-determinant-counterexample/three-kronecker-orientation-atom-gf5.json`

## 3. Why this route remains distinct from one-periodic folding

In Claim 71, a negative determinant entered through the stable orbit
endomorphism algebra, so Chen's finite-global-dimension hypothesis already
asked that smaller negative-Cartan algebra to be a counterexample.  Here the
negative orientation is present in the singular symmetric host `T_3` before
any resolution modules are added.  In principle a relative-Auslander
completion could kill the singularity while retaining the sign; no
equivalent-strength smaller finite-global-dimension hypothesis is built into
(1).

The first module choice does not achieve that separation: its syzygies retain
a two-step doubling core.  A successor should therefore alter the relative
resolution module so that this doubling map is absorbed, while controlling
the Schur-complement change from determinant `-1`.  Adding the entire standard
Coelho--Platzeck completion is unlikely to suffice, since Claim 64 shows that
the corresponding two-arrow completion repairs the sign to `+1`.

## Canonical implications

- The three-Kronecker trivial extension supplies a natural singular
  orientation atom, and the five-summand relative endomorphism family has the
  exact determinant formula `2-r`.
- At `r=3` the determinant is `-1`, but the first completion has an exact
  syzygy-doubling recurrence and infinite global dimension.
- Unlike direct Han folding, singular-host partial resolution is not yet
  shown equivalent-strength; it remains a live theoretical compiler, with
  the doubling core as the next obstruction to remove.
