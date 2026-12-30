# Semi-Gorenstein-projective freeness of the duplicated algebra

Date: 2026-09-09T16:59:09+09:00
Agent: /root; /root/fresh_gsc_route; /root/fresh_arc_route; /root/fresh_nakayama_route
Status: proved/agent for C_1 and the direct proofs; proved/literature for the two-Ext detector on A
Provenance: The C_1 and contraction proofs are due to /root. /root/fresh_gsc_route and /root/fresh_arc_route independently audited C_1; the latter audited the contraction. The former supplied the boundary-Ext counterexample. /root/fresh_nakayama_route located and checked the Ringel--Zhang antecedent; /root read the load-bearing passages.

## 1. Setting

Let A have basis 1,a,b,c,w0,w1, with ac=ba=w0 and bc=ca=w1,
all other radical-generator products zero. The proof works over every
field, not only in characteristic two. Put J=rad A and W=J^2. Then

    J^3=0,    J b=0,    soc(_A A)=kb direct_sum W,
    b A=kb direct_sum W,     b J=W.

Let

    C1 = [[A,0],[DA,A]].

Its left projectives are Q=P0=(A,DA) and P1=(0,A). The first is
injective; the second is not. We prove that every finite left
semi-Gorenstein-projective C1-module is projective. We use the fact that A is left semiGP-free. An independent contraction proof
and the stronger published two-Ext theorem are included below.

## 2. Positive A-Ext is annihilated by right multiplication by b

For every finite left A-module U and every n>0,

    Ext_A^n(U,A) b = 0.                               (1)

Take a minimal A-projective resolution. Its nth positive syzygy is
a submodule of J A^r and is consequently annihilated by J^2. Any map
from this syzygy to A has image contained in J: otherwise its image
contains a unit and is all of A, contradicting J^2 A=W nonzero.

A cocycle in Hom_A(P_n,A) factors through this positive syzygy.
Every one of its values therefore lies in J. Since J b=0, right
multiplication by b kills the cocycle itself, hence its Ext class.
This proves (1) without any rigidity or semiGP assumption on U.

Dualizing the standard Tor--Ext identity, (1) says

    b Tor_n^A(DA,U)=0,                  n>0.           (2)

Here the Tor group is a left A-module through the left action on DA.

## 3. The final projective multiplicities stabilize

Let X be semiGP over C1. Write its minimal resolution as

    P_n = Q^{alpha_n} direct_sum P1^{beta_n}.

The target P1 is a summand of C1, so Hom_C1(P_*,P1) is exact in all
positive cohomological degrees. Since Hom_C1(Q,P1)=0, this is a
complex of right A-free modules A^{beta_n}; its maps are left
multiplication by the A-diagonal coefficient matrices of the original
resolution.

Every such coefficient is radical, and J b=0. Hence (kb)^{beta_n}
lies in the kernel at the nth term, and for n>=1 exactness puts it
inside the preceding image. Modulo W, that image is spanned by at
most beta_(n-1) top-coordinate vectors. Therefore

    beta_n <= beta_(n-1),                  n>=1.

The nonnegative integer sequence stabilizes at some t. At every
sufficiently large index, the preceding image modulo W both contains
the t-dimensional b-coordinate space and has dimension at most t.
It is therefore exactly that space. It follows that each sufficiently
late diagonal matrix has the form

    D_n = b B_n + W_n,                                 (3)

where B_n is an invertible t-by-t scalar matrix and W_n has entries
in W. Matrix conventions may transpose B_n, but do not affect its
invertibility or the following left-module calculation.

## 4. W perturbations do not remove the b action on homology

Consider the homological A-free diagonal complex with terms A^t and
differentials given by right multiplication by the matrices (3).
Since all entries are in soc(_A A), every differential kills J A^t.
Its map on the top is injective because B_n is invertible. Hence

    ker D_n=J A^t.

The image of D_(n+1) is a t-dimensional subspace of (kb+W)^t which
projects isomorphically onto (kb)^t modulo W^t. In particular it is
disjoint from W^t. Consequently

    H_n = J A^t / im D_(n+1),
    rank_k(b:H_n->H_n)=2t.                            (4)

