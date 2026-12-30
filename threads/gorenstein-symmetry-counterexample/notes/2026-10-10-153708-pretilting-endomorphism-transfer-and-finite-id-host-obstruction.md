# A direct endomorphism transfer from finite-pd self-orthogonal modules

Date: 2026-10-10T15:37:08+09:00
Agent: assistant (pi; constructing agent)
Status: proved/agent; not independently audited or owner-checked; no publication novelty claim
Scope: ordinary finite-dimensional algebras over any fixed field k; finite right modules unless another side is displayed

The owner asked to begin the finite-pd self-orthogonality attack as a
possible intermediate route to ordinary GSC. The following transfer does
not require a Wakamatsu module, faithful balance, or a regular-module
coresolution over the original algebra. It supplies the prospective
finite regular side explicitly, rather than just a rank reformulation.
It remains conditional on a module not yet constructed.

## 1. Endomorphism-algebra criterion

Let U_A be a nonzero finite module, put E=End_A(U), with composition
multiplication, and use the natural bimodule _E U_A. Assume

    d=pd(U_A)<infinity,       Ext_A^{>0}(U,U)=0,
    t=id(_E U)<infinity.                                  (1)

Then

    id(_E E)<=d+t.                                        (2)

If additionally pd(_E U)=infinity, then

    id(E_E)=infinity.                                     (3)

In particular, if |U|>s(A), where |U| counts indecomposable summand types
and s(A) counts simple types, then (1) alone makes E an ordinary GSC
counterexample. Finite dimensionality of E is automatic.

### Proof of the finite side and the infinite-side test

Take a finite projective right A-resolution

    0 -> P_d -> ... -> P_0 -> U -> 0.

Self-orthogonality makes its Hom_A(-,U) sequence exact:

    0 -> E -> Hom_A(P_0,U) -> ... -> Hom_A(P_d,U) -> 0.     (4)

All maps are left E-linear, and every term after E belongs to add(_E U).
Each therefore has injective dimension at most t. Splitting (4) into
short exact sequences proves (2), by successive dimension shifts.

If id(E_E)=r were finite, every finite injective LEFT E-module would
have projective dimension at most r: they belong to add(D(E_E)). A
length-t injective resolution of _E U would then give it finite left
projective dimension (a bound r+t suffices). This contradicts the extra
hypothesis and proves (3).

## 2. Why summand excess supplies the infinite-side test

