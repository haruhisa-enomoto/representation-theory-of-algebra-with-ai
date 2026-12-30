# Regular-summand replacements in the tensor seed

Date: 2026-10-10T05:25:08+09:00
Agent: /root
Status: proved/agent for the approximation formula; verified-computationally for the nine rational cases

Eight replacements for the regular summand in the 100-dimensional tensor
seed fail the required regular-duality condition in degree one. Two of the
resulting endomorphism algebras have dimension 87, but neither supplies a
replacement for the existing ARC construction. The rational ARC record
remains 7708. This is a finite obstruction, not a minimum theorem.

The [computation manifest](../../../results/auslander-reiten-counterexample/regular-seed-replacements.md)
gives the program, exact scope, native QPA version, and local output.
The formula below is a constructing-agent argument, not independently
audited or owner-checked. All modules here are right modules.

## 1. The finite family

Let R0 be the rational quantum exterior tensor product

    R0 = Q<x,y,z,w> /
        (x²,y²,z²,w², xy+2yx, zw+2wz,
         xz−zx, xw−wx, yz−zy, yw−wy).

This algebra has dimension sixteen. Put

    N1=R0/(x+y)R0,       N2=R0/(z+w)R0,
    N=R0/((x+y)R0+(z+w)R0).

Their dimensions are 8, 8, and 4. For a replacement M set

    G=M direct-sum N1 direct-sum N2 direct-sum N,
    B_M=End_(R0)(G),       S=S_N.

Endomorphisms multiply in row order: fg means apply f and then g. Thus
the four indecomposable right projectives are Hom_(R0)(M_j,G), where
(M_0,M_1,M_2,M_3)=(M,N1,N2,N).

The original case M=R0 gives dim B_M=100. The replacements are the
kernel K of the sum of the two natural quotient maps N1⊕N2→N;
Omega N and Omega^(-1)N; and five quotients of R0. To define the latter,
put I=(x+y)(z+w)R0, which has dimension four. Use R0/rad I,
R0/soc I, and R0/I_lambda for lambda=0,1,infinity, where

    I_lambda=(x+y)(z+w)(y+lambda w)R0,
    I_infinity=(x+y)(z+w)wR0.

These three I_lambda have dimension two. The radical and socle in this
definition are those of the right R0-module I.

The summands are indecomposable. All displayed quotients have simple top,
and K is the cyclic module R0/I via the map r↦(r,−r). The algebra R0 is
Frobenius (use the coefficient of the top monomial), so the minimal syzygy
and cosyzygy of the nonprojective indecomposable N remain indecomposable.
N1 and N2 are nonisomorphic: restriction to the first quantum exterior
factor is projective for N2 and nonprojective for N1. All other distinctions
follow from the dimensions. Hence the four-summand generators are basic.

## 2. Computing regular Ext without presenting B_M

More generally let G=⊕ M_j be basic, with distinguished indecomposable N
among its summands. Choose a radical left add(G)-approximation

    f:N→G1.

This means that composition with f generates rad Hom_(R0)(N,G).
Suppose f is injective. Let q:G1→C be its cokernel map, and choose a
left add(G)-approximation g:C→G2. Both approximations may be nonminimal.
Let d:G1→G2 be q followed by g. Writing H(V)=Hom_(R0)(V,G),
one obtains a projective-resolution prefix

    H(G2) --H(d)→ H(G1) --H(f)→ H(N) → S_N → 0.

Indeed the kernel of H(f) consists exactly of maps that factor through q,
and the approximation g generates all maps from C into G. This proves
exactness at H(G1) and H(N); no injectivity at H(G2) is needed.

Applying Hom_(B_M)(−,H(M_j)) identifies the first three cochain terms with

    Hom_(R0)(M_j,N) → Hom_(R0)(M_j,G1) → Hom_(R0)(M_j,G2).

Since f is injective, the first map is injective. If T=ker d, then

    dim Ext^1_(B_M)(S_N,H(M_j))
      = dim Hom_(R0)(M_j,T) − dim Hom_(R0)(M_j,N).             (1)

The program uses QPA's radical right approximation and list right
approximation on dual modules, then dualizes. This computes f and g
through the native engine without constructing the larger endomorphism
presentation. Native kernels and Hom spaces evaluate (1). All nine f
are verified injective, and the saved maps satisfy f followed by d=0.

## 3. Exact results

The four entries in the last column use the projective order
(M,N1,N2,N).

| Replacement M | dim M | dim B_M | Ext^1(S_N,P_j), j=0,1,2,3 |
|---|---:|---:|---|
| R0 | 16 | 100 | (0,0,0,0) |
| K | 12 | 97 | (1,1,1,1) |
| Omega N | 12 | 87 | (2,1,1,1) |
| Omega^(-1) N | 12 | 87 | (5,5,5,5) |
| R0/rad I | 13 | 99 | (4,4,4,4) |
| R0/soc I | 15 | 100 | (5,5,5,5) |
| R0/I_0 | 14 | 99 | (2,2,2,2) |
| R0/I_1 | 14 | 99 | (2,2,2,2) |
| R0/I_infinity | 14 | 99 | (2,2,2,2) |

Every replacement therefore has positive Ext^1 to the regular module.
In particular none retains the original seed's regular duality concentrated
in degree four, and none of these distinguished simples is itself an ARC
witness. No conclusion is drawn about other modules over these algebras,
all values of lambda, or modified counterexample constructions.

The original case provides the expected zero first-Ext control. A separate
earlier scratch computation presented B_K itself with native QPA and
obtained the same four nonzero degree-one dimensions. The durable package
uses (1) and preserves its complete finite input maps.

## Canonical implications

The dimension-below-7708 goal remains active. The displayed regular-summand
replacements no longer have an unchecked regular-duality condition, and
formula (1) supplies a cheaper discriminator for future replacements.
There is no new ARC or Tachikawa dimension claim.