Indeed bJ=W and dim W^t=2t, and the disjointness just established
means none of that image disappears in the quotient. This proves
the needed assertion even with arbitrary W perturbations. One may
also identify the quotient with (J/kb)^t by a transvection on the
semisimple b-summand, but no such identification is needed.

## 5. The exact layer sequence supplies the contradiction

The degree-zero vertex of the C1-resolution is a minimal A-projective
resolution F_* of U=X_0, with F_n=A^{alpha_n}. At vertex one, there
is a short exact sequence of homological complexes

    0 -> DA tensor_A F_* -> (P_*)_1 -> G_* -> 0,       (5)

where G_n=A^{beta_n} with exactly the diagonal differentials used
in Sections 3--4. The first summand is a subcomplex because no map
Q->P1 exists. The middle complex has zero positive homology, being
the vertex-one part of an actual projective resolution.

Thus for every n>=2 the long exact sequence of (5) gives

    H_n(G_*) = H_(n-1)(DA tensor_A F_*)
             = Tor_(n-1)^A(DA,U).                     (6)

This is an isomorphism of left A-modules. The right-hand side is
killed by b by (2), whereas (4) gives b-rank 2t on the left-hand side
at all sufficiently large n. Hence t=0.

There is therefore a syzygy Y of X whose entire remaining minimal
C1-resolution uses only Q. By the [induction equivalence](2026-09-09-165909-mixed-self-extensions-and-infinite-replicated-tails.md), Y=C1 e0 tensor_A V for a semiGP A-module
V. Since A is left semiGP-free, V is projective, and Y is projective
over C1. Thus X has finite projective dimension. A finite-pd semiGP
module over any finite-dimensional algebra is projective: if its
minimal resolution terminated in positive degree, dual exactness
would force a radical map onto the final nonzero dual projective,
contradicting minimality. This completes the C1 proof.

In particular, the strip-induction reduction excludes every forward
minimum-width-two tail of a nonprojective self-orthogonal B=T(A)
module. This assertion concerns arbitrary module dimension. The
backward-tail passage requires separate right-module information.

## 6. The direct b-annihilation propagation is false

For C_m with m>=2, the analogue of the right-hand side in (6) is
the dual of a boundary-target Ext group over C_(m-1), not automatically
an Ext group over A. Such positive boundary Ext groups need not be
annihilated by b.

Already for R=C1, choose the injective-envelope embedding

    i:A -> (DA)^3,
    i(x)=(x b*, x w0*, x w1*).

The star notation denotes the coordinate dual basis. This map is
left A-linear. On soc(_A A)=span(b,w0,w1), its three coordinates
identify the three independent socle vectors with the socles of
the three DA summands. Since the socle is essential, i is injective.

Use i at vertex one to embed P1=(0,A) into Q^3=(A^3,(DA)^3), and
let V be the cokernel. Then

    0 -> P1 -> Q^3 -> V -> 0                           (7)

is a minimal projective resolution: P1 lies in the radical of Q^3,
and V is generated by the three degree-zero vertices. Since
Hom_R(Q,P1)=0, (7) gives

    Ext_R^1(V,P1)=End_R(P1)=A

as a right A-module. Its right b-action is nonzero, taking the
identity map to right multiplication by b.

This explicitly refutes the assertion that arbitrary positive
boundary-target Ext over a replicated algebra is killed by b.
The module V is not semiGP, so it does not refute semiGP-freeness of
any replicated algebra. Also, its projective dimension is one, so
this example alone does not refute an eventual-annihilation statement.
What fails is the direct reuse of (1) at the next replicated stage.
The [eventual propagation theorem](2026-09-09-170642-semi-gorenstein-projective-freeness-of-all-finite-replicates.md)
now supplies that missing control, with threshold n>=m+1 on C_m.

All proofs are symbolic; no module census or algebra computation is used.

## 7. Independent contraction proof for left A-modules

### The simple module is not semi-Gorenstein-projective

Write W=span(w0,w1), S=kb, and J=rad A. As left modules,

    J = S direct_sum R,
    R=span(a,c,w0,w1),
    soc(_A A)=S direct_sum W.

The top of R has dimension two and its radical is W. Maps factoring
from this top into the three-dimensional socle of A show
dim Hom_A(R,A)>=6. Also dim Hom_A(S,A)=3. Hence

    dim Hom_A(J,A)>=9.

