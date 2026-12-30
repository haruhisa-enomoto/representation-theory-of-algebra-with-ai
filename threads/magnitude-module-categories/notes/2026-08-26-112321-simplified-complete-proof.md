# Simplified complete proof of the magnitude conjecture

Date: 2026-08-26T11:23:21+09:00
Agent: Codex (GPT-5.6)

## Result

Let `Lambda=kQ/I` be a representation-finite bound path algebra of rank `n`
over an algebraically closed field. Then

```text
chi(Lambda-mod)>=n,
```

with equality exactly when `Lambda` is special biserial.

The proof below is the shortest complete route supported by the current
evidence. It has five blocks:

```text
AR count
  -> local directed curvature
  -> finite covering average
  -> standard-form induction
  -> equality descent and the classical converse.
```

The scalar deletion identity is a direct vertex--arrow--mesh count; it uses
no inverse Hom matrix, block inversion, or Schur complement. The equality
descent is projective-local; it uses no finite convex control window around
each lifted almost-split mesh. The proof also omits the unused converse
`thinness => zero intrinsic excess`.

All counts below include multiplicity. Since the theorem and special
biseriality are componentwise, it is enough to treat connected algebras.

## 1. The AR count

For a representation-finite algebra `A`, let `N(A)` and `a(A)` be the number
of vertices and arrows in its Auslander--Reiten quiver. There are
`N(A)-rank(A)` meshes. The inverse-Hom/mesh formula gives

```text
sigma(A):=chi(A-mod)-rank(A)
         =2(N(A)-rank(A))-a(A).                         (1)
```

Thus `sigma` is twice the number of meshes minus the number of arrows.

## 2. The local directed theorem

Let `C` be a locally bounded, locally representation-finite category whose
finite-dimensional module category is directed. Fix an object `x`, put
`B=C/(x)`, and define

```text
rho_C(X)=2-indeg_C(X)  if X is nonprojective,
rho_C(X)=  -indeg_C(X) if X is projective.
```

Extend `rho_B` by zero on indecomposables nonzero at `x`. The finite local
change

```text
Delta_x(C)=sum_X (rho_C(X)-rho_B(X))                    (2)
```

satisfies

```text
Delta_x(C)>=0,                                          (3)
Delta_x(C)=0  =>  dim_k X(x)=1                          (4)
```

for every indecomposable `X` nonzero at `x`.

Only finitely many terms occur: the indecomposables nonzero at `x` are
finite, and finite supports make their two-sided Hom-neighbourhood, relative
source/sink terms, rejection-adjoint images, and factorization witnesses
finite.

### 2.1 Direct deletion count

Put

```text
H={X in ind(mod C) | X(x)!=0},       h=|H|,
D=(mod C)/[mod B].
```

Let `a_H` count ambient AR arrows internal to `H`, `z` the ambient arrows
crossing between `H` and its complement, and `p` the number of
tau-projectives of `D`. Let `c` and `r` count, respectively, relative arrows
and relative meshes not inherited from `mod C`. Define

```text
epsilon=2h-a_H-p-1.                                    (5)
```

The required scalar identity is

```text
Delta_x(C)=epsilon+c-r.                                 (6)
```

It follows from one crossing count. In an almost-split sequence

```text
0 -> U -> V -> W -> 0
```

over a finite representation-directed support algebra, for every simple
`S` one has

```text
[U:S]=0 => [W:S]<=1,       [W:S]=0 => [U:S]<=1.         (7)
```

Indeed, Ringel's support lemma supplies a sincere indecomposable directing
module on the support of `V`. Ringel's directed-algebra results then give
global dimension at most two, a weakly positive Euler form `q`, and the
Coxeter relation `u=w Phi` for the end dimension vectors. If `p_i` is the
projective root at `S_i`, then

```text
w_i-(w Phi)_i=q(w+p_i)-q(w)-q(p_i)>=-1;
```

the opposite algebra gives the dual inequality. Projectives and injectives
are likewise thin at each simple, since the directed support algebra is
schurian.

Now take a crossing arrow `M->Y` with `M` outside `H` and `Y` in `H`. The
module `M` is not injective: an irreducible map out of an injective is epic,
whereas a quotient of a module vanishing at `x` still vanishes there. In the
almost-split sequence starting at `M`, additivity and (7) show that the other
endpoint lies in `H` with value one and that the mesh contains exactly this
one crossing occurrence. Conversely, every mesh whose left translation
endpoint is outside `H` and right endpoint is in `H` contains exactly one
such occurrence. The opposite argument treats the other orientation; its
endpoint outside `H` cannot be projective. Hence

