# Open orbits compare extension kernels and bound compositions through a fixed module

Date: 2026-10-25T18:57:14+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent, using the literature bound specified in Section 3;
not independently audited or owner-checked.

Use finite left modules over a finite-dimensional algebra A over an
algebraically closed field k, of arbitrary characteristic. Openness always
means openness of the orbit in the reduced representation variety. No
vanishing of the tangent space of the possibly nonreduced representation
scheme is assumed.

The first result compares pullback and pushout of the same extension along
the same map. The second gives a bound independent of the dimension of the
module with open orbit. The last section explains why the natural socle
factorizations do not yet apply that bound to every self-extension in the
finite-size uniqueness campaign.

## 1. An extension whose pushout splits gives a kernel family

Let f:X -> Y, and put E=Ext^1_A(Y,X). Write

    p_f:E -> Ext^1_A(Y,Y),       p_f(xi)=f_*xi,
    q_f:E -> Ext^1_A(X,X),       q_f(xi)=f^*xi.

Then:

- if X has an open orbit, ker p_f is contained in ker q_f;
- if Y has an open orbit, ker q_f is contained in ker p_f;
- if both orbits are open, ker p_f=ker q_f.

There is no injectivity or surjectivity assumption on f, and X and Y need
not be bricks.

For the first assertion, represent xi in ker p_f by

    0 -> X --i--> Z --p--> Y -> 0.

The vanishing of f_*xi says precisely that f extends to a map g:Z -> Y,
with gi=f. The maps p-tg are surjective for t in an open neighborhood of
zero. Their kernels K_t form a vector-bundle family of A-modules with
K_0=X.

Here is the first-order class of this actual family. Choose a vector-space
splitting Z=X direct-sum Y. The action and the map g have the forms

    rho_Z(a) = [ rho_X(a)   c(a)     ],       g=(f,h),
               [    0      rho_Y(a) ]

where c represents xi. On the open set det(1-th)!=0, the kernel of
p-tg is the graph of

    u_t=t(1-th)^(-1)f : X -> Y.

Using its X-coordinate, the action on this kernel is

    rho_X(a)+c(a)u_t = rho_X(a)+t c(a)f+O(t^2).

Its first-order extension class is therefore q_f(xi). If X has an open
orbit, the reduced curve lies in that orbit near zero. The tangent space
of the orbit consists of coboundaries, so q_f(xi)=0. This tangent statement
holds in every characteristic: the stabilizer is the unit group of
End_A(X), an open subset of a vector space and hence smooth.

Applying the first assertion to Df:DY -> DX proves the second. Duality
interchanges pullback and pushout and preserves orbit openness. The third
assertion follows.

If X is a brick and some xi satisfies p_f(xi)=0 but q_f(xi)!=0, this
construction yields infinitely many brick classes in dimension dim X.
Indeed, shrink the parameter set so that every K_t is a brick. If only
finitely many orbits occurred, their dimensions would all equal
(dim X)^2-1. No such orbit lies in the boundary of another orbit of that
dimension. Each orbit is consequently closed in their finite union, and
irreducibility forces the whole family into one orbit. Its tangent class
at zero would then be zero, a contradiction. Claim 2 converts this
fixed-dimension infinite brick family into an infinite semibrick. There
is a dual conclusion when Y is a brick and ker q_f is not contained in
ker p_f.

In particular, U(A) forces equality of these two kernels for every map
between bricks, by Claim 58. This conclusion is different from the
injectivity hypotheses of Claim 10: equality does not say either map is
injective.

## 2. A uniform bound for self-extensions obtained through one module

Let B have an open orbit, let C be any fixed finite module, and set
r_C=dim_k Ext^1_A(C,C). Define two subspaces of Ext^1_A(B,B):

    V_C^out(B) = sum_{f:B -> C} im(f^*:Ext^1_A(C,B) -> Ext^1_A(B,B)),
    V_C^in(B)  = sum_{g:C -> B} im(g_*:Ext^1_A(B,C) -> Ext^1_A(B,B)).

