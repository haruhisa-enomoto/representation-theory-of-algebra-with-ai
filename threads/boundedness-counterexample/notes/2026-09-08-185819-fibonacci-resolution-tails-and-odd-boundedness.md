# Universal resolution tails and Boundedness for odd Fibonacci algebras

Date: 2026-09-08T18:58:19+09:00
Agent: codex /root/boundedness_construction; independently audited by /root and /root/gsc_n2
Status: proved/agent

## Presentation and scope

Let k be any field and n>=3. Let A=F_n have vertices 0,1 and arrows
r_i, 1<=i<=n, from 0 to 1 for odd i and from 1 to 0 for even i.
Products are written in traversal order. The defining relations are

```text
r_i r_j=0 whenever i>j and i-j is odd.
```

Thus a basis consists of the two vertex idempotents and all composable
paths with strictly increasing arrow indices. Write P_i=e_iA, use right
modules, and set a=r_1 and K=P_0/aP_1. All modules below are finite.

The main conclusions are:

1. For every N of projective dimension d>=2 and every Y, there is an
   integer u>0 such that
   Ext^d_A(N,Y) is isomorphic to coker(a:Y_0 -> Y_1)^u.
2. A self-orthogonal U with pd U>=2 has a surjective. A self-orthogonal U
   with id U>=2 has r_n injective.
3. If n is odd, every self-orthogonal U has pd U<=1 or id U<=1.
   Consequently every basic self-orthogonal module has at most two
   indecomposable summands.

Conclusion 3 proves Boundedness for this infinite family over every field.
It does not resolve Boundedness for arbitrary algebras, nor for even F_n.
There is no novelty assertion here.

The algebra identification and gldim(F_n)=n are recorded in the existing
note `threads/boundedness-counterexample/notes/2026-09-05-122957-fibonacci-algebras-have-no-self-orthogonal-pd2-modules.md`.
Its literature source is Liu--Yang, *Stratifications of algebras with two
simple modules*, arXiv:1310.3480v1, local TeX lines 523--540 and 604--608.
The proof of the resolution-tail statement below is independent of that
source and strengthens the tail calculation in the existing pd-two note.

## 1. Path facts

The longest paths in P_0 and P_1 are respectively r_1...r_n and
z=r_2...r_n. Therefore

```text
LL(P_0)=n+1,  LL(P_1)=n,
LL(rad Q)<=n for every projective Q.
```

Left multiplication by a defines an injective right-module map

```text
P_1 --a--> P_0.
```

Indeed every nontrivial path in P_1 starts with an even index >=2, so
prefixing it by r_1 gives a distinct surviving path; e_1 maps to r_1.
Thus K has the minimal projective presentation

```text
0 -> P_1 --a--> P_0 -> K -> 0.                 (1)
```

Two elementary facts about maps between projectives will be used.

(a) Every radical map P_0 -> Q to any projective Q annihilates aP_1.
The image of e_0 is a linear combination of nontrivial paths ending at
vertex 0. Their last arrows have even index at least 2. Appending r_1
therefore gives zero. This applies to either type of target projective;
no assumption on the top of any module is involved.

(b) Every radical map P_1 -> P_1 kills z. Every map P_1 -> P_0 sends
kz into kaz. For the first assertion, a nontrivial path starting and
ending at 1 has final arrow of odd index >=3, which cannot be followed
by r_2. For the second, the only path from 0 to 1 which can be followed
by r_2 is r_1. Here az=r_1...r_n is nonzero.

## 2. Universal terminal syzygy

Let pd N=d>=2. The last three terms of a minimal projective resolution
have the form

```text
0 -> Q_d --delta--> Q_(d-1) --epsilon--> Q_(d-2).
```

All differentials are radical. Since Q_d embeds in rad Q_(d-1), the
Loewy-length inequality excludes P_0 summands in Q_d. Consequently

```text
Q_d=P_1^s,  s>0;       Q_(d-1)=P_0^u direct-sum P_1^v.
```

By fact (a), the specified submodule (aP_1)^u of the P_0^u summand lies
in ker epsilon=im delta. Since aP_1 is isomorphic to P_1, comparison of
vector-space dimensions gives u<=s.

Now restrict delta to the direct sum of the s lines kz, one in each
source P_1. By fact (b), its image is contained in the direct sum of
the u lines kaz in P_0^u, and has zero P_1^v component. Injectivity of
delta gives s<=u. Hence s=u>0. The already established inclusion
(aP_1)^u inside im delta is an equality, since both modules have
dimension u dim_k P_1. Taking the quotient yields

```text
Omega^(d-1) N = Q_(d-1)/im delta
             is isomorphic to K^u direct-sum P_1^v,
u>0.                                                    (2)
```

This proof does not require top N to be supported at vertex 0. In
particular it applies to arbitrary higher projective dimension, without
assuming the pd-two result generalizes.

Dimension shifting and (1) now give, for every Y,

```text
Ext^d_A(N,Y) is isomorphic to Ext^1_A(K,Y)^u
            is isomorphic to coker(a:Y_0 -> Y_1)^u.      (3)
```

The second identification uses Hom_A(P_i,Y)=Y_i. Precomposition with
left multiplication by a is right multiplication by a on Y. Equation
(3), with u>0, proves the first gate:

