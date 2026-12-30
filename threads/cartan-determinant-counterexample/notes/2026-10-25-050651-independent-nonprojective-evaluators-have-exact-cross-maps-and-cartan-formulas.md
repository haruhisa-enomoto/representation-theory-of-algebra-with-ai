# Independent full evaluators with nonprojective first sources

Date: 2026-10-25T05:06:51+09:00
Agent: /root/field_reductions
Coauthor provenance: `/root` proposed independent evaluation channels
with categorical-radical first quotients and the Cartan reduction in
Section 4. The present argument constructs the complete Hom spaces,
their multiplication, the exact radical-square quotient, and the
relative-approximation consequence. Status: `proved/agent`; not
independently audited or owner-checked. This theorem gives no finite-global-dimension assertion for a new algebra.

The construction extends the one-evaluator methods in
`2026-10-25-045103-all-semisimple-first-extensions-have-explicit-pushouts-and-full-evaluators.md`
and the unused-summand criterion in
`2026-10-25-023544-annihilator-valued-operators-force-a-relative-kernel-summand.md`.
No projectivity of the first sources is assumed.

## 1. Modules and conventions

Let R be a finite-dimensional k-algebra, and use finite-dimensional
right modules. For i=1,...,r, choose an exact sequence

    0 -> K_i -> U_i --q_i--> W_i -> 0,

with K_i nonzero, and a nonzero right R-module D_i. Assume q_i is
in the radical of the category of finite-dimensional R-modules.
Equivalently, for every a:W_i->U_i, the endomorphism 1-a q_i is
invertible. The modules U_i and W_i need not be indecomposable.

Put

    M_i=Hom_k(D_i,K_i),       M=direct_sum_i M_i,
    B=R semidirect M,        M^2=0,
    E_i=U_i(first) + D_i(second).

The bimodule structure is

    (a theta b)(d)=theta(d a)b.

Only channel i acts on E_i, by

    (u,d) theta=(theta(d),0),       theta in M_i.

Every other M_j acts by zero. Full linear evaluation gives

    E_i M=K_i,
    ann_M E_i=U_i,
    E_i/E_i M=Y_i:=W_i+D_i.                              (1)

Let G0 be a split-basic inflated R-module, and suppose its distinct
indecomposable summands are fixed. Set G=G0+sum_i E_i,
Lambda=End_B(G), and H=Hom_B(G,-), with right Lambda action by
precomposition. Source-Hom matrices are used below; their determinant
is the Cartan determinant, independently of the transpose convention.

## 2. Complete Hom spaces, localness, and multiplication

For an inflated module L, (1) gives natural identifications

    Hom_B(L,E_i)=Hom_R(L,U_i),
    Hom_B(E_i,L)=Hom_R(Y_i,L).                            (2)

For i different from j, the source channel M_i forces a map to kill
K_i. The target channel M_j forces its image to lie in U_j. Therefore

    Hom_B(E_i,E_j)=Hom_R(Y_i,U_j).                        (3)

For an endomorphism of E_i, write its R-linear blocks relative to
U_i+D_i. Commuting with all rank-one maps D_i->K_i forces the lower
left block to vanish, the lower right block to be lambda id_D_i,
and the restriction of the upper left block to K_i to be lambda id.
Thus every endomorphism has a unique expression

    lambda id_E_i + [ a q_i, b ; 0, 0 ],
    a in Hom_R(W_i,U_i), b in Hom_R(D_i,U_i).             (4)

The scalar map is an algebra homomorphism to k. Since q_i is
categorically radical, a q_i belongs to rad End_R(U_i). Hence (4)
is invertible exactly when lambda is nonzero. Its zero-scalar ideal
is therefore the Jacobson radical, and

    End_B(E_i)/rad=k.                                    (5)

In particular E_i is split indecomposable, even when U_i has unused
direct summands inside K_i. The nonzero actions on different channels
show that E_i and E_j are nonisomorphic for i different from j; they
are also nonisomorphic to inflated summands. Consequently G is basic.

For a uniform multiplication formula, write

    e_j:U_j -> Y_j,       e_j(u)=(q_j(u),0).

A zero-operator map E_i->E_j is represented by F:Y_i->U_j.
This includes every cross map and every diagonal radical map.
If G:Y_j->U_k represents a second such map, their composition is

    G e_j F:Y_i -> U_k.                                  (6)

Together with the diagonal scalars, (6) describes the entire algebra
of maps among the evaluators. In particular, independent channels
do not mean that cross products vanish: the intervening first
quotient q_j is the exact composition map.

## 3. Full Cartan matrix before specialization