```text
crossing-arrow occurrences
  <-> ambient meshes with translation endpoints on opposite sides.   (8)
```

The ambient meshes with both translation endpoints in `H` are the `h-p`
non-tau-projective meshes of `D`. Comparing the remaining inherited meshes
with the relative meshes gives

```text
r=z-(p-1).                                              (9)
```

Partitioning the density sum into removed, crossing, inherited, and new
arrows and meshes gives

```text
Delta_x(C)=epsilon+(p-1+c-z),
```

and (9) proves (6).

### 2.2 Intrinsic curvature

The function

```text
d_X=dim_k X(x)
```

is faithful on the finite strict tau-factor `D`, additive on strict
tau-sequences, and has unit defects at the distinguished projective `P_x`
and injective `I_x`. Equation (7) makes `d` equal to one on every
tau-projective and tau-injective boundary object.

Faithfulness embeds each Hom space between tau-projectives into `k`.
Nonzero boundary maps compose nontrivially and directedness excludes cycles.
Thus the tau-projectives other than `P_x` form the incidence category of a
finite poset `T`. Iyama's minimal realization identifies

```text
D ~= T-Sp,                    |T|=p-1,                  (10)
```

where `T-Sp` is the category of systems of subspaces of one total vector
space and `d_X` is that total dimension.

Local standardness supplies path-length levels `0,...,L`. Every adjacent
bipartite slice is a tree: the first is the star at `P_x`; moving one level
deletes tau-injective leaves, translates the remainder, and adjoins the
unit-valued tau-projective leaves. Summing the tree edge counts yields

```text
epsilon=L-|T|.                                          (11)
```

A linear extension of `T` gives a nonzero chain of one-dimensional
`T`-spaces of length `|T|`, so `L>=|T|` and `epsilon>=0`.

If `T` has a three-element antichain, place it consecutively in a linear
extension and insert the three-line space

```text
k e_1,       k e_2,       k(e_1+e_2)  in k^2.
```

This gives a nonzero radical chain of length `|T|+1`. Thus `epsilon=0`
forces `width(T)<=2`. Cover such a `T` by two chains. A basis simultaneously
adapted to the resulting two filtrations decomposes every `T`-space into
lines; the support of each line is upward closed, including across relations
between the two chains. Consequently every indecomposable `T`-space has
total dimension one. We have proved

```text
epsilon>=0,
epsilon=0 => dim_k X(x)=1 for every X in H.             (12)
```

### 2.3 Boundary compensation

It remains to prove `c>=r`. For a new relative almost-split sequence

```text
0 -> M -> U -> N -> 0,
```

Iyama's rejection resolution gives paired boundary markers

```text
p_M=tau_C^-(M),             q_N=tau_C(N).
```

In the incidence realization the deleted one-dimensional simple gives

```text
Hom(p_M,S_x)!=0  iff  Hom(S_x,q_N)=0.                  (13)
```

Label the mesh plus or minus by these complementary alternatives. For a
plus mesh, the ambient sink sequence has the form

```text
0 -> q_N -> V_0 direct-sum Y -> N -> 0,
```

where `V_0(x)=0`, while `Y` is the unique middle summand nonzero at `x` and
`dim Y(x)=1` by (7). Let `R(Y)` be the maximal `B`-submodule and
`T_Y=Y/R(Y)`. Hoshino's torsion-radical lemma says that applying `R` to the
ambient sink gives the minimal relative sink. The plus vanishing gives
`Hom(S_x,Y)=0`, while `T_Y` contains `S_x` in its socle. The connecting map
is therefore injective and nonzero:

```text
0 != Hom(S_x,T_Y) -> Ext^1(S_x,R(Y)).                  (14)
```

An indecomposable summand detected by (14) supplies a new incoming arrow.
AR duality preserves its plus label. The opposite construction assigns a
new outgoing minus arrow to every minus mesh. Plus choices have distinct
targets, minus choices have distinct sources, and the preserved labels make
the two families disjoint. Hence

```text
c>=r.                                                    (15)
```

Equations (6), (12), and (15) prove the local theorem (3)--(4).

## 3. Finite covering average

Let `Abar` be a connected standard representation-finite algebra and

```text
Abar=C/G
```

