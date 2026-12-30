# A uniform Serre-orbit return bound for sheaves on the Krah surface

Date: 2026-08-05T00:59:07+09:00
Agent: codex

## Status and scope

The KLS tilting algebra has a natural selfinjective companion, its trivial
extension.  Müller's theorem then turns self-extension-free windows of
objects on the Krah surface into dominant dimensions of ordinary
finite-dimensional endomorphism algebras.  This looks well adapted to
Yamagata's uniform dominant-dimension conjecture.

For every coherent sheaf, however, trace and Riemann--Roch force a return
under the relevant Serre orbit by degree seven.  The resulting 14-simple
algebras have dominant dimension at most eight.  Line bundles attain
dominant dimension eight, but twisting the line bundle does not change it.
Thus the whole natural coherent-geometric stratum is uniformly bounded and
cannot refute Yamagata.  This is a durable obstruction, not campaign
completion.

## 1. The exact trivial-extension orbit formula

Let `Gamma=End_X(T)` be the 13-simple finite-global-dimension tilting algebra
of

```text
X = Bl_10(P^2_C),
```

and put

```text
R = T(Gamma) = Gamma direct-sum D(Gamma).
```

The algebra `R` is symmetric and hence selfinjective.  Happel's equivalence
gives

```text
D^b(mod Gamma) ~= stable mod^Z R.
```

This equivalence and the finite-global-dimension hypothesis are recorded in
Minamoto--Yamaura, arXiv:1812.03746v2, `arxiv-source.tex` lines 1146--1156.
Chan--Darpö--Iyama--Marczinzik identify the functors more precisely: the
Nakayama/Serre functor `nu` corresponds to `Omega(1)` on the graded stable
category (arXiv:2012.11927v4, `arxiv-source.tex` lines 497--520).  Since
stable suspension is `Omega^{-1}`, the grading shift `(1)` corresponds to

```text
nu[1].
```

Under the tilting equivalence with the surface,

```text
nu = (- tensor omega_X)[2],       so       nu[1]=(- tensor omega_X)[3].
```

Let `E in D^b(coh X)`, let `Y_E` be its graded `R`-module image, and let
`X_E` denote the same module after forgetting the grading.  Decomposing an
ungraded map into its homogeneous components gives, for every `n>0`,

```text
Ext_R^n(X_E,X_E)
  ~= direct-sum_{m in Z}
      Hom_X(E, E tensor omega_X^m[n+3m]).                    (1)
```

The same formula holds stably because a map through an ungraded projective
decomposes into homogeneous maps through graded projective shifts.  This is
an exact formula for these gradable modules; it does not assert that the
entire ungraded stable category is literally the orbit category.

If `E` is an indecomposable coherent sheaf, the stable `n=0` version has only
the `m=0` summand: positive `m` gives cohomological degree greater than two
and negative `m` gives negative degree.  Thus the stable endomorphism ring is
`End_X(E)`, which is local.  Replace `X_E` by its projective-free
representative.  A decomposition would then give a nontrivial stable
idempotent, so `X_E` is indecomposable and nonprojective.

## 2. The trace and Riemann--Roch return bound

For a nonzero coherent sheaf `E`, define

```text
phi(E) = inf { n>=1 | Ext_R^n(X_E,X_E) != 0 }.
```

### Theorem

For every indecomposable coherent sheaf `E` on `X`,

```text
phi(E) <= 7.
```

### Proof

If `rank(E)=0`, put

```text
h = dim_C End_X(E) > 0.
```

If `Ext_X^1(E,E)` or `Ext_X^2(E,E)` is nonzero, the `m=0` term of (1)
already gives `phi(E)<=2`.  Otherwise `chi(E,E)=h`.  The degree-one part of
`ch(E^vee)ch(E)` vanishes, so Hirzebruch--Riemann--Roch gives

```text
chi(E,E tensor omega_X^{-1})=h!=0.                         (2)
```

Some `Ext_X^d(E,E tensor omega_X^{-1})`, `0<=d<=2`, is nonzero.
Taking `m=-1` and `n=3+d` in (1) gives `phi(E)<=5`.

Now assume `r=rank(E)!=0`.  For every perfect complex `P` of nonzero rank
and every line bundle `L`, the scalar-action map

```text
H^q(L) -> Ext_X^q(P,P tensor L),       alpha |-> id_P tensor alpha
```

is injective over `C`.  Indeed, composing it with the twisted trace
`RHom(P,P tensor L)->RΓ(L)` is multiplication by `rank(P)`, a nonzero
scalar.