Let L_a be the indecomposable summands of G0 and let H0 be their
source-Hom matrix. Define

    A_(a,j)=h_R(L_a,U_j),
    B_(i,a)=h_R(Y_i,L_a),
    T_(i,j)=delta_ij+h_R(Y_i,U_j).

Then the actual basic Cartan matrix of Lambda is

    [ H0, A ; B, T ].                                    (7)

This follows from (2)--(5), not from formal Euler characteristics.
If H0 is invertible, its Schur complement is T-B H0^(-1)A.
The current retained set R+Z+S2 has singular H0, so Section 4 instead
eliminates only the unimodular old-R block.

## 4. Exact Schur formula for the current three-vertex source

Retain the fixed repaired R of the current construction, of coefficient
dimension d, and G0=P0+P1+P2+Z+S2. Its supplied ordinary Hom data are

    C_R = [ d+1, d,   d-1 ;
            d+2, d+1, d   ;
            d+4, d+3, d+1 ],       det C_R=-1,

    Hom(Z,R)=(1,1,1),       Hom(S2,R)=d(1,1,1),
    Hom(R,Z)=(0,1,1)^tr,    Hom(R,S2)=(0,0,1)^tr,
    h(Z,Z)=h(S2,Z)=h(S2,S2)=1,       h(Z,S2)=0.

For an ordinary module V, put v=dimvec V, p(V)=Hom_R(V,R), and

    beta(V)=h(V,Z)-p(V) C_R^(-1)(0,1,1)^tr,
    gamma(V)=h(V,S2)-p(V) C_R^(-1)(0,0,1)^tr,
    delta(V)=h(Z,V)-dim V_1+dim V_0,
    sigma(V)=h(S2,V)-d(dim V_1-dim V_0),
    q_R(V,U)=h(V,U)-p(V) C_R^(-1)dimvec U.

These are integer-valued because C_R is unimodular. Define column
vectors a,epsilon,beta,gamma and an r-by-r matrix eta by

    a_j=delta(U_j),       epsilon_j=sigma(U_j),
    beta_i=beta(Y_i),     gamma_i=gamma(Y_i),
    eta_ij=q_R(Y_i,U_j).

Since (1,1,1)C_R^(-1)=(-1,1,0), eliminating C_R from (7), in the
order Z,S2,E_1,...,E_r, gives exactly

    [ 0,       0,       a^tr       ;
      1-d,     1,       epsilon^tr ;
      beta,    gamma,   I_r+eta    ].                    (8)

Eliminating its S2 entry gives

    [ 0, a^tr ; F, Q ],

    F=beta+(d-1)gamma,
    Q=I_r+eta-gamma epsilon^tr.                          (9)

Therefore

    det C(Lambda)
      = -det[ 0, a^tr ; F, Q ]
      = a^tr adj(Q) F.                                  (10)

No invertibility of Q is required. For one evaluator this is
delta(U_1)[beta(Y_1)+(d-1)gamma(Y_1)]. For two evaluators with
delta(U_1)=-1 and delta(U_2)=0 it is

    -[F_1 Q_22-F_2 Q_12].                               (11)

Thus mixed ordinary Hom spaces affect the determinant through Q_12
and Q_21 even though all cross evaluator operators are zero.

## 5. The exact evaluator loop quotient

Write `[G0](V,U)` for the space of R-maps factoring through add(G0).
By (5), the diagonal radical at E_i is Hom_R(Y_i,U_i). Every path
of length two through an inflated summand gives `[G0](Y_i,U_i)`.
Equation (6) gives all paths through evaluator summands. Consequently
the Gabriel-loop space at E_i is exactly

    Hom_R(Y_i,U_i) / J_i,                               (12)

where

    J_i=[G0](Y_i,U_i)
        + sum_j Hom_R(W_j,U_i) q_j Hom_R(Y_i,U_j).       (13)

The term j=i is the square of the diagonal radical; the other terms
are cross paths. Formula (13) includes all intermediate summands
of the basic generator, so it is the full radical-square quotient.

The two inputs W_i and D_i may be treated separately. Maps supported
on either direct summand of Y_i are allowed, so (12) is the direct
sum of the two quotients

    Hom_R(V,U_i) /
    ([G0](V,U_i)+sum_j Hom_R(W_j,U_i)q_j Hom_R(V,U_j)),   (14)

for V=W_i and V=D_i. The second-domain quotient can become smaller
when other evaluators are retained. A single-channel stable-Hom
calculation cannot be transferred without the additional terms in
(14).

