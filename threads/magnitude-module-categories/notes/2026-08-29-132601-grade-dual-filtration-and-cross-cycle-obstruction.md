# The grade-dual filtration and the cross-cycle obstruction

Date: 2026-08-29T13:26:01+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Retain the thick one-socle setup and notation of Claims 22--27.  In
particular, `Gamma` is the diagonal Auslander-regular functor algebra of the
factor category `Q`,

```text
G_0={I},                 G_1=Inj(Q)\{I},
G_2=ind(Q)\Inj(Q),       z=d-1_D,
```

and the minimal injective coresolutions have coefficients `a_jr`:

```text
0 -> P_(pi(r)) -> F^(d_(pi(r))) -> I_r -> 0,

0 -> P_(pi(j)) -> F^(d_(pi(j)))
  -> direct_sum_r I_r^(a_jr) -> I_j -> 0.
```

This note identifies the actual modules represented by the upper Bruhat
coefficients and gives a module-theoretic form of the remaining excess.  The
result is a sharper reduction, not a proof of the sign

```text
q_Gamma(z)>=E_I,             E_I=sum_(r in G_1) z_r.       (1)
```

It also closes two tempting shortcuts: the transformed class need not be an
actual nonnegative module, and the desired inequality is false separately on
cycles of the grade permutation.

## 1. The simple grade duals

Use the same primitive idempotents to index simple right `Gamma`-modules;
write them as `T_x`.  Put

```text
L_r=Ext^1_Gamma(S_r,Gamma)       (r in G_1),
L_j=Ext^2_Gamma(S_j,Gamma)       (j in G_2).
```

Iyama's conditions `(D_1)` and `(D_2)` give

```text
soc L_r = T_(pi(r)),
s.grade(L_r/soc L_r)>=2,
L_j = T_(pi(j)).                                      (2)
```

In the present global-dimension-two setting the composition vector of the
quotient in `(2)` can be read exactly from the coresolutions.  Namely, there
is a short exact sequence

```text
0 -> T_(pi(r)) -> L_r -> V_r -> 0                     (3)
```

such that

```text
[V_r]=sum_(j in G_2) a_jr [T_(pi(j))],
s.grade V_r>=2.                                        (4)
```

### Proof

For an idempotent corresponding to `x`,

```text
(L_r)e_x = Ext^1_Gamma(S_r,P_x).
```

Apply `Hom_Gamma(S_r,-)` to the displayed coresolutions.  Since the socle of
`F=I_I` is `S_I`, `Hom(S_r,F)=0`.  The grade-one coresolution therefore gives

```text
dim Ext^1(S_r,P_(pi(r')))=delta_(r,r'),
```

while the grade-two coresolution gives

```text
dim Ext^1(S_r,P_(pi(j)))=a_jr.
```

There is no remaining component, because `pi` is a permutation and the
projective indexed by `pi(I)` is injective.  This proves the claimed
composition vector.  Iyama's `(D_1)` identifies its unique grade-one
composition factor as the simple socle `T_(pi(r))`, so every other factor is
in the strong-grade-two quotient `V_r`.  The same computation in degree two
gives `L_j=T_(pi(j))`, agreeing with `(D_2)`.  This proves `(2)`--`(4)`.  ∎

The literature inputs are checkable in

- Iyama, *The relationship between homological properties and representation
  theoretic realization of artin algebras*, arXiv:math/0307392v1,
  `TAU4new.tex`, lines 781--793 (`(D_n)` and the grade-dual socle);
- Klász--Marczinzik--Thomas, *Auslander regular algebras and Coxeter
  matrices*, arXiv:2501.09447v2, `main_4_.tex`, lines 537--561 (support of the
  grade dual and the unique distinguished factor); and
- Klász--Marczinzik, *Auslander--Gorenstein algebras and the
  Auslander--Reiten bijection*, arXiv:2608.03856v2,
  `mainfileversion2.tex`, lines 405--466 (endpoint evaluation and endpoint
  multiplicity one).

## 2. The reduced module under grade duality

The vector `z` is the composition vector of the actual semisimple module

```text
Z=direct_sum_(x in D) S_x^(z_x).
```

Define right `Gamma`-modules

```text
R_z=direct_sum_(r in G_1) T_(pi(r))^(z_r),
L_z=direct_sum_(r in G_1) L_r^(z_r),
V_z=direct_sum_(r in G_1) V_r^(z_r),
J_z=direct_sum_(j in G_2) T_(pi(j))^(z_j).
```

Equations `(3)`--`(4)` assemble to the actual exact sequence

```text
0 -> R_z -> L_z -> V_z -> 0,                           (5)
```

and

```text
length(R_z)=sum_r z_r=E_I.                             (6)
```

Because the simples are perfect in their respective grades,
`RHom_Gamma(-,Gamma)` sends the grade-one part of `Z` to `L_z[-1]` and the
grade-two part to `J_z[-2]`.  Hence, up to an overall sign, its Grothendieck
class is

```text
u=[R_z]+[V_z]-[J_z].                                   (7)
```

The coordinates of `u` are

```text
u_(pi(r)) = z_r,
u_(pi(j)) = sum_r a_jr z_r-z_j.                        (8)
```

Substitute `d=z+1` into Claim 27's weighted recurrence.  It gives the exact
unweighted-defect formula

```text
sum_r a_jr z_r-z_j
   =z_(pi(j))+2-sum_r a_jr.                            (9)
```

