# A periodic obstruction for unbalanced Kronecker extensions

Date: 2026-09-05T13:16:49+09:00
Agent: Codex
Status: proved/agent; the separately identified finite checks are verified-computationally

## Construction and statement

Let `k` be any field and `r>=2`. Let `A_r` have vertices `0,1`, arrows
`a,b:0->1` and `c_0,...,c_{r-1}:1->0`, and relations

```text
a c_i = b c_{i+1}       (0<=i<r-1),
a c_{r-1}=0,           b c_0=0,
c_i b=0                (0<=i<r).
```

Products are in traversal order; all modules below are right modules.
Write `P_i=e_i A_r`. For `m>=1`, define

```text
sigma_m : P_1^m -> P_0^(m+1),
(sigma_m)_{ij} = b if i=j, a if i=j+1, and 0 otherwise,
N_m = coker sigma_m.
```

Thus `sigma_m` is a rectangular band matrix with `b` on its diagonal
and `a` immediately below it.

**Theorem.** For every `m>=r-1`, the module `N_m` is indecomposable,
has endomorphism ring `k`, and has dimension vector `(m+1,m+2)`.
The module `N_{r-1}` is self-orthogonal of projective dimension one.
For every `m>=r`, the module `N_m` has infinite projective dimension and

```text
Ext^1(N_m,N_m) = Ext^2(N_m,N_m) = 0,
dim_k Ext^i(N_m,N_m) = m-r+1    for odd i>=3,
Ext^i(N_m,N_m) = 0             for even i>=4.
```

In particular, none of the modules `N_m`, `m>=r`, is self-orthogonal.
Vanishing in the first two degrees does not continue to degree three.

## The algebra and a periodic module

The ideal `I=(c_0,...,c_{r-1})` is square zero. Indeed,
`c_i a c_j=c_i b c_{j+1}=0` for `j<r-1`, while
`c_i a c_{r-1}=0`; also every `c_i b` is zero. A basis of `A_r` is

```text
e_0,e_1,a,b;
c_i, c_i a                         (0<=i<r);
b c_i, b c_i a                     (1<=i<r).
```

One way to verify independence is to form the split extension `B semidirect I`,
where `B=k(0=>1)`. At either right corner, left multiplication by `a,b`
on `k^r -> k^(r-1)` has matrices

```text
L_a = [I_(r-1)  0],       L_b = [0  I_(r-1)].
```

Right multiplication by `a` identifies the two corresponding corner
spaces, and right multiplication by `b` is zero. These commuting left
and right actions give precisely the displayed basis and relations.
Consequently

```text
dim A_r=4r+2,
dim P_0=dim P_1=(r,r+1),
dim I_00=dim I_01=r-1,      dim I_10=dim I_11=r.
```

In particular these extensions do not satisfy the bijective-left-action
hypothesis of claim 63.

Let `K` have dimension vector `(1,1)`, with `a` the identity and all
other arrows zero. Put `L=bA_r`. The displayed bases give exact sequences

```text
0 -> L -> P_0 -> K -> 0,
0 -> c_0 A_r -> P_1 --b--> L -> 0,
c_0 A_r isomorphic to K.
```

The maps onto `K,L` are projective covers, and
`dim L=(r-1,r)`. Hence

```text
Omega K=L,       Omega L=K.
```

Neither is projective. Equivalently, a minimal projective resolution of
`K` alternates multiplication by `b` and `c_0`. This proves the claimed
nonzero two-periodic tail without extrapolating from a finite resolution.

## Kernel of the band presentation

Modulo `I`, the map `sigma_m` is the usual injective presentation over
the ordinary Kronecker algebra `B`, with cokernel of dimension vector
`(m+1,m+2)`. Therefore its kernel over `A_r` is contained in `(P_1 I)^m`.

At either vertex, the restriction to this ideal part is the same map

```text
(k^r)^m -> (k^(r-1))^(m+1),
```

