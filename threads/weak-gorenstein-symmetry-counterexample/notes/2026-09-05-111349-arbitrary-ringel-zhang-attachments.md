# Arbitrary one-point attachments to Ringel--Zhang algebras satisfy weak Gorenstein symmetry

Date: 2026-09-05T11:13:49+09:00
Agent: Codex
Status: proved/agent

## Statement

Let `k` be any field, let `q in k` have infinite multiplicative order, and put

```
C = k<x,y,z>/(x^2,y^2,z^2,yz,xy+q yx,xz-zx,zy-zx).
A = [[k,N],[0,C]],
```

where `N` is an arbitrary finite-dimensional right `C`-module. Then precisely
one of the following holds:

1. Every semi-Gorenstein-projective module on either side of `A` is projective.
2. `A` is neither left nor right weakly Gorenstein.

In particular, `A` satisfies weak Gorenstein symmetry. There is no hypothesis
on the socle, projective dimension, syzygy growth, or ultimate closure of `N`.
The assertion concerns this one-point construction and this core; it does
not settle weak Gorenstein symmetry for arbitrary algebras.

There is an exact rank criterion for the alternative. Write `d=dim_k N`.
For each positive integer `t`, let `B,T` be two independent generic `t` by `t`
matrices over `k`, and let `rho_t` be the rank, over the field of rational
functions in their entries, of

```
N^t -> N^t,       n |-> n H(B,T),
H(B,T) = x I_t + y B + z T.
```

Rows in `N^t` are multiplied using the right action of `C` on `N`.
Then `2 rho_t <= d t` for every `t`. Alternative 2 holds exactly when
`2 rho_t = d t` for some `t`. Otherwise alternative 1 holds.
This is an equivalence, not a claimed finite bound on the matrix sizes to test.
For `N=0`, the conclusion follows directly from `A=k x C`; below assume `d>0`.

## The source input: constant free ranks

The algebra `C` is split local, has basis `1,x,y,z,yx,zx`, and has
`J^3=0` and `soc(_C C)=soc(C_C)=J^2`, of dimension two.
The exact literature input is Ringel--Zhang, *Gorenstein-projective modules
over short local algebras*, arXiv:1912.02081v6,
`source/arxiv-source.tex`, lines 305--313, Theorem 1.4(1).
For an indecomposable nonprojective torsionless semi-Gorenstein-projective
module, it gives the same dimension vector `(t,2t)` for every syzygy.
The proof at lines 2070--2113 also makes explicit that the tops stay constant.
The theorem applies to the opposite algebra as well.

Consequently every nonprojective semi-Gorenstein-projective `C`-module on
either side has an eventually constant positive Betti sequence. To see this
for a decomposable module, decompose its first syzygy, apply the theorem to
its nonprojective summands, and discard the projective summands after one
more syzygy. The eventual free rank is a positive integer `t`.

## A bound for every square radical matrix

Set

```
Phi(B,T) = (q B, -T (I+B)^(-1)),
Psi(B,T) = (q^(-1) B, -T (I+q^(-1) B)).
```

These are inverse birational transformations. Direct multiplication using
the relations of `C` gives

```
H(Phi(B,T)) H(B,T) = 0.
```

In fact the `yx` coefficient of the product is `qB-qB`, and the `zx`
coefficient is `T-T(I+B)^(-1)-T(I+B)^(-1)B`.
Both factors have generic rank `rho_t` on `N^t`, because `Phi` is birational.
Their product being zero proves `2 rho_t <= d t`.

The same `rho_t` bounds the rank on `N^t` of **every** matrix in `Mat_t(J)`,
including matrices with quadratic entries. Write such a generic matrix as

```
x E + y B + z T + yx D + zx F.
```

On the dense open set where `E` is invertible, right multiplication by the
scalar matrix `E^(-1)` makes its `x` coefficient the identity. Rename the
other coefficients. Now right multiplication by the invertible matrix

```
U = I + y (D/q) + z (-F-TD/q)
```

removes both quadratic coefficients. The result is `H(B,T)`. The matrix
`U` is invertible since it is the identity modulo `Mat_t(J)`.
Thus the generic rank of all radical matrices is `rho_t`. Every
specialization has rank at most this generic rank, including those with
singular `x` coefficient. This last assertion follows from the vanishing
of the larger minors as polynomial identities.

This bound applies to both relevant complexes. A tensor differential in a
minimal left free resolution acts on `N^t` by a radical matrix. So does a
Hom differential after applying `Hom_C(-,N)` to a minimal right free
resolution. At an exact position between equal free ranks `t`, the sum of
the ranks of two consecutive maps is `dt`. Exactness therefore forces

