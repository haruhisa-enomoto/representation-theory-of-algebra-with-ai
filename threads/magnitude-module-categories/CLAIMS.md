# Claims: magnitude of module categories

<!--
Curated 2026-10-07. Former coordinates (old 1--135) are mapped in
notes/2026-10-07-075347-claim-catalog-curation.md, which also preserves every
removed or compacted entry verbatim.
-->

## Conjecture A and its proof components

### 1. Børve--Horiatakis--Kalck Conjecture A

Status: proved/agent

Statement: Let `Lambda=kQ/I` be a representation-finite bound path algebra
of rank `n` over an algebraically closed field `k`. Then
`chi(Lambda-mod) >= n`, with equality if and only if `Lambda` is special
biserial.

Evidence:

- [Consolidated full proof with explicit literature inputs](SIMPLIFIED-PROOF.md); independent audit pending.
- [Frozen research proof, F1](notes/2026-09-10-211227-frozen-research-proof.md)
- [Independent audit of F1](notes/2026-09-10-222631-independent-audit-of-frozen-proof-f1.md)
- [All-orbit averaging alternative and exact hammock imports](notes/2026-09-19-182152-all-orbit-average-and-hammock-import.md)
- Lean formalization of the graded-interval proof: `magnitude-conjecture-formalization`.

Dependencies: Claims 4 and 5 for directed deletion; Claims 2 and 7 for the
separate F1 proof. Literature inputs and the component simplification notes
are specified in the consolidated proof.

### 2. Top--socle weighted mesh formulas

Status: proved/agent

Statement: Let `Lambda=kQ/I` be a representation-finite bound path
algebra of rank `n`, using the unvalued Auslander--Reiten-quiver conventions of
Børve--Horiatakis--Kalck.  For every nonprojective indecomposable `X`, let
`alpha(X)` be the number of indecomposable middle summands, with multiplicity,
in the almost-split sequence ending at `X`, let `t(X)` be the composition
length of `top X`, and let `u(X)` be the composition length of `soc(tau X)`.
If `ell` is the number of Auslander--Reiten arrows ending at projectives, then

```text
sum_X t(X)(2-alpha(X)) = ell,
sum_X u(X)(2-alpha(X)) = ell,
chi(Lambda-mod)-n
  = sum_X (t(X)-1)(alpha(X)-2)
  = sum_X (u(X)-1)(alpha(X)-2).
```

All four sums are over nonprojective indecomposable modules.

Evidence:

- [`2026-08-21-003534-magnitude-weighted-mesh-identities.md`](notes/2026-08-21-003534-magnitude-weighted-mesh-identities.md)
- [`2026-09-10-130616-biserial-converse-from-weighted-upper-bound.md`](notes/2026-09-10-130616-biserial-converse-from-weighted-upper-bound.md)

Dependencies: none.

### 3. Unit two-sided additive length equations

Status: proved/agent

Statement: Let `Lambda=kQ/I` be a basic representation-finite bound path
algebra over an algebraically closed field.  Let `K` be its Auslander--Reiten
mesh matrix, let `d` be the vector of composition lengths of the indecomposable
modules, and let `p` and `i` be the indicator vectors of the indecomposable
projective and injective modules.  Then

```text
K^T d = p,                    K d = i.
```

In particular, the magnitude surplus is `1^T K 1-n=2E-A`, and the conjectural
inequality is a combinatorial inequality for a finite translation quiver
carrying one positive integral function with unit left and right boundary
defects.

Evidence:

- [`2026-08-21-021444-two-sided-length-and-pi-reduction.md`](notes/2026-08-21-021444-two-sided-length-and-pi-reduction.md)

Dependencies: none.

### 4. Thin-peak tau-factor primitive-idempotent deletion formula

Status: proved/agent

Statement: Let `A` be basic, representation-finite, and
representation-directed over an algebraically closed field. Fix a simple
`E`, its primitive idempotent `e`, and `B=A/AeA`. Put
`Q=(mod A)/[mod B]`, `phi=1-theta+tau`, and
`d_X=[X:E]=dim Q(P(E),X)`. Let `N_E,A_E,p_E` count the nonzero
indecomposables of Q, its arrows with multiplicity, and its tau-projectives;
let `x_E` count ambient arrows between these objects and `ind B`, and
`c_E` count new B-irreducibles.
The Hom-dimension matrix of Q is `phi^(-1)`, and

```text
e_E=1^T phi 1-1=(d-1)^T phi(d-1)
   =2N_E-A_E-p_E-1=L-(p_E-1)>=0,

(chi(mod A)-rank(A))-(chi(mod B)-rank(B))
  =e_E+p_E-1+c_E-x_E.
```

Here `L` is the grade of the unique sink when the unique source has grade
zero. The concrete equivalence `Q ~= T-Sp`, for the opposite projective
Hom poset T with `|T|=p_E-1`, identifies `Q(P(E),-)` with total space.
For every saturated chain of upward-closed supports from empty to T, let
`delta_i` be the radical depth of the nonzero inclusion between the
successive one-dimensional objects. Then `e_E=sum_i(delta_i-1)`.
For the step `U -> U union {t}`, one has `delta_i>1` exactly when there
are pairwise incomparable `u,t,v` with `u in U` and `v outside U union {t}`.
Moreover, `e_E=0` exactly when T has width at most two, equivalently when
every surviving indecomposable has `[X:E]=1`.

Evidence:

- [Intrinsic term and support inclusions](notes/2026-09-10-093756-intrinsic-term-and-thin-support-inclusions.md)
- [Realization through a faithful quotient](notes/2026-09-10-095630-faithful-quotient-and-concrete-realization.md)
- [Direct mesh grading](notes/2026-09-10-173409-direct-mesh-grading-of-the-primitive-factor.md)
- [Boundary proof through Schur images](notes/2026-09-10-113511-zero-end-boundary-from-schur-images.md)
- [Consolidated simplified proof](SIMPLIFIED-PROOF.md), Sections 2--6 and 9 for the parts used in the conjecture; independent audit pending.
- [Direct count and local deletion](notes/2026-08-26-104221-direct-count-and-local-directed-deletion.md)
- Independent audit of the earlier deletion proof

Dependencies: none.

### 5. Representation-directed primitive-deletion monotonicity

Status: proved/agent

Statement: Let `C` be a locally bounded category over an algebraically closed
field which is locally representation-finite and whose finite-dimensional
module category has no cycle of nonzero nonisomorphisms. For an object `x`,
put `B=C/(x)` and define `rho_C(X)=2 [X is nonprojective]-indeg_C(X)`.
Extending `rho_B` by zero on modules nonzero at `x`, the finite local change
satisfies

```text
Delta_x(C)=sum_X(rho_C(X)-rho_B(X))
          =epsilon(Q_x)+c_x-r_x>=0,
```

where `Q_x=(mod C)/[mod B]`, `epsilon` is Claim 4's intrinsic term, and
`c_x,r_x` count new arrows and meshes. Equality forces `dim_k X(x)=1` for
every indecomposable `C`-module nonzero at `x`. In particular,
`chi(mod A)>=rank(A)` for every basic representation-finite
representation-directed algebra `A`.

Evidence:

