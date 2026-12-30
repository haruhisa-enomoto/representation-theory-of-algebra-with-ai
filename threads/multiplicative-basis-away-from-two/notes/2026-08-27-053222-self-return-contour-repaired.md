# The self-return contour state is excluded with quotient guards

Date: 2026-08-27T05:32:22+09:00
Agent: codex
Status: proved/agent

## Statement

Write products from left to right.  Let

```text
r=γα=δβ:x→y,              μ=rρ≠0                 (0.1)
```

be a target-controlled nondeep contour, with terminal arrows
`α:z→y`, `β:t→y`, endpoint radical generator `ρ:y→y`, and
standard representation-finite decisive quotient

```text
P'=P/⟨μ⟩.
```

Suppose the self-return state of Claim 45 holds in `P'`:

```text
αρ=τα                                                    (0.2)
```

for a nonidentity endoray `τ:z→z`.  Then at least one of the following
holds in `P`:

1. `ρ` factors through `α` or `β`;
2. `r` is also source-controlled, and the source radical generator factors
   through a proper divisor on one contour branch.

The proof is a corrected version of the five-certificate reduction suggested
by Bongartz's contour diagrams.  Equalities between surviving rays in the
Rees quotient are equalities in `P`.  All contradictions are computed in
`P`, where Claim 47 gives `ρ²=0` under the negation of alternative 1 and
`μ=rρ≠0` remains available.  Every path used in a hereditary occurrence
in `P'` is separately certified as a proper divisor of `μ` by Claim 48.

## 1. Basic exclusions in the original category

Assume neither alternative.  Claim 47 gives

```text
ρ²=0 in P.                                                  (1.1)
```

The nonzero equality `(0.2)` lifts from `P'` to `P`.  The following
factorizations are impossible.

- `τ=αξ` gives `αρ=αξα`; cancellation gives
  `ρ=ξα`, alternative 1.
- `α=τξ` contradicts irreducibility of `α`.
- `τ=ξγ` gives

  ```text
  μ=γαρ=γτα=(γξ)r.
  ```

  Write `γξ=σᵐ`, where `σ` generates the radical of `P(x,x)`.
  The nonzero layer `σr` contains `σᵐr=rρ`, while `rρ` is the unique
  maximal proper endpoint layer below `r`; hence `σr=rρ`.  If `m>1`, the
  equality `σᵐr=σr≠0` iterates to arbitrarily high powers of the
  nilpotent ray `σ`, impossible.  Thus `m=1`: `γξ=σ` is the source
  radical generator and factors through the branch divisor `γ`, giving
  alternative 2.
- `γ=ξτ` gives

  ```text
  μ=ξταρ=ξαρ²=0,
  ```

  contrary to `(0.1)` and `(1.1)`.
- Neither `γ` nor `δ` factors through the other, since substitution in
  `γα=δβ` would interlace the two contour paths.

## 2. Two crowns in the decisive quotient remove terminal returns of `βρ`

Suppose first that

```text
βρ=ψα.                                                  (2.1)
```

All four rays are proper divisors of `μ`: `α,β` occur in `(0.1)`, `τ`
occurs in `αρ=τα`, and `ψ` occurs in `(2.1)`.  Claim 48 therefore makes
them nonzero in `P'`.  They form a cyclic zigzag there.  Besides the exclusions
in Section 1, its only possible neighbor factorizations are

```text
ψ=βξ,                 ψ=ξτ,                 τ=ξψ.    (2.2)
```

They give respectively `ρ=ξα`, `β=ξα`, and `α=ξβ`
after substitution and cancellation.  All are impossible.  Any nonzero
factorization in `P'` is the same equality between surviving rays in `P`, so
this list also proves the crown nonfactorizations in the quotient.  Claim 42
then excludes the crown because `kP'` is representation-finite.  Thus `(2.1)`
cannot hold.

Suppose instead that

```text
βρ=ψβ.                                                  (2.3)
```

These six rays are again proper divisors of `μ`, hence survive in `P'` by
Claim 48.  The cyclic zigzag there has labels
`β,ψ,δ,γ,τ,α`.  Its only
remaining neighbor factorizations are

```text
ψ=βξ,                 ψ=ξδ,                 δ=ξψ.    (2.4)
```

The first gives `ρ=ξβ`.  The second gives
`μ=(δξ)r` and hence alternative 2.  The third gives
`μ=ξβρ²=0`.  As above, a quotient factorization would lift to one of these
equalities in `P`.  Claim 42 excludes the crown in the representation-finite
`P'`.  Therefore

```text
βρ factors through neither α nor β.                      (2.5)
```

## 3. The `(3,3,1)` occurrence

Use the oriented tree

