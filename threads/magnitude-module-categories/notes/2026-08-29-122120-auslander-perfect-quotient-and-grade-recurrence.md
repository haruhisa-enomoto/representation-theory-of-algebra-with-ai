# The canonical perfect quotient and the grade--Coxeter recurrence

Date: 2026-08-29T12:21:20+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Keep the one-socle setup of Claims 22--26.  Thus

```text
Q=(A-mod)/[B-mod],                  F=Q(P,-)=D Q(-,I),
d_X=dim_k F(X),                     z=d-1_D,
H_XY=dim_k Q(X,Y),                  K=H^(-1).
```

This note extracts the part of the recent Auslander-regular literature that
does apply to the thick factor.  It gives a canonical exceptional perfect
module and an exact nonnegative grade recurrence.  It does **not** prove the
remaining inequality

```text
e^-(Q,d)=z^T K z-sum_(R in Inj Q)(d_R-1)>=0.             (1)
```

The recurrence is proved below; its use as a positivity theorem remains open.

## 1. The diagonal Auslander algebra

Let `Gamma` be the basic algebra of finite-dimensional covariant functors on
`Q`.  Write

```text
P_X=Q(X,-),                 I_X=D Q(-,X),                S_X=simple at X.
```

Iyama IV, Theorem 3.4, identifies a finite strict tau-category with the
present additive function with `mod_sp Lambda`; equivalently its functor
algebra `Gamma` is diagonal Auslander regular of global dimension at most two.
The exact source is `TAU4new.tex`, lines 707--736.  In the present minimal
one-socle realization the grade blocks are

```text
G_0={I},
G_1=Inj(Q)\{I},
G_2=ind(Q)\Inj(Q).                                      (2)
```

Indeed the minimal projective resolution of `S_X` is the functor resolution
given by the left tau-sequence at `X`: it has length zero at `I`, length one
at the other tau-injectives, and length two elsewhere.  Diagonality makes
these projective dimensions equal to the grades.

The module `F=P_P=I_I` is the sincere projective--injective brick of Claim 25,
with simple top `S_P`, simple socle `S_I`, and composition vector `d`.  The
only simple projective is `S_I`; hence `Gamma` is a right peak algebra.  Its
projectives have essential socle consisting of copies of `S_I`, and

```text
soc(P_X)=S_I^(d_X),                 E(P_X)=F^(d_X).       (3)
```

Here `(3)` also follows directly from
`d_X=dim Q(P,X)=dim Q(X,I)` and the representing/corepresenting
identification of `F`.

## 2. A canonical exceptional 1-perfect brick

Assume `F` is not simple, as is automatic in the thick stratum, and put

```text
C=F/S_I,                           c=[C]=d-e_I.          (4)
```

Then

```text
0 -> S_I -> F -> C -> 0                                  (5)
```

is a minimal projective resolution.  It does not split because `F` is
indecomposable and non-simple, so `pd C=1`.

Every nonzero submodule of a projective `Gamma`-module contains `S_I`, by the
right peak property.  On the other hand `C` has no `S_I` composition factor:
`[F:S_I]=dim F(I)=dim End_Q(I)=1`.  Consequently

```text
Hom_Gamma(C,Gamma)=0,
grade C=pd C=1.                                           (6)
```

Thus `C` is 1-perfect.  It is also exceptional.  Given an endomorphism of
`C`, projectivity of `F` lifts its composite with `F -> C` to an endomorphism
of `F`.  Since `End(F)=k`, the endomorphism of `C` is scalar.  Applying
`Hom_Gamma(-,C)` to `(5)` and using `Hom(S_I,C)=0` gives

```text
End_Gamma(C)=k,                    Ext^1_Gamma(C,C)=0.    (7)
```

In simple-composition coordinates,

```text
c^T K=e_P^T-e_I^T,                 c^T K c=1.            (8)
```

The transpose calculation applied to `(5)` gives

```text
tau_1 C=rad F.                                             (9)
```

Explicitly, the Nakayama functor sends the two projectives in `(5)` to
`I_I=F` and `I_P=S_P`.  The induced nonzero map `F -> S_P` is the top
quotient, so its kernel is `rad F`.

For the campaign's column-vector Coxeter convention
`Phi=-H K^T`, the perfect-module Coxeter formula therefore reads

```text
Phi c=d-e_P.                                               (10)
```

The general formula used in `(10)` is proved in
`2603.23354v1`, source lines 1673--1696: for an `n`-perfect module `M`,
the Coxeter transformation sends `[M]` to
`(-1)^(n+1)[tau_n M]`.

Equations `(4)`--`(10)` give an actual exceptional module behind the vector
`d-e_I`.  They do not make `z=d-1_D` an actual module class: the latter is
still the virtual difference `[C]-sum_(X!=I)[S_X]`.

## 3. Exact grade coresolutions and the weighted recurrence

Let `pi` be the grade permutation, in the convention in which the final
projective in a minimal resolution of `I_X` is `P_(pi(X))`.  The revised
Auslander--Gorenstein theorem in `2608.03856v2`, source lines 425--466, proves
that this final projective occurs with multiplicity exactly one.  Its proof is
not merely a dimension count at one vertex: it obtains inequalities along a
cycle of the grade permutation and multiplies them so the division-ring
dimensions cancel (lines 450--463).

In global dimension two, `(2)` and endpoint multiplicity one force the
following minimal injective coresolutions.  For `r in G_1`,

```text
0 -> P_(pi(r)) -> F^(d_(pi(r))) -> I_r -> 0.             (11)
```

For `j in G_2`, there are uniquely determined nonnegative integers `a_jr`
such that