- [`2026-09-10-113511-zero-end-boundary-from-schur-images.md`](notes/2026-09-10-113511-zero-end-boundary-from-schur-images.md)
- [`2026-09-10-091708-boundary-compensation-by-ext-exact-sequences.md`](notes/2026-09-10-091708-boundary-compensation-by-ext-exact-sequences.md)
- [Consolidated simplified proof](SIMPLIFIED-PROOF.md), Sections 2--9 for the finite-dimensional case; independent audit pending.
- [AR comparison by separated extension supports](notes/2026-09-22-190818-ar-comparison-by-separated-extension-supports.md), parts 4–5, replaces the finite-dimensional compensation argument without zero-or-one Ext bounds.
- [`2026-09-10-122636-finite-support-quotients-and-two-sided-equality.md`](notes/2026-09-10-122636-finite-support-quotients-and-two-sided-equality.md)
- [`2026-08-26-104221-direct-count-and-local-directed-deletion.md`](notes/2026-08-26-104221-direct-count-and-local-directed-deletion.md)
- [`2026-08-26-111029-minimal-local-curvature-package.md`](notes/2026-08-26-111029-minimal-local-curvature-package.md)
- [`2026-09-10-085127-deletion-order-average-without-finite-covers.md`](notes/2026-09-10-085127-deletion-order-average-without-finite-covers.md)

Dependencies: Claim 4.

### 6. Directed zero surplus forces multiplicity-free modules

Status: proved/agent

Statement: Let `A` be a basic representation-finite,
representation-directed bound path algebra over an algebraically closed
field.  If `chi(A-mod)=rank(A)`, then every indecomposable `A`-module is
composition-multiplicity-free.  Consequently `A` is special biserial.

Evidence:

- [`2026-08-21-111643-representation-directed-equality.md`](notes/2026-08-21-111643-representation-directed-equality.md)

Dependencies: Claims 4 and 5.

### 7. Covering reduction by averaging deletion orders

Status: proved/agent

Statement: Let `A` be a basic connected standard representation-finite algebra
over an algebraically closed field, `C -> A` its directed universal cover with group
`G`, and `x` a lift of a primitive vertex `e`. Write
`sigma(A)=chi(mod A)-rank(A)`. There is a finite set
`T subset Gx minus {x}`, of size `m`, such that Claim 5's local changes satisfy

```text
sigma(A)-sigma(A/AeA)
  = sum_{S subset T} |S|!(m-|S|)!/(m+1)! Delta_x(C/(S)).
```

The weights are positive and sum to one. Each summand is nonnegative.
Equality forces `Delta_x(C)=0`, hence every indecomposable `C`-module nonzero
at `x` has dimension one at `x`. The identity uses no residual finiteness or
intermediate finite covers. For every basic representation-finite algebra A
over an algebraically closed field, including nonstandard A, one also has
sigma(A)>=sigma(A/AeA) at every
primitive e, and sigma(A_S)<=sigma(A_T) for vertex subsets S subset T.

Evidence:

- [`2026-09-10-085127-deletion-order-average-without-finite-covers.md`](notes/2026-09-10-085127-deletion-order-average-without-finite-covers.md)
- [`2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md`](notes/2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md), Sections 1–3, for the general conclusion.

Dependencies: Claim 5 for nonnegativity and equality; the standard universal
cover and its AR orbit identifications for the identity; Claim 28's
support-function invariance for transfer to nonstandard algebras.

### 8. The representation-finite self-injective case

Status: proved/agent

Statement: Let `A` be a basic representation-finite self-injective bound path
algebra over an algebraically closed field.  Then `chi(A-mod)>=rank(A)`,
with equality if and only if `A` is special biserial.  More precisely, for a
connected nonsemisimple component with stable Auslander--Reiten quiver
`ZQ/<zeta tau^(-r)>`, where `Q` has `d` vertices and Coxeter number `h_Q`,
one has

```text
rank(A)=dr/(h_Q-1),
chi(A-mod)-rank(A)=2(r-rank(A))
                  =2r(h_Q-1-d)/(h_Q-1).
```

The surplus vanishes exactly for tree class `A`; equivalently, exactly when
the stable meshes have at most two nonprojective middle summands, which is
the special-biserial condition in finite representation type.

Evidence:

- [`2026-08-21-172004-self-injective-case.md`](notes/2026-08-21-172004-self-injective-case.md)

Dependencies: Claim 3.

## Exact surplus identities and reformulations

### 9. Eta-ladder first-Betti reduction

Status: proved/agent

Statement: Let `A` be a basic representation-finite bound path algebra over
an algebraically closed field, let `V=A/rad A`, and, for a nonprojective
indecomposable `X`, put `b_1(X)=dim_k Ext^1_A(X,V)`.
For every simple `S` with nonsimple injective envelope `I(S)`, form Iyama's
eta ladder for the Nakayama pair `(I(S),tau^-(S))`, and let `W_X` be the total
multiplicity of `X` in all layers of all these ladders.  Then

```text
W_X=b_1(X)=length(top(Omega X))>=1,
sum_X (2-alpha(X))b_1(X)=ell,
chi(A-mod)-rank(A)=sum_X (alpha(X)-2)(b_1(X)-1).
```

Moreover, for every almost-split sequence `0 -> tau X -> E -> X -> 0`,
one has the local mesh inequality `b_1(X)+b_1(tau X)-b_1(E)>=0`.

Evidence:

- [`2026-08-21-163652-eta-ladder-first-betti-reduction.md`](notes/2026-08-21-163652-eta-ladder-first-betti-reduction.md)

Dependencies: none.

### 10. General deletion and port-graph Euler formulas

Status: proved/agent

Statement: Let A be basic and representation-finite over an algebraically
closed field, e any idempotent, B=A/AeA, D=(mod A)/[mod B], and
q=n(A)−n(B). Let c be the total increase of irreducible dimensions between
B-modules on restriction to mod B, r the number of almost split B-sequences
not almost split over A, z the number of ambient crossing arrows, and t the
number of ambient almost split sequences with exactly one B-endpoint.
With delta=z−t, one has delta≥0 and

```text
sigma(A)−sigma(B)=chi(D)−q+c−r−delta.
```

For primitive e this is equivalently sigma(A)−sigma(B)=R_E+c−r, where
R_E=|I_E|−a_E+t_E−1, I_E is the surviving indecomposable set, and a_E,t_E
count ambient arrows and meshes with at least one endpoint in that set.
Directed primitive deletion has delta=0 and R_E=chi(D)−1.

Moreover, form the port graph of the AR quiver with one left port for each
noninjective indecomposable, one right port for each nonprojective
indecomposable, internal edges for arrows having both ports, and boundary
half-edges for arrows having one port.  If `C`, `b`, and `h` are its number
of internal connected components, boundary half-edges, and total cycle rank,
then `sigma(A)=C-b-h`.

Evidence:

- [`2026-08-21-130355-cyclic-deletion-and-port-sections.md`](notes/2026-08-21-130355-cyclic-deletion-and-port-sections.md)
- [General theory inside the proof](notes/2026-09-22-180649-general-theory-inside-the-magnitude-proof.md), part 6, for arbitrary idempotents and the quotient-magnitude formulation.

Dependencies: Claims 33 and 41 for the quotient-magnitude formulation;
the port-graph identity is independent of these.

### 11. Normalized arrow-orbit decomposition

Status: proved/agent

Statement: Let `A` be a basic representation-finite bound path algebra over
an algebraically closed field, let `d_X` be the composition length of an
indecomposable `X`, and let `E` be the number of nonprojective
indecomposables.  For an AR arrow `a:X->Y`, put

```text
lambda_L(a)=d_Y/(d_X+d_(tau^-X))   if X is noninjective,
lambda_R(a)=d_X/(d_Y+d_(tau Y))    if Y is nonprojective.
```

If `O` runs over the arrow-translation orbits, then

```text
sum_a(lambda_L(a)+lambda_R(a))=2E,
S(A)=sum_O(q(O)-|O|),
q(O)=sum_(a in O)(lambda_L(a)+lambda_R(a)).
```

For a cyclic orbit written `a_j:X_j->X_(j-1)`, with `z_j=d_(X_j)`,
`q(O)=2 sum_j z_j/(z_(j-1)+z_(j+1))`. Positivity of the `z_j` alone does
not make an individual orbit defect `q(O)-|O|` nonnegative; the sign of the
total requires global translation-quiver constraints.

