Date: 2026-08-07T14:46:39+09:00
Agent: codex
Type: focused computational audit

# The rank-three Ext¹–Ext⁴ goal is already attained

## Exact goal

The owner set the immediate target to a self-injective algebra with exactly
three simple modules carrying an indecomposable nonprojective module whose
self-Ext vanishes in degrees one through four.

## Witness and audit

The `r=3`, `q=1` member of the cyclic cover family supplies the witness over
`GF(13)`.  Let `B` be the bound-quiver algebra on vertices `1,2,3`, cycle
arrows `a:1->2`, `b:2->3`, `c:3->1`, and loops `d,e,f`, with left-to-right
path composition and relations

```text
abca=bcab=cabc=0,
d^2=e^2=f^2=0,
da=ae, eb=bf, fc=cd.
```

Let `M=aB`.  A focused QPA-Rust rerun on 2026-08-07 verified:

```text
dim B = 24,   B self-injective,
dim M = 6,    M nonprojective and indecomposable,
dim Ext_B^i(M,M), i=1,...,12
  = [0,0,0,0,2,2,0,0,0,0,2,2].
```

The presentation is basic with three vertices and no linear relations, hence
has exactly three simple modules; its cycle makes it connected.  Therefore
`Ext_B^i(M,M)=0` for `1 <= i <= 4`, while `Ext_B^5(M,M)` is two-dimensional.

The same run recomputed `End_B(B+M)`: it has four vertices, dimension 38,
dominant dimension six, infinite global dimension, regular injective
dimension six, and complete relations at the certification bound.  These are
consistency checks rather than prerequisites for the owner's immediate goal.

The direct certificate is important because the general cover-family proof
note retains a flagged sign-orientation bookkeeping gap.  The finite `r=3`
conclusion does not use that step.

Full conventions, invocation, engine versions, and output are preserved in
[`../../../results/yamdom-counterexample/rank3-ext1-4-witness.md`](../../../results/yamdom-counterexample/rank3-ext1-4-witness.md),
with local machine-readable certificate
`data/yamdom-counterexample/rank3-ext1-4-witness.json`.

## Canonical implications

- The exact rank-three Ext¹–Ext⁴ frontier is `verified-computationally` over
  `GF(13)` and needs no further witness search.
- The superseded rank-two active route remains preserved in its checkpoint
  notes but is no longer present-facing active state.
