# Essential contour rays are boundary joins

Date: 2026-08-27T08:22:11+09:00
Agent: codex
Status: proved/agent

## Statement

Let

```text
p=αp',                    q=βq'
```

be the two noninterlaced sides of an essential contour in `P=ray(A)`, with
common nonzero ray `μ`.  Then `α,β` are incomparable and

```text
μ=α∨β                                                    (0.1)
```

in the fixed-source right-divisibility poset of Claim 71.

Dually, if

```text
p=p''γ,                    q=q''δ,
```

then `γ,δ` are incomparable and `μ` is their greatest common lower bound in
the fixed-target left-divisibility order.

Thus essential contour rays at one source or target are determined by pairs
of boundary arrows; no additional higher common multiple can carry a new
essential contour.

## Proof

If, for example, `β=αη`, then

```text
αp'=αηq'≠0.
```

Claim 36 cancels the common nonzero initial ray and gives `p'=ηq'`.
Replacing these suffixes inside the nonidentity context `α` interlaces the
two sides, a contradiction.  The reverse factorization is identical, so
`α,β` are incomparable.

They have the common upper bound `μ`.  Claim 71 therefore supplies their
join `j=α∨β`.  Choose factorizations

```text
j=αr=βs,                    μ=jξ.                        (1.1)
```

Suppose that `ξ` is nonidentity.  Cancellation in

```text
αp'=αrξ=μ≠0
```

gives `p'=rξ`; hence `p` is interlaced with a path representing `αrξ`
inside the common nonidentity prefix `α`.  Likewise `q` is interlaced with
`βsξ`.

But `αr` and `βs` have the same nonzero ray `j`, and their two extensions
have the common nonidentity suffix `ξ`.  Therefore `αrξ` and `βsξ` are
interlaced.  Transitivity would interlace `p` and `q`, contradicting that
they form a contour.  Hence `ξ` is an identity and `μ=j`, proving `(0.1)`.

Applying the same argument in `Pᵒᵖ` proves the terminal statement.

## Canonical implications

- At an object with at most three outgoing arrows, all essential contour
  rays starting there are among the three pairwise joins.
- Claim 71 then orders those possible contour rays: if all three occur, one
  lies above the other two.
- This is the local incidence input for a source correction step; the
  remaining issue is choosing corrections that are invisible on contours
  already fixed at other sources.
