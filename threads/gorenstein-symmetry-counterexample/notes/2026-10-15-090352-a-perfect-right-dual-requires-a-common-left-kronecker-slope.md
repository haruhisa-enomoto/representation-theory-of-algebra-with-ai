# A perfect right dual requires a common left Kronecker slope

Date: 2026-10-15T09:03:52+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: arbitrary coupled right actions and compatible primitive lifts over
one specified seven-dimensional crossed base. This is a necessary condition
for the finite LEFT regular side. It is not a general GSC exclusion of every
mixed coefficient in the opposite orientation.

## 1. Statement and conventions

Use traversal-order paths and put

    S=k(0 --a_0,a_1-->1 --b-->0)/(ba_0,ba_1),
    B=S/(a_1b), E=(M --h--> S), K=ker h,
    h(M)=k a_1b, A=[[S,S],[M,S]].

All vector spaces are finite dimensional. Suppose

    bK=0, e_1K!=0, and soc(_B K) is supported only at vertex 0.       (1)

The right B-action on K is arbitrary and may couple nonisomorphic left
summands. If DE is right-perfect, a finite minimal right cell model must
have a negative cell degree. Moreover, over an algebraic closure of k,
there are positive integers p,q such that EVERY indecomposable left
Kronecker summand L of K satisfies

    p dim(e_1L)=q dim(e_0L).                                      (2)

Thus its nonzero left summands are either all copies of one preprojective
P_m, all copies of one preinjective I_m, or all regular modules. In the
first two cases m>=1. Distinct lengths within either nonregular family,
and mixtures of these three types, cannot support right perfection.
The ratio dim(e_0L)/dim(e_1L) is what is meant by slope here.

Consequently any violation of (2) forces id(_A A)=infinity by claim88.
If the right socle of K is also sincere, BOTH regular dimensions are
infinite: claim89 would otherwise identify the left DB with K, although
soc(_B DB) meets vertex 1 and soc(_B K) does not. Without that extra
hypothesis no opposite-side conclusion is asserted.

Scalar extension carries perfect modules to perfect modules, preserves
(1), and leaves this split base unchanged. It suffices to prove the
necessary condition over an algebraically closed field.

The only classification input is the standard Kronecker normal form:
indecomposables have vectors (m+1,m), (m,m+1), or (d,d); the first two
are unique at their vector. We use Csaba Szanto and Istvan Szollosi,
[Preinjective subfactors of preinjective Kronecker modules, arXiv:1309.4710v1](https://arxiv.org/abs/1309.4710v1),
Section 2, local source
references/items/arxiv/1309.4710v1/source/arxiv-source.tex,
lines 277--365. The field convention is at line 104. Only the displayed
algebraically closed classification is needed after scalar extension.
For a preprojective P_m the two inclusion matrices also give End(P_m)=k
directly: their intertwining equations force the matrix on k^m to be scalar.

## 2. Negative cell degrees force the common ratio

Use the finite minimal-cell models and two-row filtration of claim124.
The rows are B and K, and the only possible later differential goes from
B to K two cell degrees later. Set

    U=e_0K, V=e_1K, u=dim U, v=dim V>0.

In view of bK=0, U is precisely the left socle. The two maps
A_i:V->U have zero common kernel by (1). A hypothetical right model of
DE has highest cell degree one, with u copies of e_0E there.

If g<0 is its lowest cell degree, those cells are all e_1E: an e_0E
cell would retain a negative socle cycle. Let p>0 count those e_1E
cells and q count the e_0E cells in degree g+1. The K-row map is

    A_0 tensor X + A_1 tensor Y : V^p -> U^q.                     (3)

It is injective because otherwise H^(g-1) is nonzero. It is also
surjective: U is left socle, so its cokernel is closed in total degree
g, and no second differential can enter it from below the lowest cell.
Thus (3) is an isomorphism. Since v>0 and p>0, also q>0.

Choose a left Kronecker decomposition of K. Both A_i are block diagonal
for this decomposition, so (3) restricts to an isomorphism on each
summand. Its two vector-space dimensions give (2). This argument never
requires the right action to preserve the chosen individual summands.

It remains to exclude a model having no negative cell degrees. This is
the extra step needed to obtain the stated necessary condition.

## 3. The two-degree possibility cannot occur

Suppose every cell has degree zero or one. A degree-zero e_0E cell
would give H^(-1), so the model has exactly

    (e_1E)^h in degree zero, (e_0E)^u in degree one.

Write its B-row map as a_0X+a_1Y, with X,Y:k^h->k^u. The right
projective vectors of B are (2,2) and (1,1), and the right vector of
DK is (u,v). At vertex 0 only a_0b survives, while at vertex 1 the
two arrow images are independent. Therefore

    rank X=u, rank [X;Y]=2u-v.                                  (4)

The K-row map F:V^h->U^u must be injective. A common kernel vector of
X,Y, tensored with a nonzero element of V, would lie in ker F. Hence
[X;Y] is injective and

    h=2u-v, delta=u-v>=0.

The B-row kernel is S_0^delta. With T=coker F, the actual cohomology
filtration gives the exact sequence of RIGHT B-modules

    0 -> T -> DB -> S_0^delta -> 0.                             (5)

In particular it is T that embeds in DB; the B-row kernel is a quotient.
Since dim T=u^2-v(2u-v)=delta^2 and dim B=6, (5) yields

    delta^2+delta=6, hence delta=2, h=u+2.                    (6)

On an indecomposable left summand of dimensions (u_i,v_i), injectivity
of F implies v_i(u+2)<=u_i u. No regular or preinjective summand can
satisfy this. Thus K is left-preprojective. Each such indecomposable
has u_i-v_i=1, and (6) says there are exactly two summands:

    _B K=P_m direct_sum P_n.

The right vector of DB is (4,2), so (5) gives dim T=(2,2). Neither
K e_0 nor K e_1 can vanish. Each is a nonzero direct summand of the
left module K, so by Krull--Schmidt each contains exactly one of P_m,P_n.
Assign P_m to K e_0 and P_n to K e_1. The right dimensions of coker F
are then

    dim T=(u-2m,u-2n)=(n-m+2,m-n+2).

Equality with (2,2) forces m=n. Since End(P_m)=k, the entire bimodule
now has the form P_m tensor N, where N is a right B-module of vector
(1,1). The map F factors as a linear map tensor 1_N. Its cokernel T
has dimension four and is therefore N direct_sum N.

Every nonzero finite module N has a simple in its socle. Thus N^2 has
some simple with socle multiplicity at least two. But the right socle
of DB has each simple exactly once, contradicting the injection in (5).
This excludes the two-degree case. The hypothesis v>0 also rules out
the otherwise degenerate case m=n=0.

Sections 2 and 3 prove the theorem. No bound on cell length, primitive
lifts, right reverse rank, or characteristic was imposed.

## 4. Canonical implications

Mixing distinct left Kronecker slopes cannot supply the normalized finite
left regular side under (1). For that orientation, the unclassified
zero-left-b branch reduces to a single nonregular Kronecker type or to
regular left coefficients, with the existing theorems then applied at
their actual scope. Mixed slopes with nonsincere RIGHT socle have not
been excluded as opposite-orientation counterexamples by this note.

The argument is theoretical. No data/ files were produced.
