# The universal loop kernel packages all final-tail comparisons

Date: 2026-08-10T07:59:52+09:00
Agent: codex
Type: basis-free simultaneous final-tail reduction and exact last-block multiplicity

## Statement

Let `A` be a finite-dimensional split basic algebra, let `J=rad(A)`, let
`p` be primitive, put `S=S_p`, and write

```text
E=Ext_A^1(S,S),       m=dim_k(E)>0.                       (1)
```

Under the canonical identification `E=Hom_A(pJ,S)`, define the universal
loop kernel

```text
K_E=intersection_(lambda in E) ker(lambda).               (2)
```

Equivalently, `K_E` is the kernel of the evaluation epimorphism

```text
ev:pJ -> S tensor_k E^*.                                  (3)
```

If `f=1-p`, it also has the explicit right-ideal description

```text
K_E=pJ^2+pAfA.                                             (3a)
```

Put `T=S tensor_k E^*` and `R_E=pA/K_E`. Then

```text
0 -> T -> R_E -> S -> 0                                   (4)
```

is the universal self-extension: its class in
`Ext_A^1(S,T)=E tensor_k E^*` is the identity tensor.

Suppose total self-Ext is bounded and put

```text
M=max{n:Ext_A^n(S,S)!=0},       b=dim_k Ext_A^M(S,S).     (5)
```

Then:

1. the minimal resolution of `K_E` has a finite nonempty marked window,
   ending in degree `M-1`;
2. if `c` is the multiplicity of `pA` in that last projective, then

   ```text
   c=mb+dim_k coker(mu),                                   (6)
   mu:Ext_A^(M-1)(S,S) tensor_k E -> Ext_A^M(S,S),
   ```

   where `mu(eta tensor alpha)=eta[1] circle alpha` is the connecting
   Yoneda product;
3. lifting the inclusion in (4) gives a marked block of rank `mb` and a
   final-tail comparison

   ```text
   gamma_E:(Omega_A^(M+1)S)^m -> Omega_A^M(K_E)            (7)
   ```

   which is nonzero modulo projectives;
4. with `f=1-p`, `Gamma=fAf`, `U=pAf`, `V=fAp`,
   `Z=Omega_A^M(S)f`, and `Y_E=Omega_A^M(K_E)f`, the corner
   representative of (7) survives the quotient by `Gamma`-projective maps
   and bridge contractions. Consequently

   ```text
   Ext_Gamma^1(Z,Y_E)!=0
       or
   Y_E tensor_Gamma V -> Hom_Gamma(U,Y_E) is not onto.     (8)
   ```

This replaces the projective family of individual kernels `K_alpha` by one
canonical module. Formula (6) also measures the exact excess in its last
marked block: it is the space of final self-extension classes not obtained
by multiplying a degree-`M-1` class by a loop class.

## The universal extension

The semisimple top of `pJ` has `S`-isotypic multiplicity `m`. Evaluation by
all maps `pJ->S` therefore induces an isomorphism from that isotypic part to
`S tensor E^*`, proving that (3) is onto. Its kernel is (2), so quotienting
`pA` gives (4). Every such map kills `pJ^2` and `pAfA`. Conversely,
modulo `pJ^2+pAfA` only the `S`-isotypic loop top of `pJ` remains, and
evaluation separates it. Here `pAf=pJf`, since off-diagonal corners lie in
the radical. This proves (3a). In a basis
`alpha_1,...,alpha_m` of `E`, the connecting map of (4) is

```text
delta:S -> S[1]^m,       delta=(alpha_1,...,alpha_m)^T.    (9)
```

Thus its extension class is the basis-independent identity in
`E tensor E^*`.

The module `K_E` contains `pJ^2`. For every loop lift `x in pJp`,

```text
xK_E subset pJ^2 subset K_E,       x^2 in K_E.            (10)
```

Choosing any nonzero loop class in (10), claim 58 shows that a wholly
complementary resolution of `K_E` would force marked self-Ext in every
degree. Hence bounded self-Ext makes the marked window nonempty. Sequence
(4), followed by dimension shifting through
`0->K_E->pA->R_E->0`, makes it finite.

## The last degree and its exact multiplicity

The minimal projective-cover sequence `0->pJ->pA->S->0` gives
`Ext_A^n(pJ,S)=Ext_A^(n+1)(S,S)` for `n>=1`. Apply `Hom_A(-,S)` to

```text
0 -> K_E -> pJ -> T -> 0.                                 (11)
```

At the last two degrees, the long exact sequence ends as

```text
Ext_A^(M-1)(T,S) --mu--> Ext_A^M(S,S)
 -> Ext_A^(M-1)(K_E,S)
 -> Ext_A^M(T,S) -> 0.                                    (12)
```

Here

```text
Ext_A^(M-1)(T,S)=Ext_A^(M-1)(S,S) tensor E,
Ext_A^M(T,S)=Ext_A^M(S,S) tensor E,
```

and the first map in (12) is contraction with the universal class (9),
namely the Yoneda product `mu(eta tensor alpha)=eta[1] circle alpha`.
Therefore (12) gives (6). The same long exact sequence shows
`Ext_A^n(K_E,S)=0` for `n>=M`, so degree `M-1` is the last marked degree.
Its multiplicity is nonzero because `mb>0`.

## The simultaneous stable comparison

Apply `Hom_A(-,S)` to (4). Since `Ext_A^(M+1)(S,S)=0`, restriction along
`T->R_E` gives a surjection

```text
Ext_A^M(R_E,S) ->> Ext_A^M(T,S).                           (13)
```

On minimal resolutions, (13) is dual to the marked block of the comparison
lifting `T->R_E`. Its source has `mb` marked summands, so the block has full
column rank `mb`. Restriction to the next kernels is (7), and both later
resolutions are wholly complementary.

If (7) factored through a projective, the inclusion `T->R_E` would be zero
in `D_sg(A)`. Its triangle would make (9) a split epimorphism. A right
inverse to (9) would make every coordinate `alpha_i:S->S[1]` a split
epimorphism. All powers of each `alpha_i` would then be nonzero in the
singularity category and hence in ordinary self-Ext, contradicting
boundedness. Thus (7) survives the ordinary stable quotient.

The proof of claim 65 applies componentwise, so the restriction of (7) also
survives the quotient by projective-corner and opposite-bridge
contractions. Restricting the final syzygy sequence of `T=S^m` gives `m`
copies of claim 66's sequence. If `Ext_Gamma^1(Z,Y_E)=0` and the pairing in
(8) were onto, every component of (7) would extend with its `U`-components
in the contraction image, making (7) zero in that relative quotient. This
contradiction proves (8).

## Boundary exposed

There are now two algebraic branches at the last marked block.

- If `c>mb`, the excess is exactly the nonzero quotient
  `Ext_A^M(S,S)/Ext_A^(M-1)(S,S)E`; the final degree contains a genuinely
  loop-indecomposable self-extension class.
- If `c=mb`, every final class is a loop multiple and the simultaneous
  marked comparison is square and invertible before restriction to the
  final syzygy.

A closing argument may therefore treat an indecomposable-final-class branch
and a square-universal-comparison branch separately. The variable family
`K_alpha` is no longer an obstacle to formulating either branch.

The left-module version follows by passing to `A^op`.

## Canonical implications

- All loop directions are packaged by the canonical kernel (2) and one
  stably surviving comparison (7).
- The exact unmatched size of the final marked block is the cokernel of
  top-degree Yoneda multiplication by `Ext^1`.
- Every bounded candidate falls into the two explicit final-block branches
  above and still satisfies the corner dichotomy (8).
