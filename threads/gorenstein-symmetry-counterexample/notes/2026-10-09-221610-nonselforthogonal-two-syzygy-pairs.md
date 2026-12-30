# Nonselforthogonal two-syzygy pairs over symmetric algebras

Date: 2026-10-09T22:16:10+09:00
Agent: /root/regular_ext_construction; /root (durable record)
Status: proved/agent, with exact finite QPA checks over F5 for the three
listed modules. No independent audit or owner check. This argument does
not use or audit claim22, whose selforthogonality hypothesis is absent
here. The present construction was assigned by `/root`.

## Exact remaining-injective criterion

Let S be symmetric, U an indecomposable nonprojective module, L=Ω²U,
and G=S⊕U⊕L. Use R=End_S(G)^op and left R-modules H(X)=Hom_S(G,X).
For X a summand of G, its corresponding injective is
I_X=D Hom_S(X,G). For any minimal S-projective presentation

    P1(X) → P0(X) → X → 0,

symmetry identifies D Hom_S(Pi(X),G) with H(Pi(X)). Dualizing the
left-exact Hom(-,G) presentation gives H(P1)→H(P0)→I_X→0.
The kernel of H(P1)→H(P0) is H(ker(P1→P0))=H(Ω²X).
Consequently there is always an exact sequence

    0 → H(Ω²X) → H(P1(X)) → H(P0(X)) → I_X → 0.    (1)

No Ext vanishing is used. Because S is a summand of G, the two middle
terms are projective R-modules. For nonprojective indecomposable X,
this is the minimal first two steps: the original differential is
radical between S-projectives, and the inclusion of the projective-free
minimal syzygy into P1 induces a map with image in the R-radical.
At a projective S-summand this follows from minimality over S; maps
from nonprojective summands of G to S-projectives are radical as well.
Thus pd_R I_X=2+pd_R H(Ω²X), with infinity allowed.

In particular I_U has projective dimension exactly two. I_S is
projective. The remaining injective is I_L, and

    id(R_R)<∞ iff pd_R H(Ω⁴U)<∞.                    (2)

The latter is exactly finite proper add(G)-resolution dimension of Ω⁴U:
a finite add(G)-resolution must remain exact under Hom_S(G,-).
Indeed H identifies add(G) with projective R-modules, is fully faithful
because G contains S, and evaluation at the S-summand detects exactness.
Lifting a projective resolution of H(X) therefore gives precisely such
a proper resolution of X, and conversely. If this dimension is r, then
id(R_R)=r+2.

Dually, the opposite side is finite precisely when Ω^{-2}U has a finite
proper add(G)-coresolution, meaning one preserved by Hom_S(-,G).
The injective at L on this side has projective dimension two. If the
remaining coresolution dimension is r', then id(_R R)=r'+2.
These statements swap sides if ordinary End rather than its opposite
is denoted by R.

This reduction does not prove GSC for every nonselforthogonal d2 pair.
It isolates the two remaining relative approximation problems. At the
lowest finite value it does prove symmetry: if either relative dimension
is zero, Ω⁴U is isomorphic to U or Ω²U (or the dual condition), so U is
periodic of period dividing four and both regular dimensions are two.
No general equivalence for arbitrary finite positive relative dimensions
is asserted.

## A local Cartan obstruction from Ext1 and Ext2

Now assume S is split local and put

    s=dim S, u=dim U, l=dim Ω²U, h=dim End_S(U),
    k=(l−u)/s=β1(U)−β0(U),
    e1=dim Ext¹_S(U,U), e2=dim Ext²_S(U,U), δ=e2−e1,
    D0=sh−u².

Assume U and L are nonisomorphic; if they are isomorphic the redundant
summand can instead be removed. In the order S,U,L, let C have entry
C_ij=dim Hom_S(G_j,G_i), i.e. rows are targets. Then

    C = [[s, u, l],
         [u, h, h+ku+δ],
         [l, h+ku, h+k(u+l)]].                    (3)

Here is a proof requiring no selforthogonality or stable-category
identification. Evaluate (1), for X=U, at the summand U. It gives

    dim Hom(U,L)=h+ku.

Evaluate the same sequence at L to obtain

    dim End(L)=dim Hom(U,L)+kl=h+k(u+l).

