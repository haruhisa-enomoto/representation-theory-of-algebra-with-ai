Date: 2026-07-20T17:37:43+09:00
Agent: codex
Type: theory + correction
Strand: three-geometry interaction / ACY-h / TP-EX

# Extreme-point transfer and the loop-trap acyclicity boundary

This package makes two successor advances from the three-geometry
interaction note. First, it corrects the claim that the subadditivity bound
for the independence number was attained in all 17 interaction cases and
replaces that claim by an exact tight-pair optimization. Second, it computes
all rooted circuits of the image closure for the loop-trap family, proving
that its dependency digraph is acyclic exactly through `Lambda_3`.

## 1. Extreme points under a pointwise meet

Let `c` be a convex-geometry closure on a finite set `E`. For `A subset E`,

    ex_c(c(A)) = {a in A : a notin c(A minus a)}.                 (1)

Indeed, if `x in ex_c(c(A))`, then `x in A`: otherwise the closed set
`c(A) minus x` still contains `A`, a contradiction. Extremality also gives
`x notin c(A minus x)`. Conversely, finite Krein--Milman gives
`c(A)=c(ex_c(c(A)))`; since the first implication gives
`ex_c(c(A)) subset A`, any `a in A` which is not extreme belongs to the
closure of a subset of `A minus a`, and hence to `c(A minus a)`. This proves
(1).

Now let `u,v` be finite convex geometries and let `w=u meet v` be their
pointwise meet. If `X` is `w`-closed, then

    ex_w(X) = ex_u(u(X)) union ex_v(v(X)).                        (2)

For `x in X`, closedness of `X` gives

    x in ex_w(X)
    iff x notin w(X minus x)
    iff x notin u(X minus x) or x notin v(X minus x),

and (1), applied to the generating set `X` on each side, identifies the last
condition with membership in the right-hand side of (2).

For a representation-finite algebra, take `(u,v,w)=(q,s,h)` and use the
tight-pair isomorphism of claim 40. Since
`ex_q(Q)=sp(Q)` and `ex_s(S)=si(S)`, (2) gives the exact law

    alpha(L_I(A))
      = max{|sp(Q) union si(S)| :
             (Q,S) in L_Q(A) x L_S(A),
             sp(Q) subset S, si(S) subset Q}.                    (3)

Equivalently, if `a_q=alpha(L_Q)` and `a_s=alpha(L_S)`, put

    d(Q,S) = (a_q-|sp(Q)|) + (a_s-|si(S)|)
             + |sp(Q) intersection si(S)|

for a tight pair. Then

    alpha(L_I)=a_q+a_s-min d(Q,S).                               (4)

Thus literal additivity holds precisely when a single tight pair realizes
both one-sided maxima and its split-projective and split-injective sets are
disjoint. Fiberwise, (3) is

    alpha(L_I)=max_{Q in L_Q} ( |sp(Q)|
      + max_{S tight with Q} |si(S) minus sp(Q)| ).               (5)

This locates the loss in the subadditivity bound in two independent effects:
failure of the one-sided maximizing classes to form a tight pair, and overlap
of their extreme sets.

### Correction to claim 43

Literal equality in `alpha(L_I) <= alpha(L_Q)+alpha(L_S)` does not hold in
any of the 17 stored interaction cases. Already for `A=k(1 to 2)`, the only
`q`-circuit is rooted at one endpoint simple with stem the length-two module,
and the only `s`-circuit is rooted at the other endpoint simple with the same
stem. Hence `alpha(L_Q)=alpha(L_S)=2`, while `h` is the identity closure and
`alpha(L_I)=3`.

The stored K8 data were re-read directly: the defect
`alpha(L_Q)+alpha(L_S)-alpha(L_I)` is 1 in 15 cases and 2 for the linear and
cyclic three-simple radical-square-zero Nakayama algebras. The K8 script
tested only the inequality, not equality. A disposable check of (2) on every
closed set in all 17 cases passed; the proof above is independent of that
check.

## 2. A local circuit-survival test and its limit

Claim 43 says that the `w=u meet v` stems at a root `x` are the minimal
unions of a `u`-stem and a `v`-stem. The following local form is convenient.
For a `u`-stem `C` and a `v`-stem `D` at `x`, put `U=C union D` and call the
pair **side-essential** when, for every `z in U`,

    x notin u(U minus z) or x notin v(U minus z).                (SE)

Then `U` is a `w`-stem if and only if `(C,D)` is side-essential: membership
of `x` in `w(U)` is automatic, and (SE) is exactly the pointwise minimality
condition `x notin w(U minus z)`. Consequently `t -> x` belongs to
`Gamma_w` exactly when some side-essential pair has `t in C union D`.

There is an important limit. Even if `t -> x` already belongs to `Gamma_u`,
one cannot require a surviving witness to put `t` on its `u`-side; an edge
can be re-sourced through the other closure. On `E={0,1,2,3}`, take the
convex geometries whose closed families are

    F_u = {}, {0}, {1}, {0,1}, {2}, {0,2}, {0,1,2}, E,
    F_v = {}, {0}, {1}, {0,1}, {1,2}, {0,1,2},
          {3}, {0,3}, {0,1,3}, E.

