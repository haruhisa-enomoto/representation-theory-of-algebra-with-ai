# The one-degree double cannot repair the three-vertex base

Date: 2026-10-07T10:29:26+09:00
Agent: /root
Status: proved/agent

Every ordinary line simulator of a strict one-degree selection complex
over the same three-vertex B has both regular injective dimensions
infinite. Together with the preceding support argument, this excludes
every positive odd gap between the two equal selection cohomology modules.
The new argument uses the actual one-sided evaluation criterion only to
obtain annihilation of specified injectives.

Keep the source B, H, and M(Y) of the
[shorter-double construction](2026-10-07-101509-three-degree-obstruction-and-one-degree-selection.md).
Put E_i=e_iB and I_i=DE_i. All algebra tensors below are derived except
when computing with a displayed right-projective complex. The source has
r=dim_k(e_1 B e_0)>=2, no linear relations, and distinguished arrows
s:0->1 and s':1->2 acting as identities on M(Y).

Let P be any bounded B-bimodule complex, termwise projective on the
right, such that Phi=P tensor_B - satisfies

```text
H^q(Phi(M(Y))) = M(H(Y)) for q=-1,0, and zero otherwise.          (1)
```

No splitting of this complex is assumed. For every m>=1 there is Y_m
with H^m(Y_m)=0 and H^j(Y_m)!=0 for j<m.

## The lowest cohomology and a rank-one quotient lemma

The truncation-triangle induction used in the previous note also gives
the lowest cohomology:

```text
Phi^j(M(Y)) lies in D^[-j,0],
H^(-j)(Phi^j(M(Y))) = H^0(Phi^j(M(Y))) = M(H^j(Y)).              (2)
```

Indeed the induction triangle has outer objects Z[1] and Z, with
Z=Phi^(j-1)(M(H(Y))) in degrees [-(j-1),0]. The long exact sequence
identifies both extreme cohomology groups of the middle object with
the respective extreme groups of Z. The same induction proves
Phi^j(M(Y))=0 iff H^j(Y)=0. In particular Phi has unbounded finite
termination depths and is not nilpotent.

We need an elementary constraint on such an endofunctor of D^b(B-mod).
No power Phi^N can kill two distinct I_i. For if it did, it would kill
their thick closure. The injectives in the order (I_2,I_1,I_0) form a
full exceptional collection. The quotient by two of them is equivalent
to D^b(k): move the remaining member to the end by successive right
mutations, leaving the two deleted members unchanged. Evaluation triangles
for each exceptional pair preserve exceptionality and the generated
subcategory, so the remaining mutated object generates the quotient.
The deleted subcategory is admissible, since the two-member collection
has a finite-dimensional hereditary endomorphism algebra.

Consequently there are an exact functor pi:D^b(B-mod)->D^b(k) and an
object V such that

```text
Phi^N(M) = V tensor_k pi(M).
Phi^(tN)(M) = V tensor_k pi(V)^(tensor(t-1)) tensor_k pi(M).      (3)
```

If V=0 or pi(V)=0, then Phi^(2N)=0. Otherwise the Kunneth formula
over a field shows that a nonzero Phi^N(M) never terminates along the
subsequence tN. Thus every terminating orbit would end by 2N, contrary
to the Y_m family. This proves the constraint.

## Finite right injective dimension leaves one higher projective type

Choose a support interval [a,b] for P, with a<=0<=b, and form its
ordinary line simulator R. Suppose id(R_R)<infinity. By the
[line evaluation criterion](2026-10-07-095017-line-simulator-evaluation-cone.md),
some power of Phi kills D(P^n) for every n>a. Thus it kills I_i whenever
E_i occurs in any such term. The preceding constraint shows that all
terms above a use at most one right projective type E_i.

There must be at least one such type. Otherwise P is a stalk, and
P tensor_B M(Y_1)=0 would force P=0: every E_i tensors with the sincere
M(Y_1) to the same nonzero vector space Y_1. This contradicts (1) for Y_2.

Fix the unique higher type E_i. Since End(E_i)=k, the tail of P has
the bimodule form V^n tensor_k E_i, with V^n a left B-module and
differentials induced by maps of the V^n. Its tensor with M(Y_1) is
acyclic. In degrees n>=a+2 this implies that the tail V-complex is
acyclic, because tensor with the nonzero vector space Y_1 is faithful.
Truncating the acyclic tail therefore gives a quasi-isomorphic
right-projective bimodule complex

```text
P' = [ L -> V tensor_k E_i ]                       in degrees a,a+1.  (4)
```

Here L=P^a and V=ker(V^(a+1)->V^(a+2)). Formula (1) for Y_2 has
nonzero cohomology in both degrees -1 and 0, so a=-1. Hence Phi,
on every module, has cohomology in [-1,0], and Phi^N has cohomology
in [-N,0]. The replacement (4) is used only to study Phi; we do not
assert that replacing P preserves the ordinary simulator's dimensions.

