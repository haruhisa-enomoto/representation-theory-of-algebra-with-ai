# Relative evaluation over a noncommutative coefficient algebra

Date: 2026-10-24T16:56:14+09:00
Agent: /root/graded_realization
Status: `proved/agent`, every field, not independently audited or
owner-checked. No computation is used.

This note constructs the relative evaluation algebra and its modules,
with left and right coefficient actions fixed explicitly. It proves
that the old kernel of the specified minimal presentation of X splits
after Hom in the first approximation of X, for every finite coefficient
family. That first splitting alone makes no assertion about projective
dimension. Its application to the actual simple summands of that
kernel is separate.

The source R_T is the constructing input of `/root/field_reductions` in
[`2026-10-24-165614-an-augmented-noncommutative-negative-source-and-its-first-kernel.md`](2026-10-24-165614-an-augmented-noncommutative-negative-source-and-its-first-kernel.md).
The endomorphism rings and strict minimal presentation used below are
the constructing input of `/root/geometric_orientation` in
[`2026-10-24-165614-noncommutative-endomorphisms-and-a-strict-minimal-projective-cover.md`](2026-10-24-165614-noncommutative-endomorphisms-and-a-strict-minimal-projective-cover.md).
These are used with their provenance, without independent audit.

## 1. Actions and the strict minimal source

Let T be a finite-dimensional augmented algebra over k, generated
by x,y in its augmentation ideal I. In the intended application T
is genuinely noncommutative; in particular x is nonzero and 1,x
are linearly independent. The right R-module

```text
X=rad_R P2
```

has components (I,T,T). Its a-map is I -> T, its a'-map is
the identity, its c,d maps are right multiplication by x,y, and
its b-map is zero. The square-zero coefficient ideal of R
annihilates X. Left multiplication gives the strict left T action
on X, commuting with its right R action, and

```text
End_R(X)=T,
L_s composed with L_t = L_(st).                   (1)
```

Use the actual minimal right-R projective cover

```text
U=(I tensor_k P0) direct_sum P1,
rho:U -> X,
K=ker rho.                                        (2)
```

Write delta(t)=t-epsilon(t)1. The strict left T action is

```text
t · (i tensor p,v)
 = (ti tensor p + delta(t) tensor a v,
    epsilon(t)v).                                 (3)
```

The cover rho is T-linear. The source construction proves that
0 -> K -> U -> X -> 0 splits as left T-modules, even respecting
the old vertex decomposition. Its sections at vertices 0,1,2 are

```text
i |-> (i tensor e0,0),
t |-> (delta(t) tensor a,epsilon(t)e1),
t |-> (delta(t) tensor aa',epsilon(t)a').          (4)
```

In particular tensoring (2) with any right T-module remains exact.
This is the specified strict minimal cover, not a replacement by
the redundant free cover X tensor_k R.

Set

```text
D=T tensor_k S1,       V=T tensor_k P1,
f:V -> D.
```

Both are left-T/right-R bimodules, with the regular left action
on the first tensor factor. All coefficient-module tensors below
are a right T-module tensored with one of these left T-modules.

## 2. The ordinary algebra and its finite modules

Define

```text
M=Hom_T(D,K),       B=R semidirect M,       M^2=0.  (5)
```

Hom_T means left-T-linear maps. Its R-bimodule structure is

```text
(r m r')(d)=m(d r) r'.                            (6)
```

The R actions on D and K commute with T, so (6) is well-defined.
There is no claim that arbitrary left multiplication by T acts
on Hom_T(D,K) by postcomposition. Such an action would generally
fail outside the center of T and is not used.

On E=U direct_sum V define the right M action by

```text
(u,v) m = (m(f(v)),0).                            (7)
```

Together with the right R action this makes E a right B-module:
the two bimodule identities follow from (6), and a second M action
is zero because (7) lands in U. Each fixed operator (7) is
left-T-linear. Thus E is a left-T/right-B bimodule, and for every
finite right T-module Z the actual finite B-module