Then

    dim V_C^out(B) <= r_C(r_C+1)/2,
    dim V_C^in(B)  <= r_C(r_C+1)/2.                         (1)

The bounds do not depend on dim B or the dimensions of the cross-Hom and
cross-Ext spaces. C need not have an open orbit. In particular, both
subspaces vanish if C is ordinarily rigid.

To prove the first inequality, abbreviate

    H=Hom_A(B,C),       E=Ext^1_A(C,B),
    W=Ext^1_A(C,C),     V=Ext^1_A(B,B).

The bilinear maps p(f,xi)=f_*xi and q(f,xi)=f^*xi have values in W and V.
For each mu in W*, define a linear operator

    P_mu:H -> E*,       P_mu(f)(xi)=mu(p(f,xi)),

and let S be the space of these operators. Thus dim S<=dim W=r_C. For
lambda in V*, similarly define

    Q_lambda:H -> E*,   Q_lambda(f)(xi)=lambda(q(f,xi)).

Section 1 gives ker p_f subset ker q_f for every f. Hence Q_lambda(f)
vanishes on ker p_f and belongs to the image of the dual of p_f. That
image is exactly S f. In other words, Q_lambda is in the algebraic
reflexivity closure

    Ref(S)={T in Hom_k(H,E*): T f is in S f for every f in H}.

The kernel of lambda |-> Q_lambda is the annihilator of V_C^out(B).
Consequently the dimension of that subspace equals the dimension of the
image of this linear map, and is at most dim Ref(S). The literature
theorem checked in Section 3 gives

    dim Ref(S) <= (dim S)(dim S+1)/2 <= r_C(r_C+1)/2.

Duality proves the second inequality in (1).

For any finite collection F of modules, compositions through objects of
add F give exactly the sum of the corresponding spaces for the individual
members of F. This follows by expanding maps and Ext classes componentwise
on finite direct sums; a direct summand introduces no additional
compositions. Thus the space obtained by allowing both kinds of
composition through add F has dimension at most

    sum_{C in F} r_C(r_C+1).                               (2)

The one-sided bound is half this number. This observation avoids any
dependence on the multiplicities of the modules in an intermediate direct
sum.

In a minimal counterexample to finite-size uniqueness, F may be the finite
set of unfaithful bricks, or just the finite set supplying Claim 72's
bounded stable witnesses. Equation (2) gives a uniform bound on the
self-extension subspace obtained through those modules. It does not say
that this subspace equals Ext^1_A(B,B).

## 3. Source check for the operator-space bound

