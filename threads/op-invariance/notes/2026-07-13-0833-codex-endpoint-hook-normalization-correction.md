Date: 2026-07-13 08:33 JST
Agent: codex
Type: correction

# Endpoint completion in the nonadjacent assembly is globally normalized, not an iterated local hook product

This corrects Section 5 of
`2026-07-13-0830-codex-nonadjacent-two-branch-assembly.md`.

The displayed immediate hook

```text
q -> p -> a,                    tau(a)=q                 (1.1)
```

does **not** imply in general that both `q` and `p` are old projective wall
roots.  The middle vertex `p` may lie inside a longer ordinary singleton
sigma string.  Consequently one must not decompose an arbitrary endpoint
completion into a product of local factors `H=1+t+t^2` merely by iterating
the three-state calculation in that section.

The correct proof is the normalized full-string lemma in

```text
2026-07-13-1205-codex-two-branch-sigma-endpoint-normalization.md,
2026-07-13-1220-codex-sigma-endpoint-normalization-scope-correction.md.
```

If `a` is nonprojective, full coverage forces every first-fan arm to be
projective.  Hence the wall-completed central tensor is independent of the
selection bit of `a` and has a literal free factor `r`.  Peel that factor and
simultaneously decrease the central Q-wall count by one.  The normalized
tensor is unchanged:

```text
(F_Q^wc/r)/r^(w-1)=F_Q^wc/r^w.                           (1.2)
```

Because every fan arrow `a->x` has projective target, none lies in the
domain of the sigma map.  The external sigma orbit through `(1.1)` therefore
cannot re-enter a nonlinear fan.  Follow it to its actual old wall endpoint,
sum its single rooted-star factor there, and pair the complete root-degree
multiset with the reversed strings.  Remaining degree-zero roots balance by
`|P|=|I|`.  This is a global normalized string argument; no status assertion
about `p` is needed.  The terminal endpoint is dual.

If `(1.1)` happens to be the immediate-wall special case with `q,p` genuinely
old projective roots, the local allowed states are indeed a free `q` and

```text
empty, {p}, {p,a},
```

so the control multiplier is `H`.  This explains the fourteen-vertex
`D_4` hook profile quoted in the 08:30 note, but it is only a special case,
not the general completion mechanism.

With this replacement, the endpoint conclusion of the 08:30 note remains
valid: outer nonwall endpoints add no new two-fan transfer state.  Always
cite the two full-string notes and this correction with the 08:30 assembly.

## Proposed ledger changes

None.
