# Old-module syzygies for the tensor-square balanced coefficient family

Date: 2026-10-24T14:30:38+09:00
Agent: /root/field_reductions (constructing); /root (recording)

Status: proved/agent. Not independently audited or owner-checked.
Arbitrary field. No source examples, computation, or further tensor powers.

The tensor-square coefficient complex and its split cycle extension after
the common-channel functor are constructing inputs from
/root/graded_realization, recorded in the canonical note
2026-10-24-141353-tensor-square-coefficients-and-two-degrees-of-returned-homology.md.
They are used with that provenance, not independently audited.
The natural coefficient quotient and general first old-module kernel
are from the constructing proof of counterexample Claim 100.
The old-module Ext formula, actual projective-kernel splitting, and
finite-projective-dimension consequences here are new constructing work.
/root anticipated the coefficient 144 and the two adjacent Ext degrees.

This note does not prove a general singularity-transfer theorem for this
coefficient input. It gives a finite-pd compatibility formula different
from the strict descent in the length-one theorem.

## 1. Setup and the supplied coefficient maps

Use finite right modules over an arbitrary field. Let R be a finite
algebra and choose projective epimorphisms

    0 -> K -> V -> D -> 0,
    0 -> I -> U -> L -> 0,

with D,I nonzero. For the tensor-square coefficient pair (T,W), put

    M=(D^vee tensor I) tensor T,   B=R semidirect M,
    E_Z=(U+V) tensor Z,
    ((u,v) tensor z)(eta tensor i tensor t)
        =eta(f(v))(i,0) tensor zt,
    G=R+E_W,   Lambda=End_B(G),   H=Hom_B(G,-).

Write

    Phi(Z)=H(E_Z),     J=H(U+K),     N=H(K),
    C=End_T(W),        F=DW,        S=Omega_C F.

Thus J differs from N by a projective summand. The canonical coefficient
extraction pi:Lambda->C is used throughout; it exists even when
underline Hom_R(L,K) is nonzero. No zero stable-Hom assumption is made
unless explicitly stated.

The supplied tensor-square input starts from the connected pair's map
g:A->A_0, where dim A=dim A_0=20, kernel Kc has dimension 12, and
cokernel Q has dimension 12. Its lifted complex is

    L_2=A tensor A  --d_2--> L_1=(A tensor A_0)+(A_0 tensor A)
                     --d_1--> L_0=A_0 tensor A_0,

    d_2(a tensor b)=(-a tensor g(b),g(a) tensor b),
    d_1(x,y)=(g tensor 1)(x)+(1 tensor g)(y).              (1)

The term dimensions are 400,800,400. Put

    B_1=im d_2,   Z_1=ker d_1,   B_0=im d_1.

The inherited exact data are

    dim B_1=dim B_0=256,
    H_2(L)=Kc tensor Kc,                         dimension 144,
    H_1(L)=(Kc tensor Q)+(Q tensor Kc),          dimension 288,
    H_0(L)=DT,                                  dimension 144. (2)

All L_i belong to add(W), and W is T-projective. Therefore Phi is exact,
and its three values Phi(L_i) are Lambda-projective.

The supplied maps give

    0 -> J^144 -> Phi(L_2) -> Phi(B_1) -> 0,              (3)
    0 -> Phi(B_1) -> Phi(Z_1) -> J^288 -> 0,              (4)
    0 -> Phi(Z_1) -> Phi(L_1) -> Phi(B_0) -> 0.           (5)

Sequence (4) splits as an actual Lambda-sequence. The inherited splitting
uses the cycle inclusions

    Kc tensor A_0 -> Z_1,  k tensor a |-> (i(k) tensor a,0),
    A_0 tensor Kc -> Z_1,  a tensor k |-> (0,a tensor i(k)),

and any k-linear section Q->A_0 of the cokernel map. These source
modules and the two homology summands have zero Hom from W, so after
Phi their coefficient factors are mere vector-space factors of J.
Consequently those vector-space sections are actual Lambda-maps.
In particular

    Phi(Z_1) ~= Phi(B_1)+J^288.                          (6)

No splitting of the original coefficient-module extension is assumed.

## 2. The projective kernel of the inflated first coefficient syzygy

The coefficient functor identifies

    S=Hom_T(W,B_0).

For every coefficient module Z there is the natural exact sequence

    0 -> J tensor_k Z -> Phi(Z)
      -> pi^*Hom_T(W,Z) -> 0.                            (7)

Its first map is inclusion of the action-annihilator. Its last map
extracts the coefficient intertwiner; coefficient zero is exactly
image inside the annihilator. Surjectivity uses the literal maps
id_(U+V) tensor g.

Apply (7) to B_0. Its left map factors through the projective
Phi(L_1). Indeed choose a k-linear section

    sigma_0:B_0 -> L_1,       d_1 sigma_0=id_(B_0).

