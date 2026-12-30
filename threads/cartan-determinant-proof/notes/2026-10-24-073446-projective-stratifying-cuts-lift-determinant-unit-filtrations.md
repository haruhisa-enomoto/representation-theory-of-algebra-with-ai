# Noncentral projective cuts preserve determinant-unit filtrations

Date: 2026-10-24T07:34:46+09:00
Agent: /root/graded_realization
Recorded by: /root; constructing provenance retained.

Status: proved/agent over every field in the split basic setting;
not independently audited or owner-checked. No computation is used.

The central two-copy pivot construction cannot become sign-preserving
merely by allowing noncentral coefficients: its bimodule version still
squares the base Cartan determinant. There is, however, a different
noncentral construction which preserves the quotient determinant rather
than squaring it. It extends the one-heredity-step construction of Claim 92
to a nonsemisimple corner, provided the two incident modules are projective
over that corner.

The result lifts either good filtrations or the weaker determinant-unit
filtrations of Claims 96--97. It uses the source module actions and finite
radical flags to construct the weights. It does not suppose that the
incident maps are already homogeneous. Its hypotheses are not automatic
at finite global dimension; an explicit three-vertex example identifies
the obstruction to replacing projectivity by finite projective dimension
in this construction.

## 1. The sign loss survives the bimodule version of the old pivots

Let C be a finite-dimensional split basic algebra, V a finite C-bimodule,
and T an endomorphism of that bimodule. At two copies of C, take arrows
a,b:0->1 carrying the regular bimodule C and arrows V:1->0 carrying V.
Impose the balanced relations

    aV=0,       vb=T(v)a.

These relations make sense without choosing a free C-bimodule basis of V
and without writing T as a matrix of central elements. Reduction removes
every occurrence of vb, and the only overlap aVb reduces to zero by either
route. The surviving bimodules are

    C e0, C e1, C a, C b, V, bV, Va, bVa.

Thus, if P is the ordinary Peirce-dimension matrix of C and W that of V,
the source-row Cartan matrix is

    [ P+W   2P+W ]
    [ W      P+W ].

Subtracting its first block column from its second, and then its second
block row from its first, changes it to

    [ P  0 ]
    [ W  P ].

Its determinant is (det P)^2. This calculation needs neither projectivity
of V nor finite global dimension of the resulting algebra. Consequently
noncentralizing this particular pivot pattern cannot recover an arbitrary
base sign. A different block pattern is necessary.

## 2. The projective tensor-cut theorem

Let A be a finite-dimensional split basic k-algebra. Let e be a nonzero
proper sum of primitive idempotents, put f=1-e, and define

    D=eAe,       I=AeA,       C=A/I.

Assume:

1. Multiplication Ae tensor_D eA -> I is an isomorphism.
2. Ae is projective as a right D-module, and eA is projective as a left
   D-module.

In particular the cut is stratifying: the required higher tensor Tor
groups vanish by projectivity. No semisimplicity or centrality assumption
is made on D, and no algebra section of A->C is assumed.

Suppose positive finite multiplicative filtrations G on C and H on D are
given, with G^1 C=rad C and H^1 D=rad D. Then there is an explicitly
constructed positive finite multiplicative filtration F on A with:

* e(gr_F A)e is a degree-rescaled copy of gr_H D;
* the quotient of gr_F A by its e-generated ideal is gr_G C;
* the multiplication tensor map for that ideal is an isomorphism;
* its two incident modules are graded projective over e(gr_F A)e;
* its graded Cartan determinant is

      det C_(gr_F A)(t)
        = det C_(gr_G C)(t) det C_(gr_H D)(t^L)              (1)

  for an explicit positive integer L.

Therefore determinant-unit filtrations of C and D lift to A. Good
filtrations of C and D lift to a good filtration of A. If the chosen
corner has graded Cartan determinant one, (1) preserves the entire
quotient determinant polynomial, not just its value at t=1.

The corresponding ordinary identity is

    det C(A)=det C(C) det C(D).                              (2)

Thus a determinant-one corner preserves the quotient's Cartan sign.

## 3. Source block decomposition and the top actions

Write

    M=fAe,       N=eAf,       K=fIf.

The tensor-map hypothesis identifies K with M tensor_D N. The projectivity
hypothesis says that M_D and _D N are projective. Choose a unital
Peirce-preserving linear section sigma:C->fAf, agreeing with the primitive
idempotents. This gives a vector-space decomposition

    A = sigma(C) direct_sum D direct_sum M direct_sum N
        direct_sum (M tensor_D N).                          (3)

