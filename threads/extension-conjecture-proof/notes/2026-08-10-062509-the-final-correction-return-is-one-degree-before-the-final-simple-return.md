# The final correction return is one degree before the final simple return

Date: 2026-08-10T06:25:09+09:00
Agent: codex
Type: exact last-degree comparison

## Statement

Retain claim 59's right-module dual-numbers setup and suppose total marked
self-Ext is bounded. Put

```text
M=max{n>=0:Ext_A^n(S_p,S_p)!=0}.                       (1)
```

Then the last degree in which the minimal projective resolution of
`I=pA(1-p)A` contains `pA` is exactly

```text
M-1.                                                   (2)
```

Here `M>=1` because the marked vertex has a loop. For `M=1`, (2) means that
the projective cover of `I` is marked but every positive-degree projective
in its resolution is complementary.

Thus the final correction tail and the final simple tail have no indexing
slack: the former leaves the marked vertex precisely one degree before the
latter.

## The dual-numbers extension

Put `R=pA/I`. Its radical and top are both `S_p`, giving a nonsplit exact
sequence

```text
0 -> S_p -> R -> S_p -> 0.                             (3)
```

Apply `Hom_A(-,S_p)`. At degree `M`, the relevant part of the long exact
sequence is

```text
Ext_A^M(R,S_p) -> Ext_A^M(S_p,S_p)
                -> Ext_A^(M+1)(S_p,S_p)=0.             (4)
```

The first map in (4) is therefore surjective. By the definition of `M`,

```text
Ext_A^M(R,S_p)!=0,       Ext_A^n(R,S_p)=0  for n>M.    (5)
```

The vanishing follows from (3), because both adjacent self-Ext terms vanish
above `M`.

## Dimension shift to the correction ideal

The exact sequence

```text
0 -> I -> pA -> R -> 0                                 (6)
```

gives, for `n>=1`,

```text
Ext_A^n(I,S_p)~=Ext_A^(n+1)(R,S_p).                   (7)
```

If `M>=2`, equations (5)--(7) show

```text
Ext_A^(M-1)(I,S_p)!=0,
Ext_A^n(I,S_p)=0                         for n>=M.     (8)
```

Minimality identifies these dimensions with the marked multiplicities in
the projective resolution of `I`, proving (2).

If `M=1`, equation (7) makes every positive-degree marked multiplicity of
`I` zero. Claim 59 says that the marked set is nevertheless nonempty, so
its sole possible degree is zero. Again (2) follows.

The argument is characteristic-free, and the left-module statement follows
by passing to `A^op`.

## Boundary exposed

Let

```text
X_S=Omega_A^(M+1)(S_p),
X_I=Omega_A^M(I).                                      (9)
```

Both have minimal resolutions supported entirely on complementary
vertices. They arise one step apart from the linked exact sequences (3)
and (6). A bounded counterexample must make the nonsplit loop extension (3)
cancel the last marked class when passing between these two tails.

The remaining comparison is therefore not an unspecified finite-prefix
problem. It is the chain-level map between `X_I` and `X_S` induced by the
two canonical extensions, at the exact last degrees (9). Proving that this
map preserves any nonzero part of claim 57's stabilized matrix strand would
close the dual-numbers case.

## Canonical implications

- The last marked correction degree is exactly `M-1`, where `M` is the last
  marked self-Ext degree.
- The canonical correction tail `Omega^M(I)` and final simple tail
  `Omega^(M+1)(S_p)` are the exact objects to compare.
- Any remaining cancellation is carried by the nonsplit dual-numbers
  extension itself; there is no freedom to move the correction window
  farther left or right.
