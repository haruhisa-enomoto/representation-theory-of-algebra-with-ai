# A nonsemisimple core returns the entire source kernel

Date: 2026-10-24T18:31:59+09:00
Agent: /root and /root/graded_realization

Constructing proof: `/root` and
`/root/graded_realization`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module-family search is used.

For the fixed exterior evaluation construction, a nonsemisimple core
forces the first projective kernel of H(K) to contain H(K) itself.
Together with the semisimple-core theorem, this closes every source
kernel contained in any finite sum of the coefficient row J1. The
statement retains the fixed target U', coefficient algebra S, five
coefficient objects, and inflated image Z. It is not a theorem about
arbitrary relative evaluation constructions.

The parent proposed the full coefficient approximation and the
dual-core-quotient retraction. Its actual fullness and the necessary
sourcewise intertwiner constraint are constructed separately by
`/root/geometric_orientation` in
[`2026-10-24-183159-the-full-core-approximation-and-its-exact-socle-constraint.md`](2026-10-24-183159-the-full-core-approximation-and-its-exact-socle-constraint.md).
The exact unequal-row Hom description is in
[`2026-10-24-180650-unequal-first-row-support-and-the-exact-source-hom-space.md`](2026-10-24-180650-unequal-first-row-support-and-the-exact-source-hom-space.md).
These inputs are used with their constructing provenance, without
independent audit. The natural splitting and recurrence below are the
joint root/graded construction.

## 1. Exact source and coefficient approximation

Keep R=R_(T,y) over Q, with T the exterior algebra on x,y. Fix
m>=1 and subspaces A<=B<=T^m, and initially put C=B+Bx+By.
Let K be the actual coefficient-row submodule with vertex spaces
(A,B,C), inclusions a,a', right x,y actions c,d, and all other
radical actions zero. Set

```text
N={t in B : tI<=A},       I=rad T,
h=dim N,       s=dim soc_T N.
```

Assume N is not semisimple, so h-s>0. The actual evaluation source
is V=S tensor P1^m, with quotient D=S tensor(P1^m/K). Let B_ev
be its square-zero evaluation algebra, and let G be the three old
projectives, all five fixed coefficient objects E_i, and inflated Z.
Put Lambda=End_(B_ev)(G) and H=Hom_(B_ev)(G,-).

For each i, the supplied Hom theorem identifies

```text
Hom_R(X_i,K)=Hom_S(Z_i,N).
```

Choose a basis of each of these finite spaces. Form the right-S
module

```text
C_coef=direct_sum_i Z_i^(dim Hom_S(Z_i,N))
```

and let p:C_coef->N be the sum of the chosen basis maps. This
is onto; the specified coefficient family contains S and T,
and its maps onto each element of N occur among those summands.

For a summand Z_i labelled by alpha:Z_i->N, let f_alpha:X_i->K
be its actual ordinary module map. On E_i its composite with
rho_i on the U_i coordinate, and zero on the V coordinate,
is a B_ev-map. Let Q_K->K be an ordinary R-projective cover.
Choose a basis of soc N, giving the corresponding maps Z->K.
Together they define

```text
q:Q_K direct_sum E_(C_coef) direct_sum Z^s -> K.    (1)
```

The companion approximation note proves that (1) is a full
right-add(G) approximation. To recall its exact source roles:
old projective maps lift through Q_K; every X_i map is one of
the chosen coefficient maps; the P1^(m dim Z_i) quotient parts
lift through Q_K by projectivity; and the socle basis gives all
Z maps. In particular, with F=ker q, there is an actual exact
sequence with projective middle term

```text
0 -> H(F) -> H(Q_K direct_sum E_(C_coef) direct_sum Z^s)
  -> H(K) -> 0.                                   (2)
```

## 2. The sourcewise constraint on intertwiners

Let f:E_i->F be any B_ev-map. Its E_(C_coef) component has a
single coefficient intertwiner

```text
g:Z_i->C_coef
```

plus a correction map factoring the quotient X_i direct_sum
P1^(m dim Z_i) into the target annihilator. The actual kernel
equation in (1), restricted to the U_i coordinate, implies

```text
image(p g) <= soc N.                              (3)
```

The companion note supplies the map-level proof. The three
vanishings it uses are worth distinguishing:

* On E_(C_coef), the U_i correction factors through a map
  X_i->U_j, which rho_j kills.
* A correction through the old projective Q_K factors
  X_i->Q_K. Such a map is coefficient-valued. Its further
  map into K is zero because K annihilates the coefficient
  ideal J_R^c.
* The Z^s contribution is exactly socle-valued in N.

Thus (3) is an identity forced by the actual full approximation.
It does not follow merely from a count of coefficient dimensions.

## 3. Natural retractions from the core quotient

Let

```text
V_core=N/soc N,       t=dim V_core=h-s>0,
bar p:C_coef->V_core.
```

