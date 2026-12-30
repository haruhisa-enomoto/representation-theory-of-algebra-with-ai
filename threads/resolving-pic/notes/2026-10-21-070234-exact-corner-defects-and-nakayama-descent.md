# Exact corner transport preserves defects and reflects Nakayama conditions

Date: 2026-10-21T07:02:34+09:00
Agent: /root/nakayama_extension; integrated by /root
Status: proved/agent; constructing work, not independently audited or
owner-checked.
Scope: Artin algebras over a common commutative Artin base, with its fixed
Matlis duality D. Applications to previously proved Nakayama counting
criteria retain those criteria's stated scope, in particular their
finite-dimensional-field hypotheses.

## Setup

Let e be an idempotent of A and put B=eAe. Assume

    Ae is projective as a right B-module,
    eA is projective as a left B-module.

Write

    L=Ae⊗_B−:mod B→mod A,       F=e(−):mod A→mod B.

Both are exact, L is left adjoint to F, and the adjunction unit gives
FL≅Id. In particular L is fully faithful. The second projectivity
assumption ensures F(proj A)⊆proj B. The functor L also preserves
projectives, either directly from L(B)=Ae or by adjunction with the exact
functor F.

Let (C_B,V_B) be a complete hereditary pair in finite B-modules, with core
add T_B, and assume proj B⊆add T_B. This last condition is automatic when
B is self-injective. Use [claim 39’s exact-adjoint transport](2026-10-21-064917-four-cycle-canonical-success-and-idempotent-transport.md) as an input:

    V_A=F^(-1)(V_B),
    C_A=add(proj A∪L(C_B)),
    add T_A=add(A⊕L(T_B)).                               (1)

The hypothesis needed there is satisfied because
F(proj A)⊆proj B⊆V_B. No independent recheck of that finite-completeness
construction is made here.

## Exact preservation of the counting defect

The transport in (1) satisfies

    |T_A|−s(A)=|T_B|−s(B).                               (2)

Indeed full faithfulness preserves indecomposability and distinguishes
nonisomorphic indecomposable modules. It also reflects projectivity in
this situation: if L(X) is A-projective, then X≅FL(X) is B-projective,
because F preserves projectives. Conversely a projective X has projective
L(X). Thus precisely the nonprojective indecomposable summands of T_B
produce new nonprojective summands in A⊕L(T_B). All images of projective
summands are already in add A. There are |T_B|−s(B) new summands, proving
(2). Multiplicities are ignored throughout, as in the definition of |T|.

There are also exact image identities

    F(C_A)=C_B,       add F(T_A)=add T_B.                 (3)

For the first, apply F to (1), use FL≅Id, and use proj B⊆C_B. For the
second use proj B⊆add T_B. Here images are understood up to isomorphism
and additive closure; the reverse inclusions follow already from FL≅Id.

## Ext and Nakayama identities

For all finite B-modules X,Y and n≥0,

    Ext_A^n(LX,LY)≅Ext_B^n(X,Y).                         (4)

Apply the exact, projective-preserving functor L to a projective
B-resolution of X. The adjunction and FL≅Id identify its Hom complex into
LY with the original Hom complex into Y. In particular L preserves and
reflects rigidity, where rigid means Ext^1(X,X)=0. It likewise preserves
all positive self-orthogonality.

Let ν_A=D Hom_A(−,A) and ν_B=D Hom_B(−,B) be the Nakayama functors. There
is a natural isomorphism

    Fν_A L≅ν_B.                                        (5)

This calculation does not require self-injectivity. Indeed the tensor-Hom
adjunction gives a right A-module identification

    Hom_A(Ae⊗_B X,A)≅Hom_B(X,eA).

Applying F to its dual selects the e-component, and therefore

    Fν_A L(X)
      =eD Hom_B(X,eA)
      ≅D(Hom_B(X,eA)e)
      ≅D Hom_B(X,eAe)
      =D Hom_B(X,B).

All identifications respect the B-action and are natural in X. There is
no assertion that ν_A L≅Lν_B: the restriction by F in (5) matters.

