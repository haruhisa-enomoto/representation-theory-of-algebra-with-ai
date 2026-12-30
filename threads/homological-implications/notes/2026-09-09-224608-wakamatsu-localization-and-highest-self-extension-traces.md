# Wakamatsu localization and the highest self-extension trace

Date: 2026-09-09T22:46:08+09:00
Agent: /root
Status: proved/agent; full independent audit by /root/fresh_arc_route
Conventions: finite LEFT modules over a finite-dimensional k-algebra A;
S=End_A(T)^op. Hochschild chains are indexed cohomologically.

## 1. The relative category and its genuine localization

Let T be Wakamatsu tilting with pd_A T=n<infinity. Suppose its minimal
Hom_A(-,T)-exact coresolution does not terminate, and write

    0 -> K_i -> T_i -> K_(i+1) -> 0, K_0=A, T_i in add(T).

HI104 gives, for i>=n, both positive T-perpendicularities, finite
projective dimension, and pd K_i=i+c. Here c>=0, with c<=n-1 for
n>=1 and c=0 for n=0. Put

    Q=End_A(K_i)/[add(T)], H^q=Ext_A^q(K_i,K_i) for q>0.

These rings and bimodules stabilize naturally on the tail. If c>0,
H^c!=0 and H^q=0 for q>c. All the H^q are Q-bimodules, since a
factorization through add(T) acts trivially from either side.

Let C=per(A)/thick(T), and x be the image of K_i. Iyama--Yang's
subfactor theorem identifies End_C(x)=Q and
Hom_C(x,x[q])=H^q for q>0. The exact hypotheses are checked in the
companion mutation proof: add(T) is functorially finite in per(A),
and all sufficiently high positive Hom groups involving any two
fixed perfect complexes vanish. The finite coresolution segment
gives A in thick(T direct_sum K_i), so x generates C. The short
sequences also give K_(i+r)=x[r] in C. Consequently

    Hom_C(x,x[-r])=Hom_A(K_(i+r),K_i)/[add(T)], r>=0.       (1)

In particular all these groups are finite-dimensional.

For the actual A-bimodule localization, put

    U=RHom_left-A(T,A), K=T tensor_S^L U,
    K -> A -> L -> K[1].                                  (2)

U has left S and right A actions. The functor T tensor_S^L - is
fully faithful: its right adjoint is RHom_A(T,-), the unit is an
isomorphism on S by self-orthogonality, and compactness of T permits
propagation through coproducts. Thus L is the localization of A
into the derived right perpendicular of T.

Put B=A^op. The construction of the actual dg epimorphism in GSC104
applies to T considered as a right B-module; it uses compactness and
self-orthogonality, not T=DA. It gives a dg B-algebra

    B -> R=REnd_left-A(L)

whose underlying B-bimodule is L with its A-bimodule sides reversed.
Restriction D(R)->D(B) is fully faithful, so R tensor_B^L R=R, with
the map given by multiplication. On compacts its image is the
idempotent completion of C; the quotient functor is fully faithful
on the images of objects of per(A). This passage is the compact/big
localization equivalence in Keller, *On differential graded
categories*, arXiv:math/0601185v5, arxiv-source.tex 1644–1668. The
first functor in Keller's exact sequence is the embedding generated
by T, with image Loc(T); restriction from D(R) has the complementary
image. Since ell(A)=ell(K_i)[-i],

    H^0(R)=Q, H^q(R)=H^q for q>0.                         (3)

These identifications retain both endomorphism actions. In particular
the B-actions on H^q are restriction along the canonical
B=End_A(A)->Q obtained by lifting regular endomorphisms along the
coresolution. Formula (1) identifies all negative degrees too. Thus
R has degreewise finite cohomology, bounded above by c.

## 2. The trace bound uses two ordinary algebras

Perfection of T and self-orthogonality give the genuine S-bimodule
identity

    U tensor_A^L T=RHom_A(T,T)=S.                          (4)

Here the final S-bimodule structure is the regular one: identifying
tensors with endomorphisms, its left action is precomposition and
its right action is postcomposition, in accordance with
S=End_A(T)^op.

Derived cyclicity with two different base algebras gives

    Tr_A(T tensor_S^L U)=Tr_S(U tensor_A^L T)=HH(S).        (5)

The two-sided bar proof resolves the two balanced joins of the same
cyclic word. T is in degree zero and U has bounded cohomology; both
can be represented by bounded-above bimodule complexes. All bar
directions are nonpositive, so every fixed total degree has finite
diagonals. No exchange of an infinite product and a sum is used.

