# The Euler-neutral partial coefficient family preserves old infinite projective dimension

Date: 2026-10-24T14:13:53+09:00
Agent: /root/field_reductions (constructing agent); /root (recording)

Status: proved/agent. Not independently audited or owner-checked.
Arbitrary field. No computation.

This note proves, for the specific coefficient family in
[2026-10-24-135114-euler-neutral-coefficients-and-the-ninefold-kernel-return.md](2026-10-24-135114-euler-neutral-coefficients-and-the-ninefold-kernel-return.md) and under the zero stable-Hom hypothesis below,

    pd_R X <= pd_Lambda H(X)                              (1)

for every finite inflated R-module X, including infinite projective
dimension. Consequently finite global dimension of Lambda forces finite
global dimension of R. The proof does not assume that H transports an
ordinary R-projective resolution exactly.

The common-channel Hom formula and first coefficient-kernel sequence
are constructing inputs from /root/geometric_orientation, recorded in
counterexample Claim 98. The coefficient cover, its thirteen columns,
and its actual nine-dimensional kernel are constructing inputs from
/root/graded_realization, recorded in the explicit coefficient note linked below. They are used with that
provenance, not independently audited. The higher-Ext cancellation,
action-image monomorphism test, low-projective-dimension obstruction and
induction below are new constructing work.

## 1. Exact scope and source inputs

Use right modules. Let R be finite-dimensional split basic over k.
Choose projective epimorphisms

    0 -> K -> V --f--> D -> 0,
    0 -> I -> U --pi--> L -> 0,

with f a projective cover. Assume D and I are nonzero and

    underline Hom_R(L,K)=0.                              (2)

Here underline Hom is Hom modulo maps through R-projectives. No finite
global dimension of R is assumed.

Let T have arrows alpha,beta,gamma:0 -> 1, p:1 -> *, an isolated
vertex 2, and relations beta p=gamma p=0. Put

    W_i=e_i T  (i=0,1,2),        W=W_0+W_1+W_2,
    C=End_T(W).

Thus the selected family omits P_*=e_*T. Its dimensions are 5,2,1.
The algebra C is the three-Kronecker algebra times k, with right
projective P_1(C) simple. Set F=DW.

Form

    M=(D^vee tensor_k I) tensor_k T,    B=R semidirect M,
    E_Z=(U+V) tensor_k Z,
    ((u,v) tensor z)(eta tensor i tensor t)
        =eta(f(v))(i,0) tensor zt,

and inflate P=R to B. Let

    G=P+E_W,     Lambda=End_B(G),     H=Hom_B(G,-).

One can work with this possibly nonbasic Lambda. Passing to its basic
algebra preserves all projective dimensions in question. The common
channel formula says each E_(W_i) is one new indecomposable N_i plus
old projective summands, and the N_i are pairwise distinct.

By (2), the quotient of the new category by maps through old projectives
is exactly C, without its possible square-zero lower-left correction.
Write S'_1 for the Lambda-simple at N_1. Inflation of the right
C-projective P_1(C) is S'_1.

The coefficient input, with its actual map, is

    0 -> P_1(C)^13 -> P_0(C)^5+P_2(C) -> F -> 0,           (3)

represented on T-modules by

    g_0: W_1^13 -> W_0^5+W_2,       ker g_0=P_*^9.        (4)

The map Hom_T(W,g_0) is injective, despite the nonzero actual kernel in
(4). For explicit coordinates, let E_0,E_a,E_b,E_c,E_m be the five
W_0 summands. The thirteen columns of g_0 are

    E_0 alpha, E_0 beta, E_0 gamma,
    E_a beta, E_a gamma,
    E_b alpha, E_b gamma,
    E_c alpha, E_c beta,
    E_m beta, E_m gamma,
    E_a alpha-E_b beta, E_a alpha-E_c gamma.

At vertex * its kernel has the nine columns

    p_2,p_3,p_4,p_5,p_7,p_9,p_10,p_11,p_12-p_13.

These are exactly the supplied coefficient maps, with alpha,beta,gamma
used here to distinguish them from arrows in a possible source R.

Primary internal evidence:
- counterexample note
  2026-10-24-133042-common-channel-intertwiners-and-coefficient-kernels.md;
- counterexample note
  2026-10-24-135114-euler-neutral-coefficients-and-the-ninefold-kernel-return.md.

## 2. Two elementary properties of the actual functor

First, H detects zero objects, though it need not reflect epimorphisms.
For any nonzero B-module Y, ann_M Y is nonzero: if YM is nonzero it
lies in ann_M Y because M^2=0; if YM=0 then ann_M Y=Y. Therefore

    Hom_B(P,Y)=Hom_R(R,ann_M Y) != 0.                     (5)

In particular, if H(f) is injective for a B-map f, then f itself is
injective, since H is left exact and detects its kernel.

Second, if X is inflated, then

    H(X) projective over Lambda  ==>  X projective over R. (6)