with diagonal `L_b` and subdiagonal `L_a`. Write a vector in its domain
as `(v_0,...,v_{m-1})`, with coordinates `v_{j,l}`, `0<=l<r`.
The first block row sets `v_{0,l}=0` for `l>=1`; the interior rows give

```text
v_{j,l+1} = -v_{j-1,l}.
```

Writing `x_j=v_{j,0}`, the solutions are
`v_{j,l}=(-1)^l x_{j-l}`, with negative-index `x` equal to zero.
The last row forces `x_{m-r+1},...,x_{m-1}` to vanish. For `m>=r-1`
there are exactly `m-r+1` free coordinates. The dimension difference
between domain and codomain is also `m-r+1`, so this ideal-part map is
onto.

Right multiplication by `a` identifies the two vertex kernels; `b` and
the return arrows act by zero. Thus

```text
ker sigma_m = K^(m-r+1).                               (1)
```

Moreover the image contains `(P_0 I)^(m+1)`. Therefore `N_m I=0`,
and `N_m` is precisely the inflated Kronecker cokernel just described.
That Kronecker module has endomorphism ring `k`: the equations for an
endomorphism of the band presentation force equal diagonal entries and
zero off-diagonal entries. This proves both indecomposability and the
asserted dimension vector. Both forward arrows act injectively on `N_m`.

The presentation is minimal. Its image has top `S_1^m`, since the band
columns have independent arrow parts. Equation (1) is therefore the
second syzygy. It is zero when `m=r-1`, giving projective dimension one;
otherwise it is a nonzero direct sum of the periodic module `K`, giving
infinite projective dimension.

## Self-Ext in every degree

Apply `Hom_A(-,N_m)` to the minimal projective resolution. The first
map is

```text
Hom(P_0^(m+1),N_m) -> Hom(P_1^m,N_m).
```

Its kernel is `End(N_m)=k`; the two displayed spaces have dimensions
`(m+1)^2` and `m(m+2)=(m+1)^2-1`. The map is therefore onto and
`Ext^1(N_m,N_m)=0`.

Put `h=m-r+1`. For `h>0`, the next resolution term is `P_0^h`,
covering `K^h`. Its differential has entries in `I`, so the corresponding
Hom differential is zero, because `N_m I=0`. Thereafter the Hom complex
alternates copies of

```text
(N_m e_0)^h --b--> (N_m e_1)^h --0--> (N_m e_0)^h.
```

The map labelled `b` is injective and has cokernel of dimension `h`.
Its first occurrence computes `Ext^2` as its kernel and `Ext^3` as
its cokernel. Repetition proves the all-degree formula. When `h=0`,
projective dimension one and first-Ext vanishing give self-orthogonality.

## Finite checks and campaign consequence

The [computational record](../../../results/boundedness-counterexample/unbalanced-kronecker-periodicity.md)
checks 32 cases with `r=2,3,4,5` over `GF(2)` and `GF(3)`, verifies
the syzygy isomorphisms, and checks self-Ext through degree eight.
Separately, the complete `GF(2)` census for `A_3` through composition
length five has 924 indecomposable types, none self-orthogonal. Adjoining
the projectives and injectives yields only their two expected compatible
pairs. A further six-object pool including `N_1,N_2` has no compatible
triple. These censuses concern only the stated finite pools.

For `A_3`, the first three- and four-term truncations of the resolutions
of `N_3,N_4,N_5` also fail to be presilting; the record specifies their
positive self-Hom dimensions. Only the two-term truncations pass.

## Canonical implications

- Unequal corner dimensions escape claim 63, but the displayed band
  construction still cannot yield a self-orthogonal module once `m>=r`.
  Its all-degree obstruction is the fixed periodic module `K`.
- Ext vanishing only through degree two would give false candidates in
  every algebra `A_r`. The nonzero third Ext is established over every field.
- Neither the full Boundedness conjecture for `A_r` nor the global
  campaign goal is settled by this result.
