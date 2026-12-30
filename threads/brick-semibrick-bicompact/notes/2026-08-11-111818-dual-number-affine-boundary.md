# The smallest dual-number candidates have an affine-line boundary

Date: 2026-08-11T11:18:18+09:00
Agent: codex

## Result

Let `k` be algebraically closed.  Use right modules and the QPA path
convention (paths multiply from left to right) for

```text
Lambda = kQ/(x^2,ax),
Q: 1 --a,c--> 2,              x:2->2.                         (1)
```

A representation is a tuple `(V_1,V_2,A,C,X)` with
`AX=0=X^2`.  Let `D` have dimension vector `(1,2)` and matrices

```text
D(a)=(1,0),        D(c)=(0,1),        D(x)=0.                 (2)
```

For every `lambda in k`, let `U_lambda` have dimension vector `(1,2)` and

```text
U_lambda(c)=(1,0),
U_lambda(x)=((0,1),(0,0)),
U_lambda(a)=(0,lambda).                                      (3)
```

Then:

1. the `U_lambda` are pairwise Hom-orthogonal bricks;
2. `D^perp` consists exactly of the modules for which `CX:V_1->V_2`
   is injective;
3. every `U_lambda` is an intrinsic simple of the exact torsion-free
   category `D^perp`;
4. no finite-dimensional object of `D^perp` contains `U_lambda` as a
   submodule for infinitely many values of `lambda`.

Consequently `D^perp` is not finitely generated as a torsion-free class.
The compact torsion class `T(D)` is therefore not cocompact.

There is a dual one-sided failure at every spectral cut.  Fix `mu in k` and
put

```text
T_mu = ^perp U_mu.                                            (4)
```

For every `lambda!=mu`, the brick `U_lambda` is an intrinsic simple of
`T_mu`.  For a fixed finite-dimensional `M in T_mu`, the set

```text
{lambda in k | Hom_Lambda(M,U_lambda) != 0}                   (5)
```

is finite.  Hence `T_mu` is not compact, although it is cocompact by its
definition (4).

This rejects all three candidates which survive the bounded `GF(2)` QPA
screen through module length five.  The apparent upper labels `U_0,U_1`
are merely the two rational points of the affine-line boundary.  The pair
with lower label `D` is not cocompact; moving one rational label to the
lower side produces a spectral cut `T_mu`, which is not compact.  Closed
points of higher degree account for the delayed finite-field witnesses.

## The affine semibrick

A morphism `U_lambda->U_mu` is a pair of matrices commuting with (3).
The equation for `c` first makes the matrix at vertex `2` scalar, and the
equation for `a` then gives

```text
r(lambda-mu)=0.                                               (6)
```

Thus `Hom(U_lambda,U_mu)=0` for `lambda!=mu`, while
`End(U_lambda)=k`.

For a general module `V`, a morphism `D->V` is determined by a vector
`v in V_1`: its two rows at vertex `2` must be `vA` and `vC`.  Commutation
with `X` adds the sole condition `vCX=0`, since `AX=0`.  Therefore

```text
Hom_Lambda(D,V) = ker(CX),                                    (7)
```

which proves assertion 2 and places every `U_lambda` in `D^perp`.

The only nonzero proper submodules of `U_lambda` have vertex-1 part zero
and vertex-2 part either the socle of the `x`-Jordan block or the whole
block.  The corresponding quotients have `CX=0`, so they do not belong to
`D^perp`.  Hence `U_lambda` is intrinsic simple there.

## A finite module sees only finitely many parameters

Let `N in D^perp`.  A nonzero map `U_lambda->N` is automatically monic:
its image is a submodule of the torsion-free object `N`, hence belongs to
`D^perp`, and intrinsic simplicity makes the kernel zero.  Writing the map
at vertex `1` as a row vector `v`, the morphism equations are

```text
vA=lambda vCX.                                                (8)
```

The map `CX:N_1->N_2` is injective by (7).  Hence some maximal minor of
`A-lambda CX` has nonzero leading coefficient as a polynomial in `lambda`.
The map in (8) can fail to be injective for only finitely many parameters.
This proves assertion 4.

If `D^perp=F(N)` for a finite module `N`, each intrinsic simple
`U_lambda` would have to embed into a finite sum of copies of `N`; one
component would give a nonzero map `U_lambda->N`.  Assertion 4 contradicts
the infinite parameter set.  Thus `D^perp` is not finitely cogenerated.

## The complementary spectral cut is not compact

For `lambda!=mu`, equation (6) puts `U_lambda` in `T_mu`.  Its two proper
nonzero submodules both have a nonzero map to `U_mu`, so neither belongs to
`T_mu`; thus `U_lambda` is intrinsic simple in `T_mu`.

For fixed `M`, the equations defining `Hom(M,U_lambda)` form a matrix whose
entries are polynomial in `lambda`.  The locus on which its kernel is
nonzero is determinantal and therefore closed in the affine line.  If
`M in T_mu`, that locus omits `mu`; it is a proper closed subset of
`A^1_k`, hence finite.  This proves (5).

If `T_mu=T(M)` for a finite module `M`, every intrinsic simple of `T_mu`
would be a quotient of a finite sum of copies of `M`.  Some component
`M->U_lambda` would then be nonzero (indeed epic by intrinsic simplicity),
contradicting (5) for the infinitely many `lambda!=mu`.  Therefore `T_mu`
is not compact.

## Computational provenance and scope

The family was discovered with the Python binding of the source-faithful
Rust QPA port (`qpa` 0.1.0), using right modules over `GF(2)` and exhaustive
indecomposable censuses through total module length five.  The reusable
mathematical result above is not based on that bounded computation: the
matrix argument proves it over every algebraically closed field and explains
the finite-field output exactly.  The exploratory program remains at
`.research-scratch/brick-semibrick-bicompact/2026-08-10-minimal-pair/search_canonical_pairs.py`.

## Canonical implications

- The algebra (1) supplies no bicompact counterexample at the apparent
  finite spectral boundaries: compactness and cocompactness fail on opposite
  sides of the affine family.
- A finite-field canonical-boundary search must close matrix-pencil spectra
  under all closed points, not only rational parameters.
- Infinite affine families of relative simples can obstruct compactness or
  cocompactness even when every rational boundary label has stabilized at
  several consecutive module-length bounds.