The literature input is Calin Ambrozie, Bojan Kuzma and Vladimir Müller,
*An upper bound on the dimension of the reflexivity closure*, Proceedings
of the American Mathematical Society 138 (2010), 1721–1731,
[DOI 10.1090/S0002-9939-09-10184-3](https://doi.org/10.1090/S0002-9939-09-10184-3).

The checked artifact is the [author-hosted preprint refdef7.pdf](https://users.math.cas.cz/~muller/refdef7.pdf),
whose title is *On an upper bound in dimension of reflexivity closure*.
It is linked as item 116 in the author's
[publication list](https://users.math.cas.cz/~muller/papers.htm).
Its definition in Section 2, p. 4, is precisely the pointwise definition
of Ref(S) above. Theorem 2.7 on pp. 6–7 gives the bound
dim Ref(S)<=dim(S)(dim(S)+1)/2 for finite-dimensional operator spaces
over an algebraically closed field. It has no characteristic restriction
and applies to the finite spaces H and E* here. Verdict: exact match;
this input has status proved/literature. The module-theoretic application
in Section 2 is the constructing agent's argument.

No arXiv source was identified in the targeted search. The preserved
original is
`references/items/papers/ambrozie-kuzma-muller-reflexivity-closure/original/author-preprint.pdf`,
with SHA-256
`0b2eccd3a8cfdc424592807e66253bf67a07fcb36e4a4da9962529efbc365cc8`.
The reusable extraction is
`references/derived/text/ambrozie-kuzma-muller-reflexivity-closure.txt`.
The displayed formula and field hypothesis of Theorem 2.7 were also
checked in the rendered page
`references/derived/pages/author-preprint_p6.png`.

## 4. Socle factorizations and the remaining gap

There are natural factorizations of every self-extension through
unfaithful modules, but the intermediate modules are not fixed. Put

    J=rad A,       R=soc(A_A),       L=soc(_A A),
    N_B={b in B: Rb=0},              Q_B=B/LB.

Both R and L are nonzero two-sided ideals when A is nonzero. The modules
N_B and Q_B are annihilated by R and L respectively. Every self-extension
of B is a pushout of a class in Ext^1_A(B,N_B), and every self-extension
is a pullback of a class in Ext^1_A(Q_B,B).

For the pushout assertion, a minimal syzygy Omega B is a submodule of
J P_0 for a projective P_0. Since RJ=0, every map Omega B -> B has image
in N_B. Describing Ext^1 by this projective presentation proves that

    Ext^1_A(B,N_B) -> Ext^1_A(B,B)

is surjective. The pullback assertion follows by duality. More explicitly,
the cosyzygy I(B)/B is a quotient of I(B)/soc I(B) and is annihilated by
L. Therefore every map B -> I(B)/B factors through Q_B, which proves
surjectivity of

    Ext^1_A(Q_B,B) -> Ext^1_A(B,B).

If B is faithful, N_B is proper and Q_B is a proper quotient. Applying
Section 1 to N_B -> B and B -> Q_B also shows that Ext^1_A(B,B) is a
quotient of a subspace of each of Ext^1_A(N_B,N_B) and Ext^1_A(Q_B,Q_B).
For example, write p and q for the two maps on Ext^1_A(B,N_B). Here
p is surjective and openness of B gives ker q subset ker p. Hence
q(xi) |-> p(xi) defines the stated surjection from im q. In particular,

    dim Ext^1_A(B,B)
      <= min{dim Ext^1_A(N_B,N_B), dim Ext^1_A(Q_B,Q_B)}.    (3)

All Ext groups in (3) are over A. They cannot be silently replaced by
Ext over the annihilator quotients.

One useful conditional consequence is immediate. If all N_B in a family
belong to add F for a fixed finite collection F, (1) and the pushout
surjectivity give

    dim Ext^1_A(B,B) <= sum_{C in F} r_C(r_C+1)/2           (4)

for the members with open orbit. The same holds if all Q_B belong to
add F. For example, representation-finiteness of A/R or A/L respectively
supplies such a finite collection, consisting of its indecomposables
viewed as A-modules. No representation-finiteness hypothesis is available
for these quotients in the general campaign.

For a minimal U counterexample the quotients are only known to be
brick-finite. Their arbitrary modules N_B and Q_B can have unbounded
dimension and need not lie in the additive closure of their finitely
many bricks. A filtration by those bricks does not factor an Ext class
through an individual brick or a direct sum of them. Thus (3) does not
by itself supply the finite-additive-closure hypothesis of (4).

There is also an orientation distinction with Claim 72. Its small
subbrick R' has Ext^1(R',B)!=0, while compositions along R' -> B in
Section 2 start with Ext^1(B,R'). Its quotient Q' detects Ext^1(B,Q'),
while compositions along B -> Q' start with Ext^1(Q',B). The new bound
does not assert that the nonzero detecting classes in Claim 72 vanish.

## Canonical implications

Add the open-orbit kernel comparison and uniform composition bound to the
claim catalog. They are independently reusable and do not subsume the
different injectivity criterion of Claim 10. The current source-family
route gains a uniform bound for the part of self-Ext obtained through its
finite witnesses, with the missing additive-factorization step identified
above. No bound on brick dimension or number of brick classes follows.
Finite-size uniqueness remains open at the campaign's full scope. No
QPA calculation, data output, manuscript edit, or independent audit was
performed in this continuation.