Finally applying Hom_S(-,U) to the first two projective-resolution steps
of U gives

    dim Hom(L,U)=h+ku−e1+e2.

Symmetry gives the first row and column of (3).

Make the unimodular congruence change replacing the third basis vector
by [L]−[U]−k[S]. It transforms (3) into

    C' = [[s,u,0], [u,h,δ], [0,0,−δ]].

Thus det C=−δD0. If δD0 is nonzero, direct inversion gives

    (C')^{-1}(C')^t =
      [[1, −uδ/D0,   uδ/D0],
       [0, 1+sδ/D0, −sδ/D0],
       [0, −1,        1    ]].                    (4)

If a regular injective dimension is finite, the dimension vectors of
all indecomposable injectives are integral combinations of projective
vectors. Therefore the appropriate matrix C^{-1}C^t or (C^t)^{-1}C
must be integral. The two integrality tests are equivalent: these
matrices are inverses and have determinant one. Unimodular congruence
preserves the condition. Formula (4) shows that it is exactly

    D0 divides gcd(s,u)·δ.                         (5)

Failure of (5) proves BOTH regular injective dimensions infinite.
Passing (5) is only a necessary numerical condition, not finiteness.
When δ=0, C is symmetric and this test gives no obstruction. When
D0=0 but δ is nonzero, C' and its transpose have distinct rational
column spaces, so both sides already fail over Q and are again infinite.

The dependence on k cancels completely from (5). Thus fast growth of
Ω²U is not itself the discriminator; the gap e2−e1 is.

## Three exact corner16 calculations

The input algebra is the symmetric local 16-dimensional quantum complete
intersection over F5 in the repository's corner16 input. U and V are
selected positions3 and4 in `data/gorenstein-symmetry-counterexample/
corner16_F5_modules.json`. E18 is the cotilting agent's indecomposable
18-dimensional dense extension, given in the durable data file
`corner16_F5_dense_extension.json`, selected_modules[2]. Its provenance
and extension class remain that agent's; the present calculation only
uses the resulting explicit matrices.

| module | u | dim ΩU | l | h | e1 | e2 | δ | D0 | gcd(s,u) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| U | 9 | 39 | 73 | 19 | 38 | 60 | 22 | 223 | 1 |
| V | 9 | 55 | 137 | 19 | 38 | 60 | 22 | 223 | 1 |
| E18 | 18 | 30 | 66 | 36 | 26 | 35 | 9 | 252 | 2 |

Every row satisfies the strict, certified low-degree bound

    0 < gcd(s,u)·δ < D0.

This proves failure of (5) for these three modules. The bound is a
consequence of their exact first two Ext calculations; no general bound
for quantum complete intersections or all modules is claimed.

The exact Cartan matrices are respectively

    [[16,9,73],  [9,19,77],  [73,55,347]],
    [[16,9,137], [9,19,113], [137,91,1187]],
    [[16,18,66], [18,36,99], [66,90,288]].

The endomorphism algebras have dimensions678,1718,697 and determinants
−4906,−4906,−2268. All three two-syzygy pairs have both regular
injective dimensions infinite. This says nothing about the cotilting
agent's separate 167-dimensional algebra End(S⊕U⊕E18).

The standalone program
`experiments/gorenstein-symmetry-counterexample/check_corner16_d2_pairs.py` constructs
S and the indicated module using QPA, takes actual minimal syzygies,
computes e1 and e2, and directly verifies the three Hom entries involving
L against (3). All operations are source-faithful QPA; SymPy only handles
the final integer matrices. Each of the three direct Hom checks passed.
Run with optional argument U, V, or E18. Exact outputs are
`corner16_d2_discriminator_U_F5.json`,
`corner16_d2_discriminator_V_F5.json`, and
`corner16_d2_discriminator_E18_F5.json`.
No full endomorphism algebra was constructed.

## Canonical implications

Claim24 records the general relative-resolution reduction and local Cartan
obstruction. The three finite examples are closed as GSC candidates, while
the separate167-dimensional dense-extension algebra remains outside this
result. [Computation manifest](../../../results/gorenstein-symmetry-counterexample/corner16-d2-pairs.md)
records exact commands and hashes. The theoretical argument is constructing-
agent evidence and has not received an independent audit.
