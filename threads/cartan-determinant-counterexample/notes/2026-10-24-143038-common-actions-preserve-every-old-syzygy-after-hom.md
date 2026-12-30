# A functor retraction preserves every old syzygy in the common-channel construction

Date: 2026-10-24T14:30:38+09:00
Agent: /root and /root/field_reductions (constructing); /root (recording)

Status: proved/agent. Not independently audited or owner-checked.
Arbitrary field. No computation.

The proposed projection was motivated by /root/graded_realization's
source-local functor-survivor construction. The present proof keeps the
entire old syzygy and needs none of that local theorem's Hom-vanishing
hypotheses. It also needs no bound on coefficient projective dimension
and no coefficient Euler condition.

The common-channel action and coefficient-intertwiner formula are the
constructing input of /root/geometric_orientation, recorded in
counterexample Claim 98. The relevant block calculation is stated below
so that the vanishing needed for the new projection is explicit.

## 1. The theorem

Let R and T be finite-dimensional algebras over any field k. Choose
exact sequences of finite right R-modules

    0 -> K -> V --f--> D -> 0,
    0 -> I -> U --rho--> L -> 0,                          (1)

with U,V projective. Let W be any finite right T-module. Form

    M=(D^vee tensor_k I) tensor_k T,    B=R semidirect M,
    E_Z=(U+V) tensor_k Z,

with right B-action

    ((u,v) tensor z)(eta tensor i tensor t)
       =eta(f(v))(i,0) tensor zt.                         (2)

Put

    G=R+E_W,    Lambda=End_B(G),    H=Hom_B(G,-),          (3)

where R is inflated from B/M and H takes right Lambda-modules.

For every finite right R-module X, inflated to B, there is a projective
epimorphism H(Q+E_N^h)->H(X), constructed below, whose actual kernel
contains H(Omega_R X) as a direct summand. Consequently

    pd_R X <= pd_Lambda H(X)                             (4)

including infinity, and

    gldim R <= gldim Lambda.                             (5)

Thus this entire common-channel coefficient construction cannot repair
a singular source R.

No assumptions on underline Hom_R(L,K), pd_End_T(W)(DW), coefficient
Euler values, splitness, basicness or the global dimensions of T and
End_T(W) are used. Projective epimorphisms in (1) need not be minimal.
If W=0 or I=0 or D=0, the result follows directly: B=R in the latter
two cases, and G is an R-projective generator, so its endomorphism
algebra is Morita equivalent to R. Below assume W,I,D are nonzero.

## 2. Maps to inflated modules and coefficient intertwiners

For a finite right T-module Y and an inflated R-module X, a B-map
E_Y->X kills E_Y M=I tensor Y. Hence

    Hom_B(E_Y,X)
       =Hom_R((L+V) tensor_k Y,X).

Modulo maps through inflated R-projectives this gives naturally

    Hom_B(E_Y,X)/[R-projectives]
       ~= underline Hom_R(L,X) tensor_k DY.               (6)

Indeed the V-part factors through a projective. The L-part factors
through an old projective precisely when its coordinate R-maps do;
factorizations can be tensored with the finite coefficient vector
space in either direction. No property of Y as a T-module beyond
finiteness is needed for (6).

For a map F:E_Y->E_N, the induced coefficient intertwiner is a unique
T-map g:Y->N. On the U+V block decomposition, write its blocks as
a,b,c,d. Commutation with the action (2) gives

    a_I=id_I tensor g,       d_D=id_D tensor g,
    c(I tensor Y)=0,         im(c) subseteq K tensor N.    (7)

In particular F restricts on the actual action image to

    I tensor Y --id_I tensor g--> I tensor N.             (8)

After subtracting id_(U+V) tensor g, the remaining blocks are built
from

    Hom_R(L,U), Hom_R(V,U), Hom_R(L,K), Hom_R(V,K),         (9)

with k-linear coefficient maps. The first and third have U-input
factoring through rho, and the other two have V-input.