On action-annihilators the induced maps are J tensored with the
underlying coefficient maps. Thus

    J tensor B_0 --1 tensor sigma_0--> J tensor L_1
           -> Phi(L_1) -> Phi(B_0)                      (8)

is the required inclusion. The section need not be T-linear;
every map in (8) is Lambda-linear because the coefficient vector
space in an annihilator has no Lambda-action.

Compose the projective epimorphism Phi(L_1)->Phi(B_0) with (7).
Its kernel is an extension of J tensor B_0 by Phi(Z_1), and (8)
splits this extension. Explicitly, its isomorphism from
Phi(Z_1)+(J tensor B_0) sends

    (z,j) |-> inclusion(z)+(annihilator inclusion)(1 tensor sigma_0)(j).

Using (6) and dim B_0=256 gives the actual projective presentation

    0 -> Phi(B_1)+J^544 -> Phi(L_1) -> pi^*S -> 0.        (9)

This is the map-level reason for 544=288+256. It is not obtained by
treating a formal Euler sum as an exact sequence.

Together with (3), (9) gives the stable syzygy identity

    Omega_Lambda^2(pi^*S)
        ~= N^144 + (Omega_Lambda N)^544
                         modulo projective summands.    (10)

More precisely, after the chosen splittings, for every finite
Lambda-module Y and every i>=2,

    Ext_Lambda^(i+1)(pi^*S,Y)
      ~= Ext_Lambda^(i-1)(N,Y)^144
          + Ext_Lambda^i(N,Y)^544.                       (11)

The range i>=2 retains the unsplit connecting map in (3).
No unjustified formula involving Ext^0 is used.

For comparison, the same dimensions follow from the coefficient
sequence 0->P_2->P_1->S->0. Naturality of (7) identifies the higher
Ext map with the dual of d_2 on coefficient vector spaces. Its rank
is 256, hence its cokernel and kernel have dimensions 144 and 544.
The construction (8)--(9) gives the stronger actual split kernel.

## 3. The first kernel for an arbitrary old module

Let X be a finite inflated R-module and put

    h=h_X=dim underline Hom_R(L,X).

The coefficient projective cover of F has lifted object L_0, of
dimension 400. Choose stable-Hom representatives L->X, lift its h
copies to E_(L_0^h)->X, zero on V, and adjoin an old projective cover
Q_X->X. This gives a right add(G)-approximation

    q_X:Q_X+E_(L_0^h) -> X,       Z_X=ker q_X.            (12)

Its coefficient quotient is S^h. The actual first-kernel sequence is

    0 -> H(ann_M Z_X) -> H(Z_X) -> pi^*(S^h) -> 0,        (13)

and its annihilator decomposes as

    ann_M Z_X ~= Omega_R X + K^(400h) + (R-projective).   (14)

The maps are the same common-channel ones as in the length-one proof:
coefficient-kernel maps lift literally; a stable-zero composite to X
is cancelled through Q_X; coefficient zero means image in the
annihilator. Formula (14) follows by lifting the U-part through the
old projective cover. In particular (13) remains valid without
underline Hom_R(L,K)=0.

Write B_X=H(Z_X). Since H(q_X) is an epimorphism from a projective,
B_X is a chosen first projective syzygy of H(X).

For any i>=2 such that

    Ext_Lambda^i(B_X,Y)=Ext_Lambda^(i+1)(B_X,Y)=0,         (15)

the long exact sequence of (13), (11), and (14) give an isomorphism

    Ext^i(H(Omega_R X),Y)+Ext^i(N,Y)^(400h)
       ~= Ext^(i-1)(N,Y)^(144h)+Ext^i(N,Y)^(544h).        (16)

Thus

    dim Ext^i(H(Omega_R X),Y)
      =144h [dim Ext^(i-1)(N,Y)+dim Ext^i(N,Y)].          (17)

The isomorphism in (16) depends on the supplied splittings. Equation
(17) is the unambiguous dimension consequence; no canonical
cancellation isomorphism of functors is asserted.

If q=pd_Lambda H(X) is finite, condition (15) holds for all

    i>=max(q,2).                                        (18)

This is the exact finite-pd compatibility formula anticipated by /root.

## 4. Finite projective dimensions can reset rather than descend

Suppose p=pd_Lambda N is finite and p>=1. Equations (3),(9) imply

    pd_Lambda Phi(B_1)=p+1,
    pd_Lambda(pi^*S)=p+2.                               (19)

For example a Y detecting Ext^p(N,Y) detects the next degree for
Phi(B_1) and the following degree for pi^*S. The opposite inequalities
come from the displayed projective presentations. If p=0, only the
bounds <=1 and <=2 follow in general. If N has infinite pd, (11)
shows pi^*S has infinite pd as well.

