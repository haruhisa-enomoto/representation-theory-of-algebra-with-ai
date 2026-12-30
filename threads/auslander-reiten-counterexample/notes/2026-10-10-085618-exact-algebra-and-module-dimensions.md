# Exact dimensions of the rational ARC and Nakayama transfers

Date: 2026-10-10T08:56:18+09:00
Agent: /root
Status: proved/agent; inherited all-degree arguments, with finite checks recorded separately; not independently audited or owner-checked

## Scope and results

The owner stopped the minimization campaign, then requested the exact algebra
and module dimensions of the best recorded constructions. This is a bounded
calculation of the existing transfers, not a renewed search for smaller ARC
algebras. All dimensions below are over Q. Modules are left modules unless
explicitly stated otherwise. These are exact sizes of specified constructions,
not lower bounds on arbitrary counterexamples.

Let Lambda be the [7708-dimensional algebra](2026-10-09-222659-arc-7708-compatible-quotients.md)
and Z its displayed 110-dimensional Gorenstein-projective ARC witness. Write
D for Q-linear duality. Define

    G=Lambda direct-sum Z,       H=End_Lambda(G)^op,
    A=Lambda trivial-extension D Lambda,
    M=A tensor_Lambda Z,         Gamma=End_A(A direct-sum M)^op.

The exact results are:

| Counterexample | Algebra dimension | Witness module | Module dimension | Simple types |
|---|---:|---|---:|---:|
| ARC / GPC | 7708 | Z | 110 | 8 |
| Unrestricted Boundedness and maximal self-orthogonality | 7708 | G | 7818 | 8 |
| Wakamatsu tilting, including projective-module restriction | 8917 | G as a right H-module | 7818 | 9 |
| Strong / Generalized Nakayama | 8917 | omitted simple S | 1 | 9 |
| Self-orthogonal tau-tilting | 8921 | U | 8920 | 11 |
| Symmetric Tachikawa II | 15416 | M | 1196 | 8 |
| Wakamatsu tilting over an Iwanaga--Gorenstein algebra | 15416 | A direct-sum M | 16612 | 8 |
| Tachikawa I; ordinary Nakayama; Auslander--Gorenstein | 17834 | D Gamma for the Tachikawa I formulation | 17834 | 9 |
| Idempotent Nakayama, full-complement context | 33237 | K/KeK | 1 | 9, nonbasic |

The last row uses K=End_Lambda(Lambda direct-sum G)^op, with e selecting
the first Lambda. It has repeated projective summands; its basic Morita
representative is H, but the specified idempotent context uses K.
Yamagata also fails for Gamma: infinite dominant dimension violates every
finite bound for a nonselfinjective algebra. If the formulation requires an
indecomposable algebra, Gamma is connected, as explained below.

The previous 35212 and 71193 values were upper bounds for older transfers.
They are replaced here by exact dimensions of transfers from Lambda.
Full final action matrices are still unmaterialized; the exact dimensions
follow from the small corner data and complete-resolution identities.
The [finite-check manifest](../../../results/auslander-reiten-counterexample/exact-transfer-dimensions.md)
specifies the native QPA scope, inputs, output, and verification command.

## 1. The corner and the cone witness

Use the vertex order (0,1,m,p). The diagonal algebra R is weakly symmetric
of dimension 190, with Cartan matrix

    C=[[20,12,16,6],
       [12,20,16,2],
       [16,16,24,8],
       [ 6, 2, 8,6]].

Put X=S_p, I=R e_p, Q=I/X, and J=h A_5 e_q, using the five-vertex
algebra A_5 and corner h of the construction. Thus dim I=22,

    dimvec Q=(6,2,8,5),
    dimvec J=(2,6,8,2),       soc J=S_m.

The connecting bimodule F of Lambda has corner matrix

    B=[[436,412, 672,276],
       [412,340, 608,284],
       [672,608,1024,432],
       [276,284, 432,160]].

The [left-splitting calculation](2026-10-10-021734-all-compatible-boundaries-and-left-splitting.md),
Section 4, gives

    F e_j = direct-sum_i (R e_i)^(a_ij) direct-sum J^(b_j),

    (a_ij)=[[ 2, 2, 2, 0],
            [ 2, 2, 2, 2],
            [14,10,24,12],
            [20,28,32, 8]],       b=(14,10,16,6).

This is a left-module decomposition, not left projectivity of F. Retaining
the J summands is essential for the Hom calculation below.