Indeed a projective H(X) is H(S) for S in add(G), and restricted
Yoneda lifts an isomorphism H(S)->H(X) to a map f:S->X. By (5), f is
injective. Since X is inflated, f kills SM, and injectivity gives
SM=0. Every new summand N_i has nonzero M-action, so S consists only
of inflated old projectives. The isomorphism on Hom_B(P,-) now says
that f:S->X is an R-isomorphism. This proves (6).

No assertion that an arbitrary H-isomorphism is an isomorphism of
B-modules is used.

## 3. A reusable action-image monomorphism test

Let Z,Y be finite right T-modules and let Q,Q' be inflated R-modules.
Consider a B-linear map

    f: Q + E_Z -> Q' + E_Y.

Let g:Z->Y be the induced coefficient intertwiner of its E_Z->E_Y
component. Then its restriction to the actual action image is

    E_Z M=I tensor Z  --id_I tensor g-->  I tensor Y=E_Y M. (7)

In particular, if I!=0 and f is injective, then g is injective.

To prove (7), subtract the literal map id_(U+V) tensor g from the
E_Z->E_Y component. The common-channel block decomposition leaves

    Hom_R(L,U), Hom_R(V,K), Hom_R(V,U), Hom_R(L,K)

tensored with coefficient vector-space maps. The first and fourth
blocks vanish on I because they factor through U->L. The other two
have V-input and vanish on I inside the U-input. A map E_Z->Q' also
kills E_Z M because Q' is inflated. Thus all zero-intertwiner correction
blocks vanish on the submodule in (7). If 0!=z belongs to ker g and
0!=i belongs to I, then f kills the actual nonzero vector
(i,0) tensor z. This proves the injectivity assertion.

This lemma does not require (2) by itself. The zero stable-Hom hypothesis
is needed elsewhere to identify the coefficient quotient and new simple.
It also shows why mapping a coefficient-kernel vector into an
annihilator through a correction block cannot rescue injectivity here:
the corresponding nonzero vector in I tensor ker g is still killed.

## 4. The exact first old-module kernel

Let X be any inflated R-module, set

    h=dim underline Hom_R(L,X),
    W_X=W_0^(5h)+W_2^h,        dim W_X=26h.

Choose stable-Hom representatives L->X and an R-projective cover Q->X.
Use (3) to lift the coefficient cover F^h by an actual map
E_(W_X)->X, zero on its V-part. Adjoin Q->X:

    q_X: Q+E_(W_X) -> X,       Z_X=ker q_X.               (8)