Evidence:

- [`2026-08-21-140838-sections-and-orbit-charge-obstruction.md`](notes/2026-08-21-140838-sections-and-orbit-charge-obstruction.md)

Dependencies: Claim 3.

### 12. Signed separated Gram form

Status: proved/agent

Statement: Let `A` be a basic representation-finite bound path algebra over
an algebraically closed field, let `K` be its mesh matrix, let `d` be the
composition-length vector, and let `i,p` be the injective and projective
indicator vectors.  Define

```text
L_big = [[I, K-I], [K^T-I, I]],   D=(d,d),   u=(1,1),   b=(i,p).
```

Then `L_big` is the signed Gram matrix of the full separated AR graph (solid
incidences) together with the translation matching (dotted incidences), and

```text
L_big D=b,   <u,D>=2 rank(A),   q(u)=2 chi(A-mod),
chi(A-mod)-rank(A)=-1/2 <u,D-u>.
```

Hence the magnitude inequality is equivalent to the mixed signed-form
inequality `<u,D-u><=0`.  For `q(v)=v^T L_big v`, each incidence has cross
coefficient `+/-2`, so it corresponds to two parallel lines in the standard
unit-form bigraph normalization.

Evidence:

- [`2026-08-21-185141-signed-bigraph-unit-form.md`](notes/2026-08-21-185141-signed-bigraph-unit-form.md)

Dependencies: Claim 3.

### 13. Classical-Auslander Ext reformulation

Status: proved/agent

Statement: Let `Lambda` be representation-finite over an algebraically
closed field, let `M` be its additive generator, put
`Gamma=End_Lambda(M)`, and let `S` be the sum of the simple `Gamma`-modules.
If `N`, `A`, and `E=N-n` count the indecomposables, AR arrows, and
nonprojective indecomposables of `Lambda`, then

```text
dim Hom_Gamma(S,S)=N,   dim Ext^1_Gamma(S,S)=A,   dim Ext^2_Gamma(S,S)=E,
```

and Conjecture A's inequality is exactly
`dim Ext^1_Gamma(S,S) <= 2 dim Ext^2_Gamma(S,S)`. This inequality does not
follow from Auslander-regularity or even right diagonal
Auslander-regularity: the four-vertex commutative-diamond algebra with
four arrows and relation `ab-cd` is right diagonal Auslander-regular of
global dimension at most two, but the sum `T` of its simples has
`dim Ext^1(T,T)=4` and `dim Ext^2(T,T)=1`.

Evidence:

- [`2026-08-31-031117-auslander-ext-reformulation-and-regular-counterexample.md`](notes/2026-08-31-031117-auslander-ext-reformulation-and-regular-counterexample.md)

Dependencies: Claim 3; the standard simple-functor resolutions for a
classical Auslander algebra; Klász--Marczinzik, arXiv:2508.19079v1, source
lines 628--673.

### 14. Primitive-deletion Schur pairing

Status: proved/agent

Statement: Let `A` be a basic representation-finite bound path algebra over
an algebraically closed field, let `S` be a simple belonging to a primitive
idempotent `e`, and put `B=A/AeA`.  Split `ind A=C disjoint_union D`, where
`C=ind B`, let `H` be the Hom matrix, `K=H^(-1)`, and define

```text
h=(K_DD)^(-1),
a=(K^T 1)|_D,                  b=(K 1)|_D.
```

Let `d_X=[X:S]` on `D`, let `p,i` be the unit vectors at `P(S),I(S)`, put
`m=d_(P(S))=d_(I(S))`, and set `x=a-p`, `y=b-i`.  Then

```text
S(A)-S(B)=a^T h b-1=x^T h y-(m-1),
```

where `S(A)=chi(A-mod)-rank(A)`.  Thus primitive deletion at `S` is
surplus-monotone exactly when `x^T h y>=m-1`.

Evidence:

- [`2026-08-21-193328-primitive-deletion-schur-pairing.md`](notes/2026-08-21-193328-primitive-deletion-schur-pairing.md)

Dependencies: Claim 3.

### 15. Rejective factor-category Euler pairing

Status: proved/agent

Statement: Under Claim 14's hypotheses, the inclusion
`B-mod -> A-mod` is rejective, with left adjoint `L(X)=X/(AeA)X` and right
adjoint `R(X)={x | (AeA)x=0}`.  Claim 14's matrix
`h=(K_DD)^(-1)` is the Hom matrix of the factor category
`Q=(A-mod)/[B-mod]`.  If

```text
lambda_X=|L(X)|_oplus,             rho_X=|R(X)|_oplus,
ell=d-1_D+rho,                     r=d-1_D+lambda,
```

then `ell,r` are nonnegative integral vectors and

```text
x=-K_DD^T ell,    y=-K_DD r,    x^T h y=ell^T K_DD r.
```

For the factor and reverse-factor ladders in `Q`, `d_X` is respectively the
total multiplicity of `P(S)` and `I(S)` through all radical layers.  In
particular `m-1=dim rad_Q(P(S),P(S))` counts the nonidentity return layers.
Writing `a=(K^T1)|_D`, `b=(K1)|_D`, `P=P(S)`, and `I=I(S)`, the surplus drop
also has the dual exact forms

```text
lambda(P)=rho(I)=0,    S(A)-S(B)=-ell^T b=-a^T r.
```

Equivalently, with `u=1_D-rho` and `v=1_D-lambda`,
`S(A)-S(B)+1=u^T K_DD v`.

Evidence:

- [`2026-08-21-195826-factor-category-euler-pairing.md`](notes/2026-08-21-195826-factor-category-euler-pairing.md)
- [`2026-08-21-215209-convex-shelling-curvature.md`](notes/2026-08-21-215209-convex-shelling-curvature.md)

Dependencies: Claim 14.

### 16. Fac-shelling Schur curvature and exchange

Status: proved/agent

Statement: Let `C` be a finite quotient-closed additive subcategory of the
module category of a representation-finite algebra over an algebraically
closed field.  Let `X` be a splitting projective of `C`, put
`R=C\{X}`, and block the Hom matrix accordingly.  Then
`h_XX-h_XR H_R^(-1)h_RX=1`.  If

```text
q_X=1-1_R^T H_R^(-1)h_RX,        p_X=1-h_XR H_R^(-1)1_R,
```

then the magnitude curvature of this cover is `chi(C)-chi(R)=q_X p_X`.
Consequently every complete Fac-shelling telescopes magnitude into these
local products.  In the shelling-induced unitriangular factorization `H=UL`,
their coordinate vectors are `q=L^(-T)1` and `p=U^(-1)1`.

If `X,Y` are simultaneously extreme in `C` and
`R=C\{X,Y}`, then, after possibly exchanging their names, the Schur
complement of `H_R` is `S=[[1,a],[0,1]]` with `a>=0`.  Writing

```text
u^T=1_{X,Y}^T-1_R^T H_R^(-1)H_(R,{X,Y}),
v=1_{X,Y}-H_({X,Y},R)H_R^(-1)1_R,
```

the two legal orders have successive curvatures

```text
X then Y: u_X(v_X-a v_Y),        u_Y v_Y,
Y then X: (u_Y-a u_X)v_Y,        u_X v_X.
```

Thus an adjacent extreme-point exchange transfers exactly `a u_X v_Y`
between the two local terms while preserving their sum.

Evidence:

- [`2026-08-21-215209-convex-shelling-curvature.md`](notes/2026-08-21-215209-convex-shelling-curvature.md)

Dependencies: none.

### 17. Fac-cover right-approximation count and rank guard

Status: proved/agent

