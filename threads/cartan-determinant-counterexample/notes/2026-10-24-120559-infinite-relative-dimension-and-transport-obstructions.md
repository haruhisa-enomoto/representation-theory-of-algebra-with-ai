# Infinite relative dimension and the limits of kernel transport

Date: 2026-10-24T12:05:59+09:00
Agent: /root/geometric_orientation; record prepared by /root

Status: `proved/agent`. These are constructing arguments, not independent
audits of the existing host certificate. The host-specific growth statement
uses the recorded GF(5) simple-resolution recurrences of Claim 68. The
general algebra and matrix statements hold over arbitrary fields, with
splitness imposed only where raw Hom dimensions are used as Cartan entries.

These results delimit possible long construction chains. They do not
settle CDC and do not forbid operations that change the old algebra's
multiplication while retaining only the required determinant sign.

## 1. A finite-relative-dimension enlargement cannot repair singularity

Let `Λ` be a finite-dimensional algebra, `e` an idempotent, and
`Γ=eΛe`. Work with right modules. If

```
pd_Γ(Λe)=r<∞,         gldim Λ=d<∞,
```

then `gldim Γ≤d+r`.

To prove this, let `X` be any finite right `Γ`-module. Set
`Y=X⊗_Γ eΛ`. Since `eΛe=Γ`, multiplication gives `Ye≅X`.
Take a `Λ`-projective resolution of `Y` of length at most `d` and apply
the exact functor `(-)e`. Each resulting term belongs to `add(Λe)`
and has `Γ`-projective dimension at most `r`. The usual dimension-shift
bound gives `pd_Γ X≤d+r`. This applies to every `X`.

In particular, for modules over any finite-dimensional host algebra `A`,
put

```
Γ=End_A(N),       Λ=End_A(N⊕Z).
```

Composition is the usual composition of maps, and `Hom_A(N,-)` is a
right `Γ`-module by precomposition. For the idempotent of `N`,

```
Λe ≅ Hom_A(N,N⊕Z)
    ≅ Γ ⊕ Hom_A(N,Z)
```

as right `Γ`-modules. Therefore, if `Γ` has infinite global dimension
and `Λ` has finite global dimension, necessarily

```
pd_Γ Hom_A(N,Z)=∞.                                  (1)
```

No generator hypothesis on `N` over `A` is required for this idempotent
argument. For a finite sequence of endomorphism enlargements, if every
step has finite projective dimension on this restriction bimodule, a
finite-global-dimension last algebra would force the first algebra to
have finite global dimension. Thus an arbitrarily long but finite chain
of such steps cannot repair a singular starting algebra.

One practical consequence concerns universal-extension strategies.
Finite extensions and kernels of epimorphisms among finite-projective-
dimension `Γ`-modules again have finite projective dimension. Consequently
a construction staying inside these operations after applying
`Hom_A(N,-)` cannot supply (1). A successful source extension must create
a failure of this relative exactness, or otherwise introduce a module of
infinite relative projective dimension.

## 2. Why a cyclic layer can pass the sign condition formally

The following exact calculation distinguishes a genuine construction
target from an arbitrary matrix proposal. Suppose `N` and pairwise
nonisomorphic modules `Z_1,...,Z_r` form a split basic sum
`G=N⊕Z`. Assume exact source sequences

```
0 → L_i → E_i → Z_i → 0,
E_i∈add(N),
L_i ≅ N_i' ⊕ ⊕_j Z_j^(a_ji),       N_i'∈add(N),
```

such that `E_i→Z_i` is a right-minimal radical right
`add(G)`-approximation. Here the last phrase means that applying
`Hom_A(G,-)` has image exactly the radical of the projective
`Hom_A(G,Z_i)` and is onto that radical. It is a condition on actual
maps, not an inference from the multiplicities.

Each new-vertex simple then has an actual projective resolution

```
0 → Hom(G,L_i) → Hom(G,E_i) → Hom(G,Z_i) → S_i → 0.   (2)
```

Thus these new simples have projective dimension at most two. This says
nothing yet about the old-vertex simples.

Let the full Hom matrix, in source-row convention, be

```
H_G = [ H  C ]
      [ D  E ],       H = H_N,
```

and suppose `H` is invertible over the rationals. Put `A=(a_ji)`.
The coefficient columns of (2) have lower block `I+A`; write their
upper block as `-B`, allowing signed old coefficients. Taking dimension
vectors of (2) gives

```
H_G [-B; I+A] = [0; I].
```

Eliminating `B` gives the exact Schur identity

```
S(I+A)=I,       S=E-D H^(-1)C.                       (3)
```

Hence `det H_G=det H / det(I+A)`. For a unimodular negative host, a
cyclic layer with `det(I+A)=+1` would retain determinant `-1`, while
allowing the infinite relative dimension required by (1).

For example, the formal Fibonacci choice

```
F = [0 1]
    [1 1]
```

has `det(I+F)=1`. Its two source sequences would have kernels `Z_2`
and `Z_1⊕Z_2`. If the maps in the hypotheses existed, (2) would settle
the new vertices and (3) would preserve the negative determinant.
Finite resolutions of the old-vertex simples would still require a
separate construction. This formal observation is not a realizability
theorem, and the specific fixed host below actually forbids this
Fibonacci choice.

The source-recursion hypothesis also controls projective dimensions over
the old algebra. The maps `E_i→Z_i` are minimal right `add(N)`
approximations, since every old-to-new map is radical in `add(G)`.
Applying `Hom_A(N,-)` therefore gives minimal projective covers over
`Γ`; their kernels have the prescribed new summands `A` and possibly
old projective summands. A closed nonnilpotent transition consequently
produces infinite relative projective resolutions, subject to the stated
map hypotheses.