Let a:L->X, let lambda:N->k be k-linear, and define the B-map

    q_a:E_N->X,       (u,v) tensor n |-> a(rho(u))lambda(n).

Then in the quotient (6) the composite q_a F has class

    [a] tensor (lambda g).                               (10)

This retains the correction blocks: the upper-left correction factors
L->U->X through the old projective U; the upper-right correction has
projective V-input; the lower-output corrections are killed because
q_a is zero on V. Thus none contributes to (10).

## 3. An actual right add(G)-approximation

Fix X and an old projective cover

    p:Q->X,       Omega_R X=ker p.

Let a_1,...,a_h:L->X represent a k-basis of
underline Hom_R(L,X). Put C=End_T(W), F=DW. The natural identification

    F ~= Hom_T(W,DT)

sends a T-map z to the functional w|->z(w)(1); its inverse sends a
functional mu to w|->[t|->mu(wt)].

Choose a projective C-cover

    Hom_T(W,N) -> F,       N in add(W).                  (11)

Restricted Yoneda realizes it by a T-map phi:N->DT. Put
lambda(n)=phi(n)(1). Thus (11) sends g:W->N to lambda g.
There is no requirement that phi itself be onto DT.

Define

    q:Q+E_N^h -> X,
    q(r,e_1,...,e_h)
       =p(r)+sum_j (a_j rho tensor lambda)((e_j)_U),       (12)

with each V-part mapped to zero. This is B-linear. Its domain belongs
to add(G), and H(q) is onto. Indeed (11) and the basis a_j cover the
stable quotient (6) for Y=W. Every remaining map E_W->X factors
through an old projective and lifts through p. Maps from the old
summand R also lift through p.

Write Z=ker q. Left exactness and the epimorphism H(q) give

    0 -> H(Z) -> H(Q+E_N^h) -> H(X) -> 0,                (13)

with middle term projective.

## 4. The R-projection onto the entire old syzygy

Since U is projective, choose R-maps s_j:U->Q such that

    p s_j=a_j rho.

For z=(r,e_1,...,e_h) in Z, define

    p_R(z)=r+sum_j s_j((1_U tensor lambda)((e_j)_U)).       (14)

Equation (12) says p_R(z) belongs to Omega_R X. This is an R-linear
map. Together with the projection to E_N^h it gives an R-module
isomorphism

    Z ~= Omega_R X + E_N^h.

The actual B-inclusion

    iota:Omega_R X->Z,       x|->(x,0,...,0)              (15)

satisfies p_R iota=id. In general p_R itself is not B-linear on Z:
the mixed action in Z can have a nonzero p_R-coordinate. We do not
discard that action or claim a B-module splitting.

The essential assertion is weaker and sufficient:

    p_R F is B-linear for every B-map F:G->Z.            (16)

## 5. The stable-Hom calculation proves (16)

First take any finite right T-module Y and a B-map F:E_Y->Z.
Compose into Q+E_N^h, and write its components as F_Q and F_j.
Let g_j:Y->N be the coefficient intertwiner of F_j.

The composite qF is zero. Passing to (6), the Q-component has
zero class, and (10) gives

    sum_j [a_j] tensor (lambda g_j)=0
        in underline Hom_R(L,X) tensor_k DY.

The stable classes [a_j] are linearly independent. Therefore

    lambda g_j=0 as a functional on Y, for every j.       (17)

This is an equality of actual functionals, not just an equality
modulo another stable-Hom space.

Now evaluate p_R F on the action image E_Y M=I tensor Y.
The component F_Q kills that submodule because Q is inflated.
By (8),

    F_j((i,0) tensor y)=(i,0) tensor g_j(y).

Formula (14) therefore gives

    p_R F((i,0) tensor y)
       =sum_j s_j(i) (lambda g_j)(y)=0.                  (18)

The map p_R F is R-linear and its target is inflated. Killing E_Y M
is precisely the remaining condition for B-linearity. Thus (18)
proves the assertion on every E_Y, in particular E_W.

For an old projective source P, the map p_R F:P->Omega_R X is an
R-map between inflated modules and is automatically B-linear.
This proves (16) on G and hence on add(G).