The following rank fact was established in
[boundedness-counterexample:80](../../boundedness-counterexample/CLAIMS.md#80-split-endomorphism-actions-obstruct-equivariant-repairs):

    pd(U_A)<infinity, Ext_A^{>0}(U,U)=0,
    pd(_End_A(U) U)<infinity
      ==> |U|<=s(A).                                    (5)

For clarity, its category-theoretic argument is included here as the
load-bearing mechanism, not an independent audit. Write perf A for the
homotopy category of bounded complexes of finite projective right
A-modules. The functor

    F=- tensor_E^L U : perf E -> perf A

is fully faithful: its unit is an isomorphism on E because
RHom_A(U,U) is E in degree zero, and this extends to all perfect objects.
If _E U is perfect, its left dual

    U^L=RHom_E(_E U,_E E)

is perfect as a right E-complex. Consequently the functor
L=- tensor_A^L U^L is a left adjoint to F on perfect categories. Since F
is fully faithful, the counit LF->Id is an isomorphism. Thus the induced
map K_0(perf E)->K_0(perf A) has a left inverse. These groups are free
of ranks s(E)=|U| and s(A), proving (5), over any field.

Summand excess therefore forces pd(_E U)=infinity. Applying section 1
gives both required regular dimensions of E. Unlike the earlier
four-corner Wakamatsu transfer, this construction uses E itself.

## 3. An equivalent-strength mixed-dimension formulation of GSC

For each fixed field k, universal ordinary GSC is equivalent to:

    For every finite-dimensional A and finite self-orthogonal U_A,
    pd(U_A)<infinity and id(_End_A(U) U)<infinity
      imply pd(_End_A(U) U)<infinity.                    (6)

Indeed, (2) and GSC give id(E_E)<infinity, and the injective-resolution
argument above proves the implication in (6).

Conversely, suppose (6) and let id(_A A)<infinity. Take the injective
right module U=D(_A A). Then pd(U_A)=id(_A A), it is self-orthogonal,
E=End_A(U) is naturally A, and _E U is injective. Statement (6) gives

    pd(_A DA)=id(A_A)<infinity.

Applying the same argument to opposite algebras gives GSC. This is an
equivalent-strength formulation, not a resolution. The conclusion in
(6) is finite endomorphism-side pd, not that an arbitrary U is tilting.
The latter would be false even for a proper projective summand of A.

Universal GSC consequently implies finite-pd Boundedness restricted to
modules with finite endomorphism-side injective dimension. This removes
the Wakamatsu hypothesis from the usable rank consequence in the
[previous scope clarification](2026-10-10-151507-gsc-and-finite-pd-boundedness-scope-clarification.md).
It still does not prove GSC_all=>unrestricted finite-pd Boundedness_all:
there is no argument supplying id(_E U)<infinity for an arbitrary
finite-pd self-orthogonal module or for a replacement preserving excess.

## 4. A finite-right-regular-id host cannot furnish an oversized input

There is an unconditional restriction on this route. If

    id(A_A)<infinity

and U satisfies (1), then |U|<=s(A). Thus an oversized input for the
direct endomorphism construction must have id(A_A)=infinity. In
particular it cannot live over a finite-global-dimension algebra.

To prove this, retain F and its right adjoint

    G=RHom_A(U,-).

Finite pd(U_A) makes G a functor D^b(mod-A)->D^b(mod-E). Since DA is an
injective right A-module, the natural dual-Hom identification gives

    G(DA)=Hom_A(U,DA)=DU.

The hypothesis t=id(_E U)<infinity says precisely that DU is perfect
as a right E-module. Finite id(A_A) puts A in thick(DA), using its finite
injective coresolution. Hence G(A) belongs to thick(DU), and is perfect.
It follows that G restricts to perf A->perf E. Since F is fully faithful,
its adjunction unit Id->GF is an isomorphism. Again K_0(perf E) is a
direct summand of K_0(perf A), giving |U|<=s(A).

This proof uses the RIGHT regular injective dimension of the host A.
It neither assumes nor proves symmetry for A.

## 5. Consequence for the actual cancellation and ordinary-realization routes

The current balanced cyclic input lives over an algebra B of global
dimension two. The bounded-coefficient triangular realizations in
boundedness claims 75 and 77 also have finite global dimension whenever
both original corners do. Indeed tensoring a corner with the finite
radical-square-zero line preserves finite global dimension, and an
ordinary triangular algebra over two finite-global-dimension corners has
finite global dimension for every finite coefficient bimodule.

The Chang--Tang disk construction takes a perfect presilting complex over
A to a finite-pd self-orthogonal module over A tensor_k R_N, preserving
summand excess after adjoining its specified disks. If A has finite
global dimension, so does this ordinary host: the line algebra R_N is
split and has finite global dimension. Thus any hypothetical oversized
output of these finite-global-dimension constructions necessarily has

    id(_End(U) U)=infinity.                             (7)

It might still refute finite-pd Boundedness, and might still admit a
DIFFERENT GSC transfer. Equation (7) only prevents treating its present
endomorphism-side injective finiteness as an automatic consequence of
ordinary realization. One cannot supply the missing GSC hypothesis
merely by adjoining the standard disks.

The relevant Chang--Tang source is *Tilting Completion and Full-Rank
Self-Orthogonal Modules*, arXiv:2608.20722v1, local TeX
`Tilting-completion-self-orthogonal.tex`, lines 368–685. The use through
opposites for right modules is recorded in boundedness claim 1. The
present argument concerns the additional endomorphism-side hypothesis,
not a re-audit of that source theorem.

## 6. Construction milestone retained

A sufficient target is now an ordinary finite-pd self-orthogonal U_A
with |U|>s(A) and finite id as a LEFT End_A(U)-module. No Wakamatsu or
faithfully balanced condition needs to be engineered. More generally
one can replace summand excess by an independent proof of infinite
left End_A(U)-projective dimension.

The finite-id-host argument excludes the current finite-global-dimension
outputs from meeting the oversized version of this particular test. A
singular host with infinite right regular id, or a further construction
changing the relevant endomorphism module, is needed for this transfer.
No such input is supplied here. Neither GSC nor finite-pd Boundedness has
been refuted by this checkpoint.

## Canonical implications

Add claim 82 in this thread for the direct endomorphism construction,
its equivalent-strength mixed-dimension formulation, and the finite-id
host restriction. Preserve boundedness claim 80 as the primary rank
lemma. Update the GSC ledger and active route map, without asserting the
unrestricted implication asked about by the owner. No manuscript work,
QPA calculation, or data/ output is involved.
