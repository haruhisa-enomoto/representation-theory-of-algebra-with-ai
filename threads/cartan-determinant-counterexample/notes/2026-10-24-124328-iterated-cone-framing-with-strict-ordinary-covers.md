# Iterated cone framing with strict Green covers

Date: 2026-10-24T12:43:28+09:00
Agent: /root/graded_realization (constructing agent); /root (recording and synthesis)
Provenance: preserved constructing-agent argument; not independently audited or owner-checked.

Status: proved/agent, not independently audited or owner-checked.
This is a finite construction theorem conditional on an initial dg source and
strict ordinary cover. It supplies no negative-orientation source or coherent
involution. No computation or new source search is used.

The amplitude-reduction proposal and the two-copy Green-cover proposal came
from /root. The normal-form algebra, its module-theoretic global-dimension
bound, and the recursive strict action below are the constructing agent's
completion of those proposals. The earlier exceptional-framing and degree-window notes remain unchanged.

## 1. Input and conclusion

Work over a field k. Let K be a finite-dimensional dg k-algebra. Assume:

1. K is homologically smooth, and H^i(K)=0 outside [-r,0], with r>=1.
2. B is a finite-dimensional split basic ordinary algebra of finite global
   dimension d, with primitive idempotents e_1,...,e_n.
3. There is a strict unital algebra map rho:B -> Z^0(K). Its induced map
   B -> H^0(K) is surjective with kernel contained in rad B.

Thus the images of the e_i are the distinct primitive labels of H^0(K).
The strict map, not merely its induced map on cohomology, is part of the input.
No splitting of B -> H^0(K), and no injectivity of rho, is assumed.

There is a finite construction, using r triangular dg gluings and r cone
changes of generator, ending with a finite-dimensional split basic ordinary
algebra A of finite global dimension. The initial dg category Perf(K)
embeds fully faithfully in Perf(A). If D_K is the Euler matrix of the
primitive representables of K and C_B is the ordinary Cartan matrix of B,
then

    det C_A = det D_K * (det C_B)^(2^r-1).                 (1)

Since det C_B is either 1 or -1, this is det D_K * det C_B.
In particular, an actual negative-Euler input of this kind gives a CDC
counterexample: if det C_B=-1, B is already one; otherwise A is one.
The assertion does not furnish such an input.

After the first stage every required strict cover is constructed explicitly.
The cover at stage s+1 has twice as many primitive labels as the cover at
stage s, and its Cartan determinant is the square of its predecessor's.
If its predecessor has global dimension d_s, it has global dimension at
most 2d_s+2. The number of stages is the cohomological amplitude r, regardless
of the growth in algebra dimension.

A useful initial case is a finite-dimensional smooth graded algebra with zero
differential, nonpositive degrees, and finite-global-dimension degree-zero
part: take B=K^0 and rho the inclusion. This is a realization case, not a
claim that such a graded algebra has negative Euler determinant.

## 2. One cone step

Use multiplication fg=f after g for endomorphisms. Form the triangular dg
category with two collections of objects, the old representables X_i of K
and new projectives E_i of B. Its morphism complexes, assembled by collection,
are

    End(X)=K,       End(E)=B,
    Hom(E,X)=K,     Hom(X,E)=0.

The first K-action is ordinary composition, and the right B-action on the
cross term is restriction along rho. There are closed evaluation maps
u_i:E_i -> X_i represented by e_i. Put

    P_i=E_i[1],      Y_i=Cone(u_i),
    K' = End_dg( direct_sum_i(P_i direct_sum Y_i) ).

All objects and morphism spaces are finite dimensional. The new collection
generates the gluing because its triangles recover E_i and X_i.

The gluing is smooth and proper. Indeed B is smooth over k: splitness and
finite global dimension give a finite perfect diagonal resolution. The
tensor product of smooth dg algebras is smooth. A dg module with finite total
cohomology over a smooth dg algebra is perfect: tensor its finite diagonal
resolution with that module, noting that its underlying k-complex is perfect.
Apply this to the finite cross bimodule over K tensor B^op. Smoothness of
triangular gluing then applies. The exact existing literature input is Orlov,
*Smooth and proper noncommutative schemes and gluing of DG categories*,
arXiv:1402.7364v5, local source
references/items/arxiv/1402.7364v5/source/arxiv-source.tex,
lines 1731--1740, Theorem labelled smooth_glue (citing Lunts--Schnuerer 3.24).
The theorem is stated over an arbitrary field.

Applying Hom to the cone triangles gives

    RHom(Y_i,X_j)=0,
    RHom(Y_i,P_j)=B_ij,
    RHom(Y_i,Y_j)=B_ij,
    RHom(P_i,P_j)=B_ij,
    RHom(P_i,Y_j)=Cone(B_ij -> K_ij)[-1].                 (2)

Here B_ij and K_ij denote Hom from label i to label j; this is the
source-row convention, transposed from the thread's simple-row Cartan
convention when appropriate. All determinant statements are unaffected.
The first identity uses the identity map on K_ij induced by u_i. The other
identities follow from the same triangles; they are quasi-isomorphisms of
complexes and are not an assertion that higher products vanish.

