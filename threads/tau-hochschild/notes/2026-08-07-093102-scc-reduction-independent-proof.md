Date: 2026-08-07T09:31:02+09:00
Agent: codex
Type: proof

# Independent strongly-connected-component reduction for tauHC

## Statement

Let `A=kQ/I` be a split basic bound-quiver algebra.  For a strongly
connected component `C` of `Q`, put

```text
e=sum_{x in C} e_x,                 A_C=eAe.
```

Then:

1. for vertices `x,y in C`, restriction to the component preserves all
   simple Ext groups,

   ```text
   Ext_A^n(S_x,S_y) = Ext_{A_C}^n(S_x,S_y)       for every n>=0;       (1)
   ```

2. if `gldim(A)=infinity`, then `gldim(A_C)=infinity` for at least one
   strongly connected component `C`;
3. consequently, if every strongly connected bound-quiver algebra of
   infinite global dimension has infinite co+ global dimension, then the
   same is true for every bound-quiver algebra.

This is an independent agent proof for the current proof-only campaign.  It
does not use the 2026 Armenta sources.

## Convexity of a component

A strongly connected component is convex in `Q`: if a path starts and ends
in `C`, every vertex on the path belongs to `C`.  Indeed, every intermediate
vertex is reachable from a vertex of `C` and can reach a vertex of `C`; the
strong connectivity inside `C` then makes it mutually reachable with every
vertex of `C`.

It follows that `A_C` is the bound-quiver algebra obtained by restricting
`Q` and `I` to `C`.  In particular,

```text
e_y A_C e_x = e_y A e_x                         (x,y in C).   (2)
```

## Preservation of minimal resolutions

Fix `x in C` and a minimal left `A`-projective resolution

```text
... -> P_2 -> P_1 -> P_0 -> S_x -> 0.                           (3)
```

If `Ae_z` is an indecomposable summand of some `P_n`, then there is a
directed path in `Q` from `x` to `z`.  This follows by induction on `n`.
For `n>0`, the restriction of the differential to `Ae_z` has a nonzero
component into some summand `Ae_w` of `P_(n-1)`: otherwise `Ae_z` would lie
in the kernel, hence in the image of the next minimal differential and thus
inside `rad(P_n)`, which is impossible.  A nonzero map

```text
Ae_z -> Ae_w
```

is represented by a nonzero element of `e_z A e_w`, and therefore gives a
quiver path from `w` to `z`.  The inductive path from `x` to `w` completes
the claim.

Apply the exact functor `e(-)` to (3).  For `z in C`,
`e(Ae_z)=A_C e_z` is an indecomposable projective `A_C`-module.  For
`z` outside `C` which occurs in (3), one has `eAe_z=0`: otherwise there
would be a path from `z` back to `C`, while the preceding paragraph gives a
path from `C` to `z`, putting `z` in the same strongly connected component.
Thus `eP_n` consists exactly of the summands of `P_n` labelled by vertices
of `C`.

The complex `eP` is exact, resolves `S_x`, and remains minimal because

```text
rad(A_C)=e rad(A) e.
```

It is therefore the minimal `A_C`-projective resolution of `S_x`.  The
multiplicity of `A_C e_y` in degree `n` equals the multiplicity of `Ae_y`
in (3).  Since the algebra is split basic, applying `Hom(-,S_y)` proves
(1).

## Detection of infinite global dimension

Suppose every component algebra `A_C` has finite global dimension.  We show
that `A` then has finite global dimension, by induction on the number of
components.

Choose a sink component `C` in the condensation quiver and put `f=1-e`.
There is no path from `C` to its complement, so `fAe=0` and

```text
A = [ fAf    0  ]
    [ eAf   eAe ].                                               (4)
```

The upper-left algebra `fAf` has the remaining strongly connected
components and has finite global dimension by induction; `eAe` has finite
global dimension by hypothesis.  The off-diagonal bimodule `eAf` has finite
projective dimension as a left `eAe`-module.  The elementary triangular-
matrix resolution construction now gives finite projective dimension for
every left `A`-module: resolve its `fAf`-part, lift those projectives through
(4), and resolve the resulting `eAe`-module kernels.  Hence `gldim(A)` is
finite.  The contrapositive proves assertion 2.

## Lifting the co+ witness

Let `C` have infinite global dimension and suppose the strongly connected
case of the desired theorem supplies `x,y in C` with

```text
e_y A_C e_x != 0,
Ext_{A_C}^n(S_x,S_y) != 0 for infinitely many n.
```

Equations (1)--(2) give the identical Peirce and Ext conditions over `A`.
Thus the same pair is a co+ witness for `A`.  This proves assertion 3.

## Boundary

The split-basic core is therefore reduced to the case in which `Q` is
strongly connected.  Strong connectivity of the ordinary quiver does not
make every Peirce component nonzero: a path can be killed by the relations.
The remaining theorem must show that some Ext-infinite simple pair is joined
by a path which survives in `A`; the SCC reduction does not provide that
support-survival step.

## Canonical implications

- For the current `tauHC_all` proof, it is enough first to prove the
  split-basic theorem for strongly connected bound quivers.
- The Ext comparison and lifting use only minimal projective resolutions and
  component convexity; they are independent of the excluded historical
  literature in claims 4--6.