This calculation is related to the prior transition/quotient identities
in Claims 76–78, but it does not assume a representation-finite host or a
complete additive generator of its module category. No new novelty claim
is attached to the general relative-resolution method.

## 3. Exact transport cannot turn doubling into Fibonacci

For the certified negative host, use column multiplicities and write

```
A0 = [0 1],       Ω_N U = V²,    Ω_N V = U.
     [2 0]
```

Suppose an additive transport preserves the relative projective objects,
commutes with relative syzygy modulo those objects, and sends `U,V`
into the additive closure of a target Fibonacci core. If `P` is the
matrix of multiplicities of their target images, Krull–Schmidt gives

```
F P = P A0.
```

Since `A0²=2I` and `F²=F+I`, this implies

```
2P = F²P = (F+I)P,
(F-I)P=0.
```

But `det(F-I)=-1`, so `P=0`. Thus such a transport annihilates both
old core objects; it cannot identify their nonzero recurrent part with
the Fibonacci recurrent part.

The same proof extends to a target transition with only Fibonacci
blocks and nilpotent auxiliary blocks arranged block triangularly. Its
minimal polynomial has roots only in
`{0,(1+sqrt(5))/2,(1-sqrt(5))/2}`, disjoint from the roots of
`x²-2`. Bézout's identity for the two minimal polynomials forces every
intertwining matrix from `A0` to be zero. Auxiliary feedback that changes
the spectrum is not included in this statement.

This excludes core-preserving exact transport under the displayed
hypotheses. A localization that kills the old core is not excluded; its
effect on the Cartan determinant would need a separate argument.

## 4. Arbitrarily long state splitting preserves the relative sign

For rectangular matrices `R` and `S`, Sylvester's determinant identity
gives

```
det(I+RS)=det(I+SR).                                 (4)
```

For completeness, both sides are the determinant of the block matrix
`[I R; -S I]`, evaluated by eliminating either diagonal identity block.
Thus any finite chain of bipartite factorizations
`A=RS → SR`, regardless of intermediate size, preserves `det(I+A)`.
Adjoining a block-triangular nilpotent auxiliary part also preserves it,
because its factor `det(I+Q)` is one.

Here `det(I+A0)=-1` and `det(I+F)=+1`. Consequently state splitting,
amalgamation, and acyclic padding of this form cannot effect the proposed
relative sign change. These are restrictions on the particular
factorization operations, not on all bimodule couplings.

## 5. A stronger fixed-algebra growth obstruction

Let `Γ` be any split finite-dimensional algebra, and let `β_n(X)` be
the total number of indecomposable projective summands in the `n`th
term of a minimal projective resolution of `X`. If all simples satisfy

```
β_n(S) ≤ C ρ^n
```

for a common `C` and `ρ≥1`, then every finite module satisfies

```
β_n(X) ≤ length(X) C ρ^n.                            (5)
```

Indeed, for a simple target `S_j`, the long exact Ext sequence of
`0→X'→X→X''→0` gives

```
dim Ext^n(X,S_j)
 ≤ dim Ext^n(X',S_j) + dim Ext^n(X'',S_j).
```

Induct through a composition series of `X` and sum over `j`. Over a
split algebra these Ext dimensions are exactly the multiplicities of
the corresponding projectives in the minimal resolution. This proves
(5). Weighted residue dimensions give the analogous non-split bound.

Apply this to the fixed GF(5) algebra `Γ=End_T(N)` of dimension 60.
The recorded four terminating simple resolutions and two alternating
doubling recurrences yield a uniform bound

```
β_n(S) ≤ C (sqrt(2))^n.
```

One may absorb the finitely many initial terms in `C`. Fixed projective
summands stripped from the relative kernels also contribute only this
same bound: the approximation operation is additive, and the remaining
kernel multiplicities double every two steps. This uses the existing
exact recurrence certificate; no fresh host-resolution audit was made.

On the other hand, a minimal Hom(N,-)-exact Fibonacci layer as in
Section 2 has nonzero projective covers with multiplicities growing at
rate `φ^n`, where `φ=(1+sqrt(5))/2>sqrt(2)`. For example, the columns
of `F^n` are the usual consecutive Fibonacci numbers, and taking any
positive total dimension of their fixed projective covers gives this
lower bound. The extra old projective summands cannot reduce it in a
minimal resolution.

This contradicts (5). Therefore the fixed 60-dimensional algebra cannot
support that Fibonacci layer, no matter how large the ambient host or
the realizing modules become, as long as the old endomorphism algebra
is kept isomorphic to `Γ` and the prescribed approximation maps are
minimal and Hom-exact.

The obstruction is stronger than a failure of one particular transport
functor. It is also narrower than an obstruction to the counterexample
program: changing the old multiplication while preserving only a
negative Cartan determinant can change the growth bound. A different
cyclic transition with smaller growth is not excluded by (5), but a
matrix alone does not supply the necessary maps or repair the old
vertices.

## 6. Construction consequence

A useful next layer must go beyond finite-relative-dimension additions,
core-preserving syzygy transport, and bipartite state splitting. The
allowed alternatives include changing the old multiplication while
controlling the Cartan determinant, or introducing a genuinely
non-equivalent bimodule coupling with explicit relative exactness
defects. No such successful coupling is claimed here. Any new host
extension architecture is separate from this completed obstruction
package.
