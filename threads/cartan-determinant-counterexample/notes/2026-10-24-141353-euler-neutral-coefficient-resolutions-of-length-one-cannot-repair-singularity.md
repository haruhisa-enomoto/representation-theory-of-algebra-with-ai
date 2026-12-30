# Projective-dimension transfer for every degree-one Euler-neutral coefficient family

Date: 2026-10-24T14:13:53+09:00
Agent: /root/field_reductions (constructing agent); /root (recording)

Status: proved/agent. Not independently audited or owner-checked.
Arbitrary field. No computation.

The generalization was proposed by /root: replace the fixed coefficient
presentation by a length-one projective presentation of DW with equal
dimensions after lifting its two projectives to coefficient objects.
The natural quotient sequence below proves the resulting closure. It
also shows that the zero stable-Hom assumption in the fixed-family
argument is unnecessary for this general theorem.

The common-channel block formula and general first-kernel construction
are used with /root/geometric_orientation's constructing provenance
(counterexample Claim 98 and its evidence, Section 8). We spell out
their maps as needed. The natural quotient sequence, its Ext consequence,
and the projective-dimension transfer here are new constructing work.
The earlier [fixed-family proof](2026-10-24-141353-fixed-euler-neutral-family-preserves-old-projective-dimension.md) remains frozen.

## 1. The theorem and exact assumptions

Let k be any field, R and T finite-dimensional k-algebras, and W a
nonzero finite right T-module. Take exact sequences of finite right
R-modules

    0 -> K -> V --f--> D -> 0,
    0 -> I -> U --rho--> L -> 0,                          (1)

where U,V are projective and I,D are nonzero. Form

    M=(D^vee tensor_k I) tensor_k T,     B=R semidirect M,
    E_Z=(U+V) tensor_k Z,

with the common action

    ((u,v) tensor z)(eta tensor i tensor t)
       =eta(f(v))(i,0) tensor zt.                         (2)

Put

    G=R+E_W,       Lambda=End_B(G),       H=Hom_B(G,-),
    C=End_T(W),    F=DW.

All endomorphism-module conventions are right functors, with
precomposition action. Work with these actual, possibly nonbasic,
endomorphism algebras.

Assume F has a projective presentation of length at most one,

    0 -> P_1 --d--> P_0 -> F -> 0,                        (3)

and choose W_0,W_1 in add(W) such that P_i=Hom_T(W,W_i).
Let g:W_1->W_0 be the unique T-map inducing d. Assume

    dim_k W_0=dim_k W_1.                                 (4)

Then for every finite right R-module X, inflated to B,

    pd_R X <= pd_Lambda H(X),                            (5)

including infinite projective dimension. Consequently

    gldim R <= gldim Lambda.                             (6)

In particular no singular R can become a finite-global-dimension
Lambda by this operation.

No hypothesis on underline Hom_R(L,K) is required. No splitness,
basicness, finite global dimension of C or T, representability of DT,
or projectivity of W over T is required. Condition (3), with the
actual equal lifted dimensions (4), is the coefficient hypothesis.
The projective epimorphisms in (1) need not be minimal.

## 2. The coefficient quotient exists even with the stable-Hom ideal

Every B-map E_Z->E_Y has a unique induced intertwiner g:Z->Y.
More explicitly, write its four blocks with respect to U+V. The action
formula (2) gives

    im(c) subseteq K tensor Y,        c(I tensor Z)=0,
    a_I=id_I tensor g,                d_D=id_D tensor g,   (7)

and commuting with all t in T makes g T-linear. The uniqueness follows
by applying the rank-one maps D->I in (2), since both D and I are
nonzero.

Subtracting id_(U+V) tensor g leaves the four correction blocks

    Hom_R(L,U), Hom_R(V,U), Hom_R(L,K), Hom_R(V,K),

tensored with the appropriate k-linear coefficient maps. These
corrections may include maps not factoring through old projectives.
They are still zero on the induced coefficient intertwiner.

Maps through the inflated module R have intertwiner zero. Indeed such
a composite kills the action image I tensor Z, whereas (7) says that
a nonzero intertwiner is nonzero there. Intertwiners compose by ordinary
composition. Hence extraction on the E_W corner gives a surjective
unital algebra map

    pi:Lambda -> C.                                      (8)

All blocks involving old vertices are sent to zero. A literal map
id_(U+V) tensor g realizes every coefficient endomorphism, proving
surjectivity. The kernel of (8) can be larger than the ideal of maps
through old projectives; in particular it kills the possible
square-zero stable-Hom correction ideal. We do not identify these
two ideals or assume a homological quotient.

## 3. The exact coefficient quotient of H(E_Z)

