# The pure cross state completes the contour factor theorem

Date: 2026-08-27T05:45:36+09:00
Agent: codex
Status: proved/agent

## Statement

Write products from left to right.  In the setup of Claims 44--45, let

```text
r=γα=δβ:x→y,              μ=rρ≠0,
P'=P/⟨μ⟩,                                                   (0.1)
```

where `r` is target-controlled, `α:z→y` and `β:t→y` are the
terminal contour arrows, and `ρ` generates the radical of `P(y,y)`.
Assume `kP'` is standard and representation-finite.

Then one of the following holds:

1. `ρ` factors through `α` or `β`;
2. `r` is also source-controlled, and the radical generator of `P(x,x)`
   factors through a proper divisor on one contour branch.

Claim 49 proves this for the self-return state of Claim 45.  The proof below
excludes the remaining pure cross state

```text
αρ=φβ,                 φ:z→t.                         (0.2)
```

It consists of two hereditary affine occurrences and one six-ray crown in
the decisive quotient.  It supplies the details omitted in the classical assertion that the
cross case is analogous.

## 1. A source-layer observation

Assume neither alternative in the statement.  Claim 47 gives

```text
ρ²=0 in P.                                                    (1.1)
```

We will repeatedly use the following consequence of Claim 1.  If a nonzero
source endoray `u:x→x` satisfies

```text
ur=rρ,                                                          (1.2)
```

then `u` is the radical generator `σ` of `P(x,x)`, and `r` is
source-controlled.  Indeed, write `u=σᵐ`.  The nonzero proper layer
`σr` contains `σᵐr=rρ`, while `rρ` is the maximal proper target
layer below `r`; hence `σr=rρ`.  If `m>1`, the equality
`σᵐr=σr≠0` iterates to arbitrarily high powers of the nilpotent ray
`σ`.  Thus `m=1`.  Finally `σⁱr=rρⁱ` for every surviving layer, so
the source action generates the same chain as the target action.

Consequently, if the `u` in `(1.2)` factors through `γ` or `δ`,
alternative 2 holds.

All equalities produced below between nonzero rays of the Rees quotient
lift unchanged to `P`.  Algebraic contradictions are computed in `P`, using
`μ≠0` and `(1.1)`.  Claim 48 is used separately to certify the source
paths of occurrences in `P'`.

## 2. The first cross tree forces a source-side cross

Use the oriented tree

```text
v₀ ←γ— v₁ —δ→ v₂ ←φ— v₃ —α→ v₄ ←ρ— v₅ ←β— v₆,
                              ↑
                              γ
                              u.                            (2.1)
```

Repeated labels are distinct occurrence arrows.  Its three paths of length
two map to

```text
γφ,                 γα=r,                 βρ.
```

They all survive in `P'`, since

```text
(γφ)β=μ,             rρ=μ,             δ(βρ)=μ,    (2.2)
```

and Claim 48 applies.

We audit the Claim 46 table.  At the left source, a factorization between
`γ,δ` interlaces the contour.  At the middle source, `φ=αq`
would give `ρ=qβ` from `(0.2)`, while `α=φq` contradicts
irreducibility.  At the right sink, if `βρ=qr`, then
`μ=(δq)r` and the source-layer observation gives alternative 2 through
`δ`; while `r=q(βρ)` gives `μ=qβρ²=0`.

At the remaining sink, the two maximal paths are `δ` and `γφ`.
The factorization `δ=qγφ` gives

```text
r=δβ=qγφβ=qμ=q rρ,
```

so `μ=rρ=q rρ²=0`.  Thus the only possible table failure is

```text
γφ=ξδ.                                                    (2.3)
```

If `(2.3)` failed, Claims 46 and 38 would split `(2.1)`.  Its arm lengths
are `(3,3,1)` and its null vector is

```text
(4; 3,2,1; 3,2,1; 2),
```

contradicting Claims 12 and 4.  Hence `(2.3)` holds, and

```text
μ=(γφ)β=ξδβ=ξr.                              (2.4)
```

The source-layer observation identifies `ξ` with the source radical
generator.  Under our standing negation, `ξ` factors through neither
contour branch.

## 3. The second cross tree forces the reverse endpoint cross

Consider

```text
v₀ ←γ— v₁ ←ξ— v₂ —δ→ v₃ ←φ— v₄ —α→ v₅ ←ρ— v₆ ←β— v₇,
                 |
                 γ
                 ↓
                 u.                                       (3.1)
```

Its only nontrivial source paths are `ξγ` and `βρ`; they survive
in `P'` because