On the ten-point blowup,

```text
H^1(X,omega_X^{-2})=C^2.                                  (3)
```

The anticanonical system `|-2K_X|` is empty, `chi(-2K_X)=-2`, and
`H^2(-2K_X)=H^0(3K_X)^*=0`, which proves (3).  The trace injection gives

```text
Ext_X^1(E,E tensor omega_X^{-2})!=0.
```

In (1) this is the `m=-2` summand at `n=7`.  Thus `phi(E)<=7` for nonzero
rank and `phi(E)<=5` for rank zero.  QED.

## 3. Consequence for Yamagata's conjecture

The module

```text
M_E = R direct-sum X_E
```

is a generator-cogenerator over the selfinjective algebra `R`.  Müller's
theorem states

```text
domdim End_R(M_E) = phi(E)+1;
```

see arXiv:1609.00588v1, `arxiv-source.tex` lines 184--195.  After making
`Gamma` and `M_E` basic, `R` contributes 13 indecomposable projectives and
`X_E` contributes one new summand.  Thus

```text
B_E = End_R(R direct-sum X_E)
```

is a connected 14-simple algebra.  For connectedness, a central idempotent of
`End_R(R direct-sum X_E)` restricts to a central idempotent on the regular
summand; connectedness of `R` makes this zero or one, and the generator
property forces the same value on `X_E`.  Since `phi(E)` is finite, `B_E` has
finite dominant dimension and is not selfinjective.  Section 2 gives the
uniform bound

```text
domdim(B_E) <= 8.                                          (4)
```

Therefore this entire Krah-surface/trivial-extension/sheaf construction
satisfies the required uniformity in Yamagata's conjecture.

## 4. Line bundles give the exact value eight

The bound is concrete rather than merely qualitative.  For every line bundle
`L` on `X`, formula (1) depends on `L` only through
`RHom(L,L tensor omega^m)=RΓ(omega^m)`.

The anticanonical systems `|-K_X|` and `|-2K_X|` are empty by Mattoo's cited
homogeneous-system bound (arXiv:2510.26107v1,
`Arxiv-10.29.25-Submission.tex` lines 205--215).  Their higher cohomology is
then determined by Riemann--Roch and Serre duality:

```text
H^*(-K_X)=0,              H^1(-2K_X)=C^2.
```

Indeed, `chi(-K_X)=0`, `chi(-2K_X)=-2`, and the Serre-dual positive
canonical multiples have negative plane degree.  In (1), no orbit exponent
can contribute in degrees `1,...,6`: the only possible negative exponent
before then is controlled by the two empty anticanonical systems.  At degree
seven, `m=-2` contributes

```text
H^1(X,O_X(-2K_X)) = C^2.
```

Consequently

```text
phi(L)=7,                 domdim(B_L)=8                      (5)
```

for every line bundle `L`.  Varying `L` therefore creates no growing family.

## 5. Exact remaining scope

The trace argument is stronger than the theorem's stated sheaf scope: it
covers **every** nonzero-rank perfect complex, including vector bundles and
ideal sheaves, without any amplitude or rigidity hypothesis.  The rank-zero
argument covers torsion and curve sheaves and their shifts.  Applying an
autoequivalence cannot change the return profile: by uniqueness of the Serre
functor, every derived autoequivalence commutes with `nu` up to natural
isomorphism, and hence preserves every summand in (1).

Mattoo's explicit phantom objects return even earlier.  The projected
skyscraper has 14 first self-extensions (P10), and each projected
`O(E_i)` has at least 21 (P5).  They give `phi=1`, not long rigid windows.

The unclosed Krah-surface escape is therefore narrower: a family of genuinely
derived **rank-zero** indecomposables with growing positive self-extension-free
windows, not obtained from a sheaf family by autoequivalences.  Numerically
phantom complexes have exactly the rank-zero profile invisible to the trace
argument.  No concrete family with growing return time is presently
constructed; this is an exact scope gap rather than a candidate.

## Canonical implications

- Exclude all coherent sheaves, all nonzero-rank perfect complexes, and their
  autoequivalence orbits from the Krah-trivial-extension attack on Yamagata's
  conjecture.
- Record the explicit connected nonselfinjective 14-simple family with
  `domdim=8`, while not treating a constant record as campaign completion.
- Do not pursue projected skyscrapers or projected exceptional line bundles
  for dominant dimension; their first self-extensions are already nonzero.
- Reopen this route only with a concrete family of genuinely derived
  rank-zero complexes whose Serre-orbit return times can actually be shown
  to grow.
