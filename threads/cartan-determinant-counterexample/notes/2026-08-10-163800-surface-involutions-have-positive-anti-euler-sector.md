# Surface involutions have positive anti-Euler sector

Date: 2026-08-10T16:38:00+09:00

Agent: codex

## Status

The numerical argument is proved/agent.  It rules out the proposed use of an
honest involution of a smooth projective surface to supply the
orientation-reversing equivariant atom required by Claims 65 and 69.  It does
not rule out a non-geometric derived autoequivalence, which can mix rank,
divisor, and point classes.

## 1. Anti-invariant numerical classes on a surface

Let `X` be a smooth projective connected surface and let `sigma` be an
involution of `X`.  Work in the real numerical Grothendieck group

```text
N(X)_R=K_0(X)_R/rad(chi).
```

The Chern character and numerical Riemann--Roch identify this vector space
with

```text
R direct_sum NS(X)_R direct_sum R,
```

where the first coordinate is rank and the last is the degree of the
codimension-two component.  Both coordinates are fixed by every automorphism
of `X`.  Consequently the `(-1)`-eigenspace of `sigma` is

```text
N(X)_R^- = {0} direct_sum NS(X)_R^- direct_sum {0}.       (1)
```

For `x=(0,D,0)` and `y=(0,E,0)` in this eigenspace, Riemann--Roch gives

```text
chi(x,y)=-D.E.                                           (2)
```

Indeed, all rank and point terms vanish, and the only degree-two product in
`ch(x^vee) ch(y) td(X)` is `(-D)E`.

## 2. Hodge index fixes the sign

Choose an ample divisor `H_0` and put

```text
H=H_0+sigma(H_0).
```

Then `H` is ample and `sigma`-invariant.  If `D` is anti-invariant, invariance
of intersection gives

```text
H.D = sigma(H).sigma(D) = H.(-D) = -H.D,
```

so `H.D=0`.  The Hodge index theorem makes the intersection form negative
definite on `H^perp`.  Equations (1)--(2) therefore show that the Euler form
on `N(X)_R^-` is symmetric positive definite.  In particular, in every real
basis of the anti-invariant numerical lattice,

```text
det(chi restricted_to N(X)^-) > 0.                       (3)
```

This conclusion is not special to rational surfaces.  Rationality only makes
it more immediate that all numerical classes are algebraic; numerical
Riemann--Roch already gives the required decomposition for every smooth
projective surface.

## 3. Obstruction to the quadratic-descent compiler

Suppose a `sigma`-linearized tilting generator has indecomposable summands in
free pairs

```text
T=direct_sum_(i=1)^r (T_i direct_sum sigma(T_i)).
```

In the corresponding paired basis, write the Euler/Cartan matrix as

```text
C=[P Q; Q P].
```

The anti-invariant classes `[T_i]-[sigma(T_i)]` have Gram matrix
`2(P-Q)`.  Hence (3) forces

```text
det(P-Q)>0.                                              (4)
```

The quadratic-descent counterexample target of Claim 65 requires instead

```text
det(P+Q)=det(P-Q)=-1.
```

Thus no honest involution of a smooth projective surface, together with a
free-orbit invariant tilting generator, can realize the missing equivariant
orientation atom of Claim 69 or the rank-three target of Claim 68.

The remaining geometric-looking possibility must use a genuinely derived
order-two Fourier--Mukai autoequivalence whose action on numerical `K_0` is
not induced by an automorphism of the surface.  Such an action can mix the
rank and point directions with the Neron--Severi lattice and so is not covered
by (1).

## Canonical implications

- Honest finite-order surface automorphisms cannot provide the negative
  anti-invariant Euler sector required by quadratic descent.
- The generalized Green compiler should not be pursued through equivariant
  tilting bundles for geometric surface involutions.
- A surface-based successor, if any, must use a non-geometric derived
  involution; otherwise the live sources remain noncommutative dg categories
  or higher-dimensional geometry.