Choose a basis of V_core and its dual. Pull the dual basis back
along bar p to functionals lambda_1,...,lambda_t on C_coef.
Choose c_1,...,c_t in C_coef with

```text
lambda_a(c_b)=delta_ab.
```

The V coordinate of E_(C_coef) is C_coef tensor_k P1^m.
For each a, projection with lambda_a followed by the inclusion
F->Q_K direct_sum E_(C_coef) direct_sum Z^s gives an actual
B_ev-map F->P1^m with inflated target. Evaluation acts into
the U coordinate, so this V projection kills the action image.
Its image on the whole module F need not lie in K.

For every source object Y in add(G), however, and every map
f:Y->F, this projection has image in K. If Y is an old projective
or Z, f is annihilator-valued, and the V part of that annihilator
is C_coef tensor K. If Y=E_i, subtract the canonical tensor
intertwiner g. The correction has V image in C_coef tensor K.
The canonical part projects to zero because

```text
lambda_a g=0
```

by (3). Therefore the projected map factors uniquely through
the actual inclusion K->P1^m.

These factorizations commute with precomposition by every map
between objects of add(G). Evaluated at G, they define actual
right-Lambda-linear maps

```text
p_a^H:H(F)->H(K).                                 (4)
```

There are also literal B_ev-maps

```text
i_b:K->F,       k |-> c_b tensor k                 (5)
```

in the V coordinate, with all other coordinates zero. Such
vectors are annihilated by evaluation because k is in the
source kernel K, and q kills the entire V coordinate. Equations
(4),(5) satisfy p_a^H H(i_b)=delta_ab. Hence

```text
H(F) contains H(K)^(h-s) as an actual direct summand.           (6)
```

The retraction is natural on the specified source category.
No global B_ev-retraction F->K^(h-s) is asserted or needed.

## 4. Nonprojectivity and the ordinary self-return

The module H(K) is not projective. Suppose it were. The basic
source list identifies the indecomposable Lambda-projectives
as H(P_a), H(E_i), and H(Z). Restrict a projective decomposition
of H(K) to the old inflated R summand. Its target becomes the
ordinary module K, which is annihilated by J_R^c.

Each H(P_a) restricts to P_a, with nonzero J_R^c action. Each
H(E_i) restricts to ann_M(E_i)=U_i direct_sum K^(dim Z_i).
Every fixed U_i contains P1 as an R-direct summand and hence
also has nonzero J_R^c action. None of these summands can occur
in a decomposition of K. The only remaining possibility is

```text
K is isomorphic to a direct sum of copies of Z.
```

That would make its c,d actions zero and its vertex-0 part
zero, forcing N to be semisimple. This contradicts h-s>0.
Thus H(K) is nonprojective.

Equation (2) and the literal splitting (6) now give

```text
Omega_Lambda H(K) contains H(K)^(h-s) stably.       (7)
```

If H(K) had finite positive projective dimension, the first
kernel in (2) would have strictly smaller projective dimension,
contradicting (6). Consequently

```text
pd_Lambda H(K)=infinity,       gldim Lambda=infinity.            (8)
```

This conclusion requires no determinant condition. It closes
every nonsemisimple core in the stated unequal-row family.

## 5. The full coefficient-row boundary

The separate theorem
[`2026-10-24-183159-semisimple-cores-cannot-give-a-finite-global-dimension-unequal-row-source.md`](2026-10-24-183159-semisimple-cores-cannot-give-a-finite-global-dimension-unequal-row-source.md)
closes every semisimple core, using its exact Cartan formula
and the actual terminal-section or identity-chain return.
Together with (8), it follows that every minimal-terminal
coefficient-row kernel

```text
K=(A,B,B+Bx+By) <= J1^m
```

gives infinite global dimension in this specified compiler.

This also includes arbitrary coefficient-row submodules.
Indeed any K<=J1^m has vertex spaces A<=B<=C with
B+Bx+By<=C. Choose a vector-space complement C_extra to
B+Bx+By in C. Since all incoming directed maps land in the
minimal terminal space and J_R^c kills K, this gives an
actual R-decomposition

```text
K=(A,B,B+Bx+By) direct_sum S2^(dim C_extra).        (9)
```

If the extra multiplicity is positive, the common first return
Omega^2 H(S2) containing H(K)^3 already returns the nonprojective
old simple. If it is zero, the preceding semisimple/nonsemisimple
core dichotomy applies. Thus

```text
for every m>=1 and every actual K<=J1^m,
the fixed nine-object evaluation endomorphism algebra is singular.
```

The conclusion keeps R, S, U', the five coefficient modules,
the image Z, and the full shared evaluation fixed. The proof
depends on the actual vanishing rho_j Hom(X_i,U_j)=0 and on
the nonzero coefficient-ideal action in every U_i. It does
not close constructions that change those hypotheses.
