# One-socle Schur correction and boundary homology

Date: 2026-08-22T05:16:52+09:00

Agent: Codex (GPT-5.6)

## Scope and correction

Retain Claim 22's setup: `0 != w in rad A` spans a one-dimensional
two-sided ideal, `B=A/(w)`, `C=ind B`, `D=ind A \ C`, and
`K_D=(H_A^(-1))_(D,D)`.  For `X in D`, put

```text
R(X)=X_w,             L(X)=X/Xw,
u_X=|R(X)|_oplus,     v_X=|L(X)|_oplus,
rho=u-1,              lambda=v-1.
```

The block identities and reduced Euler pairing in Claim 22 are correct, but
the scalar `1^T U K_D V^T 1` was described too narrowly as new arrows minus
new meshes.  The full subcategory of modules annihilated by `(w)` is closed
under submodules and quotients, but it is not generally extension-closed.
Consequently, an ambient almost-split sequence can have both end terms in
`C` and a middle summand in `D`.  Such a lost ambient mesh contributes a
positive Schur-correction term, just as a new quotient arrow does.

The smallest example is

```text
A=k[x]/(x^2),          w=x,          B=k.
```

Writing `S=A/(x)` and ordering `ind A=(S,A)`, one has

```text
H_A=[[1,1],[1,2]],     K_A=[[2,-1],[-1,1]],
H_B=[1],               K_D=[1],     u=v=[1].
```

Thus the Schur correction on `S` is `[1]`.  There are no new arrows and no
new `B`-meshes.  Its positive unit is instead the lost ambient mesh
`0 -> S -> A -> S -> 0`.  In particular, the former identities
`C_w=c_w-r_w` and `T_w=2|D|-a_D-x_D+r_w` are false in this example, although
the matrix identity and the exact drop formula survive.

## 1. Corrected Schur decomposition

Let `U` and `V` be the decomposition matrices of `R(X)` and `L(X)`.  The
adjunction and inverse-block calculation give

```text
H_(C,D)=H_B U,                   H_(D,C)=V^T H_B,
(K_A)_(C,C)=K_B+U K_D V^T,
K_(C,D)=-U K_D,                  K_(D,C)=-K_D V^T.              (1)
```

Put

```text
M_w=U K_D V^T,                   sigma_w=1^T M_w 1=u^T K_D v.
```

Let `c_w` count the new irreducible arrows of `B-mod`.  Among ambient
meshes whose translation endpoints both lie in `C`, let `ell_w` count those
not inherited by `B-mod`; equivalently, their ambient middle term has a
summand in `D`.  Let `r_w` count the `B`-meshes not inherited from `A-mod`.
Comparing the arrow and mesh entries of the two mesh matrices gives

```text
sigma_w=c_w+ell_w-r_w.                                           (2)
```

This is an equality of total entry sums.  At matrix level, positive events
(new quotient arrows and lost ambient meshes) and negative events (new
quotient meshes) can occur in the same coordinate and cancel.

Writing

```text
q=1^T K_D 1,             a=u^T K_D 1,             b=1^T K_D v,
```

the two exact forms of the magnitude drop are

```text
Delta_w=rho^T K_D lambda
       =sigma_w+q-a-b
       =(q-a)+(sigma_w-b),                                      (3)

Delta_w=T_w+sigma_w,
T_w=2|D|-a_D-x_D-ell_w+r_w=q-a-b.                              (4)
```

Here `a_D` is the number of ambient arrows internal to `D` and `x_D` the
number crossing the `C`--`D` boundary.  In the local example above,
`sigma=q=a=b=ell=1` and `Delta=0`; hence `T=-1`, as both `(3)` and `(4)`
require.

## 2. Exact boundary charges

Let `x_(C,D)` and `x_(D,C)` count ambient AR arrows in the indicated
directions, with multiplicity.  Let

```text
t_(C,D)=#{Y in D nonprojective : tau_A Y in C},
t_(D,C)=#{Y in C nonprojective : tau_A Y in D}.
```

Summing the two cross-block identities in `(1)` gives

