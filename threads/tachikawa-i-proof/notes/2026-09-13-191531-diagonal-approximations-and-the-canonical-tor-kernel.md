# Diagonal approximations retain the canonical Tor kernel

Date: 2026-09-13T19:15:31+09:00
Agent: /root
Status: proved/agent; checked by the constructing agent, not owner-checked

Let A be a finite-dimensional algebra over any field k. Modules are finite,
D=Hom_k(-,k), and an A-bimodule is regarded as a left module over
B=A tensor_k A^op. The regular left B-module corresponds to A tensor_k A
with outer bimodule actions. No grading, separability, or homological
dimension hypothesis is imposed unless stated.

The comparison below identifies precisely what is missing from a proposed
proof of Tachikawa I by embedding the diagonal bimodule in a projective
bimodule. It supplies no proof of the conjecture and makes no novelty claim.

## 1. Tensoring a projective approximation

Choose a left add(B)-approximation of the diagonal,

    f:A -> P,             P projective over B.

This means every bimodule map from A to a finite projective bimodule factors
through f. Put J=ker f and C=coker f. Tensoring gives

    g=f tensor_A DA : DA -> P tensor_A DA.

**Proposition.** The target of g is projective as a left A-module, g is a
left add(A)-approximation, and its kernel is the ordinary evaluation kernel

    K=ker(DA -> Hom_(Aop)(Hom_A(DA,A),A)).             (1)

Indeed B tensor_A DA is A tensor_k DA, which is left A-free. Direct
summands give the assertion for P. For any bimodule X there is the natural
adjunction

    Hom_A(X tensor_A DA,A)
      = Hom_B(X,Hom_k(DA,A)) = Hom_B(X,B).            (2)

Here the bimodule structure on Hom_k(DA,A) is

    (a h b)(phi)=a h(b phi),
    (b phi)(x)=phi(x b).

The identification with the outer bimodule A tensor_k A sends
u tensor v to the function phi |-> phi(v)u. It respects both actions.
Consequently surjectivity of Hom_B(f,B) is precisely surjectivity of
Hom_A(g,A). Every map DA->A factors through g, proving the approximation
claim. Its kernel is (1), since maps to projectives separate their own
elements and every map DA->A factors through g.

This argument does not assume f or g is injective. The actions and the
adjunction were checked directly to avoid identifying ordinary restriction
with derived tensor.

## 2. Two different kernels and their exact relation

Let tau_L be the trace of the left module DA in A: the sum of the images
of all left-linear maps DA->A. Let tau_R be the corresponding right trace.
Both are two-sided ideals. Then

    J = {a in A : a tau_L=0},
    K = D(A/tau_R).                                  (3)

The second identity is the inherited injective-cogenerator trace formula
in homological-implications:99. For the first, a bimodule map A->B is
determined by an element c=sum u_l tensor v_l satisfying a c=c a for
every a. Under (2) its adjoint is

    h_c(phi)=sum phi(v_l)u_l.

Every left-linear map DA->A arises this way. The value of the bimodule
map at a is a c. Thus all such values vanish exactly when a kills every
image of every h_c, which proves the first equality in (3). Because f is
an approximation, intersecting these kernels gives ker f itself.

There is a natural exact sequence of bimodules

    0 -> Tor_2^A(C,DA) -> J tensor_A DA -> K
      -> Tor_1^A(C,DA) -> 0.                          (4)

To prove it, write I=im f and use

    0 -> J -> A -> I -> 0,
    0 -> I -> P -> C -> 0.

The underlying right modules A and P are projective. The first Tor
sequence identifies Tor_1(I,DA) with the kernel of J tensor DA->DA.
The second identifies Tor_2(C,DA) with Tor_1(I,DA), and identifies
Tor_1(C,DA) with the kernel of I tensor DA->P tensor DA. Since
DA->I tensor DA is surjective, the kernel of the composite
DA->P tensor DA maps onto this last kernel. That composite is g, giving
(4), including its initial injection.

In particular, if f is monic then

    Tor_1^A(C,DA) = K = D(A/tau_R),
    pd(C_A)<=1,                 pd(_A C)<=1.           (5)

Under the additional hypothesis that f is monic, the following are
equivalent:

    Tor_1^A(C,DA)=0;
    g is monic;
    DA is left projective;
    A is self-injective.                              (6)

If g is monic, injectivity of DA splits its embedding in the projective
target. Conversely a projective DA has zero evaluation kernel. The last
equivalence is the usual finite-dimensional quasi-Frobenius equivalence.
Thus proving f monic is only the first requirement; (5) identifies the
entire second obstruction. Projectivity of the domain A on either side
does not split a monomorphism out of A.