```text
(ξγ)α=μ,                 δ(βρ)=μ.              (3.2)
```

At the three-branch source, the complete residual table is

```text
δ=ξq,          γ=ξq,          ξγ=δq,          ξγ=γq. (3.3)
```

The two omitted comparisons are the contour nonfactorizations of `γ,δ`.
At the `δ,φ` sink, `φ=qδ` makes `(γq)r=μ` and gives
alternative 2 through `γ`, while `δ=qφ` gives
`r=qφβ=qαρ` and hence `μ=qαρ²=0`.  At the
`φ,α` source the two factorizations give alternative 1 or contradict
irreducibility as in Section 2.  At the final sink,
`α=q(βρ)` gives `αρ=0`; the reverse factorization

```text
βρ=ηα                                                     (3.4)
```

is the only new possibility.

The four equations in `(3.3)` reduce as follows.

- If `δ=ξq`, compare `μ=ξr` with `μ=rρ`; cancellation of
  the first `ξ` gives `r=qβρ`, hence `μ=qβρ²=0`.
- If `γ=ξq`, the same calculation gives `r=qαρ`, hence a
  contradiction through `ρ²`.
- If `ξγ=δq`, compare `(ξγ)α=μ` with `δβρ=μ`;
  cancellation gives `qα=βρ`, which is `(3.4)`.
- If `ξγ=γq`, cancellation in
  `(ξγ)α=γαρ` gives `qα=αρ`, a self-return
  state.  Claim 49 then gives one of the desired alternatives.

If neither `(3.3)` nor `(3.4)` occurred, Claims 46 and 38 would split
`(3.1)`.  Its arms are `(2,5,1)` and its null vector is

```text
(6; 4,2; 5,4,3,2,1; 3),
```

again contradicting Claims 12 and 4.  Under the standing negations, the only
survivor is therefore the reverse cross `(3.4)`.

Combining `(2.4)` and `(3.4)` gives one more lifted equality.  Namely,

```text
μ=ξγα=δηα,
```

so cancellation of the common right context `α` yields

```text
ξγ=δη.                                                    (3.5)
```

## 4. The simultaneous cross state is a hexagonal crown in `P'`

The six rays

```text
γ:x→z,   δ:x→t,   φ:z→t,
α:z→y,   β:t→y,   η:t→z                       (4.1)
```

are proper divisors of `μ`: the four contour arrows occur in `(0.1)`, while
`φ` and `η` occur in the nonzero divisor equations `(0.2)` and `(3.4)`.
Claim 48 therefore makes all six survive in `P'`.  They form the alternating
hexagon

```text
γ, δ, φ, α, β, η.
```

We check all six neighboring pairs required by Claim 42.  It is enough to
exclude them in `P`, because any nonzero factorization between surviving rays
in `P'` is the same ray equality in `P`.

- At their common source `x`, neither `γ` nor `δ` factors through the
  other, by noninterlacing of the original contour.
- At the common target `t`, `φ=qδ` gives alternative 2 through `γ`, and
  `δ=qφ` gives a product through `ρ²`, exactly as in Section 3.
- At the common source `z`, `φ=αq` gives `ρ=qβ`, while
  `α=φq` contradicts irreducibility.
- At the common target `y`, the distinct arrows `α,β` do not factor
  through each other.
- At the common source `t`, `η=βq` and `(3.4)` give `ρ=qα`, while
  `β=ηq` contradicts irreducibility.
- At the common target `z`, if `η=qγ`, then
  `βρ=qr` and `μ=(δq)r`, giving alternative 2 through `δ`.
  If `γ=qη`, then `r=qηα=qβρ`, so
  `μ=qβρ²=0`.

Thus `(4.1)` is a crown in `P'` under the negations of the two desired
alternatives.  Claim 42 excludes it because `kP'` is
representation-finite.  This contradiction eliminates the pure cross state
`(0.2)`.

Claim 45 gives a self-return or a cross state; Claim 49 handles the first and
Sections 1--4 handle the second.  The contour factor theorem follows.

## Canonical implications

- The first local structure theorem needed for contour normalization is
  complete without a contour list or an omitted symmetry argument.
- Its finite certificate inventory is two `Ẽ₇` trees, two `Ẽ₈` trees,
  three four-stars, and three decisive-quotient crowns across Claims 44--50; all source
  paths and all quotient/original transitions have explicit guards.
- The next task is to derive the surviving local normal forms and compatible
  endpoint corrections from this factor theorem, rather than continue a
  two-state lowering census.