```text
E_Z=Z tensor_T E
    =U_Z direct_sum (Z tensor_k P1),
U_Z=Z tensor_T U                                  (8)
```

is defined without a commutativity assumption.

Because D=T tensor S1, evaluating at 1 identifies M with K as
a vector space. For i in K, the corresponding map sends t tensor
the S1 generator to ti. Under (8), the action formula is therefore

```text
(0,z tensor p) · i = (z tensor i,0) · top_1(p),   (9)
```

where top_1:P1 -> S1 identifies the one-dimensional top with k.
Formula (9), rather than a full space of k-linear maps D -> K,
is the relative action.

By (4), the map Z tensor K -> U_Z is injective. Hence the
actual action image and quotient are

```text
E_Z M=Z tensor_T K,
E_Z/E_Z M = X_Z direct_sum (Z tensor_k P1),
X_Z=Z tensor_T X.                                 (10)
```

In this specified source there is no hidden Tor loss in (10).
The vertex description of X_Z is

```text
(Z tensor_T I, Z, Z),
a=the multiplication map, a'=identity,
b=0, c=right x, d=right y.                        (11)
```

The source also supplies a left-T direct summand of K isomorphic
to T: use any nonzero coefficient vector in the regular
T tensor_k J1 submodule of K. It is a left-T direct summand in
U as well. Thus z tensor i is not zero for all i in K unless
z=0. Equations (9),(10) give

```text
ann_M E_Z = U_Z direct_sum (Z tensor_k rad P1).    (12)
```

The finite dimension of every algebra and module above follows
from the finite dimensions of R,T and Z; no bound on those
dimensions is imposed.

## 3. The induced intertwiners are right-T-linear

Let phi:E_Z -> E_N be a B-map. By (12), it induces a k-linear
map h:Z -> N on the quotient by the action annihilator. Commuting
with (9) gives, on the U-block,

```text
phi_U(z tensor i)=h(z) tensor i,       i in K.     (13)
```

Tensor balancing in the source and target implies

```text
(h(zt)-h(z)t) tensor i=0       for every i in K.
```

The free coefficient direction just established forces
h(zt)=h(z)t. Thus h is a right-T-module map. Conversely such
an h gives the canonical map E_h=h tensor identity.

After subtracting E_h, a B-map has image in (12) and kills
the action image (10). Therefore every map has the actual
decomposition

```text
Hom_B(E_Z,E_N)
 = Hom_(right T)(Z,N)
   direct_sum Hom_R(
      X_Z direct_sum (Z tensor_k P1),
      U_N direct_sum (N tensor_k rad P1)).         (14)
```

The second summand consists of the zero-intertwiner maps. This
description proves the coefficient linearity from the evaluation
action; it does not infer it from a permutation, a dimension
formula, or a putative T action on Hom_T(D,K).

## 4. Two source identities needed for the first approximation

Tensor-Hom adjunction and (1) give the natural identity

```text
Hom_R(X_Z,X)=Hom_(right T)(Z,T).                   (15)
```

The right T action on End_R(X) is precomposition with its
left T action, so L_s composed with L_t=L_(st) is exactly the
regular right T action in (15).

There is also the vanishing

```text
rho Hom_R(X_Z,U)=0.                               (16)
```

Here is the source reason. The coefficient ideal of R annihilates
X_Z, and Hom_R(X_Z,S2)=0 because a' in (11) is the identity.
If x is nonzero, in P0 and P1 the coefficient-ideal annihilator
is the coefficient row together with directed simple vectors
ac,ad or c,d. The independence of 1,x excludes any additional
combination of a,b or aa',ba' from this annihilator. Consequently
a map from X_Z to a P0 or P1 summand has coefficient-row image:
its projection onto the directed S2 summands is zero. The cover
rho kills all such coefficient rows since X is coefficient-annihilated.
If x=0, the additional b,ba' directions in P0 are also killed
by rho. Modulo their R-submodule together with the coefficient
row, the remaining annihilator is again a sum of directed S2
modules, so the same argument applies. This proves (16) for
the actual U in (2), including this degenerate coefficient case.