## 3. What the full Tachikawa hypothesis adds

Assume now Ext_A^i(DA,A)=0 for every i>0. The derived version of (2) gives

    Ext_B^i(A,B)=Ext_A^i(DA,A)=0 for i>0.              (7)

For completeness, take a bounded-above B-projective resolution of a
bimodule X. Its tensor with DA consists of left A-projectives and
computes X tensor_A^L DA. Applying (2) termwise gives

    RHom_B(X,B)=RHom_A(X tensor_A^L DA,A).             (8)

These are natural complex identifications with the actions specified in
(2); for X=A the tensor product is simply DA, proving (7).

If f is monic, applying Hom_B(-,B) to 0->A->P->C->0 yields

    Ext_B^1(C,B)=0,
    Ext_B^(i+1)(C,B)=Ext_B^i(A,B) for i>=1.

The first equality uses the approximation property, not just injectivity
of f. Therefore C is semi-Gorenstein-projective over B, meaning
Ext_B^{>0}(C,B)=0. But this is compatible, at the level of the deduction,
with the nonzero Tor group in (5). If A were a non-self-injective algebra
satisfying the full hypothesis and admitting this monic f, then

    Ext_B^{>0}(C,B)=0,
    pd(C_A)=pd(_A C)=1.                               (9)

For the right projective dimension, (5) and K!=0 give equality. Applying
the same argument to the opposite algebra gives equality on the left;
flipping bimodules preserves the projective-approximation property.
This is conditional, not a constructed example of (9).

In particular neither one-sided finite projective dimension nor
vanishing of Ext over B has been shown to eliminate the Tor group.
Equation (8) concerns a derived tensor product and cannot be replaced
by ordinary tensor when (5) is nonzero.

## 4. A direct check that tensoring a diagonal embedding can lose injectivity

The following test checks the proposed mechanism, not Tachikawa I.
Let A have basis e_1,e_2,a with e_1 a=a=a e_2 and all incompatible
products zero; it is the path algebra of 1->2. Put

    c=a tensor e_1 + e_2 tensor a.

This element commutes with the outer actions of e_1,e_2,a. In fact all
centralizing elements of A tensor A are scalar multiples of c: the
idempotent equations first leave

    alpha(e_1 tensor e_1)+beta(a tensor e_1)
      +gamma(e_2 tensor e_2)+delta(e_2 tensor a),

and the equation a c=c a forces alpha=gamma=0 and beta=delta.
Thus f(x)=x c is a left add(B)-approximation. It is monic, since

    f(e_1)=a tensor e_1,
    f(e_2)=e_2 tensor a,
    f(a)=a tensor a

are independent. For the dual basis e_1^*,e_2^*,a^*, its tensor with DA
satisfies

    g(e_1^*)=a tensor e_1^*,
    g(a^*)=e_2 tensor e_1^*,
    g(e_2^*)=0.

Hence K=k e_2^* and Tor_1^A(C,DA) has dimension one over every field.
This example does not satisfy (7): the nonprojective injective S_2 has
resolution 0->Ae_1->Ae_2->S_2->0, and Ext_A^1(S_2,A) has dimension
one. Since DA=Ae_2 direct_sum S_2, Ext_A^1(DA,A) is nonzero.
There is no computational assertion or finite-degree extrapolation here.

## 5. Literature boundary and next proof requirement

The local catalog was checked before consulting Tiago Cruz and Rene
Marczinzik, *A new formula for the classical dominant dimension using
bimodules*, arXiv:2508.18398v2. Local source:

    references/items/arxiv/2508.18398v2/source/Bimodules_and_dominant_dimension.tex

Lines 356–409 give the projective-tensor and derived-adjunction comparisons.
Lines 646–664 treat the first two dominant-dimension comparisons, and
803–824 state the general torsion-free/diagonal-syzygy characterization
with its non-separability convention. Thus the diagonal formulation is
not a newly discovered conjecture. The formulas above are proved directly;
no novelty certification or full source-proof audit is claimed.

For the universal proof there remain two genuine requirements: eliminate
the diagonal kernel J, and eliminate the Tor kernel (5). Alternatively,
an argument may attack K directly without first proving J=0. A diagonal
embedding alone does not supply a projective embedding of DA.

## Canonical implications

The diagonal-approximation route now has the explicit comparison (4),
with its monic specialization (5). The full hypothesis provides (7)
and the semi-Gorenstein-projective cokernel in Section 3, not the
vanishing of (5). Tachikawa I remains open. This note adds no universal
conjecture implication and no completed proof campaign.