The correction blocks in (9) cannot leave a missing term in (18).
They vanish on I tensor Y by (7)--(8), and their possible
contributions to qF were already removed legitimately in (10).

## 6. Naturality gives a Lambda-module retraction

Define

    P_X:H(Z)->H(Omega_R X),       F|->p_R F.               (19)

It is well-defined by (16). For every a in Lambda,

    P_X(Fa)=p_R F a=(P_X F)a.

Thus it is an actual right Lambda-map, including precomposition
through old/new cross blocks. No assertion that p_R is a B-map
on all of Z is required for this identity.

The section is H(iota), induced by the B-map (15), and

    P_X H(iota)=id.

Consequently

    H(Z) ~= H(Omega_R X) + T_X                           (20)

for the actual Lambda-module T_X=ker P_X.

This does not assert that T_X is H of a B-submodule complement in Z.
The nontrivial coefficient interaction can remain in T_X. More
precisely, if the general first coefficient-kernel sequence is used,
then T_X has an exact sequence

    0 -> H(U+K)^(h dim N) -> T_X
      -> pi^*Omega_C(F^h) -> 0.                          (21)

Here pi is coefficient extraction. Equation (21) follows by restricting
the retraction to H(ann_M Z): the R-splitting (14) restricts there
to the inflated decomposition
Omega_R X+(U+K) tensor N^h. Hence the old syzygy summand splits from
that first kernel, while the old-K/coefficient extension need not split.
This is compatible with all earlier nonzero coefficient-return maps.

## 7. Projective dimension and the base case

If q=pd_Lambda H(X) is finite and q>=1, (13),(20) give

    pd_Lambda H(Omega_R X)<=q-1.                         (22)

For q=0 we need the following base case. The functor H detects
nonzero B-modules: if Y!=0 then ann_M Y!=0, since M^2=0, and
Hom_B(R,Y)=Hom_R(R,ann_M Y)!=0.

If H(X) is projective, choose S in add(G) and an isomorphism
H(S)->H(X). Restricted Yoneda gives a B-map f:S->X inducing it.
Its kernel has zero H-image, so f is injective. Since X is inflated,
f kills SM; hence SM=0. Its old component then identifies S itself
with X as an R-module. Every underlying R-module in add(G) is
projective because

    G_R=R+(U+V) tensor_k W.

Therefore X is R-projective.

Induction on finite q, using (22), proves (4). If pd_R X is infinite,
finite pd_Lambda H(X) would contradict (4), so infinity transfers as
well. Taking all finite R-modules proves (5).

The argument uses an actual functor retraction at every step. It does
not assume that H is exact on arbitrary R-projective resolutions,
that an arbitrary H-isomorphism is a B-isomorphism, or that ordinary
corner restriction preserves projectives.

## 8. Consequences and remaining construction boundary

The common-channel operation is singular whenever the old source R
is singular, for every coefficient algebra T and every selected
coefficient module W. This closes both degree-one balanced families
and the tensor-square degree-two family at once.

The degree-two Ext reset formula is not false or discarded. Combined
with (20), it imposes extra vanishing constraints on the coefficient
complement T_X whenever H(X) has finite projective dimension; it
cannot remove the split old syzygy. Numerical reset compatibility
alone omitted this functor-level summand.

A successor must alter a hypothesis used in (10), (17), or (18).
For example, changing only coefficient projective dimensions, adding
more coefficient objects, or changing their Euler scalar cannot
affect the argument. It would need a genuinely different action or
an approximation mechanism in which the old stable-Hom basis no
longer forces the functionals lambda g_j to vanish on every
representable component.

No alternative repair or CDC counterexample is asserted here.


## Canonical implications

The universal old-syzygy summand replaces the coefficient-resolution restriction in Claim 100. All common-action coefficient families are closed as repairs of singular sources, including arbitrary higher coefficient resolutions and nonzero stable-Hom corrections. A successor must change the action or the underlying source-module mechanism, rather than only the coefficients.