```text
0 -> P_(pi(j)) -> F^(d_(pi(j)))
  -> direct_sum_(r in G_1) I_r^(a_jr) -> I_j -> 0.       (12)
```

The first injective term is the injective envelope from `(3)`.  Diagonality
allows only grade-one injectives in the next term, and the revised endpoint
theorem gives the final copy of `I_r` or `I_j` with multiplicity one.

Take the `S_P` composition multiplicity in `(11)` and `(12)`.  We have

```text
[F:S_P]=1,                 [I_X:S_P]=d_X,
[P_X:S_P]=[X=P].                                         (13)
```

Since `pi(I)=P`, bijectivity implies `pi(r)!=P` for `r in G_1` and
`pi(j)!=P` for `j in G_2`.  Equations `(11)`--`(13)` therefore give the exact
weighted recurrence

```text
d_(pi(r))=d_r                                      (r in G_1),
sum_(r in G_1) a_jr d_r=d_j+d_(pi(j))              (j in G_2).  (14)
```

This is the intrinsic version of the Coxeter--Bruhat pattern seen in the
computations.  If the simples are ordered by grades `2,1,0`, the theorem of
Klász--Marczinzik--Thomas, `2501.09447v2`, source lines 579--594, gives

```text
Phi=P_pi U
```

with `U` upper triangular.  In the present convention its rows are exactly

```text
U_r= e_r-d_r e_I                                      (r in G_1),
U_j=-e_j+sum_r a_jr e_r-d_(pi(j))e_I                  (j in G_2),
U_I=-e_I.                                                (15)
```

Thus `(14)` can be read either from the actual coresolutions or from the new
Bruhat factorization.  The coresolution proof avoids making matrix
factorization a black box.

The open endpoint term in `(1)` is now

```text
E_I=sum_(r in G_1)(d_r-1).                              (16)
```

Equation `(14)` propagates every thick grade-one coordinate along the grade
permutation into the grade-two recurrence.  It is a genuine global coupling,
but summing `(14)` naively does not yet imply `(1)`.

## 4. What prinjective positivity does and does not give

Peña--Simson, *Prinjective modules, reflection functors, quadratic forms, and
Auslander--Reiten sequences*, Proposition 4.2, proves that finite prinjective
type makes the associated Tits form weakly positive; Proposition 4.4
identifies its bilinear form with `Hom-Ext^1`.  The prepared page-delimited
source is
`references/derived/text/pena-simson-prinjective-modules-reflection-functors-quadratic-forms-ar-sequences.txt`,
lines 779--885.

This theorem does not directly close `(1)`:

1. `z_I=0`, whereas every nonzero socle-projective `Gamma`-module has a
   positive `S_I`-socle.  Thus `z` is not the dimension vector of a nonzero
   object in `mod_sp Gamma`.
2. The augmented quadratic form

   ```text
   Qtilde(t,x)=t^2-t 1_(Inj Q)^T x+x^T Kx,
   Qtilde(1,z)=e^-(Q,d)+1,
   ```

   is not weakly positive on the whole nonnegative orthant.  Claim 25's
   `loop_rad2_D4,w=x` control has the projective-side value `-2` at
   `(1,1_D)`; passing to the opposite gives the injective-side obstruction.
   Hence no finite-prinjective Tits form can identify with this augmentation
   uniformly.
3. Socle-projective finiteness is not supplied for the one-level-higher
   Auslander algebra.  An application of Proposition 4.2 would require an
   actual finite matrix problem and a proof that `(1,z)` is an admissible
   coordinate, not just the numerical equality above.

The useful part of Peña--Simson is therefore the orbit-dimension mechanism:
if the grade-cycle recurrence can be realized as a finite matrix problem, a
lower bound on stabilizer dimension would prove `(1)`.  That realization is
the remaining issue.

## 5. Exact diagnostics

The recurrence `(14)` and Bruhat form `(15)` were checked from exact QPA AR
data in 55 larger non-thin factors: 31 S5 factors and 24 bipartite
`D_6,D_7,D_8,E_6,E_7,E_8` factors.  Together with the three earlier mixed
controls, every tested thick factor satisfies the same structure.

For the 55 larger factors, `(E_I,e^-,q-1)` has no negative `e^-`.  The two
hard symmetric S5 factors have

```text
(E_I,e^-,q-1)=(4,1,5).
```

Four thick relative injectives have local outdegree one there; compensation
appears only after following the grade permutation through distant grade-two
vertices.  The upper Bruhat transform `Uz` is not sign-uniform across the
whole corpus, and even Coxeter iterates can pass through mixed-sign vectors.
Consequently neither vertexwise positivity nor a single positive-vector
reflection proves `(1)`.  The revised paper's cycle-product argument is the
right scale for the next attempt.

The ignored diagnostics are

```text
.research-scratch/magnitude-module-categories/claude-layer-hammock/
  auslander_canonical_module.py
  auslander_canonical_module.json
  thick_dual_excess_profile.py
  thick_dual_excess_profile.json
  thick_dual_excess_profile_bruhat.json
  hard_s5_auslander.py
  hard_s5_auslander.json
```

They use the QPA Python binding over the fields recorded by the source
corpora; the session preflight passed for qpa-rust commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

## Canonical implications

- Record `C=F/S_I` as a canonical exceptional 1-perfect brick with
  `Phi[C]=[rad F]`.
- Record the exact grade-one/grade-two coresolutions and recurrence `(14)`.
- Retain the generalized excess and coupled boundary Hall sign as open.
- Do not invoke prinjective weak positivity until an actual finite matrix
  realization of the distinguished augmented coordinate has been proved.
