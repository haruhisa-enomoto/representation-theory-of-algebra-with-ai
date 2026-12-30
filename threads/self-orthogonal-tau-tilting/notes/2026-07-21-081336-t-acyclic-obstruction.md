Date: 2026-07-21T08:13:36+09:00
Agent: codex
Type: proof

# The quotient obstruction is grade-two and the FDC ladder is T-acyclic

## Scope

Keep the setup and notation of claim 1.  Thus `A` is an Artin algebra,
`T` is a self-orthogonal tau-tilting left `A`-module,
`I=Ann_A(T)`, and `R=A/I`.  Let

```text
... -> P_3 -> P_2 -> P_1 -> P_0 -> T -> 0
```

be a minimal `A`-projective resolution and put `C_i=R tensor_A P_i`.
The proof of claim 1 gives `dbar_2=0` and an exact dual tail

```text
0 -> C_2^* -> C_3^* -> C_4^* -> ...,
```

where `(-)^*=Hom_R(-,R)`.  Its successive cokernels are denoted by
`L_j`, so that

```text
0 -> C_2^* -> C_3^* -> ... -> C_{j+3}^* -> L_j -> 0             (1)
```

is a projective resolution of the right `R`-module `L_j`.

## Result

Put

```text
N=Tor_2^A(R,T)=coker(C_3 -> C_2).
```

For `j>=0` and `1<=n<=j+1`, there are natural identifications

```text
Ext_{R^op}^n(L_j,R) = Tor_{j+3-n}^A(R,T),                       (2)
Tor_n^R(L_j,T)       = Ext_A^{j+3-n}(T,T) = 0.                  (3)
```

In particular, every module in the unbounded finite-projective-dimension
ladder from claim 1 is `T`-acyclic for tensor product:

```text
Tor_{>0}^R(L_j,T)=0.
```

The common top Ext obstruction in (2) is `N`, and it has the additional
orthogonality

```text
Hom_R(N,T)=Ext_R^1(N,T)=0,
Hom_R(N,R)=Ext_R^1(N,R)=0.                                      (4)
```

Thus, when it is nonzero, `N` has `R`-grade at least two and belongs to
the degree-zero-and-one left perpendicular of the tilting module `T`.
Moreover,

```text
N = Tor_1^A(I,T) = Omega_A^2(T)/I Omega_A^2(T),
L_0 = Tr_R(N),
```

with the transpose represented by the displayed projective presentation.

This isolates the remaining gap more tightly than an arbitrary failure of
the finitistic dimension conjecture.  A counterexample must realize a
nonzero grade-two module `N` whose transpose is a nonprojective actual
infinite syzygy of projective dimension one, and the entire resulting
finite-projective-dimension ladder must remain `T`-acyclic.

As a useful conditional consequence, the counterexample cannot occur if
`T` is also a `1`-cotilting `R`-module.  Indeed, a cotilting sequence

```text
0 -> T_1' -> T_0' -> D(R) -> 0
```

with `T_i'` in `add(T)`, together with (4), gives
`Hom_R(N,D(R))=0`, and hence `N=0`.

## Proof

Dualizing (1) termwise identifies its Hom complex with

```text
C_{j+3} -> C_{j+2} -> ... -> C_2.
```

At the term `C_{j+3-n}`, its homology is
`H_{j+3-n}(C)=Tor_{j+3-n}^A(R,T)`.  Since `dbar_2=0`, this also applies
at the last term `C_2`.  This proves (2).  In particular,

```text
Ext_{R^op}^{j+1}(L_j,R)=H_2(C)=N.                               (5)
```

For each finitely generated projective `C_i`, evaluation and adjunction
give

```text
C_i^* tensor_R T = Hom_R(C_i,T) = Hom_A(P_i,T).
```

Tensoring (1) with `T` therefore produces the corresponding finite segment
of the cochain complex `Hom_A(P,T)`.  Its positive cohomology groups are
`Ext_A^{>0}(T,T)` and vanish by self-orthogonality.  At the left endpoint,
the incoming map into `Hom_A(P_2,T)` is zero: the equality `dbar_2=0`
means `im(d_2)` is contained in `I P_1`, and `I T=0`.  Consequently the
homology in degree `n` of the tensor complex is exactly
`Ext_A^{j+3-n}(T,T)`.  This proves (3), including its top degree.

The same exactness at `Hom_A(P_2,T)` gives
`Hom_R(N,T)=0`: a map `N -> T` is a map `C_2 -> T` killed by the map
induced from `C_3`, and that kernel is zero.

It remains to prove `Ext_R^1(N,T)=0`.  Use the first-quadrant
change-of-rings spectral sequence obtained from derived tensor
associativity:

```text
E^2_{p,q}=Tor_p^R(DT,Tor_q^A(R,T))
          => Tor_{p+q}^A(DT,T).                                 (6)
```

The row `q=1` is zero because `Tor_1^A(R,T)=0`.  On the row `q=0`,

```text
Tor_p^R(DT,T)=D Ext_R^p(T,T)=0                                  (p>0),
```

because `T` is `1`-tilting over `R`.  The positive-degree abutment in
(6) is

```text
Tor_m^A(DT,T)=D Ext_A^m(T,T)=0                                  (m>0).
```

There are therefore no possible nonzero differentials entering or leaving
`E^2_{0,2}=DT tensor_R N` or `E^2_{1,2}=Tor_1^R(DT,N)`.  Both terms must
vanish.  Artin duality identifies their duals with, respectively,
`Hom_R(N,T)` and `Ext_R^1(N,T)`, proving the first line of (4).

The tilting sequence over `R`,

```text
0 -> R -> T_0 -> T_1 -> 0,
```

has `T_0,T_1` in `add(T)`.  Applying `Hom_R(N,-)` and using the first
line of (4) yields `Hom_R(N,R)=Ext_R^1(N,R)=0`, proving the second line.

Finally, the long Tor sequence of `0 -> I -> A -> R -> 0` identifies
`Tor_2^A(R,T)` with `Tor_1^A(I,T)`.  If `X=Omega_A^2(T)=im(d_2)`, then
exactness of the original projective resolution gives

```text
C_2/im(dbar_3)
  = P_2/(im(d_3)+I P_2)
  = X/I X.
```

This proves the two descriptions of `N`.  The presentation
`C_3 -> C_2 -> N -> 0` dualizes to the presentation defining `L_0`, so
`L_0=Tr_R(N)` with the stated representative.

## Canonical implications

- Refine the claim-1 obstruction by recording the Ext--Tor identities
  (2)--(3), the grade-two obstruction (4), and the `T`-acyclicity of the
  entire finitistic-dimension ladder.
- Record simultaneous `1`-cotiltingness of `T` over `R` as a sufficient
  fixed-module condition.
- Replace the generic search for structure on `L_0` by the sharper task of
  excluding this special grade-two/transpose/`T`-acyclic package.