For every finite right T-module Z there is a natural exact sequence

    0 -> H((U+K) tensor_k Z) -> H(E_Z)
      -> pi^*Hom_T(W,Z) -> 0.                            (9)

The last map extracts the intertwiner on E_W and is zero on maps
from the old summand R. It is a Lambda-map because intertwiners
compose and every composition through R has intertwiner zero.
It is surjective by the literal lifts id_(U+V) tensor g.

Its kernel consists exactly of maps whose images lie in
ann_M E_Z=(U+K) tensor Z. For a map with intertwiner zero, (7) forces
its V-output into K; its U-output already belongs to the annihilator.
Conversely a map landing in the annihilator has zero D-output and
therefore zero intertwiner because D!=0. The old-source maps always
land in this annihilator. This proves (9), including its module action.

If Z belongs to add(W), H(E_Z) is Lambda-projective. Since U is
R-projective, H(U) is also Lambda-projective. Write d_Z=dim_k Z.
Dimension shifting in (9) gives, for every finite Lambda-module Y and
every i>=1,

    Ext_Lambda^(i+1)(pi^*Hom_T(W,Z),Y)
       ~= Ext_Lambda^i(H(K),Y)^(d_Z).                    (10)

The degree range starts at i=1. This is the point that removes the
low-degree stopping problem of the earlier fixed-family argument.
There is no need to replace (9) by a two-step annihilator cover.

## 4. The first approximation kernel for an arbitrary old module

Let X be inflated and put

    A_X=underline Hom_R(L,X),       h=dim_k A_X.

For such X the common-channel formula gives

    Hom_B(E_W,X)/[old projectives] ~= A_X tensor_k F.      (11)

The V-part factors through old projectives, and the L-part gives
stable Hom. The possible stable-Hom correction ideal from (7) acts
as zero on (11): choose representatives E_W->X zero on their V-input.
Every remaining correction to the coefficient block then factors
through an R-projective or contributes zero.

Take h copies of (3). Choose stable-Hom representatives L->X for a
basis of A_X and lift the coefficient epimorphism P_0^h->F^h to an
actual B-map E_(W_0^h)->X, using these representatives on the U-input
and zero on V. Explicitly a map Hom_T(W,W_0)->F corresponds under
restricted Yoneda to a T-map W_0->DT. If lambda:W_0->k is evaluation
at 1 of this map, the associated B-map is

    (u,v) tensor z |-> a(rho(u)) lambda(z),

where a:L->X is the chosen stable representative.

Adjoin an R-projective cover Q->X:

    q_X:Q+E_(W_0^h) -> X,      Z_X=ker q_X.              (12)

By (11), H(q_X) is onto: the coefficient epimorphism covers the
stable-Hom quotient and the remaining maps lift through Q->X.
Thus H(Z_X) is a first projective syzygy of H(X), allowing
projective summands.

There is an actual exact Lambda-sequence

    0 -> H(ann_M Z_X) -> H(Z_X) -> pi^*(P_1^h) -> 0.      (13)

Here is the map-level proof. A map E_W->Z_X has an induced
coefficient map into W_0^h; its composite with the coefficient
epimorphism is zero by (11), so it lies in its kernel P_1^h.
Conversely an element of that kernel lifts literally to
E_W->E_(W_0^h). Its composite to X is zero modulo old-projective
factorizations. Lift that old-projective factor through Q->X and
subtract it; this gives an actual map E_W->Z_X with the prescribed
coefficient. Coefficient zero is equivalent to landing in the
annihilator by (7), exactly as in Section 3. Old-source maps have
coefficient zero. These facts give exactness and also show that the
last term has the action inflated through pi.

Write d_i=dim_k W_i. Since the V-part of (12) is zero on K,
the annihilator has an R-module decomposition

    ann_M Z_X ~= Omega_R X + K^(h d_0) + Q_X,             (14)

with Q_X R-projective. To see this directly, separate K tensor W_0^h.
The remaining map Q+U tensor W_0^h->X has projective source and
contains the old cover. Lifting its U-part through that cover
identifies its kernel with Omega_R X plus U tensor W_0^h.
Everything in this annihilator is inflated, so (14) is also a
B-module decomposition.

Neither (11)--(14) nor their proofs use
underline Hom_R(L,K)=0.

## 5. Exact cancellation and descent of projective dimension

Suppose q=pd_Lambda H(X) is finite. Put B_X=H(Z_X).
The projective epimorphism in (12) gives

    pd_Lambda B_X <= max(q-1,0).

For every i>=max(q,1) and every finite Lambda-module Y, applying
Ext(-,Y) to (13) gives an isomorphism

    Ext^i(H(ann_M Z_X),Y) ~= Ext^(i+1)(pi^*P_1^h,Y).