The lists are intersection-closed and accessible. At root `0`, the
`u`-stems are `{1,2},{3}`, the `v`-stems are `{1,3},{2,3}`, and the pointwise
meet has stems `{1,3},{2,3}`. Thus `1 -> 0` lies in both `Gamma_u` and
`Gamma_w`, but its surviving stem `{1,3}` is the union of the `u`-stem `{3}`
and the `v`-stem `{1,3}`; the only `u`-stem containing `1` is killed by
minimality. Any general crossing-pair criterion must therefore track the
whole side-essential union, not an inherited edge label.

## 3. Rooted circuits for the loop-trap family

Fix `r>=2` and

    Lambda_r = k(u --a--> v, loop rho)/(rho^r, rho a).

Write `B=k[t]/(t^r)` and `U_i=B/(t^(i+1))`. In the indecomposable list from
the 2026-07-12 loop-trap note, use the uniform notation

    M_i=(0,U_i),
    N_i=(k,U_i; a(1)=t^i)                 (0<=i<=r-1),

so `M_0=S_v`, `N_0=M_a`, `M_{r-1}=P_v`, and `N_{r-1}=I_v`; the remaining
indecomposable is `S_u=I_u`.

### The rooted-circuit table

The stems of the rooted `h`-circuits are exactly:

1. at `M_i`, for `0<=i<=r-2`, the singletons

       {M_j}, {N_j}                         (i<j<=r-1);

2. at `N_i`, for `1<=i<=r-2`, the pairs

       {N_p,N_j}                            (0<=p<i<j<=r-1).

There are no other roots or stems.

To prove the table, first compute the one-sided stems. The `q`-stems at
`M_i` are `{M_j}` and `{N_j}` for `j>i`. The `s`-stems at `M_i` are
`{M_j}` for `j>i` and `{N_j}` for `j>=i`. Images into and kernels out of
the uniserial `B`-module `U_i` are linearly ordered, so an epimorphism onto,
or a monomorphism from, `M_i` has an epi or mono component. The compatibility
with `a(1)=t^j` excludes an epimorphism `N_i -> M_i` but permits one from
`N_j` exactly when `j>i`; this gives the stated lists.

For `1<=i<=r-2`, the `q`-stems at `N_i` are

    {N_p,M_j}  (0<=p<i<=j<=r-1),
    {N_p,N_j}  (0<=p<i<j<=r-1).                              (6)

Indeed, a morphism with nonzero `u`-component can come only from some `N_p`
with `p<=i`. With the root excluded, `p<i`, and its `v`-image is the proper
submodule `t^(i-p)U_i`. To cover the `v`-top, a second component must be
surjective there; it comes from `M_j` with `j>=i`, or from `N_j` with zero
`u`-component and `j>i`. Conversely each pair in (6) visibly gives an
epimorphism, and linear ordering of the submodules of `U_i` proves
minimality and exhaustiveness.

The `s`-stems at `N_i` are exactly `{N_j}` for `j>i`. The socle of `N_i` is
the simple `S_v` and is essential. If every component of a map from `N_i`
to a direct sum has nonzero kernel, all component kernels contain this
socle, so the map is not monic. Hence a monomorphism has a monic component;
the component calculation says that this is a map to `N_j` with `j>=i`,
and excluding the root gives `j>i`.

Apply the circuit-union theorem (claim 43). At `M_i`, the common singleton
stems remain minimal. At `N_i`, union with a singleton `{N_j}`, `j>i`,
reduces every minimal union from (6) to `{N_p,N_j}`; all other unions contain
one of these. This proves the table. Finally, `N_0` and `M_{r-1}` are
projective roots, while `S_u` and `N_{r-1}` are injective roots, so none can
root an `h`-circuit.

### Acyclicity and supersolvability

The dependency arrows are therefore

    M_j -> M_i,  N_j -> M_i                 (i<j),
    N_p -> N_i,  N_j -> N_i                 (p<i<j).

There are no arrows from an `M` into an `N`. For `r=2` the only root is
`M_0`. For `r=3`, the roots are `M_0,M_1,N_1`, and, for example,

    S_u, N_0, M_2, N_2, N_1, M_1, M_0

is a topological order. Thus `Gamma_h` is acyclic for `r<=3`.

For every `r>=4`, the stem `{N_0,N_2}` at `N_1` gives `N_2 -> N_1`, while
the stem `{N_1,N_3}` at `N_2` gives `N_1 -> N_2`. Hence `Gamma_h` contains
a 2-cycle. We have proved

    Gamma_h(Lambda_r) is acyclic iff r<=3.                       (7)

By the finite-convex-geometry supersolvability criterion
(`two-geometries:19`),

    L_I(Lambda_r) is supersolvable iff r<=3.                     (8)

This explains the exact `Lambda_3 -> Lambda_4` transition. At `r=3`, the
module `N_2=I_v` has no `s`-stem, so the one-sided dependency needed for the
back edge dies in the pointwise meet. At `r=4`, the new injective is `N_3`;
`N_2` now embeds in it, and `{N_1,N_3}` is the minimal union that makes the
back edge survive. The `Lambda_4` certificate in claim 44 is the first
instance of the uniform pattern (7).

## Canonical implications

- Correct claim 43 and the ledger: the 17 cases satisfy alpha
  subadditivity, not equality.
- Add the exact extreme-point/tight-pair alpha law and its defect criterion.
- Add the side-essential survival test, its re-sourcing obstruction, and the
  loop-trap circuit classification with exact supersolvability boundary
  `r<=3`.
- In ACY-h, the loop-trap transition is resolved; the hereditary `D_4`
  cycle remains live.