```
dt <= 2 rho_t <= dt.
```

No normalization of the actual resolution, and no assumption that its
differentials have only linear entries, is needed.

## Explicit modules with square presentations

We next show that equality for one matrix size constructs bad modules on
both sides. The necessary core calculations are given here for arbitrary
matrix size, rather than inferred from the three-dimensional examples.

For matrices `B,T` over a field containing `k`, define

```
W(B,T) = coker(C^(1 x t) --right H(B,T)--> C^(1 x t)),  left C-module;
L(B,T) = coker(C^(t x 1) --left H(B,T)--> C^(t x 1)),   right C-module.
```

All scalar extensions of `C` are understood in these formulas.
Left multiplication by `H(B,T)` on columns of `C` always has rank `3t`.
Its image has `t` independent linear generators, and its quadratic image
is all of `(J^2)^t`: multiplication of the domain by `y` supplies the
`yx` coordinates and multiplication by `z` supplies the `zx` coordinates.
Right multiplication by `H(B,T)` on rows has rank

```
2t + rank [ T ; I+B ],
```

where the bracket is vertical stacking. Indeed its quadratic image has
arbitrary `yx` coordinates, while its `zx` coordinates are the sum of the
row spaces of `T` and `I+B`.

It follows that, whenever `I+B` is invertible,

```
Omega W(B,T) = W(Phi(B,T)).
```

There is also, without a condition on `B,T`, an identity

```
Omega L(B,T) = L(Psi(B,T)).
```

The products of consecutive presentation matrices are zero; the stated
rank calculations prove exactness and minimality. In the cases in use,
all these modules have dimension `3t` and radical square zero.

The following two choices supply the required non-Gorenstein modules.

**Left choice.** Suppose `B` is diagonal with entries `-q^(s_j)`, where
all `s_j>=1`. Every `I+q^i B`, `i>=0`, is invertible. Iterating `Phi`
therefore gives an exact left resolution; its dual is exact by the
unconditional rank `3t` calculation for left multiplication. Thus
`W(B,T)` is semi-Gorenstein-projective.

It is not Gorenstein-projective. Here is the torsionlessness calculation
that detects the end of the backwards sequence. A homomorphism from
`W(B,T)` to `C` is specified, on the top generators, by a column

```
x a + y b + z c + (arbitrary quadratic terms),
b = q^(-1) B a,       c = -T (I+q^(-1) B) a.
```

The images lie in `J` since the domain is annihilated by `J^2`.
On the `z` part of the radical, these maps have values given by
`(I+q^(-1)B)a` in the `zx` coordinates. If `I+q^(-1)B` is singular,
a nonzero linear combination of the `z` generators is killed by every
map to `C`. These generators are independent in the quotient, since its
linear relations eliminate the `x` generators. Thus the module is not
torsionless.

Apply `Psi` backwards `min(s_j)-1` times. All the matrices required to
reverse these steps are invertible. The resulting left module is still
semi-Gorenstein-projective, but its `B` has eigenvalue `-q`, so it is not
torsionless. The original `W(B,T)` is a syzygy of this module, and cannot
be Gorenstein-projective.

We use here the elementary fact that a semi-Gorenstein-projective module
with a Gorenstein-projective syzygy is Gorenstein-projective. For one
syzygy, push out `0->G->P->X->0` along a projective embedding
`0->G->Q->G'->0` from a complete resolution of `G`. The two resulting
sequences split because `Ext^1(X,Q)=Ext^1(G',P)=0`. Hence `X` is a
summand of a Gorenstein-projective module. Iterate for more syzygies.

**Right choice.** Suppose `B` is diagonal with entries `-q^(-s_j)`,
all `s_j>=1`, and `T` is invertible. Iterating `Psi` preserves the
invertibility of `T`. The resulting right resolution and its dual have
all differential ranks `3t`. Thus `L(B,T)` is semi-Gorenstein-projective.

To see that it is not Gorenstein-projective, apply `Phi` backwards
`min(s_j)` times. The resulting matrix `B_0` has eigenvalue `-1`, and
`T_0` remains invertible. Its right module is still semi-Gorenstein-
projective: all the subsequent `Psi` iterates have invertible `T`, so
the same rank argument applies, including the starting position.
But this starting module is not torsionless. A map to `C` is specified
by a row `x a+y b+z c` plus arbitrary quadratic terms satisfying

```
b=q a B_0,       c(I+B_0)=-a T_0.
```