The assumed finite dimension has also given Phi^N(I_i)=0 for some
N>=1. Each of the three possibilities for i leads to a contradiction.

## Higher type 0

There are no right-module maps E_j->E_0 for j>0. Since (4) tensors
with M(Y_1) to an isomorphism, L cannot have such a summand. Thus
L=U tensor_k E_0, and its differential is f tensor id_(E_0).
The map f tensor id_(Y_1) is an isomorphism, so f itself is an
isomorphism. Then P'=0 in the derived category, a contradiction.

## Higher type 1

Similarly, L has no E_2 summand. Its E_1-isotypic summand is a
B-sub-bimodule: a right-linear endomorphism of L cannot send E_1
to E_0. Write it U_1 tensor_k E_1. Its map to V tensor_k E_1
is injective, since tensoring with M(Y_1) gives an isomorphism of
the full two-term complex. Quotient out the contractible subcomplex
given by this summand and its image. We obtain a bimodule complex

```text
[ U tensor_k E_0 -> V' tensor_k E_1 ].                          (5)
```

The tensor with M(Y_1) gives U^d isomorphic to (V')^d as left
B-modules, where d=dim_k Y_1>0. Krull--Schmidt cancellation gives
U isomorphic to V'. Choose that identification. For a basis
c_1,...,c_r of the arrows from 0 to 1, the differential in (5) is

```text
sum_(t=1)^r f_t tensor c_t,                f_t in End_B(U).
```

Its invertible evaluation on M(Y_1) is a d-by-d matrix over End_B(U)
whose entries are k-linear combinations of the f_t. Multiplying by
its inverse and taking a diagonal entry gives sum_t f_t g_t=1 for
some g_t in End_B(U). Thus the row (f_1,...,f_r):U^r->U is split
surjective, with kernel U^(r-1) by Krull--Schmidt cancellation.

The injective I_1 has dimensions r,1,0 at vertices 0,1,2; its arrow
maps are the coordinate functionals. Therefore

```text
Phi(I_1) = U^(r-1)[1].
```

Since r>=2, Phi^N(I_1)=0 implies Phi^(N-1)(U)=0. But (5) puts
Phi(M) in thick(U) for every bounded M. Hence Phi^N=0, again a
contradiction.

## Higher type 2

Every M(Y) embeds in I_2^(dim_k Y). Its socle is supported at
vertex 2: the identity arrows s,s' ensure that any nonzero submodule
at an earlier vertex reaches vertex 2. Equivalently, the coinduction
unit M(Y)->I_2 tensor_k e_2M(Y) is injective. Write its cokernel C_Y.

Apply Phi^N to this short exact sequence, using Phi^N(I_2)=0.
It gives

```text
Phi^N(M(Y)) = Phi^N(C_Y)[-1].
```

By (4), Phi^N(C_Y) has cohomology in [-N,0]. The displayed shift
therefore forces H^(-N)(Phi^N(M(Y)))=0 for every Y. Taking
Y=Y_(N+1) contradicts (2), whose lowest cohomology is the nonzero
M(H^N(Y_(N+1))). This excludes the final possibility.

Thus id(R_R)=infinity in every case. The exact terminating depths
give unbounded finite left projective dimensions by the ordinary
simulation and bar argument, so id(_R R)=infinity as well.

## All odd gaps, and a constraint on enlarging the base

For an odd gap t>=3, the preceding support-width argument applies
without change: a block supported in three consecutive degrees cannot
meet both -t and 0. The extreme-cohomology induction uses Z[t] and Z
and still gives exact selection depths. Hence both regular dimensions
are infinite for every positive odd gap, whether or not a split
formula is part of the initial data. For a positive even gap, such a
selection complex cannot exist: tensor Euler characteristic is a fixed
integer times dim Y, vanishes on Y_1, and would be
2 dim M(H(Y_2))>0 on Y_2.

There is also a useful bound for a larger directed base with n vertices,
provided the test modules have dimension vectors dim(Y) times one fixed
sincere vector. If only two projective types occur above the initial
degree, the same minimal-complex argument still gives blocks of support
width at most two. A gap of three therefore requires at least three
higher projective types. Finite right injective dimension kills the
corresponding injectives after a common tensor power. Killing n-1
injectives leaves a rank-one exceptional quotient and contradicts
unbounded finite termination depths by (3). Thus at least two injective
types must remain, and a three-degree construction of this form needs
at least five vertices. Merely adding one vertex to this directed base
cannot repair the original three-degree strategy.

## Canonical implications

The one-degree modification remains a valid selection construction, but
its line simulator cannot refute Gorenstein symmetry over the same
three-vertex base, even after changing the strict representative. All
positive odd gaps are excluded there. A next line-simulation attack must
change the directed base substantially: the three-degree version needs
at least five vertices, while the one-degree version must leave this
three-vertex setting. Other ordinary realizations remain possible.
The campaign target itself is unresolved and active.