Write V=F tensor_R X. The quotient leaves this module and the cone witness
unchanged, since the removed bimodule has zero tensor with X. The original
corner calculation gives

    dimvec V=(20,28,32,8),       dim V=88,
    N=(V direct-sum I)/im(v,-j),
    Z=(X,N,i),
    dimvec N=(26,30,40,13),     dim N=109.

Here j:X->I is the socle inclusion, v:X->V represents the nonzero stable
class, and i:V->N is injective with cokernel Q.

The module V has no R-projective summand. Before taking the corner, it is
the simple tensor column of a side-projective bimodule with no projective
bimodule summand. Such a column is projective-free: a projective summand
lifts to the corresponding idempotent column; right projectivity identifies
the simple tensor column with right multiplication by the primitive socle.
A nonzero left socle action would then give a map from an external product
of primitive projectives nonzero on its essential bimodule socle, splitting
off a projective bimodule. This is the left-right version of the argument
in [the quotient socle-row note](2026-10-10-071749-quotient-socle-row-and-product-obstructions.md),
Section 3. Restriction to h preserves projective-freeness, and the subsequent
quotient does not change V.

## 2. No projective summands need to be removed from Z

A projective summand of Z cannot have a nonzero upper component: that would
give a nonzero projective summand of the simple nonprojective R-module X.
Every remaining possible summand is (0,P), with P R-projective. Its split
projection from Z must vanish on V and therefore induces a split surjection
Q->P. But Q has dimension 21, whereas every nonzero R-projective has
dimension at least 22. Thus Z is projective-free.

The inherited complete-resolution result gives

    completeExt_Lambda^a(Z,Z)=Q for a=-1,0, and 0 otherwise.       (1)

In particular stableEnd(Z)=Q. Since Z is projective-free, it is
indecomposable with endomorphism residue field Q. Its dimension 110 is
therefore the exact indecomposable witness dimension, not merely the size
before deleting projective summands.

To compute its ordinary endomorphisms, the upper component of any
endomorphism is a scalar. Subtract that scalar identity; the lower component
then vanishes on V. Consequently

    End_Lambda(Z)=Q direct-sum Hom_R(Q,N) as vector spaces.

Let z_p generate soc(R e_p). A map I->N is specified by an element of e_p N
and factors through Q precisely when z_p annihilates that element. Since
V is projective-free, soc R annihilates V. On the generator of the I part
of N, multiplication by z_p gives the nonzero element v(X). Thus z_p has
rank exactly one on e_p N. Since dim e_p N=13,

    dim Hom_R(Q,N)=12,       dim End_Lambda(Z)=13.               (2)

## 3. Exact regular Hom and induced-module dimensions

For each primitive projective R e_i, injectivity and the socle sequence
0->X->I->Q->0 give

    dim Hom_R(Q,R e_i)=(6,2,8,5)_i.

Also Hom_R(X,J)=0 because soc J=S_m, so

    Hom_R(Q,J)=Hom_R(I,J),       dim Hom_R(Q,J)=2.

These observations also give Ext_R^1(Q,F e_j)=0 for every j: the
projective summands are injective, and Hom_R(X,J)=0 makes the connecting
map onto Ext_R^1(Q,J) have zero source. Combining with the decomposition
of F gives

    dim Hom_R(Q,F e_j)=(256,256,400,152)_j.                      (3)

The indecomposable Lambda-projectives are (R e_j,F e_j,id) at the upper
level and (0,R e_j) at the lower level. A map from Z to an upper projective
is a pair (a,b) with b i=F a. Every a:X->R e_j extends in this sense
because Ext_R^1(Q,F e_j)=0; the kernel is Hom_R(Q,F e_j). Maps to a lower
projective are exactly Hom_R(Q,R e_j). Hence

    dim Hom_Lambda(Z,upper projectives)=(256,256,400,153),
    dim Hom_Lambda(Z,lower projectives)=(6,2,8,5),
    dim Hom_Lambda(Z,Lambda)=1086.                             (4)

Finite-dimensional tensor-dual adjunction identifies

    nu Z=D Lambda tensor_Lambda Z = D Hom_Lambda(Z,Lambda).

Thus dim nu Z=1086. Since A=Lambda direct-sum D Lambda as a bimodule,

    dim M=dim Z+dim nu Z=110+1086=1196.                         (5)

In the two levels, M has dimension vectors (256,256,400,154) and
(32,32,48,18). The earlier transfer proves its positive self-Ext vanishing.
It is indecomposable: the surjection End_A(M)->End_Lambda(Z) induced by
A->Lambda has square-zero kernel and is split by induction. It is
nonprojective, since a projective M would yield a projective Z after
tensoring along A->Lambda.