Because B -> H^0(K) is onto, the last complex in (2) has no positive
cohomology. Its negative cohomology is H^(q-1)(K) in degree q<0. Consequently

    H^i(K')=0 outside [1-r,0].                            (3)

The interval reduces by one, even though the actual complex K' can have
positive-degree acyclic terms.

The diagonal degree-zero endomorphism algebras of the two collections P,Y
are each B. The map End(Y) -> B is induced by postcomposition with the
projection alpha:Y -> P. In cone matrices it records the P-to-P diagonal
entry. It is an isomorphism on H^0.

## 3. Actual cycle data for the next cover

Write P=E[1] and Y=X direct_sum P, with cone differential having upper-right
entry u:P -> X of degree 1. A degree-zero map P -> Y has the form

    beta_(b,k) = column(k,b),       b in B, k in K^(-1).

Using the ordinary differential of a Hom complex, this map is closed exactly
when

    d_K(k) + rho(b) = 0.

Define the finite B-bimodule and its bimodule map

    W = { (b,k) in B direct_sum K^(-1) : d_K(k)+rho(b)=0 },
    pi:W -> B,       pi(b,k)=b.                           (4)

The actions are c*(b,k)*c'=(cbc',rho(c)k rho(c')). In particular

    pi(W) = ker(B -> H^0(K)) subseteq rad B.               (5)

Let alpha:Y -> P be the projection. The strict B-actions on P and Y are

    b on P,          lambda_b=diag(rho(b),b) on Y.

The literal composition of closed maps is

    alpha beta_w = pi(w) on P.                           (6)

The reverse composition is the closed matrix

    beta_(b,k) alpha = [ [0,k], [0,b] ] on Y.              (7)

It must be retained. When pi=0 it is exact, but it need not be the zero
chain map. When pi is nonzero its H^0 class is lambda_pi(w), rather than
zero. Thus the later cohomology algebra need not be a zero-pairing Morita
context. Formula (7), with all bimodule actions retained, is what makes the
recursive strict construction possible.

## 4. The ordinary cover Gamma(B,W,pi)

This construction works for every finite B-bimodule W and bimodule map
pi:W -> B. Use two objects labelled 0 and 1, each with endomorphism algebra
B, a regular B-bimodule of morphisms alpha:1 -> 0, and the bimodule W of
morphisms beta:0 -> 1. Take the tensor/category algebra over B direct_sum B
and impose just

    alpha beta_w = pi(w) in End(0).                       (8)

Composition is read right to left. Thus a normal length-two path is
beta_w alpha at object 1; the opposite length-two path is reduced by (8).
The relations include the prescribed B-bimodule balancing at each step.

Every word reduces to length at most two. The only reducible adjacent arrow
pattern is beta followed by alpha in traversal order. This pattern has no
self-overlap: its last arrow has the other type from its first. Disjoint
reductions commute. Balancing a B-coefficient through a reduction commutes
with reduction because pi is a B-bimodule map. Consequently normal forms
are unique, with source-row Hom blocks

    [ B       W       ]
    [ B       B + W   ].                                  (9)

The second summand W in the last block is the path beta_w alpha, independent
of the original diagonal B. No identity pi(w)w'=w pi(w') is required or
imposed. In particular no unstated centrality assumption enters (9).

Let e be the identity of object 0 and I=Gamma e Gamma. The normal forms give

    e Gamma e = B,
    e Gamma is B direct_sum B as a left B-module,
    Gamma e is B direct_sum W as a right B-module,
    Gamma/I = B,
    Gamma e tensor_B e Gamma -> I is an isomorphism.       (10)

The multiplication map is injective because its four matrix blocks are
precisely the four independent normal subspaces B,B,W,W. In particular I
is a stratifying ideal, but a recollement theorem is unnecessary for the
following global-dimension bound.

Suppose gldim B=d<infinity. Resolve Gamma e as a right B-module, and tensor
with e Gamma. Since e Gamma is free as a left B-module, this is a resolution
of I by projective right Gamma-modules of length at most d. Therefore

    pd_Gamma I <= d,       pd_Gamma(Gamma/I) <= d+1.       (11)

Every finite right B-module, inflated through Gamma/I, consequently has
Gamma-projective dimension at most 2d+1.

Now let Z be any finite right Gamma-module and consider the evaluation map

    L=Ze tensor_B e Gamma -> Z.

Its source has projective dimension at most d. After multiplication by e
this map is the identity on Ze. Its kernel N and cokernel C are therefore
annihilated by e, hence are modules over Gamma/I=B. From

    0 -> N -> L -> image -> 0,
    0 -> image -> Z -> C -> 0

and the preceding bounds one obtains

    pd_Gamma Z <= 2d+2.

Thus

    gldim Gamma <= 2d+2.                                  (12)

This proves the asserted finite global dimension for arbitrary pi.

When B is split basic and pi(W) is contained in rad B, Gamma is split basic
with two copies of B's primitive labels. One direct verification is as follows.
Put R=rad B and W_p=sum_(a+b>=p) R^a W R^b. Then
pi(W_p) is contained in R^(p+1), and both the R^p and W_p filtrations terminate.
Give R^p weight 2p in each original diagonal block, the alpha-block R^p
weight 2p+1, the beta-block W_p weight 2p+1, and the retained length-two
W_p block weight 2p+2. These normal-form subspaces define a finite descending
multiplicative filtration: for the only reducing arrow composition this is
exactly pi(W_p) subseteq R^(p+1); all other checks use the bimodule actions.
Its positive-weight ideal has quotient

    (B/R) direct_sum (B/R).

It is nilpotent since the filtration terminates. It is therefore exactly the
Jacobson radical, and the displayed 2n idempotents are a complete primitive
family with residue field k.

Let D be the source-row Hom-dimension matrix of B and V that of W. Formula
(9) gives the source-row Cartan matrix

    C_Gamma = [ D       V     ]
              [ D       D+V   ],

so subtracting the first block row from the second proves

    det C_Gamma = (det C_B)^2.                            (13)

## 5. The cover acts strictly and the hypotheses repeat

Send the two diagonal copies of B to its strict actions on P and Y; send
alpha to the projection Y -> P; send beta_w to the actual closed column
map in (4). The bimodule relations and (8) hold literally by (6). We get

    rho':Gamma(B,W,pi) -> Z^0(K').                        (14)