Statement: In Claim 16's setting, let `f_X:Y_X->X` be the minimal right
`R`-approximation and let `|Y_X|_oplus` be the total number of indecomposable
summands with multiplicity.  Then `f_X` is monic and `q_X=1-|Y_X|_oplus<=1`.
If `q_X<=0`, the exact sequence `0 -> Y_X -> X -> Z_X -> 0` has `Y_X,Z_X`
in `R`.  Hence `[X]=[Y_X]+[Z_X]` in `K_0(A)`, so deleting `X` does not
lower the span of the composition vectors.  A Fac-cover can lower that span
only when `q_X=1`.  No corresponding one-step rank assertion for `p_X=0` is
included.

Evidence:

- [`2026-08-21-224749-shelling-rank-and-capacity.md`](notes/2026-08-21-224749-shelling-rank-and-capacity.md)

Dependencies: Claim 16.

### 18. One-socle Schur correction, compensation, and boundary charges

Status: proved/agent

Statement: Let `A` be a basic representation-finite bound path algebra over
an algebraically closed field, let `0!=w in rad A` span a one-dimensional
two-sided ideal, put `B=A/(w)`, and split `ind A=ind B disjoint_union D`.
Let `K=H_A^(-1)`, `K_D=K|_(D x D)`, and for `X in D` let
`u_X=|X_w|_oplus`, `v_X=|X/Xw|_oplus`, `rho=u-1_D`, `lambda=v-1_D`.
If `U` and `V` are the decomposition matrices of `X_w` and `X/Xw` in
`ind B`, then

```text
H_(B,D)=H_B U,     H_(D,B)=V^T H_B,     (K_A)_(B,B)=K_B+U K_D V^T.
```

Put `M_w=U K_D V^T` and `sigma_w=1^T M_w 1`.  Let `c_w` count new
irreducible arrows of `B-mod`, let `ell_w` count ambient meshes with both
translation endpoints in `ind B` which are not inherited by `B-mod`, and let
`r_w` count `B`-meshes not inherited from `A-mod`.  If `N_D=|D|`, `a_D` is
the number of ambient arrows internal to `D`, and `x_D` is the number crossing
its boundary, then

```text
sigma_w=u^T K_D v=c_w+ell_w-r_w,
Delta_w:=chi(A-mod)-chi(B-mod)=rho^T K_D lambda=T_w+sigma_w,
T_w=2N_D-a_D-x_D-ell_w+r_w=1^T K_D 1-u^T K_D 1-1^T K_D v.
```

If `x_(C,D)`, `x_(D,C)` count ambient boundary arrows and `t_(C,D)`,
`t_(D,C)` count ambient meshes whose translation crosses from `C=ind B` to
`D`, respectively from `D` to `C`, then

```text
a:=u^T K_D1=x_(C,D)-t_(C,D)>=0,   b:=1^T K_Dv=x_(D,C)-t_(D,C)>=0,
Delta_w=(q-a)+(sigma_w-b),        q=1^T K_D1.
```

The faithful factor hammock `F_w(X)=Xw` has dimension vector `d` with
`K_D^T d=e_(P_i)` and `K_D d=e_(I_j)`.  No sign assertion for `T_w`,
`sigma_w`, `q-a`, or `sigma_w-b` is included.

Evidence:

- [`2026-08-22-031851-one-socle-factor-correction.md`](notes/2026-08-22-031851-one-socle-factor-correction.md)
- [`2026-08-22-051652-one-socle-schur-boundary.md`](notes/2026-08-22-051652-one-socle-schur-boundary.md)

Dependencies: none.

### 19. Thin one-socle quotients are magnitude-monotone

Status: proved/agent

Statement: Under Claim 18's hypotheses, assume `d_X=dim_k Xw=1` for every
`X in D`.  Then there is a finite poset `T` for which the factor category
`Q=(A-mod)/[B-mod]` is the incidence category of the distributive lattice
`L=Up(T)`.  Its projectives are `P=empty` and `p_t=up(t)`, and its injectives
are `I=T` and `q_t=T\down(t)`.  There is an upset `s in L` such that, after
indexing the active boundary rows by `T union {star}`, the Schur correction
matrix has the exact entries

```text
M(*,*)=1,
M(*,t)=1  iff t is minimal in s,
M(t,*)=1  iff t is maximal in T\s,
M(t,u)=-1 iff t=u,
M(t,u)= 1 iff u covers t,
M(t,u)= 0 otherwise.
```

Equivalently, its negative edges are the matching between the two copies of
`T`, while its positive edges are the Hasse edges, two boundary fans, and one
star edge.  This bipartite graph `G_s` is connected and

```text
sigma_w=1+beta_1(G_s),           Delta_w=beta_1(G_s)>=0.
```

In particular, every thin one-socle quotient is magnitude-monotone, with
equality exactly when `G_s` is a tree.

Evidence:

- [`2026-08-29-093546-thin-one-socle-lattice-correction.md`](notes/2026-08-29-093546-thin-one-socle-lattice-correction.md)
- Intermediate one-socle steps: [`2026-08-22-070243-one-socle-factor-hammock-excess.md`](notes/2026-08-22-070243-one-socle-factor-hammock-excess.md), [`2026-08-29-073820-one-socle-rank-one-frames.md`](notes/2026-08-29-073820-one-socle-rank-one-frames.md), [`2026-08-29-082206-thin-factor-and-reduced-pi-class.md`](notes/2026-08-29-082206-thin-factor-and-reduced-pi-class.md)

Dependencies: Claim 18; the audited Iyama minimal realization.

### 20. Terminal mono--epi balance and finite degree strands

Status: proved/agent

Statement: Let `A` be a basic representation-finite algebra over an
algebraically closed field with no nonsimple projective--injective
indecomposable, and hence with at most three middle summands in every
almost-split sequence.  For the mesh
`0 -> tau X -> direct_sum_(i=1)^alpha(X) B_i -> X -> 0`,
let `p_X` be the number of mono arms `tau X->B_i` and `q_X` the number of
mono arms `B_i->X`, counted with multiplicity.  If `ell` counts AR arrows
ending at projectives, then `sum_X(p_X-q_X)=ell`.
Locally, `(p_X,q_X)=(1,0)` for `alpha(X)=1`, `p_X=q_X` for
`alpha(X)=2`, and for `alpha(X)=3` every possible pair belongs to

```text
(0,0),(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(3,3).
```

In particular `q_X>=p_X` at every three-arm mesh, with equality only when
all six arms are epi or all six are mono.  If `E_j` counts the `j`-middle
meshes, the terminal magnitude surplus has the exact cover-free form

```text
E_1-ell-E_3=sum_(alpha(X)=3)(q_X-p_X-1).
```

Moreover, smooth opposite arms of the same mono--epi type through every
two-arm mesh, and cut at one-arm and three-arm meshes and at the projective
and injective boundaries.  Each resulting component is a finite path.  On
epi paths Liu's left degree strictly decreases in one orientation; on mono
paths his right degree strictly decreases.  The kernel is constant up to
isomorphism along an epi path, and the cokernel is constant up to isomorphism
along a mono path.  No compensation or equality-lifting theorem is included.

Evidence:

- [`2026-08-29-183918-terminal-mono-epi-degree-strands.md`](notes/2026-08-29-183918-terminal-mono-epi-degree-strands.md)

Dependencies: Claim 3; Krause's four-terms theorem; Liu's cover-free strict
degree comparison for opposite arms of an almost-split sequence.

## Magnitude beyond Conjecture A

### 21. Valued Auslander--Reiten count over an arbitrary field

Status: proved/agent

Statement: Let `Lambda` be a representation-finite algebra over any field
`k`.  For an indecomposable `X` put `d_X = dim_k End(X)/rad End(X)`, and for
indecomposables `X, Y` let `m(X,Y)` be the multiplicity of `X` in the minimal
right almost split map into `Y` and `ell(P)` the number of indecomposable
summands of `rad P` with multiplicity.  Then