Thus `(8)` is precisely the grade-ordered upper Bruhat transform followed by
the grade permutation:

```text
u=Phi z.                                                (10)
```

Derived duality, or directly the Coxeter isometry, now gives

```text
q_Gamma(z)=q_(Gamma^op)(u).                             (11)
```

Consequently the open inequality `(1)` is exactly

```text
q_(Gamma^op)([R_z]+[V_z]-[J_z])>=length(R_z).           (12)
```

This is stronger information than the numerical recurrence: `V_z` is an
actual strong-grade-two quotient and `(5)` retains all cross-cycle maps.  It
also isolates the missing step.  The subtraction of `J_z` in `(12)` is real;
neither the revised endpoint theorem nor grade duality supplies a uniform
monomorphism or epimorphism between `J_z` and `V_z`.

## 3. The exceptional perpendicular slice

The canonical module `C=F/S_I` from Claim 27 is fully right-orthogonal to
`Z`:

```text
Hom_Gamma(C,Z)=Ext^1_Gamma(C,Z)=0.                      (13)
```

Indeed, apply `Hom_Gamma(-,Z)` to

```text
0 -> S_I -> F=P_P -> C -> 0.
```

Claim 25 gives `d_P=d_I=1`, hence `z_P=z_I=0`.  Therefore
`Hom(F,Z)=Z(P)=0` and `Hom(S_I,Z)=0`, proving `(13)`; higher Ext vanishes
because `pd C=1`.

Moreover `C` is pure of grade one.  The Björk criterion quoted in
Gottesman--Klász--Kleinau--Marczinzik, *Pure minimal injective resolutions
and perfect modules for lattices*, arXiv:2511.03385v2, `main.tex`, lines
390--418, says that purity is equivalent to the vanishing of the off-grade
double Ext groups.  Those groups vanish immediately for the 1-perfect module
`C`.

Thus the new literature genuinely places `Z` on the perpendicular slice of a
canonical pure exceptional module.  This still does not prove `(1)`:
perpendicular-category theory alone supplies no weak-positivity statement, and
`(7)` can have mixed signs.  The reduction therefore needs an admissible
object or a rank estimate, not just its lattice and quadratic form.

## 4. Exact finite diagnostics and closed shortcuts

The identities `(8)`--`(11)` were checked by exact integer arithmetic on the
55 larger non-thin factors used in Claim 27.  The run reconstructed `Gamma`'s
Euler matrix from the QPA factor data and checked

```text
q_Gamma(z)=q_(Gamma^op)(u)
```

record by record; a mismatch was configured to stop the run.  There were no
mismatches.  The ignored working files are

```text
.research-scratch/magnitude-module-categories/claude-layer-hammock/
  thick_dual_excess_profile.py
  thick_dual_excess_profile_grade_dual.json
```

The exact command, run from the displayed directory, was

```text
uv run python thick_dual_excess_profile.py \
  > thick_dual_excess_profile_grade_dual.json
```

The engine is the QPA Rust port through its Python binding, commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`; the S5 controls use `GF(2)`,
right modules, and traversal-order path presentations.  This is
`verified-computationally` only on the stated 55 factors; the proof above is
independent of the computation.

Two uniform strengthenings are false.

1. **The transformed class need not be nonnegative.**  In each of
   `S5_11.12.31_rad3+ab, w=c*a` and
   `S5_11.12.31_rad3+ca, w=a*b`, some grade-two coordinates
   `sum_r a_jr z_r-z_j` are `1` and others are `-1`.  Thus `(7)` cannot
   uniformly be replaced by an actual semisimple module.

2. **Grade-permutation cycles do not carry the inequality separately.**  In
   `S5_11.12.32_rad3, w=c`, the 38 factor vertices form two `pi`-cycles.  If

   ```text
   q_Omega=sum_(x in Omega) z_x (Kz)_x,
   E_Omega=sum_(r in Omega intersect G_1)z_r,
   ```

   then their exact values are

   ```text
   cycle length 22:       (E_Omega,q_Omega)=(1,-1),
   cycle length 16:       (E_Omega,q_Omega)=(3, 6).
   ```

   The total is `(E_I,q(z))=(4,5)`, so the desired excess is one, but one
   cycle has negative contribution.  The symmetric factor
   `S5_11.21.23_rad3, w=c` has the same profile.  Hence the cycle-product
   argument proving endpoint multiplicity one in arXiv:2608.03856v2 cannot be
   transplanted by proving `(1)` on each cycle.  The coefficients `a_jr` in
   the actual quotients `V_r` connect the cycles and carry the compensation.

The most precise remaining target is therefore to use `(5)` together with
the rank-one frame two-extensions of Claim 24 to construct a global map whose
kernel or cokernel realizes

```text
q_(Gamma^op)([R_z]+[V_z]-[J_z])-length(R_z).
```

It must retain the cross-cycle maps in `V_z`; composition-vector dominance,
cyclewise positivity, and abstract perpendicular weak positivity are all
insufficient.

## Canonical implications

- Record the exact grade-dual filtration `(3)`--`(5)` and the transformed
  excess formula `(12)`.
- Record `Z in C^perp` and the purity of the canonical exceptional module
  `C`.
- Treat cyclewise grade-permutation positivity and sign-uniformity of `Phi z`
  as refuted shortcuts.
- Keep the thick generalized excess and the coupled Hall boundary sign open.