A left endomorphism of A is right multiplication by an element r.
Its restriction to J is zero exactly when Jr=0, namely when
r belongs to the three-dimensional left socle. Thus the restriction
Hom_A(A,A)->Hom_A(J,A) has rank three, and the projective-cover
sequence of the simple module gives

    dim Ext_A^1(k,A)>=6>0.

All these spaces and dimensions use the left-module convention.

### Why no simple summand forces socle equal to radical

Let M be semi-Gorenstein-projective and K=Omega M be the kernel of a
minimal cover A^n->M. Dimension shifting makes K semi-Gorenstein-
projective too. A simple direct summand of K would contradict the
positive Ext group just computed.

Since K is contained in J A^n and J^3=0, one has J^2K=0. Therefore
JK is contained in soc K. Conversely, if x belongs to soc K but not
JK, choose a linear functional on the top K/JK nonzero on its class.
It gives an A-linear map K->k which retracts the inclusion of the
simple submodule kx, after normalization. Thus kx would split off.
Consequently

    soc K = JK.

This supplies the required module-theoretic splitting justification;
it does not treat an arbitrary vector-space complement as a submodule.

### Coordinate bounds

Write T=K/JK and t=dim T. Each element x of K, in coordinate i of A^n,
has the unique expression

    x_i = alpha_i(x) a + beta_i(x) b + gamma_i(x) c + w_i(x).

The three coefficient vectors alpha,beta,gamma descend to linear maps
from T to k^n, because JK is contained in W^n. If alpha(x)=gamma(x)=0,
then x belongs to (kb+W)^n=soc(A^n), hence to soc K=JK. Therefore

    T -> k^n direct_sum k^n,  x -> (alpha(x),gamma(x))

is injective. Let V be the span of the images of alpha and gamma in
k^n, with v=dim V. It follows that t<=2v.

Every functional theta:T->k determines an A-map K->kb. The equality
Ext_A^1(M,A)=0 makes every such map the restriction of an A-map
F:A^n->A. Write F using right multiplication by entries r_i, and let
lambda_i be their scalar coefficients. Products of two radical
elements land in W, so the a,b,c coefficients of F(x) are respectively

    lambda(alpha(x)), lambda(beta(x)), lambda(gamma(x)).

Because the restriction has image in kb, lambda vanishes on V. Its
b coefficient realizes theta. Thus every functional on T is obtained
by composing beta with a functional on k^n/V. The dual map is onto,
so

    T -> k^n/V,  x -> beta(x) mod V

is injective. This yields t<=n-v. No assumption is made that every
lambda in V-perp extends: extension of all theta only supplies the
necessary surjectivity just used.

Combining t<=2v and t<=n-v gives t<=2n/3.

### Termination and projectivity

Apply the same argument to every syzygy. The minimal generator numbers
are nonnegative integers bounded above by (2/3)^i beta_0, so some
syzygy is zero. If M were nonprojective, choose the last nonzero
syzygy. It would be a nonzero projective submodule of J A^n for the
preceding cover. This is impossible: J^2 annihilates J A^n, whereas
J^2 acts nontrivially on every nonzero free A-module; every finite
projective over this local algebra is free. Therefore M is projective.


## 8. Stronger published detection on both sides of A

### Exact primary source