```text
chi(mod Lambda) = sum_X 1/d_X - sum_{X,Y} dim_k irr(X,Y)/(d_X d_Y) + sum_{X nonprojective} 1/d_X
               = sum_{Y nonprojective} (2 - alpha(Y))/d_Y + sum_{P projective} (1 - ell(P))/d_P,
```

with `alpha(Y) = sum_X m(X,Y)`.  Consequently the surplus
`sigma(Lambda) = chi(mod Lambda) - chi(Lambda/rad Lambda)` equals
`sum_{Y nonproj} (2 - alpha(Y))/d_Y - sum_P ell(P)/d_P`, where
`chi(Lambda/rad Lambda) = sum_S 1/d_S`.  For bound path algebras this is
Børve--Horiatakis--Kalck Lemma 1.9.

Evidence:

- [`2026-09-04-113000-magnitude-over-arbitrary-fields.md`](notes/2026-09-04-113000-magnitude-over-arbitrary-fields.md) (Theorem 1, Corollary 2).
- [Correction to the no-loop step over arbitrary fields](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md#canonical-implications).

Dependencies: Chuang--King--Leinster's arbitrary-field formula
`Z^{-1}_{ij} = <S_j,S_i>/(d_i d_j)`; BHK's projective resolutions of the
simple Auslander-algebra modules and irreducibility of almost split components.

### 22. Magnitude of hereditary module categories over any field

Status: proved/agent for symmetric types and for uniform-orbit types
(`w_0 = -1`), which together cover every Dynkin valued graph; also
verified-computationally by direct Hom-matrix inversion on the 218 oriented
species listed in the evidence note.

Statement: For a connected representation-finite hereditary algebra
`Lambda` over any field, with Coxeter number `h` of its Dynkin valued graph,

```text
chi(mod Lambda) = (h - 1) * chi(Lambda),      chi(Lambda) = sum_i 1/d_i - sum_{edges} dim_k M_ij/(d_i d_j).
```

In particular `sigma(Lambda) = (h-1) chi(Lambda) - sum_i 1/d_i >= 0`, with
equality exactly for the valued graphs `A_n` (any realization) and `C_n`
(Bourbaki labelling, the species `(F,...,F,G)` with `[G:F] = 2`), and these
are exactly the hereditary species whose almost split sequences have at most
two middle summands with multiplicity.  `B_n` (`n >= 3`), `D_n`, `E_n`,
`F_4`, `G_2` have `sigma > 0`.

Evidence:

- [`2026-09-04-113000-magnitude-over-arbitrary-fields.md`](notes/2026-09-04-113000-magnitude-over-arbitrary-fields.md), Theorem 4 and table.
- `experiments/magnitude-module-categories/valued_dynkin_species_magnitude.py`

Dependencies: Claim 21; Dlab--Ringel structure of representation-finite
hereditary algebras; BHK Theorem 4.4 in the split case.

### 23. Local and colocal type give equality over any field

Status: proved/agent

Statement: For representation-finite `Lambda` over any field, the weighting
of the Hom matrix of `ind Lambda` is supported on the simple modules iff
every indecomposable has simple top, and the coweighting is supported on the
simples iff every indecomposable has simple socle; in either case the
support values are `1/d_S` and `chi(mod Lambda) = sum_S 1/d_S`.

Evidence:

- [`2026-09-04-113000-magnitude-over-arbitrary-fields.md`](notes/2026-09-04-113000-magnitude-over-arbitrary-fields.md), Proposition 5.

Dependencies: none.

### 24. Generalized Conjecture A over arbitrary fields

Status: open (conjecture); consistent with Claims 22 and 23 and with
scalar restriction

Statement: For every representation-finite algebra `Lambda` over a field,
`chi(mod Lambda) >= chi(Lambda/rad Lambda) = sum_S 1/dim_k End(S)`, with
equality iff every almost split sequence has at most two nonprojective
indecomposable middle summands counted with multiplicity.

Evidence:

- [`2026-09-04-113000-magnitude-over-arbitrary-fields.md`](notes/2026-09-04-113000-magnitude-over-arbitrary-fields.md), Conjecture 3.

Dependencies: Claim 1 for the split case.

### 25. Recollement superadditivity and local monotonicity

Status: open (two conjectures).  (RS) is proved/agent for primitive `e`
and every `A` (Claim 7), for Dynkin path algebras and every `e`, and for
string algebras and every `e` (where (LM) also holds); both are
verified-computationally in the finite scopes of the linked census.

Statement: For representation-finite `A` over an algebraically closed field
and idempotents `x <= f`, `x` primitive, `e` arbitrary,

```text
(RS)  chi(mod A) >= chi(mod eAe) + chi(mod A/AeA),   i.e.  sigma(A) >= sigma(eAe) + sigma(A/AeA);
(LM)  Delta_x(A) >= Delta_x(fAf),                   Delta_x(B) = sigma(B) - sigma(B/BxB).
```

(LM) implies (RS) by telescoping along a primitive decomposition of `e`,
and (RS) implies Conjecture A's inequality by induction on the rank.  For
`A = kQ` Dynkin and `e` a set of vertices, (RS) is the Coxeter-number
inequality `h_Q - 1 >= sum_C (h_C - 1) + sum_D (h_D - 1)` over the
components `C` of the valued graph of `eAe` and `D` of the complement.

Evidence:

- [`2026-09-04-121500-recollement-superadditivity.md`](notes/2026-09-04-121500-recollement-superadditivity.md)
- [`2026-09-04-134500-hereditary-superadditivity-highest-root.md`](notes/2026-09-04-134500-hereditary-superadditivity-highest-root.md)
- [`results/magnitude-module-categories/recollement-superadditivity-census.md`](../../results/magnitude-module-categories/recollement-superadditivity-census.md)

Dependencies: Claim 7 (the general primitive case); Auslander's recollement
`mod A/AeA -> mod A -> mod eAe`.

### 26. Finite Galois coverings multiply magnitude

Status: proved/agent (from Gabriel's covering theorem)

Statement: If a finite group `G` acts freely on a representation-finite
finite-dimensional algebra (or finite locally bounded category) `Lambda~`
with Galois covering `Lambda~ -> Lambda = Lambda~/G`, then
`chi(mod Lambda~) = |G| chi(mod Lambda)` and `sigma(Lambda~) = |G| sigma(Lambda)`.

Evidence:

- [`2026-09-04-150000-magnitude-under-standard-constructions.md`](notes/2026-09-04-150000-magnitude-under-standard-constructions.md), Proposition 5.1.

Dependencies: Gabriel's covering theorem (density of
push-down, free action on `ind`, preservation of almost split sequences).

### 27. `mod eAe` is a full subcategory of `mod A`

Status: proved/agent (standard adjunction argument)

Statement: For any algebra `A` and idempotent `e`, `Ae (x)_{eAe} -` is
fully faithful with essential image `U` disjoint from `T = mod A/AeA` and
`Hom_A(U, T) = 0`.  Hence `chi(mod eAe)` is the magnitude of the full
subcategory `U` of `ind A`, and `eAe` is representation-directed whenever
`A` is.  Conjecture (RS) of Claim 25 reads `chi(ind A) >= chi(U) + chi(T)`.

Evidence:

- [`2026-09-04-150000-magnitude-under-standard-constructions.md`](notes/2026-09-04-150000-magnitude-under-standard-constructions.md), Lemma 7.1 and Remark 7.2.

Dependencies: none.

### 28. Vertex-support invariance, positive coefficients, and node splitting

Status: proved/agent

Statement: Let A be basic and representation-finite over an algebraically
closed field, with primitive vertex set V. Put A_S=A/A(sum_(v notin S)e_v)A,
f_A(S)=chi(mod A_S)-|S|, and
mu_A(T)=sum_(S subset T)(-1)^(|T|-|S|) f_A(S). Then
f_A(S)=sum_(T subset S)mu_A(T). For hereditary Dynkin A=kQ, mu_A(T) is zero
unless Q[T] is connected of type D_j, E_6, E_7, E_8; its respective values
are 1,2,4,10. If B is obtained from A by node splitting and p:ob B->V is
the identification of split vertices, then
mu_A(T)=sum_(U subset ob B, p(U)=T)mu_B(U). Consequently all coefficients
are nonnegative for representation-finite radical-square-zero algebras,
and more generally for algebras that become hereditary Dynkin after node
splitting. In the radical-square-zero case each coefficient is the sum of
these weights over connected induced D/E subdiagrams of the separated quiver
whose projection to V is exactly T. Any isomorphism of full AR translation
quivers identifies the complete vertex-quotient excess functions and their
coefficients under the induced correspondence between indecomposable
projectives. In particular, A and its standard form have identical f and mu.

Evidence:

- [`2026-09-12-181432-positive-excess-support-and-stability.md`](notes/2026-09-12-181432-positive-excess-support-and-stability.md), Sections 1–3.
- [`2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md`](notes/2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md), Sections 1–2, for AR invariance.

Dependencies: BHK's hereditary and separated-quiver formulas; the
[September 5 node-splitting comparison](notes/2026-09-05-091058-node-splitting-magnitude-surplus.md);
Hom exactness of AR sequences and projective radical inclusions; the
standard-form theorem for its stated application.

### 29. Nonstandard algebras with excess requiring every vertex

Status: proved/agent

Statement: Let k be algebraically closed of characteristic two, m>=2, and
let A_m be the opposite of Dugas's nonstandard representative of type (D_(3m),1/3,1): the
oriented m-cycle a_i:i->i+1 (indices modulo m), with a loop b at 0 and,
in traversal order, relations a_0...a_(m-1)=b^2, all length-(m+1) cyclic
words zero, and a_(m-1) b a_0=a_(m-1) a_0. Then A_m is representation-finite
and self-injective, chi(mod A_m)=3m-2, and sigma(A_m)=2(m-1).
Every proper vertex quotient is a string algebra up to a change of arrow
generators. In Claim 28's support notation, mu_(A_m)(V)=2(m-1) and all
other coefficients vanish. In particular, the rank and excess of an algebra
whose every proper vertex quotient is special biserial can be arbitrarily large.

Evidence:

- [`2026-09-12-181432-global-excess-nonstandard-family.md`](notes/2026-09-12-181432-global-excess-nonstandard-family.md)
- Earlier finite checks and terminal-rejection census: [`2026-09-01-034232-nonstandard-strict-surplus.md`](notes/2026-09-01-034232-nonstandard-strict-surplus.md)

Dependencies: Dugas's exact presentation and type (arXiv:0808.1311v2,
Section 6, source lines 395–397); BHK's self-injective and special biserial
magnitude formulas, with locators in the proof note.