The common-channel approximation result gives a projective epimorphism
H(q_X) onto H(X). Its coefficient-kernel sequence is

    0 -> H(ann_M Z_X) -> H(Z_X) -> (S'_1)^(13h) -> 0.     (9)

The annihilator has an actual R-module decomposition

    ann_M Z_X ~= Omega_R X + K^(26h) + Q_X,              (10)

where Q_X is R-projective. For example the K-part of every E_(W_X)
is killed by q_X; the remaining annihilator map has projective source
Q+U tensor W_X and surjects onto X. Lift its U-part through Q->X
to split its kernel as Omega_R X plus a projective summand.

Put A_X=H(ann_M Z_X), B_X=H(Z_X). We therefore have

    A_X ~= H(Omega_R X)+H(K)^(26h)+(Lambda-projective),
    0 -> A_X -> B_X -> (S'_1)^(13h) -> 0,                (11)

and B_X is a first projective syzygy of H(X), with possible projective
summands. This is an actual exact sequence; it is not a numerical
syzygy formula.

## 5. The new-simple identity needed for higher Ext

Let Q_K->K be an old projective cover and write Z_K=Omega_R K.
By (2), every map E_W->K factors through old projectives, so this
cover is a right add(G)-approximation. Hence

    0 -> H(Z_K) -> H(Q_K) -> H(K) -> 0.                  (12)

For the coefficient object W_1 there are no incoming radical
coefficient maps from the selected family. By (2), every radical map
to its new summand factors through old projectives. Since dim W_1=2,
the annihilator cover (U+Q_K)^2 -> E_(W_1) therefore gives

    0 -> H(Z_K)^2 -> H(U+Q_K)^2
      -> H(E_(W_1)) -> S'_1 -> 0.                       (13)

Its maps into E_(W_1) send (u,q) to (u,r(q)) tensor e_1 and to
(u,r(q)) tensor p, respectively, where r:Q_K->K. Thus their actual
kernel is Z_K^2. Old summands inside E_(W_1) are covered as well and
do not change the sequence.

Dimension shifting in (12)--(13) gives, naturally for every finite
right Lambda-module Y and every i>=2,

    Ext_Lambda^(i+1)(S'_1,Y)
       ~= Ext_Lambda^i(H(K),Y)^2.                        (14)

This does not assume finite projective dimension of H(K).

## 6. Higher-degree descent

Suppose q=pd_Lambda H(X) is finite. Since H(q_X) in (8) is a
projective epimorphism,

    pd_Lambda B_X <= max(q-1,0).

For i>=max(q,2), apply Ext_Lambda(-,Y) to (11). Its two surrounding
Ext groups of B_X vanish, giving

    Ext^i(A_X,Y) ~= Ext^(i+1)((S'_1)^(13h),Y).

Use (10) and (14), and take finite k-dimensions. The equality is

    dim Ext^i(H(Omega_R X),Y)
      +26h dim Ext^i(H(K),Y)
      =26h dim Ext^i(H(K),Y).

Every group here is finite-dimensional, even if its module has infinite
projective dimension. Cancellation therefore proves

    pd_Lambda H(Omega_R X) <= max(q-1,1).                 (15)

The equality 26=13 times 2 is load-bearing. This is a statement about
actual Ext groups arising from exact sequences, not a Cartan identity.

## 7. The low-degree obstruction uses the nine actual kernel columns

Suppose pd_Lambda H(X)<=1. Then the module H(Z_X)=B_X in (8) is
projective. Choose S in add(G) and an isomorphism H(S)->H(Z_X).
Restricted Yoneda lifts it to f:S->Z_X. Equation (5) proves f injective.

Each E_(W_i) is its new indecomposable N_i plus old projectives. By
adding old projective summands to both source and target, we may write
this monomorphism in the form

    f': Q' + E_(W') -> Z_X + Q''

for W' in add(W) and old projectives Q',Q''. The induced H-map is
still an isomorphism. Compose with the inclusion supplied by (8) into

    Q + Q'' + E_(W_X).

Its coefficient map g:W'->W_X is injective by (7).

On the other hand, the coefficient image of all maps G->Z_X is exactly
the kernel of the cover F^h in (3), by (9). Old summands have coefficient
zero, while maps E_W->E_(W') realize every element of Hom_T(W,W').
Therefore

    Hom_T(W,g):Hom_T(W,W') -> Hom_T(W,W_X)

is an isomorphism onto this coefficient kernel. Injectivity follows
also directly from injectivity of g.

The Yoneda equivalence add(W)->proj(C) now forces
W'~=W_1^(13h). More precisely, under an isomorphism a:W'->W_1^(13h),
the two maps g and g_0^h a have the same image map after Hom_T(W,-).
This functor is fully faithful on add(W), and both W' and W_X belong
to add(W). Thus

    g=g_0^h a.

But the supplied actual T-map g_0^h has kernel P_*^(9h). It is
injective only when h=0. Hence

    pd_Lambda H(X)<=1  ==>  underline Hom_R(L,X)=0.        (16)

For h=0, (8) is simply Q->X and Z_X=Omega_R X. Its H-image is
projective, so (6) makes Omega_R X R-projective. We have proved

    pd_Lambda H(X)<=1  ==>  pd_R X<=1.                   (17)

The decisive step is an actual monomorphism test on I tensor W', not
the unsupported assertion that every coefficient-kernel vector itself
is killed by the full map. Zero-intertwiner correction blocks were
explicitly handled in Section 3.

## 8. The projective-dimension bound and closure

We now prove (1) by induction on finite q=pd_Lambda H(X).

If q=0, use (6). If q=1, use (17). If q>=2, (15) gives
pd_Lambda H(Omega_R X)<=q-1. The induction hypothesis therefore gives
pd_R Omega_R X<=q-1, and hence pd_R X<=q.

Consequently every old infinite-pd module remains infinite after H:

    pd_R X=infinity  ==>  pd_Lambda H(X)=infinity.        (18)

Taking all finite X gives

    gldim R <= gldim Lambda                              (19)

in the extended sense. In particular the Euler-neutral coefficient
family cannot repair any singular split source R under (2).

If K contains an old module of infinite R-projective dimension as a
direct summand, then pd_R K=infinity. Equation (18) directly gives
pd_Lambda H(K)=infinity. This conclusion is not restricted to the
38-dimensional source or to any chosen cycle-simple recurrence.

The ninefold identity for H(E_DT) from the explicit coefficient note is compatible with
this result, but is not the proof of it. The closure uses both the
higher-degree equality of Ext multiplicities and the actual omitted-
projective kernel in the low-degree monomorphism obstruction.

## Exact limitations

The theorem is for the specified partial family
W=e_0T+e_1T+e_2T and for underline Hom_R(L,K)=0, with D,I nonzero.
It does not assert closure for arbitrary partial families, a nonzero
stable-Hom correction ideal, or a different coefficient action.
It does not prove that H preserves all old projective dimensions
with equality: only the lower bound (1) is established.

The proof makes no use of the old Cartan determinant, CDC, or an
independent verification of the supplied constructing inputs.


## Canonical implications

The fixed family preserves old infinite projective dimension, with the exact hypotheses above. Its action-image monomorphism lemma remains independently reusable. The [general theorem](2026-10-24-141353-euler-neutral-coefficient-resolutions-of-length-one-cannot-repair-singularity.md) subsequently removes the stable-Hom and splitness restrictions and includes arbitrary balanced presentations of length one.