```text
v₀ ←δ— v₁ —γ→ v₂ ←τ— v₃ —α→ v₄ ←ρ— v₅ ←β— v₆,
                              ↑
                              γ
                              u.                            (3.1)
```

Repeated labels are distinct occurrence arrows.  Its three paths of length
two map to `γτ`, `γα=r`, and `βρ`.  They all survive in `P'`:

```text
(γτ)α=μ,             rρ=μ,             δ(βρ)=μ,
```

so Claim 48 applies.  Thus `(3.1)` defines a nonvanishing ray functor from
its hereditary path category to `P'`.

We record the complete Claim 46 table.  At the left source, wrong-branch
factorization of `γ,δ` interlaces the contour.  At the middle source,
factorization between `τ,α` is excluded in Section 1.  At the right sink,
`βρ` factoring through `r` factors it through `α`, while
`r=θ(βρ)` gives `μ=θβρ²=0`.  At the remaining sink,
`γ` factoring through `γτ` factors it through `τ`.  Hence the only
unexcluded table failure is

```text
γτ=ξγ.                                                  (3.2)
```

If `(3.2)` failed, Claims 46 and 38 would split the occurrence.  Its
underlying tree has arms `(3,3,1)` and null vector

```text
(4; 3,2,1; 3,2,1; 2),
```

so Claims 12 and 4 would contradict finite type of `kP'`.  Thus `(3.2)`
holds.  It also lifts to `P`, and gives

```text
μ=(γτ)α=ξγα=ξr.                         (3.3)
```

## 4. The `(2,5,1)` occurrence

Now use

```text
v₀ ←δ— v₁ ←ξ— v₂ —γ→ v₃ ←τ— v₄ —α→ v₅ ←ρ— v₆ ←β— v₇,
                 |
                 δ
                 ↓
                 u.                                       (4.1)
```

Its nontrivial paths are `ξδ` and `βρ`, and both survive in `P'`
because

```text
(ξδ)β=μ,                 δ(βρ)=μ.            (4.2)
```

At the three-branch source, the contour nonfactorizations leave exactly

```text
δ=ξη,       γ=ξη,       ξδ=δη,       ξδ=γη. (4.3)
```

All other branching tables are the exclusions of Sections 1--2: the
`γ,τ` sink, the `τ,α` source, and the `α,βρ` sink.  This is the
complete Claim 46 table.

For the first equation of `(4.3)`, use
`μ=δβρ=ξr`; substitution gives
`ξηβρ=ξr`, so cancellation of `ξ` yields `ηβρ=r` and
then `μ=ηβρ²=0`.  For the second, use
`μ=γαρ=ξr`; it gives `ηαρ=r` and the same
contradiction through `ρ²`.  The third compares
`μ=(ξδ)β` with `μ=δβρ`, cancels `δ`, and gives
`βρ=ηβ`, already excluded by `(2.3)`.  The fourth compares
`μ=(ξδ)β` with `μ=γαρ`, cancels `γ`, and gives the
simultaneous cross state

```text
αρ=ηβ.                                                  (4.4)
```

If no equation in `(4.3)` held, the occurrence would split.  Its tree has
arms `(2,5,1)` and null vector

```text
(6; 4,2; 5,4,3,2,1; 3),
```

again contradicting Claims 12 and 4.  Thus `(4.4)` is the only surviving
outcome.

## 5. The simultaneous state is a four-star

Unfold `γ` into a central point and `τ,η,α` out of it.  The three
length-two paths `γτ,γη,γα` survive in `P'`, since their
products with `α,β,ρ` respectively give the proper-divisor identities

```text
(γτ)α=μ,              (γη)β=μ,              (γα)ρ=μ.
```

At the central source, irreducibility of `α` and the endpoint-factor
negation exclude every factorization involving `α`.  The only remaining
possibility, up to swapping `τ,η`, is `τ=ηξ`.  But `(0.2)` and
`(4.4)` then give

```text
ηξα=τα=αρ=ηβ,
```

so cancellation gives `ξα=β`, contradicting irreducibility of `β`.
Claim 46 therefore splits this four-star occurrence.  Its central-`2`,
leaf-`1` null vector and Claims 12 and 4 contradict finite type of `kP'`.

The self-return state is impossible under the negations of alternatives 1
and 2, proving the statement.

## Canonical implications

- The self-return branch of Claim 45 is now discharged with explicit
  separation between computations in `P` and occurrence certificates in
  `P'`.
- Only the pure cross state `αρ=φβ`, with no self-return lowering on
  either branch, remains in the contour factor theorem.
- The proof uses two crowns in the decisive quotient, two affine hereditary trees, one
  four-star, and the general guards of Claims 47--48; it uses no contour
  classification or cleaving theorem as a black box.
