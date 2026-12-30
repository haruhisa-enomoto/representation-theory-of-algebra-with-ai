Date: 2026-08-18T09:03:06+09:00
Agent: Codex (GPT-5)
Type: proof

# The representation-scheme obstruction space contains every module-deformation obstruction

## Result and exact source statement

Let `k` be an algebraically closed field, let `A` be a finitely generated
associative `k`-algebra, let `B=V_n(A)` be the coordinate ring of the scheme
of `n`-dimensional representations of `A`, and let `f:B->k` correspond to a
representation `rho:A->M_n(k)` and its module `M=k^n`.  Ardizzoni, Galluzzi,
and Vaccarino construct an injection

```text
alpha: Harr^2(B,_f k) -> H^2(A,_rho M_n(k)_rho) = Ext_A^2(M,M).
```

Their complete formal conjecture is:

> The image of the embedding
> `Harr^2(V_n(A),{_f k}) -> Ext^2(M,M)` contains the subspace of
> `Ext^2(M,M)` of the obstructions to integrate the infinitesimal
> deformations of `M`.

This is the unnumbered conjecture in Ardizzoni--Galluzzi--Vaccarino,
*A new family of algebras whose representation schemes are smooth*,
[arXiv:1307.4304v3](https://arxiv.org/abs/1307.4304v3), source lines
178--184.  It is true at its full stated scope.  More strongly, the Harrison
and module obstruction classes agree under `alpha` for every small extension
of commutative local deformation bases.

Status: `proved/agent`.

## Stronger small-extension statement

Let

```text
0 -> I -> R' -> R -> 0                                      (1)
```

be a small extension of finite-dimensional local commutative `k`-algebras,
so `m_(R') I=0`, and let `g:B->R` be a deformation of the point `f`.  Denote
the corresponding representation by

```text
rho_R = M_n(g) eta : A -> M_n(R),                            (2)
```

where `eta:A->M_n(B)` is the universal representation.  Then the obstruction
classes to lifting (2) and `g` across (1) satisfy

```text
o_A(rho_R,R'/R)
  = (alpha tensor id_I)(o_B(g,R'/R))                         (3)
```

under the standard identification

```text
H^2(A,_rho M_n(k)_rho) = Ext_A^2(M,M).
```

Here the coefficient spaces with `I` are identified componentwise with the
displayed cohomology groups tensored over `k` with `I`.

## Proof

Choose a unital `k`-linear lift `g_tilde:B->R'` of `g`.  Its multiplicativity
defect

```text
omega(x,y) = g_tilde(xy)-g_tilde(x)g_tilde(y)                (4)
```

lies in `I`.  Associativity makes `omega` a Hochschild `2`-cocycle, and the
commutativity of `B` and `R'` makes it symmetric.  Since (1) is small, the
`B`-action on `I` factors through `f:B->k`.  Thus

```text
[omega] in Harr^2(B,_f k) tensor_k I
```

is the obstruction `o_B(g,R'/R)`.  Changing the linear lift changes `omega`
by a coboundary, and its class vanishes exactly when `g` has an algebra-map
lift to `R'`.

Use `g_tilde` entrywise to lift (2) linearly:

```text
rho_tilde = M_n(g_tilde) eta : A -> M_n(R').                 (5)
```

Write `eta(a)=(a_ij)` and `eta(b)=(b_ij)`.  Because `eta` is an algebra map,
the `(i,j)` entry of the multiplicativity defect of (5) is

```text
(rho_tilde(ab)-rho_tilde(a)rho_tilde(b))_ij
  = sum_l [g_tilde(a_il b_lj)-g_tilde(a_il)g_tilde(b_lj)]
  = sum_l omega(a_il,b_lj).                                  (6)
```

This is not merely cohomologous to the image cocycle: it is exactly the
cocycle defining `alpha`.  Indeed, if `sigma:B->B_omega` is the linear
section of the commutative square-zero extension represented by `omega`, the
paper applies matrices to obtain a section `sigma_n`.  For matrices
`X=(x_ij)` and `Y=(y_ij)`, the cocycle of that matrix extension is

```text
omega_n(X,Y)_ij
  = [sigma_n(XY)-sigma_n(X)sigma_n(Y)]_ij
  = sum_l omega(x_il,y_lj).                                  (7)
```

The paper defines `alpha([omega])` by precomposing (7) with
`eta tensor eta`.  Equations (6)--(7) therefore give (3) on cocycle
representatives.  In particular every actual module-deformation obstruction
belongs to `im(alpha) tensor I`.

Finally, the attempt to integrate an infinitesimal one-parameter deformation
uses the successive small extensions

```text
k[t]/(t^(r+1)) -> k[t]/(t^r).
```

Formula (3) applies at every stage.  Hence each Gerstenhaber obstruction, and
therefore the linear span of all such obstructions inside `Ext_A^2(M,M)`, is
contained in `im(alpha)`.  This proves the conjecture.

The source uses the same defect convention as (4), namely
`sigma(xy)-sigma(x)sigma(y)`.  Reversing the common convention changes both
sides of (3) by the same sign and does not affect the image containment.

## Source and audit locators

- Exact conjecture and setup: arXiv source lines 178--184.
- The Harrison-to-Hochschild injection and its cocycle representative: lines
  326--365, especially 354--364.
- The paper's definition of module deformations and placement of their
  obstructions in `Ext_A^2(M,M)`: lines 594--607.
- The representability dictionary identifying module deformations with
  deformations of the corresponding representation-scheme point: lines
  632--646.

The local source catalog contains no later source claiming a resolution of
this exact conjecture.  The proof above was checked both by the explicit
entrywise formula (6) and by the equivalent pullback-extension description:
the commutative extension obtained by pulling (1) back along `g`, after
applying `M_n(-)` and pulling back along `eta`, is precisely the associative
extension whose class is the module obstruction.

## Canonical implications

- Add the obstruction-image conjecture to the umbrella catalog as
  `proved/agent` at full scope.
- Exclude it from future target selection unless the owner requests an
  independent audit or publication treatment.