### 30. Directed excess bounds vertex deletions and disjoint nonthin supports

Status: proved/agent

Statement: Let A be basic, representation-finite, and representation-directed
over an algebraically closed field, and let s=chi(mod A)-n(A).
At most s primitive vertices can be deleted so that every indecomposable
module of the resulting quotient is thin; that quotient is special biserial.
Every family of nonthin indecomposable A-modules with pairwise disjoint
supports has size at most s. Both constants are sharp on products of kD_4.
If s=1, every nonthin indecomposable contains in its support every vertex
at which any indecomposable has dimension at least two. At each such vertex,
Claim 4's realization poset has exactly one three-element antichain, its
intrinsic excess is one, and c-r=0 in the directed deletion formula.

Evidence:

- [`2026-09-12-181432-positive-excess-support-and-stability.md`](notes/2026-09-12-181432-positive-excess-support-and-stability.md), Sections 5–6.

Dependencies: Claims 4, 5, and 6; the imported thin-module biseriality
criterion and the finite-type biserial/special-biserial equivalence used in F1.

### 31. Nonnegative vertex-support coefficients in general

Status: open (conjecture)

Statement: For every basic representation-finite algebra over an algebraically
closed field and every subset T of its primitive vertices, the coefficient
mu_A(T) of Claim 28 is nonnegative. Equivalently, the unique multiaffine
polynomial with values chi(mod A_S)-|S| at the Boolean vertex subsets S has
nonnegative coefficients. This predicts nonnegative mixed differences of
all orders for the excess of vertex quotients, including supermodularity.
By Claim 28 it suffices to prove this for standard representation-finite
algebras. First-order monotonicity is already established in Claim 7.

Evidence:

- [`2026-09-12-181432-positive-excess-support-and-stability.md`](notes/2026-09-12-181432-positive-excess-support-and-stability.md), Section 7.
- [Finite-scope computation](../../results/magnitude-module-categories/support-excess.md)

Dependencies: Claims 28 and 29 supply proved cases. No general proof is known
in this thread; Claim 1 alone does not establish coefficient positivity.

### 32. Augmented magnitude homology and its vertex-support quotients

Status: proved/agent

Statement: Let A be basic and representation-finite over an algebraically
closed field k, G a basic additive generator, Gamma=End_A(G), and
E=Gamma/rad Gamma. Augment ind A by the residue End(X)->k on each diagonal
and zero off the diagonal. Its magnitude homology is Tor_*^Gamma(E,E), and
its magnitude cohomology is Ext^*_Gamma(E,E), with the Yoneda product.
Writing N=|ind A|, n=n(A), and a for the number of AR arrows with
multiplicity, the homology dimensions in degrees 0,1,2 are N,a,N-n and
all higher groups vanish.
The normalized complex C has C_0=direct sum_X k[X] and, in degree r>=1,
the direct sum over X_0,...,X_r of tensor products of the consecutive
radical Hom spaces, with differential the alternating internal compositions.
Let R(A) be C modulo the simple A-module classes in degree zero; then its
homological Euler characteristic is sigma(A). Vertex quotients give
compatible inclusions R(A_U)->R(A_T) for U subset T. For nonempty T put
D(T)=R(A_T)/sum_(U proper subset T) R(A_U). Then H_i(D(T)) is finite-dimensional,
vanishes for i>|T|+1, and its Euler characteristic equals mu_A(T) of Claim 28.
The finite support filtration of R(A) has associated graded pieces
direct sum_(|T|=p) D(T). These statements do not imply positivity of mu.

Evidence:

- [`2026-09-12-184739-magnitude-homology-and-support-filtration.md`](notes/2026-09-12-184739-magnitude-homology-and-support-filtration.md), Sections 2–4.

Dependencies: Claim 28; Asao--Ivanov's augmented magnitude-homology
construction; normalized relative bar resolutions; the CKL Euler-form formula
and simple Auslander-algebra resolutions; finite inclusion-exclusion for
support subcomplexes. Exact source locators and the specialization proof are
in the note.

### 33. Magnitude and Hom reconstruction for finite tau-categories

Status: proved/agent

Statement: Let C be a Hom-finite k-linear Krull--Schmidt tau-category over
an algebraically closed field, with N indecomposable isomorphism classes.
Its full AR tau-quiver determines H_(Y,X)=dim_k C(Y,X), hence determines
existence and value of magnitude over Q. For the right mesh matrix Phi
with column X equal to [X]-[theta X]+[tau X], one has H Phi=I+K, where
K_(Y,X)=dim_k ker(C(Y,tau X)->C(Y,theta X)). If C is strict, H^(-1)=Phi
and chi(C)=2N-a-p, where a counts irreducible arrows with multiplicity
and p counts tau-projective indecomposables. Strict categories, including
finite torsionfree classes and their opposite torsion classes, can have
arbitrarily negative magnitude even with N=2.

Evidence:

- [`2026-09-12-190320-magnitude-of-finite-tau-categories.md`](notes/2026-09-12-190320-magnitude-of-finite-tau-categories.md), Sections 1–3.