Its map to H^0(K') is surjective. The P,P block is already B; the Y,Y block
is covered by lambda_B; the Y,P block is the regular B generated by alpha;
and every class in the remaining P,Y block has a cycle representative
(b,k) belonging to W. No choice of cohomology representative compatible
with multiplication is being assumed.

The kernel of the induced cohomology map in (14) is radical. Here is a
blockwise justification. A kernel element has zero P,P and Y,P blocks.
Its P,Y block is represented by W, which is radical in Gamma. Its Y,Y block
is lambda_c + beta_w alpha with c+pi(w)=0 in B, because projection by alpha
identifies H^0 End(Y) with B. Hence c=-pi(w) belongs to rad B by (5), and
that entire block is also radical. Thus the whole kernel is in rad Gamma.
This simultaneously ensures that H^0(K') has exactly the same split primitive
labels as Gamma.

Consequently (K',Gamma,rho') satisfies the original hypotheses with amplitude
r-1. Its cochain complex is finite dimensional; smoothness and properness
are retained; the next ordinary cover is explicitly given by (4) and (8).

## 6. Termination and determinant tracking

Repeat the cone step until r reductions have been made. The last dg algebra
K_r has cohomology only in degree zero. The zigzag through its connective
truncation identifies it up to quasi-isomorphism with A=H^0(K_r). Smoothness
passes to A. Tensoring a finite perfect diagonal resolution with each simple
A-module proves that every simple has finite projective dimension, so A has
finite global dimension. The final radical-kernel statement, or the last
cone blocks directly when r=1, shows splitness and the asserted primitive
labels.

For completeness, the primitive representables give a K_0 basis at every
stage. Generation is automatic. Independence follows by pairing with the
simple modules of H^0: these modules are perfect by smoothness, and their
Euler pairing with the primitive representables is the identity matrix.
There are no unrecorded extra K_0 generators.

The initial gluing has block triangular Euler matrix with diagonal blocks
D_K and C_B. Changing from (X,E) to (P,Y) is an integral unimodular basis
change because

    [P]=-[E],       [Y]=[X]-[E].

An Euler matrix changes by congruence, whose determinant multiplier is the
square of that unimodular determinant, namely 1. Thus one stage multiplies
the Euler determinant by det C_B. By (13), successive framing determinants
are

    det C_B, (det C_B)^2, (det C_B)^4, ...,
    (det C_B)^(2^(r-1)).

Their product gives (1). This calculation uses actual categories and
ordinary covers, rather than a formal replacement of their Euler matrices.

## 7. Remaining scope

The former recursive ordinary-cover problem is solved under the displayed
initial strict-cover hypotheses. The construction allows genuine differentials
and kernel elements in all later stages, and uses the actual cycles needed
to couple them. It does not require the failed direct sum of independent
height windows and makes no claim that vanishing negative Hochschild
cohomology alone implies ordinary realization.

What remains for the counterexample goal is an actual smooth proper finite
dg source of the required negative orientation, together with an initial
strict finite-global-dimension cover as in Section 1. A negative integral
Euler lattice is insufficient. For a quadratic-descent application, a genuine
coherent group action and suitable equivariant initial cover are additional
inputs; this note does not construct them or claim their sector signs.
The existing non-equivariant Green realizations have positive total Euler
determinant and therefore are not negative inputs to (1).

## Canonical implications

The recursive strict-cover and amplitude-reduction construction is complete under the initial hypotheses. The negative dg input and its initial strict cover remain open. This is Claim 91; it does not resolve CDC.