Thus `a=-c(I+B_0)T_0^(-1)`. For a nonzero column
`v in ker(I+B_0)`, the nonzero combination of `z` generators with
coefficients `T_0 v` is annihilated by every such map. The original
`L(B,T)` is a syzygy of this non-torsionless semi-Gorenstein-projective
module, so the preceding pushout argument again excludes Gorenstein
projectivity.

## Making all attachment differentials exact over a finite field extension

Assume `2 rho_t=dt`, and put `r=rho_t`. Simultaneous conjugation of `B,T`
does not change the rank on `N^t`. Matrices `B` with distinct eigenvalues
are dense after algebraic closure. Consequently there is a nonzero
`r`-minor

```
h(lambda_1,...,lambda_t,T)
```

of the action matrix with `B=diag(lambda_1,...,lambda_t)`. Its degree
in the entries of `T` is at most `r`.

Choose a subfield `k_0` finitely generated over its prime field containing
`q` and the action matrices of `N`. The polynomial `h` has coefficients
in `k_0`. The sets of positive powers and of negative powers of `q` are
both infinite. Their Cartesian powers are Zariski dense. We may therefore
choose distinct positive integers `s_j` such that
`h(-q^(s_1),...,-q^(s_t),T)` is not identically zero in `T`. For a
simultaneous shift of all `s_j`, this remains true except at finitely many
shifts: take a coefficient of `h` that is nonzero at the chosen tuple and
evaluate it at `(v lambda_1,...,v lambda_t)`, a nonzero polynomial in `v`.
Shift far enough that it stays nonzero at every subsequent positive shift.
The identical argument with negative powers gives a right-choice tuple
with this property at every subsequent negative shift.

Along either resolution, `B_i` is this scalar multiple of the chosen
diagonal matrix, and `T_i=T D_i` for an invertible diagonal matrix `D_i`
over `k_0`. Thus every polynomial `h(B_i,T D_i)` is nonzero, and all have
degree at most `r` in the `t^2` entries of the starting matrix `T`.
Include `det T` among the polynomials to be kept nonzero.

These countably many conditions admit a simultaneous specialization over
a **finite** extension of `k`. This does not require `k` to be uncountable.
For completeness, put `D=r+t`, enumerate the entries of `T` by
`j=0,...,t^2-1`, and replace the `j`-th entry by `a^((D+1)^j)`.
For polynomials of degree at most `D` in each entry, distinct monomials
give distinct powers of `a`. Every polynomial under consideration remains
a nonzero univariate polynomial of degree less than `(D+1)^(t^2)`.
Choose `a` algebraic over `k_0` of larger degree. Such elements exist
because a finitely generated field has finite extensions of unbounded
degree. One can use extensions of its finite constant field in positive
characteristic, or extensions of its number field of algebraic constants
in characteristic zero. Embed the chosen algebraic element in an
algebraic closure of `k`, and set `K=k(a)`. The extension `K/k` is finite.

All the required minors are now nonzero. Every attachment differential
along the chosen left and right resolutions has rank `r=dt/2`.
Consecutive products are zero, so

```
Tor_i^(C_K)(N_K,W)=0,     Ext_(C_K)^i(L,N_K)=0       for every i>=1.
```

Here `W` and `L` are the non-Gorenstein semi-Gorenstein-projective
modules from the preceding section.

## Transfer to the attachment and to the original field

For any finite-dimensional core `C`, write
`F(W)=(N tensor_C W,W,id)` and `J(L)=(0,L,0)`.
The corrected coextension classification in claim 3 makes `F(W)`
semi-Gorenstein-projective under the displayed Tor condition. For `J(L)`,
the identities

```
Ext_A^i(J(L),e_2 A)=Ext_C^i(L,C),
Ext_A^i(J(L),e_1 A)=Ext_C^i(L,N)
```

give the corresponding right assertion.

Neither induced module is Gorenstein-projective. For the left assertion,
restriction to the `C` component of a complete projective `A`-resolution
is an exact complex of projective `C`-modules. Each restricted cycle is
semi-Gorenstein-projective over `C`, by claim 3 applied to the original
cycle. Therefore the restricted complex is also Hom-exact against `C`.
In particular, `F(W)` Gorenstein-projective would imply `W`
Gorenstein-projective.

For the right assertion, take a minimal complete projective resolution
of `J(L)`, splitting off projective and contractible summands if necessary.
Its differentials have zero maps on the first-vertex components: those
components of `e_1A` are `k`, and every radical map has zero component
there. Exactness forces every term to be a sum of `e_2A`. Restricting to
`C` and applying `Hom_A(-,e_2A)` now gives a complete projective
`C`-resolution. Thus `J(L)` Gorenstein-projective would imply `L`
Gorenstein-projective.