Claus Michael Ringel and Pu Zhang, *Gorenstein-projective modules over short
local algebras*, Journal of the London Mathematical Society (2) 106(2)
(2022), 528--589, DOI [10.1112/jlms.12577](https://doi.org/10.1112/jlms.12577).
The author's publication list identifies the June 1, 2022 revision with
this publication. The exact arXiv version checked is
[1912.02081v6](https://arxiv.org/abs/1912.02081v6), revised June 1, 2022.

Local source:

    references/items/arxiv/1912.02081v6/source/arxiv-source.tex

Locators:

* Lines 110--126: finite LEFT modules; finite-dimensional local k-algebras,
  k an arbitrary field, with A/J=k; short means J³=0.
* Lines 166--174: semi-Gorenstein-projective means Ext_A^i(M,A)=0 for every
  i>=1.
* Lines 305--308, Theorem 1.4: if a non-self-injective short local algebra
  has an indecomposable nonprojective module that is semi-Gorenstein-projective
  or infinity-torsionfree, then J²=soc(_A A)=soc(A_A), in addition to its
  numerical Hilbert-type restrictions.
* Lines 1128--1139, Corollary 4.4: the existence of ANY nonprojective
  reflexive module likewise forces J²=soc(_A A)=soc(A_A).
* Lines 221--232: the stated reduction from a nonprojective module N with
  Ext_A^1(N,A)=Ext_A^2(N,A)=0 to the nonprojective reflexive module Ω²N.
* Lines 715--727, Lemma 3.1 and proof: a finite module of finite projective
  dimension over a local artinian ring is projective.

These are readable TeX passages, so no PDF extraction or page rendering was
needed. The local Gao--Lu--Zhang survey, arXiv:2505.12637v1, lines 1839--1842,
first pointed to Theorem 1.4. The assertions here were then checked against
the Ringel--Zhang source itself.

### Application to the host, with sides retained

Let A have basis 1,a,b,c,w0,w1 and radical multiplication

    ac=ba=w0,  bc=ca=w1,

with all other products of radical basis elements zero. This presentation
makes sense over every field. Its radical J satisfies

    J²=span(w0,w1), J³=0,
    soc(_A A)=span(b,w0,w1),
    soc(A_A)=span(w0,w1).

In particular A is split local and not self-injective, and its left socle
properly contains J². Theorem 1.4 therefore excludes every indecomposable
nonprojective LEFT semi-Gorenstein-projective module. By decomposition, all
finite LEFT semi-Gorenstein-projective modules are projective.

Apply the same theorem to A^op to obtain the RIGHT assertion. The theorem
requires equality of both socles with J², so its contradiction still uses
the original left-socle defect, now the right-socle defect of A^op. No
identification A≅A^op is used; their socle dimensions actually differ.

Thus the qualitative theorem has an exact literature antecedent over every
field, including the characteristic-two field used for the symmetric host.

### Stronger finite detection available from the same source

For this A and any finite left module N,

    Ext_A^1(N,A)=Ext_A^2(N,A)=0  implies N is projective.      (1)

Indeed if N were nonprojective, the source's reduction at lines 221--232
would give a nonprojective reflexive module Ω²N. Corollary 4.4 would then
force soc(_A A)=J², contradicting b in soc(_A A) outside J². Applying this
argument to A^op gives the identical conclusion for finite right modules.

Likewise all finite reflexive modules are projective on both sides. The
source states the reflexive restriction without an indecomposability
hypothesis, and the reduction explicitly retains nonprojectivity; alternatively
one can take a nonprojective indecomposable summand and use Lemma 3.1 to
exclude a terminating projective resolution.

The statement (1) is the literature consequence obtained by joining those
exact source assertions. It is stronger than qualitative all-degree freeness.
The new direct contraction proof's numerical inequality
β_(i+1)<=2β_i/3 was not asserted to occur in the checked source passages.
This check does not certify novelty of that inequality or of its proof.


## Canonical implications

Over every field, the duplicated algebra C_1 in Section 1 has no
nonprojective finite left semi-Gorenstein-projective modules. This is
proved/agent, with two independent audits. The result for A on both sides,
and its stronger two-Ext detector, are proved/literature consequences of
Ringel--Zhang at the exact locators above. The contraction proof was
obtained independently before that source match and is retained with its
provenance; no novelty is claimed for its qualitative conclusion.

The C_1 proof closes forward minimum-width-two tails in the Tachikawa
host reduction. Its [all-replicated extension](2026-09-09-170642-semi-gorenstein-projective-freeness-of-all-finite-replicates.md)
now excludes every forward tail. The corresponding right-module
assertion remains separate, and neither result is a complete classical
conjecture resolution. The counterexample in Section 6 only refutes
all-positive boundary-Ext annihilation; it does not refute eventual
annihilation or semi-Gorenstein-projective-freeness. No data files were
produced.

The [subsequent universal boundary-map proof](2026-09-09-170642-semi-gorenstein-projective-freeness-of-all-finite-replicates.md) proves the eventual annihilation left open in Section 6, with a uniform threshold, and establishes freeness for every finite replicate.
