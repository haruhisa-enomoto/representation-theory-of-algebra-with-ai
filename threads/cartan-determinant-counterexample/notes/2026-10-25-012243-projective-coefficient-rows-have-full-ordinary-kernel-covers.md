# Projective coefficient rows and their ordinary kernel covers

Date: 2026-10-25T01:22:43+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` proposed the subtraction of the canonical
coefficient intertwiner in the first row kernel. The stable-map quotient
and tensor-kernel coordinates used below are supplied by
`/root/graded_realization`. Status: `proved/agent` over Q; not independently
audited or owner-checked. No module computation is used.

This note concerns only the current source with left terminal actions
`c=f` and `d=h`. It gives exact projective prefixes, not a finite-projective-
dimension conclusion for their remaining kernels. The separate attached-row
return is in `2026-10-25-012243-the-idempotent-repair-returns-its-attached-augmentation-row.md`.

## 1. Source and supplied inputs

Use the coefficient algebra and idempotent repair in
`2026-10-25-005812-an-idempotent-terminal-action-removes-the-loop-but-retains-a-derived-socle-defect.md`.
Write `T` for the coefficient algebra, `I=ker epsilon`, `f` for the
augmentation idempotent, and `g` for the new one-point idempotent. The
unique right augmentation socle of the regular coefficient module is
`k zeta`, with `zeta in gTf`. The diagonal generator `x` has eigenvalue
zero only at `f`, and all its other eigenvalues are at least two.

All modules are right modules. Let `P0,P1,P2` be the old R-projectives,
and let `C_i` run through the seven indecomposable coefficient projectives.
Put

```text
X=(I,T,T),       U=(I tensor_k P0) + P1,       K=ker(rho:U->X),
X_i=C_i tensor_T X,       U_i=C_i tensor_T U,       K_i=C_i tensor_T K,
E_i=U_i(first)+U_i(second),
G=R + direct sum_i E_i + Z,
Z=(0,k,k; a'=1,c=d=0),       H=Hom_B(G,-).
```

Here `B=R semidirect M`, with `M=Hom_left-T(X,K)`. The evaluation action
on `E_i` sends the second copy into the first copy. The supplied evaluator
theorem gives

```text
E_i M=K_i(first),
ann_M E_i=U_i(first)+K_i(second),
E_i/E_i M=X_i(first)+U_i(second).
```

It also gives the actual coefficient intertwiner in every map between
evaluators. We use the coefficient-image fact

```text
rho_i Hom_R(X_j,U_i)=0.                                      (1)
```

For this source, (1) follows from the independence of `1,x` at vertex one
and the surjectivity of `a'` on `X_j`; it is recorded for the repaired
source in
`2026-10-25-005855-the-idempotent-action-source-has-its-own-full-old-simple-prefix.md`.

## 2. A full evaluator cover of each ordinary nonexceptional row

For `i != f`, multiplication `C_i tensor_T I -> C_i` is an isomorphism.
Consequently

```text
X_i=J_i=(C_i,C_i,C_i),       U_i=C_i tensor_k P0.
```

Suppose also `i != g`. Define

```text
q_i:E_i->J_i,       q_i(v,w)=rho_i(v).                         (2)
```

This is a full right `add(G)` approximation. Old projective maps lift
through the ordinary epimorphism `rho_i`. A map `E_j->J_i` factors through
`X_j(first)+U_j(second)`. Its first component is a coefficient map
`C_j->C_i`, and lifts by the canonical map of evaluators. Its second
component lifts through `rho_i` because `U_j` is R-projective; putting
that lift in the first target copy gives a B-map. Finally,

```text
Hom_R(Z,J_i)=Hom_T(k_epsilon,C_i)=0
```

when `i != g`, by the unique-socle input. This proves fullness of (2).

Its actual kernel is

```text
L_i=K_i(first)+U_i(second),
(v,w)theta=(theta rho_i(w),0).                               (3)
```

We now determine the maps into this kernel, rather than assuming that
its displayed R-decomposition is a B-decomposition. Let `F:E_j->L_i`,
and view it as a map to `E_i`. Write `a:C_j->C_i` for its coefficient
intertwiner and `a_U,a_X,a_K` for the induced maps. The first diagonal
block satisfies `F11|K_j=a_K`. Hence

```text
F11-a_U=beta rho_j
```

for an R-map `beta:X_j->U_i`. Since `F11` lands in `K_i`, applying
`rho_i` and using (1) gives `a_X rho_j=0`. The map `rho_j` is onto,
so `a_X=0`, and its vertex-one component is `a`. Thus `a=0`.

The zero-intertwiner description now shows that every such map lands
in `K_i(first)+K_i(second)`. Maps from inflated old projectives and
from `Z` land there as well, since this is `ann_M L_i`. Conversely,
both inclusions of the inflated `K_i` are B-maps. We obtain a natural
isomorphism of right `End_B(G)`-modules

```text
H(L_i)=H(K_i) + H(K_i).                                    (4)
```

The equality (4) is a representable-functor statement. No B-linear
retraction from all of `L_i` is asserted. Combining (2)--(4) gives the
exact projective prefix

```text
0 -> H(K_i)^2 -> H(E_i) -> H(J_i) -> 0,       i != f,g.       (5)
```

## 3. Ordinary projective covers of K_i are already full when i != f

The supplied stable-map calculation before adjoining `Z` is

```text
Hom_R(X,K)/[add R] = _epsilon(T/fT)_T.
```

Taking the target coefficient summand indexed by `i != f` kills this
bimodule. Therefore every `X_j->K_i` factors through an ordinary
R-projective. The second component `U_j` of the inflated evaluator
quotient is itself R-projective. These facts account for all evaluator
maps to `K_i`.

It remains to account for the retained `Z`. We use the actual coordinates
from
`2026-10-25-004405-tensor-defects-have-a-fixed-path-carrier-and-an-embedding-dependent-next-kernel.md`.
At vertex one, `K_i` has a coefficient part `C_i tensor T` and a part
`B(C_i)`. If the image of the generator of `Z` is `beta+B_a`, its product
with `c` is

```text
beta x + a tensor 1 = 0.
```

Apply the augmentation to the second tensor factor. This forces `a=0`.
The products with `c,d` then say `beta x=beta y=0`, so
`beta in C_i tensor k zeta`. These conditions also give a valid map
from `Z`, and its vertex-two value is forced by `a'`.

Every such map factors through an old `P1`. Indeed the map
`Z->P1` with coefficient parameter `zeta`, followed by the map
`P1->K_i` sending `e1` to `lambda_g^(-1) B_a`, sends the Z generator
to `a tensor zeta`, because

```text
B_a z1j(zeta)=a tensor x zeta=lambda_g a tensor zeta,
lambda_g != 0.
```

Here `B_a` is available for every `a in C_i` because `C_i I=C_i`.
This last step explains the exclusion of `i=f`; it is not merely a
dimension restriction.

It follows that **any ordinary R-projective epimorphism** `Q_i->K_i`
is a full right `add(G)` approximation for `i != f`. Each factorization
through an old projective lifts through that epimorphism. In particular,
if `V_i=ker(Q_i->K_i)`, then

```text
0 -> H(V_i) -> H(Q_i) -> H(K_i) -> 0                         (6)
```

is exact and `H(Q_i)` is projective. For a completely explicit finite
choice, take P0 generators for a basis of all coefficient rows
`C_i tensor T`, P1 generators for the B heads, and P2 generators for
the C and D terminal heads. Their indicated images generate `K_i`.
One may instead take its minimal ordinary cover; (6) remains full.

Equations (5) and (6) are the completed reduction. They do not resolve
the ordinary kernels `V_i`, and do not infer finite projective dimension
from finite global dimension of the coefficient algebra.

Source provenance: frozen scratch SHA256 `cbe3843bbf30220aa7ce79c3cbb3022897b92008e6f3d447a4a705684d9b9ee4` before date, link, and record normalization.
