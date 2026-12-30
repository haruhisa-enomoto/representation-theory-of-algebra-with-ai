# Gendo-symmetric hosts for finitistic dimension, Wakamatsu tilting and Gorenstein symmetry

Date: 2026-09-18T21:56:55+09:00
Agent: /root
Status: proved/agent; no independent audit, owner check or certified publication novelty
Scope: finite-dimensional algebras over an arbitrary fixed field k; right modules unless a side is displayed

## 1. A common reduction for several conjectures

For a nonzero algebra A, let S=T(A)=A direct_sum DA be its ordinary
symmetric trivial extension. Regard A as a right S-module through
S->A, and put

    B(A)=End_S(S direct_sum A),                          (1)

with composition multiplication. This is gendo-symmetric, meaning an
endomorphism algebra of a generator over a symmetric algebra. It has
dimension 5 dim_k A and twice as many simple types as A, and is connected
when A is connected.

Each of the following universal conjectures over k is equivalent to its
restriction to the algebras B(A), and therefore to its restriction to
gendo-symmetric algebras:

- little finitistic dimension;
- big finitistic dimension, allowing arbitrary modules in the supremum;
- Wakamatsu tilting, also with any fixed bound on the input projective dimension;
- boundedness of the number of indecomposable summand types of a self-orthogonal module;
- Proj=Inj, in its Wakamatsu-module rank formulation;
- Gorenstein symmetry.

These are separate reductions, not equivalences between the six conjectures.
They do not establish any previously missing implication among them or
resolve any of the conjectures. The actual embedding and dimension controls
below are the reusable conclusions.

The construction is chosen for unrestricted module transport. The input A
in (1) is the inflated quotient module, not an induced regular-orthogonal
module over a cyclic cover. The eventual target is gendo-symmetric and
generally not self-injective. No regular Ext-vanishing hypothesis on the
modules being transported will be needed.

## 2. The endomorphism algebra and its two quotients

Let e and f select S and A, respectively. Then e+f=1 and

    eBe=S,       eBf=DA,       fBe=A,       fBf=A.        (2)