```text
a=x_(C,D)-t_(C,D),                 b=x_(D,C)-t_(D,C).           (5)
```

Both charges are nonnegative.  For example, if `Y in C` and `tau_A Y in D`,
the middle term of the almost-split sequence ending at `Y` has a summand in
`D`: otherwise that middle term would be annihilated by `w`, and its
monomorphism would force `tau_A Y` to be annihilated by `w` as well.  Thus
every subtracted term in `t_(D,C)` has a distinct target with at least one
incoming `D`-arrow.  This proves `b>=0`; duality proves `a>=0`.

More precisely, for `Y in C` define the `D`-boundary mesh vector

```text
d_Y=sum_(X in D, X->Y) [X] - [tau_A Y if tau_A Y in D].         (6)
```

It is the `Y`-column of `K_D V^T=-K_(D,C)`.  Therefore

```text
(M_w)_{-,Y}=U d_Y,
columnsum_Y(M_w)=u^T d_Y,
boundarycharge_Y=1^T d_Y,
columnsum_Y(M_w)-boundarycharge_Y=rho^T d_Y.                    (7)
```

There is a source-dual row formula with `lambda`.  Formula `(7)` explains
why compensation cannot be proved target by target: the last quantity can
be negative even though its global sum is `sigma_w-b`.

## 3. Net correction graph: bounded evidence and failed strengthenings

Form the bipartite support graph of the *net* matrix `M_w`, expanding unit
multiplicities.  Its negative edges still form a matching: every surviving
negative entry comes from a new `B`-mesh, and translation is injective.  Its
positive edges must now be called positive Schur events, not merely new
arrows.

Two existing finite diagnostics have a striking stronger shape:

- all 134 records of the mixed one-socle corpus have one nonzero balanced
  component, a negative matching of mass `s-1` on sides of size `s`, and
  `sigma_w=1+beta_1`; the two local Nakayama records have a positive diagonal
  arising from a lost ambient mesh;
- all 228 raw S5 records have the same four properties.

Consequently, in these records `sigma_w` is exactly
`dim H_0(G_w)+dim H_1(G_w)`.  On the 139 S5 records for which the ambient
boundary was recomputed, `b<=1+beta_1` holds in all 139.  A stronger
edge-disjoint boundary-strand statement fails in four charge-two records:
the edge connectivity is only one, while a remote cycle supplies the missing
homological capacity.  Targetwise nonnegativity fails in 100 of the 139
records, and the source-dual version fails in 90.  Thus the surviving target
is a global map into `H_0+H_1`, not a local matching or a path-flow theorem.

These are bounded diagnostics, not general claims.  The QPA computations use
right modules over `GF(2)` for S5 and the fields recorded by the mixed corpus;
AR knitting and the Python binding backed by qpa-rust commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99` were used.  The exact local
artifacts are

```text
.research-scratch/magnitude-module-categories/claude-layer-hammock/
  correction_component_diagnostic.json
  s5_correction_components.json
  correction_boundary_local_check_part0.json ... part3.json
  correction_strand_flow.json
```

## 4. Live proof target

Equality `a=b` remains true in every corrected diagnostic but is no longer
needed for the induction.  By `(3)`, it suffices to prove the two independent
inequalities

```text
q>=a,                            sigma_w>=b.                     (8)
```

The evidence suggests that essential right/left rejection ladders should
construct two homology injections: the factor-side boundary space of
dimension `a` into the Euler homology counted by `q`, and the correction-side
boundary space of dimension `b` into `H_0(G_w)+H_1(G_w)`.  The four failed
flow cases show that this map must retain cycles rather than choose disjoint
paths.  Iyama II, Theorem 8.2.2, is the precise available mechanism: its
essential ladders transport a negative local boundary coordinate through
successive rejection steps until it dies at an endpoint or closes a cycle.

## Canonical implications

- Correct Claim 22 by adding lost ambient meshes to the Schur correction.
- Record the exact nonnegative boundary-charge formulas `(5)`--`(7)`.
- Replace the common-charge target by the strictly weaker sufficient pair
  `(8)` and formulate the correction side homologically rather than as
  targetwise or pathwise matching.
