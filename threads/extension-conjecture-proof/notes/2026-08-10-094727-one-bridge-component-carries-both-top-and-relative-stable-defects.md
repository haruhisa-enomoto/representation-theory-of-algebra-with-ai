# One bridge component carries both top and relative-stable defects

Date: 2026-08-10T09:47:27+09:00
Agent: codex
Type: simultaneous component refinement in the square universal branch

## Statement

Retain Claims 73--75 and suppose the square universal tail map extends.
For any extension

```text
H:U^r direct-sum P -> Y,       U=pAf,       r=mb,
```

write `h_1,...,h_r:U->Y` for its marked components. After an invertible
scalar change of basis among the `U`-summands, one component `h:U->Y`
satisfies both

```text
h(U) not-subset Y rad(Gamma),                              (1)
h notin P_Gamma(U,Y)+C_p(U,Y),                            (2)
```

where `P_Gamma` denotes maps through projective `Gamma=fAf`-modules and
`C_p` is Claim 65's contraction span through `pAf,fAp`.

Thus a single outgoing bridge map both survives on semisimple tops and
survives the complete relative stable quotient. Claim 75's path-compatible
mixed-Ext escape can be selected from an extension containing this same
load-bearing bridge map.

## Proof

Let

```text
L=span_k{h_1,...,h_r} subset Hom_Gamma(U,Y),
R_top={g:g(U) subset Y rad(Gamma)},
R_rel=P_Gamma(U,Y)+C_p(U,Y).                              (3)
```

Both `R_top` and `R_rel` are linear subspaces.

Claim 74 says that not every marked component is radical, so

```text
L not-subset R_top.                                       (4)
```

Also

```text
L not-subset R_rel.                                       (5)
```

Indeed, if every `h_i` belonged to `R_rel`, then precomposing them with the
marked components of `X_T->U^r direct-sum P`, and adding the `P`-component
of `H`, would put the universal tail map in
`P_Gamma(X_T,Y)+C_p(X_T,Y)`. This contradicts Claim 65.

By (4)--(5), `L intersect R_top` and `L intersect R_rel` are two proper
linear subspaces of `L`. A vector space is not the union of two proper
linear subspaces over any field. Choose

```text
h in L \ (R_top union R_rel).                             (6)
```

Write `h=sum_i lambda_i h_i` with the coefficient row `lambda` nonzero.
Extend `lambda` to an invertible scalar matrix in `GL_r(k)`. The associated
automorphism of `U^r` makes `h` one marked component. Applying the same
basis change to the marked target block preserves Claim 73's identity
normal form. Equations (1)--(2) follow from (6).

## Boundary exposed

The square-branch witness is not a superposition in which top visibility
and stable nontriviality live in unrelated marked directions. One bridge
map carries both. Its induced comparison of minimal resolutions therefore
has a unit on some corner top and cannot be removed by projective or Morita-
contraction corrections at degree zero.

The unresolved step is higher ancestry: a top-unit, relatively stable map
between `U` and the correction tail may still acquire radical comparison
matrices at all later degrees. Showing that a unit reappears at a return
vertex would close the square branch; support alone does not ensure it.

## Canonical implications

- One marked bridge component simultaneously detects Claims 65 and 74.
- The path-compatible mixed escape in Claim 75 is carried by an extension
  with a genuinely relative-stable outgoing bridge map.
- The remaining loss occurs under higher syzygy comparison, not in choosing
  a marked direction.