## 5. Every finite coefficient family retains the first old kernel

Fix any finite list of finite right T-modules Z_1,...,Z_r and put

```text
G=R_inflated direct_sum E_(Z_1) direct_sum ... direct_sum E_(Z_r),
Lambda_G=End_B(G),       H_G=Hom_B(G,-).
```

There is no requirement that regular T belong to the list. Choose
an actual right add(Z_1 direct_sum ... direct_sum Z_r)-approximation

```text
g:N -> T.                                         (17)
```

For example take one copy of Z_i for every element of a k-basis
of Hom_(right T)(Z_i,T) and use the evaluation map. If all those
spaces vanish, N=0 is allowed.

Let U_g:N tensor U -> U be the canonical tensor map induced by
g:N -> T. The B-map

```text
q: U_inflated direct_sum E_N -> X,
q(u,e)=rho(u+U_g(e_U))                             (18)
```

is a right add(G)-approximation. For an E_Z source, every map to
the inflated X factors through (10). Its X_Z part is given by
a map Z -> T in (15), which factors through g; use the canonical
E_Z -> E_N for that factorization. The remaining P1 copies are
old R-projectives, so their maps to X lift through U. The old
inflated projective sources also lift through U. This proves full
Hom-surjectivity in (18).

Write Lq=ker q. As R-modules, its kernel projection onto K is

```text
p_R:Lq -> K,
p_R(u,e)=u+U_g(e_U).                              (19)
```

Its section is k -> (k,0). The projection need not itself be
a B-map on all of Lq. Nevertheless it induces a natural map
H_G(Lq) -> H_G(K), as follows.

For any B-map F:E_Z -> Lq, let h:Z -> N be the induced
intertwiner of its E_N component. Its old U component is a map
to an inflated projective, and the zero-intertwiner correction
in its E_N component factors through X_Z. Applying q on the
X_Z input and using (16) gives

```text
g h=0                                             (20)
```

by (15). On a source action vector z tensor i, formula (13)
therefore gives

```text
p_R F(z tensor i)=(g h)(z) tensor i=0.
```

Thus p_R F is an actual B-map E_Z -> K. The same assertion
holds for old inflated sources. Since (19) is an R-linear map,
these sourcewise composites commute with every source morphism,
and hence define a Lambda_G-module retraction. Its section is
the Hom image of k -> (k,0). We have proved the actual splitting

```text
H_G(Lq) = H_G(K) direct_sum Lrest.                 (21)
```

Since H_G(U direct_sum E_N) is projective and (18) is a full
right approximation, (21) places H_G(K) in the first projective
kernel of H_G(X). The result is valid for arbitrary finite
coefficient families in the specified strict construction.

## 6. Scope of the retraction

The proof checks the relative action directly. It does not treat
Hom_T(D,K) as all k-linear maps D -> K and does not invoke the
full rank-one common-action compiler theorem.

Its decisive hypotheses are the strict tensor lift U_g in (18),
the actual action-image faithfulness in (12), the source identity
(15), and the vanishing (16). For a different target Y, the
coefficient module becomes Hom_R(X,Y). A balanced lift of its
evaluation through an R-projective cover Q -> Y is an additional
condition: the map obtained from a proposed g:N -> Hom_R(X,Y)
by precomposing with rho must lift, as a right-T-module map, through

```text
Hom_R(U,Q) -> Hom_R(U,Y).
```

The obstruction is the pulled-back class of
0 -> Hom_R(U,Omega_R Y) -> Hom_R(U,Q)
-> Hom_R(U,Y) -> 0 in right-T Ext^1. Even when that lift exists,
its values on the actual kernel intertwiners must annihilate
N tensor K for the analogue of (19) to be natural. Thus no
whole-target singularity-transfer theorem is inferred from (21).
For the particular target X both conditions were proved above.