There is nevertheless a useful obstruction that survives every
independent channel. Suppose N is an indecomposable actual direct
summand of both D_i and U_i, and N is not in add(G0). Compose a map
Y_i->U_i with the inclusion of this N in D_i and the projection
U_i->N, and then reduce in End_R(N)/rad. Every old-G0 factorization
has zero residue: an invertible composite N->L->N would make N a
summand of L in add(G0). Every evaluator factorization has zero
residue because its extracted composite factors through q_j, which
is categorically radical. The identity transfer from this copy of
N in D_i to its copy in U_i has residue 1. Hence (12) is nonzero.

This gives an actual loop, and the established no-loop obstruction
then excludes finite global dimension. The conclusion does not
require N to be projective, to lie in K_i, or to be split over k.
The residue quotient itself has dimension at least
dim_k(End_R(N)/rad). A way around this particular obstruction must
change one of its hypotheses, rather than merely add more
independent categorical-radical channels.

## 6. Minimal approximation classes and scalar detection

For an inflated target X, the multiplicity of E_i in a minimal
right add(G) approximation is the dimension of

    Hom_R(Y_i,X) /
    ([G0](Y_i,X)+sum_j Hom_R(W_j,X)q_j Hom_R(Y_i,U_j)).   (15)

Indeed these are precisely the maps E_i->X modulo precomposition
with the categorical radical of add(G). The scalar residue of E_i
is k, so no division-ring normalization is needed. This is also
an exact test for whether a previous single-channel approximation
is still minimal after adjoining other evaluators.

For example, if W_i is indecomposable and W_i is not in add(G0),
the first projection E_i->W_i remains nonzero in (15). Restricting
a purported factorization to W_i would express its identity as
a sum of old-G0 factorizations and maps through the q_j. Each is
radical in End_R(W_i), which is impossible. This observation does
not by itself assert any kernel return.

Now let

    f:P + sum_i E_i^(r_i) -> X,       P in add(G0),       (16)

be a full right-minimal approximation. Full means Hom_B(G,f) is
surjective; ordinary surjectivity is not required. Put C=ker f and

    C0=C intersect (P + sum_i U_i^(r_i)).

Then inclusion gives a natural isomorphism

    H(C0) -> H(C).                                      (17)

To prove it, a map from an inflated source into C automatically
lands in the annihilator. For a map E_j->C, all cross components
already land in U_i by (3). If an E_j-to-E_j component had a
nonzero scalar, it would be invertible by (5). The resulting map
E_j->P+sum E_i^(r_i) would be a split monomorphism killed by f.
Removing that summand contradicts right minimality of (16).
Every remaining diagonal component is radical and lands in U_j.
Thus all generator maps factor uniquely through C0, proving (17)
as an isomorphism of Lambda-modules.

Fullness and right minimality make H(f) a projective cover, so

    Omega H(X)=H(C0).                                   (18)

This argument is unaffected by the number of independent channels.
What does change is the minimality calculation (15).

## 7. Unused summands and the restriction-rank extension

Suppose N is an actual direct summand of U_i. Let rho be the rank
of the linear map

    k^(r_i) -> Hom_R(N,X),
    (lambda_a) -> sum_a lambda_a (f_(i,a)|N).

Changing basis on just these r_i copies of N makes r_i-rho
restrictions zero. Since N is a direct summand of the annihilator
domain in (16), its kernel then has an actual direct summand
N^(r_i-rho). Equations (17)--(18) give

    H(N)^(r_i-rho) as a summand of Omega H(X).            (19)

In particular, r_i>dim_k Hom_R(N,X) suffices. If N is contained
in K_i, every restriction is zero because an inflated target kills
E_i M, so rho=0.

For a precise infinite-dimension consequence, suppose r_i>rho,
H(N) is nonzero, and there is an exact projective prefix

    0 -> H(X) -> Q_(ell-1) -> ... -> Q_0 -> H(N) -> 0,

with ell>=1 and each Q_j projective. The nonzero summand in the
kernel of the projective cover (18) makes H(X) nonprojective.
If pd H(N)=t were finite, the prefix would imply
pd H(X)=t-ell, whereas (19) would give
t<=pd Omega H(X)=t-ell-1, a contradiction. The case ell=0 has
the same conclusion if H(X) is isomorphic to H(N).

All prefixes in this last statement are required to be exact after
applying H. Neither ordinary exactness nor a determinant calculation
supplies that condition. No universal finite- or infinite-dimension
claim is made for multiple evaluators outside these stated tests.

Source provenance: frozen scratch SHA256 `05fb3a3980491a4b4e4ab5ff2693481e4e94105bf346bbbe3382a0f46f255c9d` before date and reference normalization.