Let h_X>0 and q=pd_Lambda H(X)<infinity. From (13)--(14) and (19),

    pd_Lambda H(Omega_R X) <= max(q-1,p+1).               (20)

When q<=p+1, put i=p+1 in (17), choosing Y with Ext^p(N,Y)!=0.
Its right side is nonzero and (20) is sharp:

    pd_Lambda H(Omega_R X)=p+1
               if h_X>0 and q<=p+1.                     (21)

For q>=p+2, (20) gives only descent to at most q-1. If h_X=0,
(12) uses just the old cover and the usual one-step descent holds.

Therefore source syzygies may descend until a nonzero stable-Hom term
returns their H-image to the fixed level p+1. This is precisely what
the length-one cancellation theorem excluded. Equations (17),(21)
do not contradict finite global dimension of Lambda by themselves.

They also imply: if h_X>0 and both H(X) and H(Omega_R X) have finite
pd, then N has finite pd. Indeed otherwise its nonzero arbitrarily
high Ext groups contradict (17).

## 5. Two additional necessary conditions for a hypothetical repair

First suppose pd_R K=k<infinity. Restriction to the old idempotent
is exact. It sends H(X) to X, and sends every Lambda-projective to
a direct summand of a sum of R and U+K. Such a restricted projective
has R-projective dimension at most max(k,0). A finite projective
Lambda-resolution therefore gives

    pd_R X <= pd_Lambda H(X)+max(k,0).                   (22)

Consequently, if R is singular but Lambda has finite global dimension,
then necessarily pd_R K=infinity. This uses actual restriction
modules, not an assertion that restriction preserves projectives.

Second, for this coefficient input,

    pd_Lambda H(X)<=1  ==>  pd_R X<=1.                   (23)

Here is a direct low-degree proof. If H(Z_X) in (12) is projective,
restricted Yoneda lifts its projective representation to a map from
an object S_0 in add(G) into Z_X. It is injective: H is left exact
and detects every nonzero B-module, since M^2=0 guarantees a nonzero
M-annihilator, detected by the old summand R.

Coefficient extraction extends to add(G) by splitting idempotents.
Thus S_0 has a coefficient object W' in add(W), and its action image
is I tensor W'. The induced coefficient map g:W'->L_0^h must be
injective. Indeed every zero-intertwiner correction vanishes on
I tensor W'; the full monomorphism restricts there to id_I tensor g,
with I!=0. Its image after Hom_T(W,-) is exactly S^h by (13).
Therefore S^h would be C-projective, since Hom_T(W,W') is projective.

But pd_C F=2, so S=Omega_C F is nonprojective. It follows that h=0.
Now Z_X=Omega_R X and H(Z_X) is projective. A projective H of an
inflated module implies that module is R-projective: a Yoneda lift
from add(G) is monic, its source must have M-action zero, and its
old component is then an R-isomorphism; all underlying R-modules
in add(G) are projective. This proves (23). The q=0 case gives
R-projectivity directly.

If in addition underline Hom_R(L,K)=0, the old cover of K is a
right add(G)-approximation, so

    Omega_Lambda H(K) ~= H(Omega_R K)
                         modulo projective summands.    (24)

Combining (23)--(24), a hypothetical finite-pd H(K) with
pd_R K=infinity must satisfy

    p=pd_Lambda H(K)>=3.                                 (25)

For p=0 or 1 this follows directly from the projective base case and
(23); for p=2, (24) puts H(Omega_R K) in pd at most one, so (23)
would imply pd_R K<=2.

Equations (19),(22),(25) give the necessary bound

    gldim Lambda >= p+2 >=5                              (26)

for a repair of singular R under the additional zero stable-Hom
hypothesis. These are restrictions, not a proof that a repair exists.

## 6. Exact remaining issue

The length-one input forced strict descent of pd H(Omega_R X).
For this fixed tensor-square input the completed map calculation
instead gives the nonnegative reset term (17). Finite p and repeated
resets at p+1 are compatible with the proved identities.

A universal singularity-transfer theorem would need an additional
source-side argument ruling out that pattern, or showing N itself
has infinite pd. Neither the zero coefficient Euler scalar nor the
split cycle extension supplies that argument. Conversely, a proposed
repair must terminate the actual higher modules while respecting
(13), (17), and the necessary conditions above.

No source example, generalized closure for all pd-two fibers, or
finite-global-dimension candidate is asserted.


## Canonical implications

The exact Ext relations and their conditional compatibility statements are preserved. The later [whole-syzygy retraction](2026-10-24-143038-common-actions-preserve-every-old-syzygy-after-hom.md) closes the apparent finite-pd reset possibility for singular sources in this operation: it supplies additional source information that the Ext-only relations did not contain. No tensor coefficient family remains a live common-action repair route.
