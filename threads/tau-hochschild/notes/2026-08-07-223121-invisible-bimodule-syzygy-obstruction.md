# Eventual tau-Hochschild vanishing forces an invisible bimodule-syzygy tail

Date: 2026-08-07T22:31:21+09:00
Agent: codex

## Scope

This note records the closed singular-category route in the resumed
proof-only attack on `tauHC_all`.  It gives a sharper necessary structure for
a counterexample, but it does not prove or refute the conjecture.

Let `A` be a finite-dimensional algebra over a field, assume that
`E=A/rad(A)` is separable, and let

```text
... -> P_2 -> P_1 -> P_0 -> A -> 0
```

be the minimal `A^e`-projective resolution.  Happel's minimal resolution has

```text
P_n = A tensor_E Tor_n^A(E,E) tensor_E A.
```

Cibils--Lanzilotta--Marcos--Solotar identify eventual vanishing of
`HH_tau^n(A)` with eventual vanishing of the cochain terms

```text
Hom_{A^e}(P_n,A)
  = Hom_{E-E}(Tor_n^A(E,E),A).
```

The exact source is arXiv:2509.05135v2, TeX lines 485--554 and 969--1021.

## Invisible-tail theorem

Assume `gldim(A)=infinity` and `HH_tau^n(A)=0` for all sufficiently large
`n`.  Then, for every sufficiently large `m`, the nonzero bimodule

```text
X_m = Omega_{A^e}^m(A)
```

has all of the following properties.

1. `X_m` is projective as a left `A`-module and as a right `A`-module.
2. Its complete minimal projective tail is invisible to the regular
   bimodule:

   ```text
   Hom_{A^e}(P_{m+j},A)=0                 for every j>=0.
   ```

3. Consequently

   ```text
   Hom_{A^e}(X_m,A)=0,
   Ext_{A^e}^i(X_m,A)=0                  for every i>0.
   ```

4. Tensoring the truncated bimodule resolution with any left `A`-module is
   exact and has projective middle terms.  Hence

   ```text
   X_m tensor_A -  ~=  Omega_A^m(-)
   ```

   in the singularity category.  In particular, `X_m tensor_A -` is the
   inverse `m`-fold suspension there and is not the zero functor.

### Proof

Choose `m` after the cochain terms have become zero.  The source's minimal
resolution formula and its tau-vanishing criterion give (2).  Infinite
global dimension implies that the minimal bimodule resolution does not
terminate, since its terms are controlled by the simple `Tor` groups;
therefore `X_m` is nonzero.

The resolution of `X_m` is the tail beginning with the epimorphism
`P_m -> X_m`.  Every cochain group obtained by applying
`Hom_{A^e}(-,A)` is zero.  This proves all positive `Ext` vanishings, and
any map `X_m -> A` is zero because its composite with the epimorphism
`P_m -> X_m` is zero.  This proves (3).

Starting with `Omega_{A^e}^0(A)=A`, each short exact syzygy sequence splits
after forgetting either the right or the left action: its quotient and
middle term are projective on that side.  Induction proves (1).  The
truncated resolution is therefore split exact as a complex of right
`A`-modules.  Tensoring it with a left module stays exact, and an
`A^e`-projective middle term becomes a projective left `A`-module.  This
gives (4).

## Why the Keller comparison does not close the argument

The completed Keller theorem identifies singular Hochschild cochains with
the Hochschild cochains of the dg singularity category.  It does not turn
the displayed ordinary vanishing into the vanishing of the singular
identity.  In the singular bimodule category,

```text
X_m ~= Sigma^{-m} A,
```

so the nonzero identity is a morphism `X_m -> X_m`.  The invisible-tail
hypothesis instead kills ordinary maps and extensions `X_m -> A`.  A
nonzero triangulated category can have no morphisms from a specified
nonzero shift of its unit back to the unit, so the categorical identity
alone supplies no contradiction.

Equivalently, the proposed Keller shortcut stops at a special relative
Strong-Nakayama-type obstruction over `A^e`: a nonzero, two-sided-projective,
singularly invertible bimodule syzygy whose entire minimal projective tail is
orthogonal to `A`.  Ruling this out is a new theorem of essentially the same
strength as the unresolved strongly-connected support statement, not a
formal consequence of `KSHC_all`.

## Campaign consequence

This closes the attempted singular-identity route without reviving the
false associated-monomial support-survival lemma.  The exact tauHC target
remains open.  A future return must rule out the invisible syzygy tail by a
new algebra-specific tensor or support theorem; Keller's comparison by
itself does not do so.