Dependencies: Iyama's radical-layer recurrence, strict tau-category
characterization, and exactness of the representable tau-sequence complexes.
Exact literature locators are in the note.

### 34. Magnitude of finite triangulated categories and stabilization

Status: proved/agent

Statement: Let T be a Hom-finite k-linear Krull--Schmidt triangulated
category over an algebraically closed field with N indecomposable
isomorphism classes and Auslander--Reiten triangles. If a counts its
irreducible arrows with multiplicity, magnitude exists over Q and equals
N-a/2, including when the Hom matrix is singular. If all suspension
orbits on indecomposables have odd length, that matrix is invertible.
For a connected Dynkin cluster category C_Q,
chi(C_Q)=(chi(mod kQ)+3)/2. For a basic representation-finite self-injective
algebra A with n simples and no simple projectives,
chi(stmod A)=(chi(mod A)+n)/2.

Evidence:

- [`2026-09-12-190320-magnitude-of-finite-tau-categories.md`](notes/2026-09-12-190320-magnitude-of-finite-tau-categories.md), Sections 4–5.

Dependencies: AR triangles and their Hom exact sequences; Claim 33 for
the strict module formula; Børve--Horiatakis--Kalck's cluster-quiver count.

### 35. Monomial Auslander-regular magnitude detects Nakayama algebras

Status: proved/agent

Statement: Let Gamma be a basic finite-dimensional Auslander-regular algebra
of global dimension at most two over an algebraically closed field. Let
p(Gamma) count its indecomposable projective-injective modules, and let
chi(Gamma) be the magnitude of proj Gamma. The boundary count of tau-projectives
whose sink is not an epimorphism equals p(Gamma), equivalently the number
of grade-zero simples. If Gamma is monomial, then chi(Gamma)=p(Gamma)+d(Gamma),
where d counts quiver vertices with two incoming and two outgoing arrows.
Consequently chi(Gamma)=p(Gamma) if and only if Gamma is Nakayama, allowing
disconnected products. Thinness of all projective Hom spaces does not imply
equality, even for a monomial algebra whose underlying quiver is a tree.
For a finite faithful hereditary torsionfree realization F=add G in mod Lambda
with Serre complement generated by a set S of simples,
p(End_Lambda G)=n(Lambda)-|S|.

Evidence:

- [`2026-09-12-200023-auslander-regular-magnitude-and-monomial-branching.md`](notes/2026-09-12-200023-auslander-regular-magnitude-and-monomial-branching.md), Sections 2–4.

Dependencies: Claim 33; Iyama's strict tau-category and radical-layer
theorems; Klász's monomial 2-Gorenstein classification. The note gives exact
source locators and an all-field proof of the thin counterexample.

### 36. Ambient-simple lower bound for finite hereditary torsionfree classes

Status: open

Statement: Conjecturally, if (T,F) is a faithful hereditary torsion pair over
a finite-dimensional algebra over an algebraically closed field and F has
finitely many indecomposables, then chi(F) is at least the number of ambient
simple modules belonging to F. Dually, the same bound holds for a finite
cofaithful torsion class with Serre torsionfree complement. Equivalently,
every basic finite-dimensional Auslander-regular Gamma of global dimension
at most two satisfies chi(proj Gamma)>=|ind(proj Gamma intersect inj Gamma)|.
No general equality characterization is asserted; the analogous algebraic
inequality without the global-dimension bound is false.

Evidence:

- [`2026-09-12-200023-auslander-regular-magnitude-and-monomial-branching.md`](notes/2026-09-12-200023-auslander-regular-magnitude-and-monomial-branching.md), Sections 2 and 5.
- [`2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md`](notes/2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md)
- [`2026-09-12-205030-serre-localization-adjunction-and-splitting.md`](notes/2026-09-12-205030-serre-localization-adjunction-and-splitting.md), Section 4, for the sharper open localization criterion.
- [Finite GF(2) comparisons](../../results/magnitude-module-categories/torsionfree-localization.md)

Dependencies: Claim 35 proves the monomial case and identifies the count;
Claim 1 proves the module-category case; Claims 37–39 give further cases.
The finite computations do not prove the general conjecture or extend their
field scope.

### 37. Nakayama torsionfree classes attain the ambient-simple bound

Status: proved/agent

Statement: Let Lambda be a finite-dimensional Nakayama algebra over an
algebraically closed field, and let (T,F) be a faithful hereditary torsion
pair. Then chi(F) equals the number of simple Lambda-modules belonging to F.
The statement includes connected cyclic algebras and disconnected products,
and holds dually for cofaithful torsion classes with Serre complement.

Evidence:

- [`2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md`](notes/2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md), Section 3.

Dependencies: Claim 33; the uniserial structure of Nakayama modules.

### 38. The directed one-simple torsionfree bound

Status: proved/agent

Statement: Let (T,F) be a faithful hereditary torsion pair over a basic
finite-dimensional algebra over an algebraically closed field. Suppose F
is finite and directed and exactly one ambient simple, with idempotent e,
belongs to F. Then chi(F)>=1. Equality implies dim_k Me=1 for every
indecomposable M in F.

Evidence:

- [`2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md`](notes/2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md), Section 4.
- [Frozen proof F1](notes/2026-09-10-211227-frozen-research-proof.md), Sections 3–6.

Dependencies: Claim 33; Iyama's projective-socle recognition and the
intrinsic poset argument of F1, with the categorical interfaces checked in
the new note.

### 39. Serre-localization defect and preservation of indecomposables

Status: proved/agent

Statement: Let (T,F) be a faithful hereditary torsion pair over a basic
finite-dimensional algebra Lambda over an algebraically closed field, with
F finite. Let e select its ambient simples, B=e Lambda e, and q(M)=Me.
Then mod B is representation-finite and is the localization of F at its
bimorphisms. If r(M) counts the indecomposable summands of qM and
c(M)=1-m^+(M)+[tau^+M nonzero], where m^+ counts middle occurrences in the
right tau-sequence, then chi(F)-chi(mod B)=sum_M(1-r(M))c(M).
If q preserves indecomposability, chi(F)=chi(mod B)>=n(B), with equality
to n(B) exactly when B is special biserial.

Evidence:

- [`2026-09-12-205030-serre-localization-adjunction-and-splitting.md`](notes/2026-09-12-205030-serre-localization-adjunction-and-splitting.md), Sections 1–2.

Dependencies: Claims 1 and 33; the fully faithful coinduction realization
proved in the preceding localization note.

### 40. Tau-sequences under Serre localization

Status: proved/agent

Statement: In the setting of Claim 39, call X local when the adjunction unit
X->j_*qX is invertible. The image under q of the left tau-sequence at a
nonlocal indecomposable is split short exact. At a local indecomposable X,
it is the left tau-sequence of qX in mod B plus a complex 0->W->W with
identity differential. If qX is decomposable, the image of the right
tau-sequence ending at X is split short exact as well.

Evidence:

- [`2026-09-12-205030-serre-localization-adjunction-and-splitting.md`](notes/2026-09-12-205030-serre-localization-adjunction-and-splitting.md), Section 3.

Dependencies: Claim 39's localization and adjunction; strict tau-sequences
in finite faithful hereditary torsionfree classes.

### 41. Serre subcategories, additive quotients, and almost split restriction

Status: proved/agent