Apply (10) with Z=W_1, and use (14). In finite k-dimensions this is

    dim Ext^i(H(Omega_R X),Y)
      + h d_0 dim Ext^i(H(K),Y)
      = h d_1 dim Ext^i(H(K),Y).

The equality d_0=d_1 therefore gives

    pd_Lambda H(Omega_R X) <= max(q-1,0).                 (15)

All individual Ext groups used here are finite-dimensional even when
H(K) has infinite projective dimension. No cancellation of infinite
cardinals is involved, and H(K) is not assumed to have finite pd.

## 6. The projective base case without basicization

The functor H detects zero objects. If a nonzero B-module Y satisfies
YM!=0, then 0!=YM lies in ann_M Y because M^2=0. If YM=0, then
ann_M Y=Y. Thus

    Hom_B(R,Y)=Hom_R(R,ann_M Y) != 0.                     (16)

Suppose H(X) is projective. Choose S in add(G) and an isomorphism
H(S)->H(X). Restricted Yoneda, with source in add(G), gives a
B-map f:S->X inducing it. By left exactness and (16), f is injective.
Since X is inflated, f kills SM, so SM=0. Its restriction to
Hom_B(R,-) now identifies S itself with X as an R-module.

Every underlying R-module in add(G) is projective:
G_R=R+(U+V) tensor_k W. Therefore X is R-projective.

This argument does not require a classification of the indecomposable
summands of E_W, and does not identify an arbitrary H-isomorphism with
an isomorphism of B-modules. Injectivity and the vanishing of SM are
the two explicit intermediate steps.

Induct on finite q=pd_Lambda H(X). The case q=0 was just proved.
For q>=1, (15) gives pd_Lambda H(Omega_R X)<=q-1. The induction
hypothesis gives pd_R Omega_R X<=q-1, hence pd_R X<=q.
This proves (5). Taking all finite R-modules gives (6).

## 7. Euler-neutrality, the actual nonmonic lift, and applications

Assume additionally W is basic with split indecomposable summands and
its source-row Hom matrix C_W is invertible. Write w for their
k-dimensions. The projective dimension-vector identity from (3) gives

    dim_k W_0-dim_k W_1 = w^tr C_W^(-1) w.                (17)

Indeed if a_i are the multiplicity columns of W_i in add(W), then
C_W(a_0-a_1)=w, while dim W_i=w^tr a_i. Thus the coefficient
condition in this theorem is exactly zero fiber Euler value whenever
the displayed inverse is available. Finite global dimension of C
is one sufficient reason for invertibility; it is not a hypothesis
of the theorem.

The actual map g in (3) must be noninjective under (4). If it were
injective, equal finite dimensions would make it an isomorphism,
so its Hom_T(W,-) map would be an isomorphism and F would be zero.
But F=DW!=0. The fixed-family proof used this noninjectivity and the
action-image monomorphism lemma at its last step. The stronger
sequence (9) makes that separate low-degree argument unnecessary
for the general theorem.

The following two applications use the original constructing agents'
coefficient inputs without independent audit:

- [The three-Kronecker partial family](2026-10-24-135114-euler-neutral-coefficients-and-the-ninefold-kernel-return.md) has d_0=d_1=26, with lifted presentation
  W_1^13 -> W_0^5+W_2. Hence the closure applies with no condition on
  underline Hom_R(L,K), strengthening the fixed-family scope.
- /root/geometric_orientation's connected duplicated-Kronecker family
  in 2026-10-24-141353-connected-duplicated-kronecker-coefficients-and-their-return.md has C-cover kernel P_1(C)^5,
  lifted map W_1^5 -> W_0^4+W_1, and dim W_0=dim W_1=4.
  Both lifted terms therefore have dimension 20. Its actual kernel
  has dimension 12 on omitted vertices. The same closure applies.
  The present proof uses its projective presentation and dimensions;
  the explicit twelve-dimensional kernel remains its constructing
  evidence and is not rederived here.

These are consequences of a source-level homological theorem, not
of determinant positivity or an assumed transfer of old resolutions.
The common-channel Cartan formula still explains why these coefficient
families are Euler-neutral; it is not used to prove (5).

## Boundary

The result closes coefficient families with pd_C(DW)<=1 and zero
lifted fiber Euler value. A longer projective resolution, unequal
fiber dimensions, or a changed channel action is outside its scope.
It makes no assertion that the general common-channel operation is
always singular, and no assertion that pd_R X=pd_Lambda H(X).


## Canonical implications

This gives the strongest general closure for Euler-neutral common coefficients whose dual fiber has projective dimension at most one. It needs neither a vanishing stable-Hom correction nor splitness. It replaces the explicit-family entry in the current claim catalog; all earlier coefficient maps and finite-dimensional examples remain in their evidence notes. Longer coefficient resolutions are outside the proved scope.
