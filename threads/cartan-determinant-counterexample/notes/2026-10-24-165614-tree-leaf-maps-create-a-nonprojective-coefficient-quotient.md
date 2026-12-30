# The inward tree leaves, their quotients, and the failure of projective lifting

Date: 2026-10-24T16:56:14+09:00
Agent: /root/field_reductions
Status: `proved/agent`, every field; not independently audited or
owner-checked. No computation is used.

The parent proposed the inward binary tree after the strict relative
construction was closed by the simple recurrence. The coefficient action
and its faithfulness are constructed by `/root/geometric_orientation` in
[`2026-10-24-165614-a-noncommuting-tree-action-absorbs-eight-terminal-relations.md`](2026-10-24-165614-a-noncommuting-tree-action-absorbs-eight-terminal-relations.md).
This note supplies its actual projective leaf maps, every radical-power
quotient, and the exact lifting obstruction. The Hom compiler and Cartan
calculation belong to `/root/graded_realization`.

## 1. Source and leaf maps

Take

```text
T=k<x,y>/(x,y)^3,
S=k<s,t>/(s,t)^4,
S -> T,  s|->x, t|->y.
```

Write I=(x,y) in T and J=(s,t) in S. Thus dim T=7, dim S=15,
and ker(S->T)=J^3. The ordinary algebra R is R_(T,z) from
[`2026-10-24-165614-independent-cocycle-returns-retain-the-source-simple-summands.md`](2026-10-24-165614-independent-cocycle-returns-retain-the-source-simple-summands.md),
where one may fix z=y. All conclusions below also hold for any fixed
z in T: the return value does not enter the displayed leaf maps.

Let X=rad P2 and let

```text
rho: U=(I tensor P0) direct_sum P1 -> X,
K=ker rho
```

be its minimal projective cover. Give U the strict left T action
constructed in the companion presentation note:

```text
a(i tensor p,v)=(a i tensor p+delta(a) tensor (a_arrow v),
                 epsilon(a)v).
```

Here a_arrow is the arrow 0->1, whereas a in this formula is an element
of T; delta(a)=a-epsilon(a). We keep that distinction in subsequent
formulas by using s,t for the coefficient generators.

The terminal simple submodule in this case is

```text
L=I^2 tensor span_k{ac,ad_a} <= I tensor P0 <= K.
```

It has basis w tensor ac and w tensor ad_a, for
w in {xx,xy,yx,yy}. It is S2^8. Indeed all these terminal paths
annihilate the radical of R, while rho sends them to wx or wy,
which vanish in T. They are exactly the terminal kernel from the
source calculation, since its dimension is dim T+1=8.

For each w and v=c,d_a define the actual right-R map

```text
beta_(w,v):P2 -> U,     e2 |-> w tensor av.
```

Its image is the corresponding simple line in L and its kernel is X.
Thus the eight maps have independent images and their sum has image L.

## 2. The tree and its radical powers

The buffer is

```text
F=direct_sum_{|w|<=2} P2_w,
U'=U direct_sum F,
I'=ker(rho,0)=K direct_sum F.
```

Words here use s,t, so F has seven projective summands. The coefficient
generators act on U through T. On P2_w with |w|<2 they map identically
to P2_(sw) and P2_(tw), respectively. On a word of length 2, the
resulting length-3 word uv s maps by beta_(bar u bar v,c), and uv t
maps by beta_(bar u bar v,d_a). Bars denote the corresponding x,y
letters. These are the leaf maps supplied above. The companion note
proves this is a faithful S action; length four vanishes because
I L=0.

For i=1,2 the exact radical-power images are

```text
J^i U' = I^i U direct_sum (direct_sum_{i<=|w|<=2} P2_w),
J^i I' = I^i K direct_sum (direct_sum_{i<=|w|<=2} P2_w).
                                                               (1)
```

At the final two powers they are

```text
J^3 U'=J^3 I'=L,       J^4 U'=J^4 I'=0.                         (2)
```

For (1), the buffer terms have exactly the indicated heights. Every
leaf output already belongs to I^2 U. More strongly L lies in I^2 K:
the source kernel vectors C*=c-x tensor aa' and
D*=d_a-y tensor aa' have quadratic translates

```text
w C*=w tensor ac,       w D*=w tensor ad_a   (w in I^2),
```