Statement: In any abelian recollement with Serre subcategory S⊂C and
quotient Q=C/S, the induced functor F:C/[S]→Q is faithful and essentially
surjective, with fully faithful left and right adjoints induced by j_!
and j_*. It preserves and reflects monomorphisms and epimorphisms, and
identifies Q with the localization of C/[S] at its bimorphisms.
For C=mod A, with A any finite-dimensional algebra over any field and S
any Serre subcategory, this recollement exists and C/[S] is a strict
tau-category retaining the surviving indecomposable classes and their
irreducible spaces. Applying i^! (largest S-subobject) to the ambient
almost split sequence ending at a nonprojective indecomposable Y in S
gives its almost split S-sequence; dually i^* (largest S-quotient) does
so for sequences starting at noninjective X in S. Thus
tau_S Y≅i^!tau_C Y and tau_S^−X≅i^*tau_C^−X. No directedness or
representation-finiteness is required.

Evidence:

- [General theory inside the proof](notes/2026-09-22-180649-general-theory-inside-the-magnitude-proof.md), parts 2–3.
- [Serre quotients and recollement](notes/2026-09-22-184134-serre-quotients-and-recollement-picture.md), parts 1–3.
- [Literature replacements](notes/2026-09-29-204935-literature-replacements-in-magnitude-proof.md), Hoshino §1, Lemmas 2–3 for the classical almost split restriction component.

Dependencies: Iyama's quotient tau-category theorem and classical AR duality;
the abelian recollement adjunctions; Hoshino, *On splitting torsion theories
induced by tilting modules*, §1, Lemmas 2–3, for almost split restriction.
The remaining package retains its agent proof in the notes.

### 42. AR statistics and almost split sequences in general graded intervals

Status: proved/agent

Statement: Let A be a finite-dimensional representation-finite algebra over
an algebraically closed field, with any nonnegative integer grading.
Let A_m have (r,s)-block A^(s−r) for 0≤r≤s≤m. Every A_m is
representation-finite. If w_X is the support width of a graded lift of
X in ind A, then for m≥max_X w_X,

```text
n(A_m)=(m+1)n(A),       N(A_m)=sum_X(m+1−w_X),
a(A_m)=(m+1)a(A)+O(1), sigma(A_m)=(m+1)sigma(A)+O(1).
```

The errors are bounded independently of m. For every sufficiently large m,
beta_R(A)≤beta_R(A_m), where beta_R counts nonprojective indecomposable
middle summands of almost split sequences with multiplicity. Neither
standardness, semisimple degree zero, nor directedness is assumed.

Evidence:

- [General theory inside the proof](notes/2026-09-22-180649-general-theory-inside-the-magnitude-proof.md), parts 7–8.
- [Literature replacements](notes/2026-09-29-204935-literature-replacements-in-magnitude-proof.md), graded almost split sequence inputs and the retained finite-interval deduction.

Dependencies: Gordon–Green's graded indecomposability, shift uniqueness,
finite-type gradability and finite-interval theorems, and their
*Representation theory of graded Artin algebras*, Theorem 3.5 and Lemma 3.6;
classical AR counting.

### 43. Magnitude of representation-finite poset subspace categories

Status: proved/agent

Statement: Over any field, let T be a finite poset whose category T-sp of
finite-dimensional representations by subspaces has finite representation
type. Its Hom matrix on indecomposables is invertible, and
chi(T-sp)=1+L−|T|≥1, where L is the common source-to-sink path length in
its AR quiver. Equality holds precisely when width(T)≤2, equivalently
when every indecomposable has one-dimensional total space.

Evidence:

- [General theory inside the proof](notes/2026-09-22-180649-general-theory-inside-the-magnitude-proof.md), parts 4–5.

Dependencies: Ringel–Vossieck's hammock/poset equivalence and length theorem;
the strict tau-category count, valid here over any field because the
indecomposable endomorphism rings are k.

### 44. Compensation under separated extension supports

Status: proved/agent

Statement: Let C=mod A for a finite-dimensional algebra over an algebraically
closed field, S⊂C a representation-finite Serre subcategory, and E the sum
of one representative of each simple outside S. Suppose every indecomposable
W in S satisfies Ext_C¹(E,W)=0 or Ext_C¹(W,E)=0. Put
c_VW=dim Irr_S(V,W)−dim Irr_C(V,W), c=sum c_VW, and let r count almost
split S-sequences not almost split in C. There is an injection from these
sequences into the ordered pairs (V,W) with c_VW>0, so
r≤#{(V,W):c_VW>0}≤c. No directedness or representation-finiteness of A,
one-simple restriction, or bound on nonzero Ext dimensions is required.
The support condition holds when C is directed and E is simple, and also
when either extension functor vanishes on all of S.

Evidence:

- [AR comparison by separated extension supports](notes/2026-09-22-190818-ar-comparison-by-separated-extension-supports.md), parts 1–5.

Dependencies: Claim 41's almost split restriction; classical AR duality.

### 45. Head and socle defects under Serre restriction

Status: proved/agent

Statement: Let C=mod A for a finite-dimensional algebra over an algebraically
closed field, S⊂C a representation-finite Serre subcategory, F(C),F(S) the
finitely presented contravariant functor categories, and res their restriction.
Let M be the sum of the indecomposables in S, a=rad_C(−,M), and
e=Ext_C¹(−,M). The kernel K of top_(F(S))(res a)→res(top_(F(C)) a)
and the cokernel R of res(soc_(F(C)) e)→soc_(F(S))(res e) are canonical
semisimple functors. Their lengths are respectively the number c of new
irreducible arrows with multiplicities and the number r of almost split
S-sequences not almost split in C. Let T be the sum of the simple functors
of F(C) indexed by ind S. Restriction induces injections on Ext^i(T,T)
for i=1,2, with cokernel dimensions c,r respectively. Consequently
c−r=<T,T>_(F(C))−<res T,res T>_(F(S)) for the Ext Euler forms.
No directedness or finite representation type of A is required.

Evidence:

- [Functorial heads, socles, and AR comparison](notes/2026-09-22-193550-functorial-heads-socles-and-ar-comparison.md), parts 1–4.

Dependencies: Claim 41's Serre adjunctions; classical simple-functor,
AR socle, and projective-resolution descriptions.

## Dynkin-derived classes (direction set aside by the owner)

### 46. Magnitude extremum in the D4 derived class

Status: proved/agent (finite exhaustive certificate; not owner-checked)

Statement: Let k be algebraically closed of arbitrary characteristic and
let B be a connected finite-dimensional k-algebra with
D^b(mod B) equivalent to D^b(mod kQ), where Q has Dynkin type D4.
Then chi(mod B) belongs to {4,5}, and chi(mod B)=5 if and only if B is
hereditary. Every such B has global dimension at most two.

Evidence:

- [Finite covering proof and certificate](notes/2026-10-02-192228-d4-extremum-and-nonhereditary-d5-e6-equality.md)
- [Execution manifest](../../results/magnitude-module-categories/dynkin_magnitude_extrema.md)
- [Focused coverage clarification and old-scan correction](notes/2026-10-02-194042-focused-d4-coverage-and-old-scan-correction.md)

Dependencies: Gabriel's Dynkin classification; hereditary Euler identity
and AR duality; directedness; Rickard's tilting equivalence; BHK's
hereditary magnitude formula.

### 47. Nonhereditary hereditary-value representatives in D5 and E6

Status: proved/agent (not owner-checked)

Statement: Over every algebraically closed field there are connected
finite-dimensional algebras of global dimension two, derived equivalent
to Dynkin path algebras of types D5 and E6, whose module-category
magnitudes are respectively 7 and 11, equal to the hereditary values.
Thus equality chi(mod B)=h_Delta-1 does not force B to be hereditary
in either of these types. No upper bound for the full classes is asserted.

Evidence:

- [Explicit bound quivers and tilting modules](notes/2026-10-02-192228-d4-extremum-and-nonhereditary-d5-e6-equality.md)
- [Execution manifest](../../results/magnitude-module-categories/dynkin_magnitude_extrema.md)

Dependencies: hereditary tilting equivalence; Gabriel's classification;
hereditary Euler identity and AR duality; BHK's magnitude definition.