Finally, for a finite field extension `K/k` and any finite-dimensional
`k`-algebra `R`, restriction from `R_K` to `R` preserves and reflects
Gorenstein projectivity, and preserves semi-Gorenstein projectivity.
Here is a verification that does not assume separability. Choose a nonzero
linear functional `ell:K->k`. The pairing `(a,b)|->ell(ab)` is nondegenerate,
so `Hom_R(R_K,R)` is the usual Frobenius bimodule `R_K`. Adjunction yields

```
Hom_R(Res X,R) = Res Hom_(R_K)(X,R_K),
Ext_R^i(Res X,R) = Res Ext_(R_K)^i(X,R_K),
```

up to the isomorphisms determined by `ell`. The same holds on the opposite
side, and the two dual identifications respect the evaluation maps into
double duals. Apply the characterization of finite Gorenstein-projective
modules by reflexivity and positive Ext vanishing for the module and its
dual. All three conditions are equivalent before and after restriction.
Thus the two bad modules over `A_K` restrict to two bad finite-dimensional
modules over the original `A`.

The characterization just used is also stated in Ringel--Zhang,
*Gorenstein-projective and semi-Gorenstein-projective modules*,
arXiv:1808.01809v4, `source/arxiv-source.tex`, lines 410--417, as
conditions (G1)--(G3).

## Exhausting the alternatives

Suppose a nonprojective semi-Gorenstein-projective left `A`-module exists.
By claim 3 it has a summand `F(W)` with `W` a nonprojective
semi-Gorenstein-projective `C`-module and `Tor_(>0)^C(N,W)=0`.
Its minimal free resolution over `C` has eventually constant rank `t>0`.
The square-radical-matrix bound and tensor exactness force `2 rho_t=dt`.
The preceding construction makes `A` fail weak Gorensteinness on both sides.

Likewise, the first syzygy of a semi-Gorenstein-projective right
`A`-module `Y` has the form `J(L)`, where
`Ext_C^(>0)(L,C)=Ext_C^(>0)(L,N)=0`. If `L` were projective, the
projective-cover sequence of `Y` would split, so `Y` would be projective.
For nonprojective `Y`, the right `C`-module `L` therefore has eventually
constant positive free rank. Hom exactness forces equality for that rank,
and again both weak Gorenstein properties fail.

If there is no equality for any rank, these arguments show that all
semi-Gorenstein-projective modules on both sides are projective. This
proves the theorem and the rank criterion.

## Why scalar presentation tests are insufficient

There is a small exact example with `rho_1<d/2` but `rho_2=d`.
Let `N` have a three-dimensional top and three-dimensional radical, with
`J^2` acting as zero. On the map from top to radical, let `x,y,z` act by

```
X = [ 0  1  0 ]    Y = [ 0  0  1 ]    Z = [ 0  0  0 ]
    [-1  0  0 ]        [ 0  0  0 ]        [ 0  0  1 ]
    [ 0  0  0 ],       [-1  0  0 ],       [ 0 -1  0 ].
```

These matrices define a right `C`-module because all products of two
radical actions are zero. The scalar matrix `X+bY+cZ` has rank two
generically, so `rho_1=2`, while `d=6`.

For matrix coefficients `B,T`, the nonzero block of the action is, after
reordering coordinates,

```
[ 0   I   B ]
[-I   0   T ]
[-B  -T   0 ].
```

This block is invertible exactly when `TB-BT` is invertible: its kernel
equations give `v=-Bw`, `u=Tw`, and `(TB-BT)w=0`.
For `t=2`, take `B=diag(-q,-q^2)` and `T=[[0,1],[1,0]]`. The commutator
is invertible since `q != q^2`. Hence `rho_2=6`.
The corresponding thirteen-dimensional attachment fails weak
Gorensteinness on both sides by the theorem. Its socle has exactly half
the dimension of `N`, so the strict socle certificate does not apply.
This is a hand calculation, not a finite computational extrapolation.

## Canonical implications

- All one-point attachments `[[k,N],[0,Lambda(q)]]` with `q` of infinite
  multiplicative order are excluded as counterexamples, with arbitrary `N`.
- The exclusion includes higher-rank and nonlinearly presented witnesses;
  checking only the rank of `x+b y+c z` on `N` would not suffice.
- The unbounded-resolution route for other cores, and constructions with
  interaction in both directions between vertices, are not decided here.
- Weak Gorenstein symmetry for arbitrary Artin algebras remains open.