```text
pd N=d>=2 and Ext^d_A(N,Y)=0  =>  a:Y_0 -> Y_1 is onto.  (4)
```

## 3. Opposite algebra and the dual gate

In A^op reverse each arrow and give r_i^op the new index n+1-i. If n
is even, retain the vertex names. If n is odd, interchange 0 and 1.
This is an isomorphism from A^op to the same displayed F_n.

To check directions: for even n the new index has parity opposite to i,
matching the reversed arrow. For odd n it has the same parity as i;
the additional vertex interchange restores the displayed direction.

To check relations: r_i r_j=0, with i>j and odd i-j, becomes
r_j^op r_i^op=0. Its new indices n+1-j and n+1-i are again in strictly
descending order, with odd difference. This gives exactly the original
set of monomial relations and is invertible. In particular original
r_n^op becomes the first arrow of the identified copy.

For the k-dual DU, one has pd_(A^op) DU=id_A U and
Ext^d_(A^op)(DU,DU) is isomorphic to Ext^d_A(U,U). Applying (4) to DU
therefore says that dual action D(U r_n) is surjective. Finite
dimensionality makes this equivalent to injectivity of U r_n. Thus

```text
id U>=2 and U self-orthogonal  =>  r_n acts injectively. (5)
```

## 4. Odd Fibonacci algebras

Suppose n is odd and U is nonzero and self-orthogonal. If both pd U>=2
and id U>=2, equations (4)--(5) say

```text
r_1:U_0 -> U_1 is onto,
r_n:U_0 -> U_1 is one-to-one.
```

Hence dim U_0=dim U_1=t>0 and both maps are isomorphisms. Every even
arrow r_i:U_1 -> U_0 has r_i r_1=0. Since r_1 is injective, every such
r_i is zero on U.

Consequently U is the inflation of a representation of the ordinary
m-arrow Kronecker algebra H, with m=(n+1)/2>=2, consisting of the odd
arrows from 0 to 1. Its dimension vector is (t,t). The hereditary Euler
identity gives

```text
dim_k End_H(U) - dim_k Ext^1_H(U,U) = (2-m)t^2 <=0.
```

Since U is nonzero its identity is nonzero, so Ext^1_H(U,U) is nonzero.
Inflation along A -> H gives an injective map on first Yoneda extension
groups: an extension of H-modules which splits as A-modules also
splits as H-modules, since an A-linear map between H-modules is
H-linear. It follows that Ext^1_A(U,U) is nonzero, a contradiction.

We have proved

```text
n odd, U self-orthogonal  =>  pd U<=1 or id U<=1.         (6)
```

This assertion applies to the entire U, not only to its individual
indecomposable summands. In the first case U is a partial classical
tilting module and admits a Bongartz tilting completion. In the second
case dual Bongartz completion makes it a summand of a classical
cotilting module. Either completion has precisely two nonisomorphic
indecomposable summands over this two-simple algebra. Therefore

```text
n odd, U basic and self-orthogonal  =>  |U|<=2.          (7)
```

No algebraic-closure assumption is needed in the path argument, Euler
identity, inflation argument, or the tilting/cotilting bound.

## 5. Projective and injective boundary checks

The hypotheses pd>=2 and id>=2 are essential to the corresponding
gates. The gates do not assert that every self-orthogonal module has a
surjective or r_n injective.

For P_0, right multiplication by a kills every positive-length path
ending at 0 and maps e_0 to a. Its rank is exactly 1, whereas P_0 e_1
contains the three independent paths r_1, r_3, r_1 r_2 r_3. Thus a is
not onto P_0 e_1. For P_1 its rank is 0, whereas P_1 e_1 contains e_1.
These projective modules are self-orthogonal but lie outside pd>=2,
exactly as required. Conversely, multiplication by r_n is injective
on the appropriate source component of every P_i: every basis path
ending at the source of r_n has final index strictly less than n and
appends r_n to a distinct surviving basis path.

For every injective I, (1) gives Ext^1_A(K,I)=0, so a:I_0 -> I_1 is
surjective. This includes injectives of high projective dimension and
checks the boundary stressed in the investigation. Under the explicit
opposite-algebra identification, duals of projectives are injectives;
the failure of surjectivity of the first arrow on projectives therefore
also shows that r_n need not be injective on injectives. These lie
outside id>=2.

The conclusion (6) does not claim that the first gate alone forces
injective dimension <=1. It uses self-orthogonality, the second gate,
and the coincidence of the two extreme-arrow directions when n is odd.

## 6. Limit of the argument for even n

When n is even, r_1 is onto U_1 and r_n is injective into U_0, but the
arrows have opposite directions. Their relation r_n r_1=0 only gives
im r_n inside ker r_1 and dim U_0>=2 dim U_1. It does not make either
map invertible or kill the other return arrows. Thus (2)--(5) apply to
all F_n, whereas (6)--(7) have so far been established only for odd n.


## Canonical implications

Claim 64 now includes the universal last-Ext formula for all F_n and
Boundedness for odd n. Its earlier projective-dimension-two obstruction
remains useful for even n. This proof does not settle even F_n or the
classical conjecture; finite diagnostic searches are not dependencies.