because wx=wy=0. Thus leaf outputs introduce no additional term into
either line of (1). Cubic words applied to the root buffer give all
eight independent leaf images, proving (2).

The original sequence 0->K->U->X->0 splits as left T-modules,
by the explicit section in the strict-presentation note. Therefore

```text
K intersection I^i U=I^i K.
```

Combining this with (1),(2) gives, for every i=1,2,3,4,

```text
I' intersection J^i U'=J^i I'.                                  (3)
```

Consequently tensoring the source by S/J^i yields an exact sequence

```text
0 -> I'/J^i I' -> U'/J^i U' -> X/J^i X -> 0.                    (4)
```

In particular all four image-defect modules
(I' intersection J^i U')/J^i I' vanish. The new operation does not
produce a Tor failure in (4). This is compatible with the old section
remaining S-linear: S acts through T on its image in U.

## 3. Actual right-R quotient modules

Put

```text
Y=P0/aP1,
Z0=P0/(k ac direct_sum k ad_a).
```

The map a:P1->P0 is monic, by the directed basis and the identity
coefficient transports. Thus Y has basis e0,b,ba'. The paths ac,ad_a
are independent simple socle elements, so there is an exact sequence

```text
0 -> S2^2 -> P0 -> Z0 -> 0.                                    (5)
```

As R-submodules of I tensor P0, the strict coefficient action gives

```text
I U = (I^2 tensor P0)+(span{x,y} tensor aP1),
I^2 U = I^2 tensor aP1.
```

Use the word basis I=span{x,y} direct_sum I^2. It follows from
(1),(2) that U_i=U'/J^i U' has the following actual R-decomposition:

```text
U1 = P1 direct_sum Y^2 direct_sum P2,
U2 = P1 direct_sum P0^2 direct_sum Y^4 direct_sum P2^3,
U3 = P1 direct_sum P0^2 direct_sum Z0^4 direct_sum P2^7,
U4 = P1 direct_sum P0^6 direct_sum P2^7.                         (6)
```

For U3, the four length-2 coefficient copies of P0 have precisely
their ac,ad_a socle lines removed. No other coordinate is identified.

Here dim R=74, dim P0=28, dim P1=25 and dim P2=21. Formula (6)
therefore gives

```text
(dim U1,dim U2,dim U3,dim U4)=(52,156,332,340).
```

The left-T decompositions from the strict-presentation construction
give dim K=173, dim IK=146, and dim I^2K=92. Thus the kernels
I_i=I'/J^i I' in (4) have dimensions

```text
(48,144,312,320),
```

while the four X quotients have dimensions (4,12,20,20). These
dimension equalities follow from actual decompositions and (4), not
from a guessed Hom formula.

For reference the first kernel has a particularly simple R-model.
Let M12 be the two-dimensional module supported on vertices 1,2,
with a' the identity and all other radical actions zero. The map
rho_1 on P1 is its usual quotient, and on each Y sends e0 to one
of the two S0 coordinates of X/IX. Therefore

```text
I_1 = J1 direct_sum S2^2 direct_sum M12^2 direct_sum P2.          (7)
```

This is a source-kernel decomposition only. Its effect on a later
Hom functor still requires that functor's actual approximation maps.

## 4. The projective lifting premise really fails

The quotient map U/L->X induced by rho does not lift through rho:U->X.
Suppose a right-R map theta:U/L->U satisfied rho theta=rho_bar.
Then id_U-theta pi has image in K and restricts to the identity on L.
The source construction supplies an R-retraction p:K->L. Consequently

```text
p(id_U-theta pi):U -> L
```

would retract the inclusion L->U. This would make the nonprojective
module L=S2^8 a summand of the projective U, a contradiction.

The same conclusion holds for the map
U3=(U/L) direct_sum F->X: a lift to U would restrict to the forbidden
lift on U/L. Since rho:U->X is epic, projectivity of U3 would force
such a lift. Thus U3 is not R-projective. In fact it has infinite
R-projective dimension: S2 has infinite projective dimension by the
source theorem, so (5) gives infinite projective dimension for Z0,
which is a summand in (6).

This establishes the intended new interaction. The cubic coefficient
kernel kills all eight old terminal simple lines, and its quotient
cannot be treated as an old R-projective source. It does not assert
that the resulting endomorphism algebra has negative determinant or
finite global dimension. Those remain separate obligations of the
actual relative construction.