its universal cover. The category `C` is locally representation-finite and
directed, and the free group `G` is residually finite. Let `x` lift a
primitive vertex `e`.

The local change at `x` is controlled by a finite set: start with the
finitely many indecomposables nonzero at `x` and close under the ambient and
relative source/sink terms, rejection adjoints, and factorization witnesses.
The same finite Hom-neighbourhood controls every intermediate deletion from
the orbit `Gx`; passing to a full exact subcategory can remove ambient
indecomposables but introduces none outside this package.

Choose a finite-index normal subgroup `Gamma<=G` which separates all
nontrivial translates of that finite package. Put `nu=[G:Gamma]`, choose
coset representatives `g_1=1,...,g_nu`, and define

```text
C_0=C,
C_j=C_(j-1)/(Gamma g_j x),
A_j=C_j/Gamma.
```

Then `A_0` and `A_nu` are respectively `nu`-sheeted covers of `Abar` and
`Abar/Abar e Abar`. Separation identifies the finite change
`A_(j-1)->A_j` with the local change at `g_jx` in `C_(j-1)`. Covering
preserves arrow multiplicities, meshes, and projectivity flags. Therefore

```text
sigma(A_(j-1))-sigma(A_j)=Delta_(g_jx)(C_(j-1)),
sigma(A_0)=nu sigma(Abar),
sigma(A_nu)=nu sigma(Abar/Abar e Abar).
```

Telescoping gives the exact average

```text
sigma(Abar)-sigma(Abar/Abar e Abar)
  =(1/nu) sum_(j=1)^nu Delta_(g_jx)(C_(j-1)).           (16)
```

Every intermediate category is locally representation-finite and directed,
so the local theorem makes every summand nonnegative. Hence

```text
sigma(Abar)>=sigma(Abar/Abar e Abar).                  (17)
```

If equality holds, the first summand in (16) vanishes. Since `g_1=1`, the
local equality clause makes every indecomposable `C`-module nonzero at `x`
one-dimensional at `x`.

## 4. Inequality and equality

Let `Abar` be the standard form of the original `Lambda`. They have the same
AR translation quiver, hence the same rank and

```text
sigma(Lambda)=sigma(Abar).                              (18)
```

Induct on the rank. For a primitive `e` of `Abar`, the quotient

```text
B=Abar/Abar e Abar
```

is representation-finite of smaller rank. It need not be standard; the
inductive hypothesis is applied to `B` through its own standard form. Thus
the characteristic-two standard-form issue does not enter. Equations (17)
and (18) give

```text
sigma(Lambda)=sigma(Abar)>=sigma(B)>=0.                 (19)
```

This proves the inequality.

Now suppose `sigma(Lambda)=0`. For every primitive vertex of `Abar`, (19)
forces equality in its deletion, so (16) applies with any prescribed lift
first. Every indecomposable finite-dimensional `C`-module is therefore
one-dimensional at every object in its support.

Every finite convex full subcategory `D` of `C` consequently has only
multiplicity-free indecomposables: extension by zero is a full exact
embedding `mod D -> mod C`. Pogorzały--Skowroński, Proposition 1, makes `D`
biserial. The left and right representables of `C` have finite support, so a
finite convex `D` containing that support supplies the two-uniserial radical
decomposition of each representable. Hence `C` is biserial.

Let `F_lambda` be covering pushdown. Bongartz--Gabriel prove

```text
F_lambda is exact,
F_lambda C(?,x)=Abar(?,Fx),
F_lambda(rad M)=rad(F_lambda M),
F_lambda sends simples to simples.                     (20)
```

Induction on length shows that pushdown preserves uniserial modules. If

```text
rad C(?,x)=U+V,                 W=U intersection V,
```

is a biserial decomposition, apply `F_lambda` to

```text
0 -> W -> U direct-sum V -> rad C(?,x) -> 0.
```

Exactness and (20) give the corresponding decomposition of
`rad Abar(?,Fx)` into two uniserials with simple or zero intersection. The
opposite covering handles right projectives. Thus `Abar` is biserial.

For a representation-finite algebra, the Skowroński--Waschbüsch criterion
identifies biseriality with `beta<=2`, and equivalently with special
biseriality. Hence `beta(Abar)<=2`. The common AR translation quiver gives
`beta(Lambda)=beta(Abar)<=2`, so `Lambda` is special biserial.

## 5. Special biserial converse