Taking Tr_A of (2) therefore gives a triangle

    HH(S) -> HH(A) -> Tr_A(L).                            (6)

Because A and S are ordinary algebras, both first complexes have
cohomology only in degrees <=0. The same is true of Tr_A(L).
Reversing the cyclic word identifies Tr_B(R)=Tr_A(L), with the
usual opposite-algebra bar signs. Alternatively one can carry out
(4)--(6) throughout with the right B-module T and its ordinary
endomorphism algebra S^op. Either way,

    H^q Tr_B(R)=0 for q>0.                               (7)

Diagonal base change along B->R also identifies Tr_B(R)=HH(R).
This is an unbounded derived-tensor identity; the spectral sequence
in the next step is over B, not over the potentially positive dg R.

## 3. The top coefficient has no trace

Suppose c>0. Since B is ordinary and R has cohomology in degrees
<=c, the coefficient bar spectral sequence is

    E_2^(p,q)=HH_p(B,H^q(R)) => H^(q-p)Tr_B(R),
    p>=0, q<=c.

A fixed total degree t has 0<=p<=c-t, hence finite diagonals.
The (0,c) term has no entering or leaving higher differentials and
is the sole term of total degree c. By (7),

    HH_0(B,H^c)=0.                                      (8)

Likewise (1,c) has no entering or leaving higher differentials;
when c>=2 the entire total degree c-1 vanishes, so

    HH_1(B,H^c)=0 for c>=2.                              (9)

Under (3), the B-actions factor through the actual map B->Q.
Thus [B,H^c] is contained in [Q,H^c], giving a surjection of
coinvariant spaces. Equation (8) implies

    HH_0(Q,H^c)=0.                                      (10)

Surjectivity of B->Q is not assumed. Nor does (9) imply the
corresponding vanishing over Q without a further change-of-rings
argument.

## 4. The resulting restriction on the Wakamatsu branches

Let J=rad Q. The finite Q-bimodule H^c is nonzero and so is
Htop=H^c/(JH^c+H^cJ), since the ideal generated by the two radical
actions is nilpotent. If Q/J is a single split matrix block,
HH_0(Q/J,Htop) is nonzero by matrix Morita equivalence with k.
It is a quotient of HH_0(Q,H^c), contradicting (10).

Therefore, in every positive-offset branch, Q/J cannot be a
single split simple block. Under splitness it has at least two
blocks, or equivalently each late K_i has at least two distinct
indecomposable types after removing add(T) summands. The equivalence
uses that the ideal of add(T) factorizations is radical on a module
without such summands.

If a late K_i has only one such type and its residue division
algebra is k, the only nonterminating possibility is c=0. HI104
then supplies the actual classical tilting module T direct_sum K_n
and the right ARC counterexample over End_A(T)^op. In particular
this rules out the one-type Wakamatsu countercase conditionally on
ARC for that algebra. It does not prove ARC or WTC.

Over an unsplit residue division algebra, a nonzero twisted bimodule
can have zero coinvariants. No all-field local-ring exclusion is
being claimed without the stated splitness condition.

The argument generalizes the DA trace proof to arbitrary finite-pd
Wakamatsu T. It neither removes the multi-type positive branch nor
establishes a rigid generating summand in it. No computations, data
outputs or publication-novelty assertion are involved.

## Source locators

The local catalog was checked before using the sources. The exact
Iyama–Yang input is *Silting reduction and Calabi–Yau reduction of
triangulated categories*, arXiv:1408.2678v3,
references/items/arxiv/1408.2678v3/source/arxiv-source.tex 1037–1067
and 1153–1162, with the intervening proof checked in the companion
note. Keller's compact-localization statement was read in
references/items/arxiv/math-0601185v5/source/arxiv-source.tex
1644–1668. Its mixed-complex localization theorem at 1977–1985
also gives (6); the proof above establishes the needed trace
triangle directly from the actual bimodules. These are ingredients,
not sources claiming the new Wakamatsu tail conclusion.

## Canonical implications

HI105 records the trace bound for the full Wakamatsu localization,
its highest-coefficient coinvariant vanishing and the single-type
exclusion in the positive-offset branch. HI104 supplies the exact
tail growth and the ARC reduction when the offset is zero. GSC104
keeps its stronger canonical DA scope and consequences.