## The known Nakayama hypotheses cannot be created by this enlargement

Suppose now that A and B are self-injective, so their Nakayama functors
are exact autoequivalences.

First, if the transported resolving class is Nakayama stable in the
one-sided form

    ν_A(C_A)⊆C_A,

then ν_B(C_B)⊆C_B. For X∈C_B, LX∈C_A, so (3) and (5) give
ν_BX≅Fν_A LX∈C_B. Similarly ν_A(add T_A)⊆add T_A implies
ν_B(add T_B)⊆add T_B. Thus imposing Nakayama stability on the transported
pair does not bypass the same condition on the original pair.

Second, suppose ν_A fixes the isomorphism class of every rigid A-module.
Then ν_B fixes the isomorphism class of every rigid B-module. Given rigid
X, equation (4) makes LX rigid. Hence ν_A LX≅LX, and applying F and (5)
gives

    ν_BX≅Fν_A LX≅FLX≅X.                                (6)

This applies directly to the existing rigid-module Nakayama criterion:
an exact corner enlargement into an algebra satisfying that criterion
already forces the original algebra to satisfy it. In its recorded
finite-dimensional scope, the criterion therefore proves counting for
the original algebra without obtaining any genuinely new case from
transport. In particular this obstruction covers a proposed target whose
Nakayama automorphism lies in the geometric identity component, via the
previously recorded implication that it fixes rigid modules. That
geometric implication is an input, not re-proved here.

Even the weaker property that ν_A fixes all indecomposable projectives
descends. For a projective B-module P, LP is projective and (5) gives
ν_BP≅P. Thus a weakly symmetric target cannot hide a nontrivial Nakayama
permutation of the original corner.

## Symmetric and homological completion boundaries

A symmetric target cannot have a nonsymmetric corner. If DA≅A as
bimodules, then

    DB=D(eAe)≅e(DA)e≅eAe=B

as B-bimodules. This conclusion does not even require the two projectivity
assumptions. The same observation applies to a fully faithful exact
adjoint embedding presented as a projective corner of a matrix algebra:
matrix algebras over a symmetric algebra and their projective corners
remain symmetric.

There is also no improvement to a finite-global-dimension target for a
nonsemisimple self-injective B under these exactness hypotheses. Equation
(4) implies gl.dim B≤gl.dim A whenever the latter is finite. A
self-injective Artin algebra of finite global dimension is semisimple:
in a finite projective resolution, the first nonzero projective syzygy is
also injective, so its inclusion splits; descending along the resolution
shows every module is projective.

These are obstructions to the specific transport construction, not claims
that arbitrary nonsymmetric or self-injective algebras have no useful
embeddings or covers of other kinds. No Cartan-completion argument is
used here.

## Consequence for the proposed counting attack

Equation (2) makes this an actual defect-preserving transport. However,
the most direct target conditions already known to settle the
self-injective case descend through it: Nakayama stability of the
transported class, fixation of all rigid modules, and symmetry. Thus a
hypothetical self-injective counterexample cannot be moved by this exact
corner construction into one of those positive classes. Any successful
completion would need a counting criterion not reflected by (4) and (5),
or a transport mechanism outside these exact-corner hypotheses.

No new counting inequality is established. The new structural constraint
is the Nakayama sandwich identity together with its descent consequences,
which explains why the defect-preserving identity alone does not produce
a self-injective-to-symmetric or Nakayama-stable reduction.

## Provenance and handoff

/root proposed testing the claim 39 transport for numerical defect
preservation and a possible positive-class enlargement. The defect count,
Nakayama identity, and descent arguments above are the constructing return
from /root/nakayama_extension. Claim 39 is used at its recorded evidence
level. No computational data were produced.

## Canonical implications

For the exact corner transport of claim 39, Nakayama stability of the transported pair and fixation of rigid modules descend to the original corner. Symmetry likewise descends, while a finite-global-dimension target forces a self-injective corner to be semisimple. Thus these familiar positive classes do not give a new counting reduction through this transport. The more general defect formula is recorded in the relative Tor transport note.
