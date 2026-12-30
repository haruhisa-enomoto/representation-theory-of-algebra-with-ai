Date: 2026-08-07T09:37:31+09:00
Agent: codex
Type: proof

# Reduction of tauHC from separable quotients to split basic algebras

## Statement

Assume the following split-basic theorem over algebraically closed fields:

```text
for every split basic bound-quiver algebra B,
gldim(B)=infinity => HH_tau^*(B) is infinite.                 (SB)
```

Then `tauHC_all` holds for every finite-dimensional algebra `A` over an
arbitrary field `k` for which `A/rad(A)` is separable over `k`.

Combined with claim 7, the full conjecture therefore reduces to proving the
simple-resolution/path theorem for split basic algebras with strongly
connected quiver.

## The cochain-term criterion

Put `J=rad(A)` and `E=A/J`.  Separability permits the relative minimal
resolution used by Cibils--Lanzilotta--Marcos--Solotar.  For `n>=0`, set

```text
C_n(A)=Hom_{E-E}(Tor_n^A(E,E),A).                             (1)
```

Their Theorem 5.1 (arXiv:2509.05135v2, TeX lines 970--991) gives

```text
HH_tau^n(A)=0 eventually  <=>  C_n(A)=0 eventually.           (2)
```

Thus it is enough to prove that `C_n(A)` is nonzero in infinitely many
degrees whenever `gldim(A)=infinity`.

## Faithfully flat scalar extension

Let `K` be an algebraic closure of `k` and write

```text
A_K=A tensor_k K,          E_K=E tensor_k K.
```

Since `E` is separable,

```text
rad(A_K)=J tensor_k K
```

and `E_K` is split semisimple.  A finite relative projective resolution of
`E` in each degree base-changes to one over `A_K`; hence

```text
Tor_n^{A_K}(E_K,E_K)
  = Tor_n^A(E,E) tensor_k K.                                  (3)
```

All modules in a fixed degree are finite-dimensional, so finite-presentation
base change for Hom gives

```text
C_n(A_K)=C_n(A) tensor_k K.                                   (4)
```

The field extension is faithful, and therefore

```text
C_n(A_K)!=0  <=>  C_n(A)!=0.                                  (5)
```

Likewise, Ext between finite-dimensional modules commutes with field
extension.  Infinite global dimension of `A` is detected by nonzero Ext (or
Tor of `E`) in arbitrarily high degrees, so (3) shows

```text
gldim(A)=infinity  =>  gldim(A_K)=infinity.                   (6)
```

No descent of individual simple modules is required.

## Passage to a basic algebra

Choose a full basic idempotent `e` of `A_K`, with one primitive idempotent
from each simple matrix block of `E_K`, and put

```text
B=e A_K e,                 F=e E_K e.
```

Then `B` is a split basic bound-quiver algebra and `A_K` is Morita equivalent
to `B`.  The idempotent `e tensor e^op` is full in `E_K tensor E_K^op`, so
the induced equivalence of semisimple bimodule categories identifies

```text
e Tor_n^{A_K}(E_K,E_K) e = Tor_n^B(F,F),
e A_K e = B.
```

Consequently it gives a degreewise vector-space isomorphism

```text
C_n(A_K)=Hom_{E_K-E_K}(Tor_n^{A_K}(E_K,E_K),A_K)
        =Hom_{F-F}(Tor_n^B(F,F),B)
        =C_n(B).                                               (7)
```

The same Morita equivalence preserves global dimension, so (6) makes
`gldim(B)=infinity`.

## Conclusion

Assumption (SB) and (2) imply that `C_n(B)` is nonzero in infinitely many
degrees.  Equations (7) and (5) give the same conclusion for `C_n(A)`.
Using (2) once more, `HH_tau^*(A)` is infinite.  This proves `tauHC(A)`.

## Boundary

There is no remaining field or Morita-descent obligation.  The unresolved
core is exactly:

```text
B split basic, Q_B strongly connected, gldim(B)=infinity
  => some x,y have e_y B e_x!=0 and
     Ext_B^n(S_x,S_y)!=0 for infinitely many n.
```

## Canonical implications

- The full separable-quotient scope of `tauHC_all` follows from the
  algebraically closed split-basic case.
- Together with claim 7, it suffices to work with strongly connected bound
  quivers; later work must not reintroduce a spurious descent gap.
