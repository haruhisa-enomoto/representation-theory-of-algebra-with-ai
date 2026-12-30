# Split canonical action and the nonsplit separability boundary

Date: 2026-08-07T21:26:55+09:00
Agent: codex

## Status

This note closes the explicit arity-one component left open in
[`2026-08-07-082644-split-square-zero-canonicality.md`](2026-08-07-082644-split-square-zero-canonicality.md).
Consequently the linear coefficient of the Chen--Li--Wang comparison agrees,
in the split radical-square-zero case, with Keller's canonical action.  This
is a `proved/agent` special-case result, not a proof of `KSHC_all`.

The same check also finds a genuine defect in the proposed arbitrary-
separable normalization from the conditional full-proof note: a separability
section is not strictly monoidal and therefore does not commute strictly with
Wang's stabilization.  The full conjecture still needs a homotopy-coherent
relative-to-absolute comparison, as well as the arbitrary-separable
radical comparison and compatibility with deformation.

## 1. Setup and the remaining component

Let `Q` be a finite quiver without sinks and put

```text
Lambda=kQ/(kQ_1)^2,       E=kQ_0,       M=kQ_1,
L=L(Q).
```

Use left `Lambda`-modules, equivalently Keller's right modules over
`A=Lambda^op`.  For a radical-output singular cochain

```text
y=s^-1(gamma,beta_p...beta_0)
```

write

```text
u=beta_0^* beta_1^* ... beta_p^* gamma in L.
```

The earlier note checked the object component of Keller's tensor action.  It
also showed that the whole remaining comparison is the identity

```text
h_(y,1)(s alpha)=-alpha u                              (1.1)
```

for every arrow `alpha`; see its equations (1)--(2).  The issue was to
derive (1.1) from Keller's action, rather than import it from the
Chen--Li--Wang comparison.

## 2. The canonical nullhomotopy at the singular localization

Chen--Keller--Yu Wang--Zhengfang Wang construct the relative Yoneda dg
category `Y`, the endofunctor

```text
Omega_nc(X)=sM tensor_E X,
```

and the natural transformation `theta_X:X->Omega_nc(X)`.  Their formulas are
at arXiv:2109.11278v3, TeX lines 1384--1415.  The singular Yoneda category is
obtained by inverting every `theta_X` (lines 1495--1510).

The load-bearing point is that the homotopy used in this localization is
explicit.  For

```text
i_X: M tensor_E X -> Lambda tensor_E X,
i_X(a tensor x)=a tensor x-1 tensor ax,
```

put `C_X=Cone(i_X)`.  There are maps

```text
(m_X,0): C_X -> X,       pr:C_X->Omega_nc(X)
```

and a degree `-1` map

```text
kappa_X(a tensor x,0)=s a tensor x,
kappa_X(0,s b tensor y)=0.
```

The direct calculation in the source (TeX lines 1453--1464) is

```text
delta(kappa_X)=pr-theta_X o (m_X,0),                    (2.1)
```

with external component

```text
delta_ex(kappa_X)(s alpha tensor (a tensor x,0))
    =-s alpha tensor ax.                                (2.2)
```

Thus (2.2), including its minus sign, is the canonical naturality homotopy
which occurs when Keller's derived tensor action is passed through the
singular quotient.  It is not a choice made in the Leavitt comparison.

## 3. Restriction to the Yoneda generator

Restrict (2.1) to `X=E`.  The CKWW tensor--Hom isomorphisms
`widetilde psi_p` identify the stabilization `theta` with insertion of the
coevaluation

```text
sum_alpha alpha^* tensor alpha;                         (3.1)
```

see TeX lines 1621--1654.  In particular, after localization, the suspended
factor `s alpha` in (2.2) is the primal Leavitt generator `alpha`, while
contraction of the remaining input and output factors of `y` is exactly

```text
beta_0^* beta_1^* ... beta_p^* gamma=u.                 (3.2)
```