Suppose `Lambda` is representation-finite special biserial. Repeatedly
quotient by the socles of the nonuniserial indecomposable
projective-injectives. At each Drozd--Kirichenko rejection step, one AR
vertex, two arrows, and one mesh disappear, while the rank is unchanged.
Formula (1) shows that `chi` and `sigma` are unchanged. The terminal quotient
is a representation-finite string algebra.

For a representation-finite string algebra let `E_i` count the meshes with
`i` middle summands and let `ell` count the AR arrows entering projectives.
There are no meshes with more than two middle summands, so

```text
a=ell+E_1+2E_2,                 N-n=E_1+E_2.           (21)
```

A string algebra is monomial, so `ell` is the number of arrows in its
ordinary quiver. Butler--Ringel identify those arrows bijectively with the
one-middle AR meshes; hence `ell=E_1`. Substituting (21) into (1) gives

```text
sigma=2(E_1+E_2)-(ell+E_1+2E_2)=E_1-ell=0.
```

Rejection transports the equality back to `Lambda`. This proves the
converse and completes the theorem.

## 6. Minimality and dependency audit

The proof uses the following irreducible inputs.

1. The local intrinsic term still needs Iyama's strict factor and minimal
   incidence realization, local standardness, and the slice-tree count.
   Recorded counterexamples rule out replacing them by a sign of the
   symmetric mesh form, a level charge, or composition-superlevel charges.
2. Boundary compensation still needs Hoshino minimality and preservation of
   the plus/minus label. The former ensures the `Ext^1`-detected summand
   survives minimalization; the latter makes the two arrow families disjoint.
3. Covering still needs finite control and residual finiteness. Direct
   deletion over an arbitrary non-directed algebra reduces to an indefinite
   Euler pairing, and the tested termwise and one-module shelling
   strengthenings fail.
4. Equality descent needs only finite convex enlargement around a
   representable, not around every lifted AR mesh.

The dependencies removed from the proof are:

- block Hom inversion and the Schur complement for the scalar deletion
  identity;
- a separate finite convex algebra for each covering-average summand;
- the reverse intrinsic implication `all thin => epsilon=0`;
- lifted-mesh factorization and projectivity witnesses in the equality case;
- finite-hammock theory, Ringel--Vossieck, and von Höhne as load-bearing
  inputs.

No further strict deletion is presently justified: each remaining mechanism
either supplies a logically distinct sign or is protected by an explicit
counterexample/obstruction.

## Source locators

- Ringel, directed weak positivity and Coxeter calculation: locators in
  [`2026-08-23-135659-hammock-free-zero-end-boundary.md`](2026-08-23-135659-hammock-free-zero-end-boundary.md).
- Iyama incidence realization, Nakayama pairing, and its independent audit:
  [`2026-08-23-115324-iyama-incidence-hammock-free-repair.md`](2026-08-23-115324-iyama-incidence-hammock-free-repair.md) and
  [`2026-08-23-121826-independent-iyama-repair-audit.md`](2026-08-23-121826-independent-iyama-repair-audit.md).
- Hoshino boundary injection: source locators and proof in
  [`2026-08-22-165222-hammock-free-short-proof.md`](2026-08-22-165222-hammock-free-short-proof.md).
- Finite deletion control and covering:
  [`2026-08-22-145332-finite-deletion-control-covering-average.md`](2026-08-22-145332-finite-deletion-control-covering-average.md).
- Direct scalar count and its local form:
  [`2026-08-26-104221-direct-count-and-local-directed-deletion.md`](2026-08-26-104221-direct-count-and-local-directed-deletion.md).
- Projective descent and exact source locators:
  [`2026-08-26-105655-projective-descent-equality-transfer.md`](2026-08-26-105655-projective-descent-equality-transfer.md).
- Butler--Ringel, printed pp. 148 and 174--175: derivative lines 102--121
  and 606--633 in
  `references/derived/text/butler-ringel-few-middle-terms.txt`.
- Drozd--Kirichenko rejection and the Skowroński--Waschbüsch string reduction:
  exact statements are recorded in the source audit for Claim 21 and in the
  source manuscript lines 526--585 and 746--798.

## Canonical implications

- This note is the present shortest complete evidence for Claim 21.
- Claim 20 should continue to use the local average (16), with finite convex
  deletion windows retained only as an optional realization of its terms.
- Claim 21's equality implication should continue to use projective descent,
  not per-mesh finite windows.