For example, Hom_S(A,S) is the annihilator of DA in S, namely DA.
The product (eBf)(fBe) is the DA ideal in S, whereas
(fBe)(eBf)=0. Explicitly,

    [(a,phi), psi; b,c] [(a',phi'), psi'; b',c']
      = [(aa', a phi'+phi a'+psi b'), a psi'+psi c';
          b a'+c b', cc'] .                            (3)

All dual actions here are the standard A-bimodule actions on DA.
Formula (3) follows by composing the four kinds of maps between S and A.
It gives two quotient homomorphisms

    pi_e:B->A,   pi_e([(a,phi),psi;b,c])=a,
    pi_f:B->A,   pi_f([(a,phi),psi;b,c])=c.             (4)

Their kernels are BfB and BeB, respectively. These two quotients serve
different purposes below; they must not be interchanged.

As a left A-module, with A=fBf,

    _A fB = A direct_sum A.                            (5)

As a right A-module, Bf=DA direct_sum A. The S summands of S direct_sum A
give s(A) indecomposable projective types, and the inflated A summands
give another s(A). No nonzero inflated projective A-module is projective
over S: each nonzero projective S-module has a nonzero product with DA,
while the inflated module is annihilated by DA. This proves the count in
section 1. Connectedness follows from connectedness of S and the
surjection S->A, which attaches every additional summand to the S part.

The modules eB and Be are projective-injective. For instance,
Be=Hom_S(S,S direct_sum A)=S direct_sum A and symmetry of S gives

    D(Be)=D(S direct_sum A)=Hom_S(S direct_sum A,S)=eB.  (6)

The dual equality also holds. This verifies directly the injectivity
needed below without relying on a general homological conjecture.

## 3. Exact embedding with projective dimensions unchanged

Define

    F:Mod-A -> Mod-B,          F(M)=M tensor_A fB.

This functor is exact by (5), preserves projectives, and satisfies
(FM)f=M. Induction--restriction adjunction and an induced projective
resolution give, for all modules M,N, every right B-module Z, and n>=0,

    Ext_B^n(FM,Z)=Ext_A^n(M,Zf),
    Ext_B^n(FM,FN)=Ext_A^n(M,N).                        (7)

In particular F is fully faithful and

    pd_B FM=pd_A M,                                    (8)

including infinity. The upper inequality follows from an induced
projective resolution; the lower inequality follows by testing (7) on
FN for all N. This proof also covers infinitely generated modules.

Consequently

    findim_R A <= findim_R B(A),
    Findim_R A <= Findim_R B(A).                        (9)

Thus either right finitistic-dimension conjecture restricted to the
algebras (1) implies its unrestricted universal version. The reverse is
just restriction. The unrestricted universal left and right assertions
are equivalent by taking opposites. The gendo-symmetric class is also
closed under opposites; no fixed-algebra side symmetry is assumed.

This is stronger information than merely realizing A as an idempotent
corner: projective dimensions of all the transported modules are equal.
There is no claim here that finite global or finitistic dimension passes
from arbitrary idempotent corners to their ambient algebras.

## 4. Self-orthogonal and Wakamatsu modules

For a finite right A-module T put

    U=FT direct_sum eB.

Since eB is projective-injective, (7) gives

    Ext_B^{>0}(U,U)=0 iff Ext_A^{>0}(T,T)=0,
    pd_B U=pd_A T.                                    (10)

Full faithfulness preserves indecomposable types and their distinctions.
An indecomposable summand of FT cannot be a summand of eB: the top of
FT is supported at the f vertices, whereas those of eB are supported at
the e vertices. Therefore, writing |T| for its number of distinct
indecomposable summand types,

    |U|-s(B)=|T|+s(A)-2s(A)=|T|-s(A).                 (11)

Equation (11) transports every boundedness counterexample to B(A).

Suppose now T is Wakamatsu tilting: it is self-orthogonal and there is a
Hom_A(-,T)-exact coresolution 0->A->T_0->T_1->... by add(T).
Applying F gives an exact coresolution of fB by add(FT), which remains
Hom_B(-,FT)-exact by adjunction. It is also Hom_B(-,eB)-exact because
eB is injective. Add the split coresolution of eB to obtain a proper
add(U)-coresolution of B. Thus U is Wakamatsu tilting. Equation (11)
then transports every Proj=Inj rank defect.

Moreover,

    U is classical tilting iff T is classical tilting. (12)

The forward lift of a finite coresolution is the same argument. For
descent, use pi_f, and regard Q_f=B/BeB as a B-A bimodule. From (7)'s
induced resolution, for every M one has

    FM tensor_B Q_f=M,       Tor_i^B(FM,Q_f)=0 (i>0).

Also eB tensor_B Q_f=0, with zero positive Tor since eB is projective.
Thus all terms of a finite add(U)-coresolution of B are Tor-acyclic for
- tensor_B Q_f. Starting at the finite right endpoint and dimension
shifting backward shows that all its intermediate kernels are also
Tor-acyclic. Tensoring produces an exact finite add(T)-coresolution of A.
Self-orthogonality and finite projective dimension descend by (10),
so T is tilting. This proves (12), and gives the Wakamatsu-conjecture
reduction, preserving every fixed projective-dimension bound.

This finite-tail descent does not assert that arbitrary infinite
coresolutions descend: the argument needs its finite endpoint.

## 5. The oriented Gorenstein-symmetry transfer

The key one-sided facts are

    id(_A A)<infinity iff id(_B B)<infinity,             (13)
    id(A_A) <= id(B_B).                                 (14)

If d=id(_A A)<infinity, the proof gives id(_B B)<=2d+2.
We do not infer an exact equality of these dimensions.

Write jN for a right A-module inflated through pi_e. Directly from (3),
there are exact sequences

    0 -> F(DA) -> eB -> jA -> 0                         (15)

of right B-modules and

    0 -> Bf -> Be -> j_l A -> 0                        (16)

of B-A bimodules, where j_l A is the quotient through pi_e, with its
left B action. In (16) the injection is right multiplication by the
element 1 in fBe=A; at its two components it includes DA into S and
identifies A with A. Thus (16) is a projective resolution on the left.
Dualizing (16) and using (6) gives

    0 -> j(DA) -> eB -> D(Bf) -> 0                     (17)

as right B-modules. The right injectives have additive generator
DB=D(Be) direct_sum D(Bf)=eB direct_sum D(Bf).

We need the following detection property:

    pd_A N <= pd_B jN.                                 (18)

To see it, tensor (16) with jN. Its f component is zero and its e
component is N, so Tor_i^B(jN,j_l A)=0 for every i>0 and
jN tensor_B j_l A=N. A finite B-projective resolution therefore tensors
to an A-projective resolution of N of no greater length. This proves
(18), without invoking a general recollement theorem.

Set d=pd_A DA=id(_A A). If d is finite, (8) and (15) give
pd_B jA<=d+1. A length-d A-projective resolution of DA, inflated through
pi_e, now gives

    pd_B j(DA)<=2d+1.

Equation (17) yields pd_B D(Bf)<=2d+2. Along with (6), this proves the
forward direction of (13) and its bound.

Conversely, finite id(_B B) means DB has finite right projective
dimension. Thus D(Bf) does, and (17) makes j(DA) have finite projective
dimension. Equation (18) forces pd_A DA finite, proving the reverse
direction of (13).

For (14), apply (7) with Z=B. Since Bf=DA direct_sum A as right
A-modules and DA is injective,

    Ext_B^n(FM,B)=Ext_A^n(M,A)                for n>0.  (19)

Testing all finite M gives (14). Notice that (13) concerns the left
regular module whereas (19) concerns the right one; these sides are
kept separate throughout.

Suppose Gorenstein symmetry holds for every algebra B(A). If id(_A A)
is finite, (13) makes id(_B B) finite. Symmetry for this B makes
id(B_B) finite, and (14) makes id(A_A) finite. To start instead with
finite id(A_A), apply the same construction to A^op. This proves
universal GSC from its restriction to (1). The other implication is
restriction, completing the final reduction in section 1.

## 6. What the transport does not give

The finitistic-dimension and Wakamatsu reductions use different extra
information: the former transports arbitrary finite projective dimensions,
while the latter also transports proper coresolutions and detects finite
termination. Neither makes these two conjectures equivalent.

The method does not directly transport a strong-Nakayama witness. For
nonzero M, adjunction gives

    Hom_B(FM,eB)=Hom_A(M,DA)!=0.

Thus the degree-zero regular orthogonality required by SNC is destroyed.
Likewise, although (19) preserves positive regular Ext, its degree-zero
analogue contains the extra injective-cogenerator term. The statement
about all Ext groups in (7) concerns transported targets, not the whole
regular B-module in degree zero.

These are ordinary module constructions, without a finiteness assumption
on id(A) or a replacement of a module by a derived object in sections
2--4. The one-sided injective-dimension assumption is used only where
explicitly displayed in section 5.

## 7. Sources and novelty boundary

The general class and its duality (6) are classical. See Marczinzik,
*Gendo-symmetric algebras, dominant dimensions and Gorenstein homological
algebra*, [arXiv:1608.04212v2](https://arxiv.org/abs/1608.04212v2), local
`source/arxiv-source.tex`, lines 215--233, for the right-module conventions,
the identity D(Be)=eB, and the endomorphism characterization. The block
calculation and all transport arguments needed here were proved above.

Related endomorphism and recollement constructions occur in Chen--Fang--Xi,
*Mirror-reflective algebras and Tachikawa's second conjecture*,
[arXiv:2211.08037v2](https://arxiv.org/abs/2211.08037v2), published as
*Tachikawa's second conjecture, derived recollements, and gendo-symmetric
algebras*, Compositio Math. 160 (2024), 2704--2737. Local source lines
165--198 describe their gendo-symmetric starting setting and mirror
construction; lines 1217--1234 give finitistic-dimension estimates for
the resulting iterated algebras. These are relevant antecedents, not
evidence for the unrestricted-input reductions in section 1.

Local catalog/text checks and targeted public searches for gendo-symmetric
reductions of finitistic dimension, Wakamatsu tilting, boundedness and
Gorenstein symmetry did not establish an exact match for this package.
This is not an exhaustive literature or forward-citation audit. The
construction itself may have earlier appearances, and no publication
priority is claimed. None of these reductions is a conjecture resolution.

No algebra computation or data output is used. The proofs were checked by
the constructing agent only, including the two quotient orientations and
the finite-Tor descent.

## Canonical implications

Add one claim for this common construction and its six universal
restrictions; it is not subsumed by the existing right-Kasch reduction,
which has different structural conclusions. Update the ledger and map
with the actual broader scope requested by the owner. Preserve all open
implications among FDC, WTC, BC, PIC, SNC and GSC. No manuscript changes.