The section need not be an algebra map. Its defect

    alpha(c,c')=sigma(c)sigma(c')-sigma(cc')

lies in K. The reverse product

    delta:N tensor_k M -> D,       delta(n,m)=nm

need not vanish. It does lie in J_D=rad D: both off-block spaces M,N
belong to rad A and e(rad A)e=rad D.

This has an important consequence. K acts on M through M J_D, and on N
through J_D N:

    K M=M(NM) is contained in M J_D,
    N K=(NM)N is contained in J_D N.

Consequently the source actions on

    M_top=M/M J_D,       N_top=N/J_D N

factor through a genuine left C-action and right C-action, respectively.
These actions commute with the appropriate primitive-idempotent action
of D/J_D. The full source actions on M,N are not assumed to factor
through C. Keeping this distinction is what allows nonzero delta.

## 4. Choose projective generators from finite source flags

Let W be the largest weight in an adapted Peirce basis for G on C, with
W=0 if C is semisimple. Let ell>=1 satisfy (rad C)^ell=0, and put

    H0=(ell-1)W,       K0=W+1,
    L=2K0+2H0+W+1.                                           (4)

For M_top choose a basis adapted to all spaces

    (rad C)^p M_top,

and to both sets of primitive idempotents. Assign a basis vector its depth
p, meaning the largest flag index containing it. For N_top use the flag
N_top(rad C)^p in the same way. Every depth is between 0 and ell-1.

Lift these top bases to generators m_mu of M and n_nu of N, retaining their
primitive-idempotent labels. Since M_D and _D N are projective, these are
projective decompositions

    M ~= direct_sum_mu e_(j_mu) D,
    N ~= direct_sum_nu D e_(i_nu).                           (5)

For completeness, the maps from the displayed projectives to M,N induce
isomorphisms on the tops and are surjective by Nakayama's lemma. Their
targets are projective, so they split. The kernels then have zero tops,
and are zero. Thus (5) gives actual projective coordinates, not merely
projective covers with unknown kernels.

Multiply all D weights by L. Give m_mu the generator weight K0+Wp_mu and
n_nu the generator weight K0+Wq_nu. Extend these to their projective D
summands by addition of the D coefficient weight. Thus all generator
weights lie between K0 and K0+H0.

These choices make every source section action filtered. Indeed, expand
sigma(c)m_mu in the projective coordinates, where c is an adapted radical
basis element of C. A nonzero semisimple D coefficient sends depth p_mu
to depth at least p_mu+1, so its output weight exceeds the input generator
weight by at least W, which is at least w(c). A radical D coefficient has
weight at least L; even the largest adverse generator-shift difference is
only H0. Hence its output-minus-input weight is at least L-H0>W.

The same argument applies to N acting on the right by sigma(c).
Primitive idempotents preserve the chosen generator labels and need no
inequality. Thus all section actions are compatible, including their
noncentral radical-D matrix coefficients.

## 5. Preserve the tensor pivots and remove both defects

Give K=M tensor_D N the convolution filtration. The projective coordinates
(5) identify its adapted basis with tensors of the form

    m_mu tensor d n_nu,

where d is a compatible Peirce basis element of D. Their weights are

    2K0+W(p_mu+q_nu)+L w_H(d).                              (6)

In particular every element of K has weight at least 2K0. These projective
coordinates prove, without a strictness assumption, that

    gr K ~= (gr M) tensor_(gr D) (gr N).                    (7)

Use G on sigma(C), the rescaled H on D, the preceding module filtrations
on M,N, and (6) on K to define F through (3).

The section defect alpha is strictly deeper than the two input degrees:
the latter sum is at most 2W, whereas all of K starts in degree 2K0>2W.
Thus alpha disappears in the associated graded multiplication.

For the reverse pairing it is enough to consider the projective
generators n_nu,m_mu. Its output lies in J_D and so has weight at least L.
Their combined generator weight is at most 2K0+2H0<L. Outside D
coefficients preserve this strict inequality by multiplicativity of H.
Thus delta also disappears in the associated graded multiplication.

All remaining products are filtered: source section actions were checked
above; MN is the tensor product defining (6); and products involving K
reduce to outside section actions or to the reverse pairing. For example,

    (m tensor n)(m' tensor n')=m delta(n,m') tensor n'.

The same strict inequality handles KM, NK and K^2. This verifies all
products in (3), rather than checking only a generating subquiver.

All off-block and tensor coordinates have positive weight; the radical
coordinates in C,D have positive weight; the primitive idempotents have
weight zero. Since K is in rad A, the radical of fAf maps to rad C under
the quotient by K. Therefore F^0 A=A and F^1 A=rad A.

Writing G0=gr_G C and D0=gr_H D with its degrees multiplied by L, the
resulting fibre has the vector-block form

    B = [ G0 plus (M0 tensor_D0 N0)    M0 ]
        [ N0                         D0 ],                 (8)

where M0,N0 are the graded projective modules constructed above, the
section defect is zero, and N0 M0=0. Its e-generated multiplication
tensor map is an isomorphism. This proves the structural assertions of
the theorem.

## 6. Exact graded Cartan cancellation

Use source-row Peirce dimensions throughout this section. Let Q(t) be the
graded Cartan matrix of G0 and P(t) that of D0. Let U(t) record the shifted
right-D0 projective multiplicities of M0, with rows indexed by quotient
vertices, and let V(t) record the shifted left-D0 projective multiplicities
of N0. All entries are polynomials with nonnegative integer coefficients.
Then (5)--(7) give the whole matrix, not just its determinant:

    C_B(t) = [ Q+UPV   UP ]
             [ PV       P ].                               (9)

Subtract U(t) times the bottom block row from the top block row. This is
a determinant-one block row operation over Z[t], and produces

    [ Q   0 ]
    [ PV  P ].

Therefore det C_B(t)=det Q(t)det P(t), proving (1). This proof needs no
inverse for P, no global-dimension hypothesis and no cancellation in an
infinite resolution. Evaluating at t=1 proves (2). It is a source tensor
factorization that supplies the determinant cancellation.

## 7. Actual finite resolutions when both pieces have finite global dimension

The hypotheses imply that I is projective on both sides as an A-module:
for example Ae_D is a summand of a finite sum of projectives e_jD, so
Ae tensor_D eA is a summand of the corresponding sum of e_jA. Hence
pd_A C<=1 for right modules. If d_C=gldim C is finite, every inflated
C-module has A-projective dimension at most d_C+1.

Let X be a simple right D-module. Tensor a finite D-projective resolution
of X with eA. Since _D eA is projective, it remains exact and has
A-projective terms. Thus Q_X=X tensor_D eA has A-projective dimension
at most d_D=gldim D. There is an exact sequence

    0 -> X tensor_D N -> Q_X -> S_X -> 0,                    (10)

where S_X is the corresponding simple A-module on the e vertices. The
kernel is a C-module: its product with M is zero because NM is in J_D
and XJ_D=0; consequently its product with K=MN is zero as well.
It follows from (10) that

    pd_A S_X <= max(d_D,d_C+2).

The other simples are inflated C-simples. Therefore

    gldim A <= max(d_D,d_C+2).                              (11)

This is a bound from actual source module resolutions. The same argument
applies to (8). Thus if G0,D0 have finite global dimension, so does B.
If only their graded Cartan determinants are one, equation (9) still
proves the determinant-unit conclusion without asserting finite global
dimension of B.

## 8. Why finite projective dimension does not replace the pivot hypothesis

A finite filtered D-module whose associated graded module is graded
projective over gr D must itself be projective. To see this, choose
homogeneous projective generators for gr M, lift them to M, and use them
to define a map from the corresponding direct sum of shifted e_jD.
Its associated graded map is an isomorphism. Since the filtrations are
finite, the underlying map is an isomorphism as well.

Consequently no choice of weights can turn a genuinely nonprojective
incident module into the projective coordinates used in (5)--(7).
Finite projective dimension is not enough for this form of pivot
certificate.

This failure already occurs at finite global dimension two. Take

    A=k(0 --a--> 1 --b--> 2)/(ab),       e=e1+e2.

Then D=eAe is the hereditary path algebra on 1->2 and C=A/AeA=k.
The multiplication Ae tensor_D eA -> AeA is an isomorphism, because
eAf=0 and eA=D. But fAe is the nonprojective simple right D-module
S1, of projective dimension one. No positive filtration can make its
associated graded module projective. In this example the direct simple
resolutions give pd S0=2, pd S1=1, pd S2=0.

This is not an obstruction to good-filtration existence: the same algebra
already has its path grading. It is an exact obstruction to extending
the projective-tensor pivot proof by replacing its module hypothesis
with finite projective dimension. Such an extension must retain finite
complexes and their tensor Tor data, rather than one projective pivot.

## 9. Reach and next discriminator

The theorem is a noncentral, sign-preserving extension of one step of
Claim 92. It allows a nonsemisimple corner, nonzero reverse pairing in
the source, a nonmultiplicative quotient section, and arbitrary radical
matrix coefficients in the source module actions. Its finite source
flags construct compatible weights and remove these defects together.
The corner and quotient need only have determinant-unit filtrations if
that is the desired conclusion.

It does not supply such a cut for every finite-global-dimension algebra.
The already recorded Happel pivot family has no proper stratifying
idempotent cut, so even allowing nonsemisimple projective cuts is not a
universal reduction by itself. Nor does the theorem construct a good or
determinant-unit filtration of either remaining piece from no input.

The next concrete question is whether the tensor cancellation (9) can
be replaced by an alternating finite-complex factorization when the
incident modules have finite projective dimension. The three-vertex
example shows that those complexes really must remain complexes: no
choice of ordinary module weights can make them into the projective
modules demanded here. Any proposed extension must preserve the tensor
Tor cancellations and the two outside algebra actions simultaneously.
This is a smaller, source-derived compatibility problem; it is not
claimed solved in this note.

The input records are Claim 92's one-heredity-step construction and
Claims 96--97's determinant-unit target. No independent audit of those
records was performed. The proof above is a constructing-agent argument.
No QPA computation or data output was used.

## Canonical implications

Claim 100 extends the source filtration construction to two-sided
projective stratifying cuts. It supplies a sign-preserving conditional
construction and isolates the remaining finite-complex compatibility
problem. Claim 92 retains its explicit quasi-hereditary weight bound.
