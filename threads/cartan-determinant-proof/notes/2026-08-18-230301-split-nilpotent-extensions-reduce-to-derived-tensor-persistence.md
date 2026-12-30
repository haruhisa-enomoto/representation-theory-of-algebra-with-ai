# Split nilpotent extensions reduce to derived tensor persistence

Date: 2026-08-18T23:03:01+09:00
Agent: codex

## Theorem

Let `A` and `R` be finite-dimensional split-basic algebras over a field and
suppose that a quotient map `A->R` has an algebra section.  Write

```text
A=R direct-sum I
```

with `I` a nilpotent ideal.  Assume `gldim A<infinity`.  Then:

1. `gldim R<infinity`;
2. `I`, viewed as a right `R`-module, is perfect;
3. if the derived tensor endofunctor

   ```text
   F=- tensor_R^L I : per(R)->per(R)
   ```

   acts nilpotently on `K_0(per R)`, then

   ```text
   det C(A)=det C(R);
   ```

4. in particular, the equality holds if
   `I tensor_R^L ... tensor_R^L I` vanishes for some positive tensor length.

The determinant assertion is proved here.  The global-dimension descent is
a direct consequence of Giatagantzidis's cleft-extension theorem.

## Global dimension descends through every split nilpotent ideal

A nilpotent ideal lies in `J(A)`.  For a split cleft extension
`A=R direct-sum I`, Giatagantzidis proves

```text
J(A)=J(R) direct-sum I
```

and, for a radical-preserving cleft extension with superfluous kernel,

```text
gldim R <= gldim A.
```

See Giatagantzidis, *Arrow reductions and homological dimensions of
algebras*, arXiv:2507.12978v1, source lines 795--814 and 1157--1165.
Thus no convexity or projective-dimension hypothesis is needed for this
one-way descent.  His more symmetric Theorem A at lines 597--603 and
1125--1132 assumes finite projective dimensions of the kernel; those are
automatic here once `gldim A` is finite.

Every split extension can be written as a multiplicative-bimodule extension
`R semidirect_theta I`; see source lines 2241--2252.  Product nilpotence of
the ideal means nilpotence of the iterated multiplication `theta`, not
vanishing of the abstract tensor powers of the `R`-bimodule `I`.

## The Cartan calculation

Use right projectives for the calculation; the standing left-module
convention transposes every displayed Cartan matrix and does not change its
determinant.  The primitive idempotents and simple modules of `A` and `R`
are naturally the same because `I` lies in the radical.  In
`K_0(per R)`, write the matrix of `F` in the indecomposable-projective basis
as `T`.  Restriction of an indecomposable `A`-projective gives

```text
e_j A restricted to R = e_j R direct-sum e_j I.
```

The class of `e_j I` is the `j`-th column of `T` in the projective basis.
Passing to simple composition vectors therefore gives

```text
C(A)=C(R)(I+T).
```

Consequently

```text
det C(A)=det C(R) det(I+T).                 (1)
```

If `T` is nilpotent, then `det(I+T)=1`.  Derived tensor nilpotence of `I`
implies nilpotence of `T`, proving the theorem.  Formula (1) also shows that
nilpotence merely on `K_0` is the exact weaker sufficient condition.

## Relation with perfect tensor-nilpotent bimodules

Giatagantzidis calls `I` right perfect when `pd I_R<infinity` and

```text
Tor_i^R(I^(tensor j),I)=0       for all i,j>=1.
```

See source lines 2540--2548.  If a right-perfect `I` is tensor-nilpotent in
the ordinary bimodule sense, these Tor vanishings identify its iterated
derived tensor powers with the ordinary ones.  Hence it satisfies the
determinant theorem above.  His Corollary at lines 2598--2615 proves the
stronger two-way global-dimension equivalence under two-sided perfectness
for arbitrary multiplication `theta`; for `theta=0`, right perfectness
alone suffices.  The present one-way implication starts from finite
`gldim A`, so right perfectness is enough for the determinant conclusion.

There are three different conditions:

```text
derived tensor nilpotence
        => ordinary tensor nilpotence
        => product/ideal nilpotence.
```

Neither converse is formal.  For example, `k[epsilon]/(epsilon^2)=k
semidirect k` has square-zero ideal but every tensor power of the kernel over
`k` is nonzero.  More sharply, for `R=k(1->2)` one can choose a bimodule
`I=L tensor_k N` with `I tensor_R I=0` but
`Tor_1^R(I,I) nonzero`; the associated radical-square-zero two-cycle has
singular Cartan matrix.  Thus the Tor/perfectness condition is load-bearing,
not a technical replacement for ideal nilpotence.

## Standard AR-component consequence

Consider a finite-global-dimension block assembled from finitely many full
standard AR components containing projectives.  Let

```text
R = product of the diagonal component corners,
I = direct sum of the cross-component Hom spaces.
```

Then `I` is a two-sided nilpotent ideal and the quotient splits.  Indeed, a
product which leaves and later returns to one standard component is an
infinite-radical map inside that component and is zero.  A sufficiently long
product repeats a component, so it vanishes.

Global-dimension descent now proves `gldim R<infinity`.  Each diagonal
corner inherits the mesh path-length grading, so its Cartan determinant is
one by the graded Cartan theorem.  Therefore (1) becomes

```text
det C(A)=det(I+T),
```

where `T` is the `K_0` action of derived tensoring with the cross-component
ideal.  Any determinant-negative standard-component block must have
non-nilpotent `T`; in particular its derived tensor powers cannot terminate.

This removes the earlier concern that the nonconvex diagonal corners might
fail to inherit finite global dimension.  The exact residual is now a split
algebra-nilpotent ideal whose *derived tensor action persists cyclically*.
That persistence is the homological content which the coarse component graph
and the ordinary ideal multiplication both miss.

## Relation to the previous Morita-context theorem

Claim 54's zero-pairing Morita context is the two-block special case.  If
one derived round trip vanishes, the cross-component bimodule is derived
tensor nilpotent, so the theorem above gives the same determinant
factorization.  The present result therefore subsumes the determinant part
of that claim while retaining its concrete Green--Psaroudakis sufficient
conditions as examples.

## Canonical implications

- Finite global dimension descends through every split nilpotent ideal.
- The Cartan sign is unchanged when the kernel acts nilpotently on
  `K_0(per R)` under derived tensor; derived tensor nilpotence is a concrete
  sufficient condition.
- In the standard AR-component route, all diagonal mesh corners now have
  finite global dimension.  The only remaining extension obstruction is a
  derived-tensor-persistent cross-component ideal.
- Algebra/ideal nilpotence alone is insufficient and must not be conflated
  with tensor or derived tensor nilpotence.