There is no additional permutation here: `kappa_E` acts on the new
outermost stabilization factor and the remaining factors retain the order
in `widetilde psi_p`.  The signs `(-1)^(pn)` in `widetilde psi_p` before and
after stabilization are the same signs used in the structure map at TeX
lines 1502--1505; they cancel.  Hence (2.2) and (3.2) give

```text
s alpha |-> -alpha u.                                  (3.3)
```

This is already (1.1).  The following equivalent small-resolution check
guards the convention.  Let `P->L` be the two-term Leavitt bimodule
resolution.  The localization homotopy (2.2) identifies its suspended
generator with the universal derivation, whose value on a primal generator
is

```text
D(alpha)=-alpha tensor s1 tensor 1.
```

The tensor--Hom contraction (3.2) sends the suspended generator to `u`.
Therefore the induced map `P_1->L` sends `D(alpha)` to `-alpha u`.  After
precomposition with `P->Bar_E(L)`, this is precisely the normalized
arity-one value (3.3).  This recovers the formula independently of the
Chen--Li--Wang cochain formula, which gives the same value at
arXiv:2007.06895v3, TeX lines 3843--3881.

The `E`-output cochains were already checked in the previous note: their
object value is the corresponding Leavitt word, while a radical-output
cochain has zero object value.  Those object values together with (3.3) are
the two terms of `Hom_(L-L)(P,L)`.  Consequently the finite-stage action
square commutes on the two-term projective resolution, hence in
`D(L^e)`.  Dg Morita restriction along the compact generator then gives the
same class in the Hochschild cohomology of the dg singularity category.
Thus, for split radical-square-zero algebras, the linear coefficient of the
recorded `B_infinity` comparison induces Keller's specified `Phi`.

## 4. Why the old nonsplit normalization is not strict

Let now `E` be a nontrivial finite-dimensional separable `k`-algebra and
write a separability idempotent as

```text
epsilon=sum_r x_r tensor y_r,
sum_r x_r y_r=1.
```

The quotient `X tensor_k Y -> X tensor_E Y` has the natural section

```text
sigma(x tensor_E y)=sum_r x x_r tensor_k y_r y.          (4.1)
```

The conditional proof claimed that iterating (4.1) gives a strict map of
Wang's singular directed systems.  Already at one stabilization this would
require

```text
sigma(j tensor_E z)=j tensor_k sigma(z)                  (4.2)
```

for all `j` in the relative augmentation ideal.  Instead, the left side of
(4.2) contains a new copy of `epsilon` at the boundary, while the right side
does not.

This failure is structural, not a poor choice of separability idempotent.  A
section compatible with the tensor unit would satisfy

```text
sigma(x tensor_E 1)=x tensor_k 1.
```

Balancing would then give

```text
x e tensor_k 1=x tensor_k e
```

for every `e in E`, which is false in general when `E!=k`.  For example,
with `E=M_2(k)`, the standard separability section gives

```text
sigma(x tensor_E 1)=sum_i x E_(i1) tensor E_(1i),
```

not `x tensor 1`.

Wang's transition is exactly `1 tensor -`.  Therefore (4.1) can provide
stagewise splittings but not the strict transition-compatible inclusion
asserted in equation (1.4) of the conditional proof.  A valid nonsplit
argument must retain the extra separability pair as a coherent homotopy (or
use an equivalent homotopy-colimit/operadic comparison).  It cannot call
the separability section a strict monoidal inclusion.

## Canonical implications

- The split radical-square-zero canonical-action gap in the previous note
  is closed: the missing arity-one value follows from the canonical cone
  homotopy used in the singular localization.
- This does not close the arbitrary-separable or deformed cases.
- The strict arbitrary-separable relative-to-absolute map asserted in the
  conditional full-proof note is withdrawn.  The required replacement is a
  homotopy-coherent `B_infinity` comparison.
