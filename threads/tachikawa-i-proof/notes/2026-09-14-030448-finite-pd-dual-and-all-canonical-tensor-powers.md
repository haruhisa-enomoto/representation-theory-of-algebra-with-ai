# A finite-pd regular dual controls all canonical tensor powers

Date: 2026-09-14T03:04:48+09:00
Agent: /root
Status: proved/agent; the endomorphism comparison used below is proved/literature

Let A be finite-dimensional over any field, W=DA, and
E=Hom_A(W,A), with its canonical actions (a h b)(w)=h(w a)b.
Assume

    Ext_A^{>0}(W,A)=0,
    pd_(Aop) E <= d < infinity,          d>=0.              (1)

The projective-dimension condition concerns the right module E.
No finite projective dimension on the left is assumed. It is an
extra condition, equivalent to finite left injective dimension of
W tensor_A W, and has not been established universally.

Under (1), every derived power of W and every derived power of E
is concentrated in degree zero. This closes the third-power
obstruction for the canonical endomorphism algebra in this branch,
but does not force A to be self-injective. Section 4 gives a
separate unconditional warning about trying to prove finite pd of
E first: for left Kasch A that condition already implies
self-injectivity without a Tachikawa hypothesis.

## 1. The finite-pd tensor-evaluation input

For every finite right module Y of finite projective dimension,
[Claim 4's tensor-evaluation argument](2026-09-13-224623-both-traces-and-the-supported-dual-resolution.md),
section 1, gives

    Y tensor_A^L E ~= RHom_A(DY,A),
    Tor_i^A(Y,E)=0 for i>0,
    Ext_A^i(DY,A)=0 for i>0.                               (2)

The first object is consequently the ordinary module
Y tensor_A E=Hom_A(DY,A). Only the first hypothesis of (1)
is needed for (2).

These identifications retain an additional left action on Y
when Y is a finite bimodule. To check this without lifting an
action to a minimal resolution, start with a finite-termwise
projective A-bimodule resolution of Y and truncate it after
pd_(Aop) Y steps. The last syzygy is projective on the right,
although it need not be projective as a bimodule. The resulting
bounded complex R has its actual left action and is a right
projective resolution. Its dual DR is a bounded left injective
coresolution of DY. Each term is regular-Hom acyclic by the
first hypothesis of (1). The natural maps

    R^j tensor_A E ~= Hom_A(DR^j,A)

prove (2) compatibly with both outer actions. This is a bounded
acyclic-complex argument, not an assertion about an unbounded
injective coresolution.

If pd_(Aop) Y<=a, tensor a finite projective resolution of Y
with E. By (2) it remains exact. All its terms are in add(E)
on the right, and have projective dimension at most d. Hence

    pd_(Aop)(Y tensor_A E) <= a+d.                         (3)

The integer bound permits E=0 without choosing a convention for
the projective dimension of the zero module.

## 2. All pure powers, with their dimensions bounded homologically

Put E_0=A and, for r>=1, let E_r be the ordinary r-fold tensor
power of E. Induction using (2)--(3) proves

    E tensor_A^L ... tensor_A^L E ~= E_r,
    pd_(Aop) E_r <= r d.                                   (4)

In particular the induction does not presume that E is flat on
its left side. It applies (2) to the right finite-pd module E_r.

Taking k-duals of the bimodule identity in (2), with Y=E_r,
gives

    W tensor_A^L D E_r ~= D E_(r+1).                       (5)

Starting from D E_0=W, this identifies every canonical power.
For m>=1, put W_m=W tensor_A ... tensor_A W with m factors.
Then, as derived bimodule objects,

    W tensor_A^L ... tensor_A^L W ~= W_m ~= D E_(m-1),
    id_A W_m <= (m-1)d,
    RHom_A(W_m,A) ~= E_m, concentrated in degree zero.     (6)

The last line is again (2), now with Y=E_(m-1). Associativity
of derived tensor and concentration in (4) and (6) also give
for all r,s>=1 and i>0,

    Tor_i^A(E_r,E_s)=0,       E_r tensor_A E_s=E_(r+s),
    Tor_i^A(W_r,W_s)=0,       W_r tensor_A W_s=W_(r+s).     (7)

In the case d=0, all E_r are projective right modules and
all W_m are injective left modules. There is no assertion
that these powers are faithful, nonzero, or generators.

Nor does (7) concern mixed products E_r tensor_A^L W_s or
W_s tensor_A^L E_r. For example

    D Tor_i^A(E,W) = Ext_(Aop)^i(E,A),

which is not the given Tachikawa hypothesis. No inverse-bimodule
or evaluation-isomorphism conclusion follows from the pure-power
calculation.

## 3. The canonical endomorphism algebra now has full vanishing

Set M=A direct_sum W and Gamma=End_A(M)^op, with ordinary
composition and left modules. Under the first hypothesis of
(1), M is a self-orthogonal generator-cogenerator. The already
checked [endomorphism comparison](2026-09-13-195402-the-canonical-endomorphism-host-retains-the-third-power.md)
then gives

    domdim Gamma=infinity,
    Ext_Gamma^i(D Gamma,Gamma)=Ext_A^i(W_2,A),       i>0.    (8)

For the exact source, Hongxing Chen and Changchang Xi,
*Virtually Gorenstein algebras of infinite dominant dimension*,
arXiv:2509.04990v1, `source/VGADM-arxiv.tex`, lines 431--451,
contains the lemma labelled WG and its proof. Those lines were
reread for this application. The linked note checks its
composition and opposite-ring convention.

Equation (6) at m=2 makes the right side of (8) zero. Thus

    Ext_Gamma^{>0}(D Gamma,Gamma)=0.                        (9)

For this conclusion alone, finite id_A W_2 suffices: dimension
shifting through a finite injective coresolution, whose terms
belong to add(W), already gives Ext_A^{>0}(W_2,A)=0. The
power calculation additionally controls every subsequent pure
tensor power, rather than just this first obstruction.

No finite projective dimension of Hom_Gamma(D Gamma,Gamma)
has been proved here. Therefore (9) does not authorize iterating
the finite-pd hypothesis through an endomorphism-algebra tower.
Nor is infinite dominant dimension a proof of self-injectivity.

## 4. Projective duals and the Kasch boundary

This section does not assume any Ext vanishing. Suppose first
that E is projective as a right A-module. Its regular dual

    P=Hom_(Aop)(E,A)

is projective on the left. The evaluation f:W->P induces an
isomorphism f*:P*->E. Indeed the evaluation map E->E** is an
isomorphism for projective E, and the usual evaluation identity
f* composed with that map is id_E. If B=coker f, exactness of
regular Hom consequently gives

    Hom_A(B,A)=0.                                         (10)

If A is left Kasch, every simple left module embeds in A.
Every nonzero finite module then admits a nonzero map to A,
by taking a simple quotient and its embedding. Equation (10)
forces B=0. The epimorphism f splits since P is projective,
so W=ker f direct_sum P. Any map ker f->A now extends to W
and is killed by the defining evaluation kernel. Thus
Hom_A(ker f,A)=0; the same Kasch argument makes ker f=0.
It follows that W is projective and A is self-injective.

For left Kasch A, every finite right module of finite projective
dimension is projective. The minimal-resolution proof is given
in [the finite-pd trace note](2026-09-13-213915-finite-projective-dimension-of-the-canonical-trace.md),
section 4: the last radical differential kills a nonzero element
of its final projective term supplied by the left Kasch socle.
Combining that fact with the preceding argument proves

    pd_(Aop) Hom_A(DA,A)<infinity
       iff A is self-injective,       for left Kasch A.    (11)

The converse uses projectivity of DA over a self-injective A.
In particular (11) applies to every finite-dimensional local
algebra. Proving the finite-pd assumption in the local Tachikawa
problem is already the desired conclusion in another form;
it is not an independently justified preliminary reduction.

For general A, (10) does not force B=0. Also, the evaluation
argument alone does not identify B with P/JP, for
J=tr_A(W,A), or make B a projective generator over a quotient
annihilating ker f. Thus the quotient-amplitude lemma of
Claim 11 has not been applied universally by replacing its
unit assumption with projectivity.

## Source check on a possible structural shortcut

The local catalog was checked for the broader Morita-algebra
characterizations. Cigdem Yirtici, *Gendo-Frobenius algebras and
comultiplication*, arXiv:2012.13758v3, was then fetched as versioned
TeX and cataloged by the repository helper. The official arXiv
record lists v3 as current. Exact source `arxiv-source.tex`,
lines 174--194, requires a one-sided regular-module isomorphism
for the gendo-Frobenius characterization. Its Morita-algebra
characterization retains both faithfulness of the appropriate
left E and domdim A>=2. Lines 219--240 provide an automorphism
twist of the bimodule under the stronger gendo-Frobenius premise.
These statements do not supply the missing premises merely
from projectivity or finite pd of the right module E.

## Canonical implications

Claim 12 gives all-degree pure-power propagation under finite
right pd of E, with the linear bounds (4)--(6), and closes
the canonical endomorphism algebra's third-power gap in that
branch. This does not establish the finite-pd condition or
eliminate a hypothetical counterexample. Claim 3 already
shows that such a counterexample with finite right pd of E
would have infinite right finitistic dimension.

The independent Kasch result (11) identifies a particularly
important limit of this strategy. No universal finite-pd,
factorization, or self-injectivity theorem has been proved.
The full Tachikawa I goal remains open. No novelty claim,
algebra-engine computation, data file, or manuscript edit is
involved.