## 4. The remaining endomorphism dimension from the complete resolution

For any finite Gorenstein-projective module Z over a finite-dimensional
algebra Lambda, write Z*=Hom_Lambda(Z,Lambda). A complete projective
resolution, indexed so that Z=coker(P_1->P_0), gives an exact sequence

    0 -> completeExt^(-1)(Z,Z) -> Z* tensor_Lambda Z
      -> End_Lambda(Z) -> stableEnd_Lambda(Z) -> 0.              (6)

Indeed Z injects into P_(-1), and total dual exactness gives the
presentation P_(-2)*->P_(-1)*->Z*->0. Tensoring with Z identifies its
cokernel with the cokernel of Hom(P_(-2),Z)->Hom(P_(-1),Z).
Restriction to Z gives (6). Its kernel is degree-minus-one cohomology;
its image consists of maps factoring through projectives. For the latter
assertion, every map Z->P to a projective extends to P_(-1), because the
cokernel of Z->P_(-1) is Gorenstein-projective.

Tensor-dual adjunction gives

    Hom_Lambda(Z,nu Z)=D(Z* tensor_Lambda Z).

Equations (1), (2), and (6) yield

    dim Hom_Lambda(Z,nu Z)=13-1+1=13.

Induction-restriction adjunction now determines the last previously
bounded term exactly:

    dim End_A(M)=dim End_Lambda(Z)+dim Hom_Lambda(Z,nu Z)=26.    (7)

This uses the proved all-degree calculation, not a finite Ext-vanishing
window or a guess at a matrix rank.

## 5. Algebra sizes and named witnesses

The two endomorphism algebras therefore have dimensions

    dim H=7708+110+1086+13=8917,
    dim Gamma=15416+2*1196+26=17834.

Both are split basic with nine vertices. The regular projectives supply
eight types and the additional indecomposable nonprojective Z or M supplies
the ninth. The original diagonal quiver is connected, the connecting
bimodule is nonzero, and the additional vertex has nonzero maps from the
regular generator. Thus Lambda, A, H, and Gamma are connected.

The [recorded transfer arguments](2026-10-09-115730-counterexample-family-size-comparison.md),
Sections 2--5, apply to the new pair without requiring Lambda to be
Iwanaga--Gorenstein:

- G is a projective Wakamatsu tilting right H-module with eight summand
  types over the nine-simple algebra H. Its dimension is 7818. Opposite
  algebras give the standard-left convention with the same sizes.
- The omitted H-injective type has a one-dimensional simple socle S with
  Ext_H^i(S,H)=0 for every i>=0. This witnesses SNC and GNC on H.
- The [two-added-vertex transfer](../../homological-implications/notes/2026-09-16-185647-artin-base-strong-nakayama-tau-tilting-transfer.md)
  has algebra dimension dim H+dim S+3=8921 and self-orthogonal tau-tilting
  module U of dimension dim H+3=8920.
- A direct-sum M is Wakamatsu tilting but not tilting over the symmetric
  algebra A; its dimension is 16612. This supplies the Gorenstein-restricted
  Wakamatsu example without asserting that Lambda itself is Gorenstein.
- Gamma is nonselfinjective of infinite dominant dimension and satisfies
  Ext_Gamma^(>0)(D Gamma,Gamma)=0. The dual regular module has dimension
  17834 and is nonprojective. Ordinary Nakayama and Auslander--Gorenstein
  are algebra assertions; D Gamma is the displayed Tachikawa I module,
  not an extra module required in their formulations.
- For the full-complement idempotent context,
  dim K=4*7708+2*(110+1086)+13=33237. Its quotient K/KeK is the stable
  endomorphism ring of Z, hence one-dimensional.

The dimension-10 seed still gives numerical generalized ARC and IGSO with
a one-dimensional simple. The separate little-FDC family is outside this
comparison. No global minimum is claimed for any row.

## Canonical implications

The original minimization campaign stays stopped. This bounded calculation
determines exact algebra and module sizes, replacing the old endomorphism
transfer bounds by 8917 and 17834. The ARC and symmetric algebra records
remain 7708 and 15416. Their displayed modules are now proved
indecomposable of exact dimensions 110 and 1196, respectively.
The all-degree claims and new arguments are proved/agent, not independently
audited or owner-checked. The finite certificate has only its listed scope.
