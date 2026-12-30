# Regular solid ideals: conormal detection and a symmetric obstruction

Date: 2026-10-03T15:08:22+09:00
Agent: Codex
Status: proved/agent for the elementary deductions and all-field witness;
not independently audited or owner-checked; novelty unverified.
Classical inputs and their exact verified scope are distinguished below.

## 1. Outcome and scope

For general finite-dimensional A and a two-sided ideal I, write B=A/I.
The elementary identities

    Hom_A(I,B) = Hom_B(I/I^2,B) ~= Ext^1_A(B,B)

explain the gap between a solid ideal and an idempotent ideal. Solidity
only says that the regular B-module does not detect I/I^2 by Hom.
Idempotence says I/I^2 itself is zero. Those are different conditions.

Self-injectivity of A makes ideal and quotient rigidity equivalent, but
does not close that gap. Even for the six-dimensional symmetric algebra

    A=k(1 --a--> 2 --b--> 1)/(aba,bab)

there are nonzero square-zero solid ideals, and Sol(A_A) is NOT a lattice.
The same example is a projective-injective generator. No hereditaryness
is assumed or used, and no quiver-family classification is undertaken.

The point is the distinction between rigidity of one regular quotient
and extension closure of its whole module category. The elementary
identities are not advertised as a new theorem or a lattice criterion.

## 2. Classical literature checked first

### Projective traces and idempotence

Auslander--Platzeck--Todorov, *Homological theory of idempotent ideals*,
Transactions of the AMS 332 (1992), 667--692:

- Printed p. 667, introduction: traces of finite projective modules in an
  artin algebra are precisely its idempotent two-sided ideals; additive
  equivalence of projectives is detected by equality of traces.
- Printed p. 668: idempotence is equivalent to mod(A/I) being a Serre
  subcategory of mod A, and to preservation of Ext^1 between all quotient
  modules.
- Proposition 1.3, printed p. 670, specializes at k=1 to equivalence with
  Ext^1_A(B,Y)=0 for EVERY B-module Y, or testing injective B-modules.
  It also gives the corresponding Tor criterion.

The paper uses LEFT modules. Apply its statements to A opposite for our
right-module convention. These passages were visually checked against
the primary PDF, not accepted from OCR alone. Its abstract omits a
qualification in its initial trace assertion; the introduction's precise
projective-trace/idempotent statement is the one used here.

Local primary PDF:
references/items/papers/benson-auslander-platzeck-todorov-homological-theory-of-idempotent-ideals/original/homological-theory-of-idempotent-ideals.pdf.
PDF pages 1,2,4 correspond to printed 667,668,670.
Derivative: references/derived/text/apt-idempotent-ideals-opening.ocr.txt.
Images: references/derived/pages/apt-idempotent-ideals-opening/.

### TTF triples are stronger data than torsion parts of A

Jans, *Some aspects of torsion*, Pacific J. Math. 15 (1965), 1249--1259,
Corollary 2.2, is the classical correspondence between idempotent ideals
and TTF triples. The original Jans article was not newly verified here.
The exact statement and a proof recovering it were checked in
Psaroudakis--Vitoria, *Recollements of Module Categories*,
[arXiv:1304.2692v1](https://arxiv.org/abs/1304.2692v1):
source/arxiv-source.tex, lines 395--396, label Jans;
lines 657--661, proposition classif Mod and proof;
bibliographic identity at lines 789--790.

Thus idempotent-ideal/TTF/recollement theory does not identify all possible
values t_T(A) as T ranges over arbitrary torsion classes.
For I=AeA, the familiar torsion radical X |-> XI gives I at A.
But general torsion radicals need not have this multiplication form.
The nonidempotent witness below shows the distinction inside symmetric
finite-dimensional algebras already.

Pavon [2312.04384v1](https://arxiv.org/abs/2312.04384v1),
source/torsion-simple.tex, lines 562--585, proves full invariance of
torsion parts and attributes the resulting two-sided-ideal observation
for a regular module to Jans, p. 4. Lines 434--461 give the fixed-object
Hom characterization. These are the direct torsion-part inputs.

## 3. The elementary conormal computation

Let X be any finite right B-module, inflated to A. Every A-linear map
I->X kills I^2, and the induced map I/I^2->X is B-linear. Applying
Hom_A(-,X) to 0->I->A->B->0 gives

    Hom_A(A,X) -> Hom_A(I,X) -> Ext^1_A(B,X) -> 0.

The first map is zero, since f(i)=f(1)i=0 for i in I.
Consequently, naturally in X,

    Ext^1_A(B,X) ~= Hom_A(I,X) ~= Hom_B(I/I^2,X).       (*)

Taking X=B gives the solid-ideal criterion above. Taking X=I/I^2
instead shows that vanishing for ALL B-modules forces I/I^2=0:
the identity of I/I^2 cannot vanish unless the module does.

Equivalently, if I is not idempotent, the canonical sequence

    0 -> I/I^2 -> A/I^2 -> B -> 0

is a nonsplit extension of B-modules in mod A whose middle term is not
annihilated by I. Under (*) its extension class is the identity of I/I^2.
So mod B is not extension-closed, even when B is rigid as an A-module.
This is the concrete obstruction behind the classical distinction.

As a diagnostic, if B is itself a finite-dimensional self-injective
algebra, its regular right module is an injective cogenerator. Then
Hom_B(I/I^2,B)=0 forces I/I^2=0. Self-injectivity of the AMBIENT A
does not imply that hypothesis on the QUOTIENT B. This is an explanatory
boundary, not a proposed hierarchy of new sufficient conditions.

## 4. What projective-injective structure actually gives

Recall the existing projective/injective identities of Claim 33.
If P is finite projective-injective and U<=P is fully invariant, then

    Hom_A(U,P/U)
       ~= Ext^1_A(P/U,P/U)
       ~= Ext^1_A(U,U).

For the first isomorphism, maps P->P/U lift to endomorphisms of P,
whose restrictions to U vanish modulo U. For the second, maps U->P
extend to endomorphisms of P, with the same consequence.
The two long exact sequences then give the asserted isomorphisms.

In particular, for self-injective A and a two-sided ideal I,

    I solid in A  iff  I is rigid  iff  A/I is rigid.

This couples the two existing descriptions; it does not replace them
by idempotence or establish closure under sums/intersections.

Write Tr_A(N) for the sum of images of all maps N->A.
Every solid ideal I satisfies Tr_A(I)=I: solidity forces all such images
to remain in I, and the inclusion supplies the reverse containment.
If A is self-injective, EVERY two-sided ideal I has Tr_A(I)=I,
since each map I->A extends to a left multiplication A->A.
Thus being an arbitrary trace ideal is not restrictive in this setting.
Being the trace of a PROJECTIVE module is the much stronger classical
idempotent condition.

A finite projective-injective generator P gives, under its usual Morita
equivalence, the regular module of a self-injective endomorphism algebra.
Exact equivalences preserve actual subobject orders and the defining
Hom vanishing. The regular counterexample therefore concerns the proposed
natural-generator mechanism directly, rather than an exotic choice of M.

## 5. One small symmetric counterexample over every field

Use traversal-order products and the basis

    e1,e2,a,b,ab,ba,    with all paths of length three zero.

Define t:A->k by t(ab)=t(ba)=1 and t(e1)=t(e2)=t(a)=t(b)=0.
The bilinear form (x,y)=t(xy) is associative and symmetric. Its only
nonzero pairings on the displayed basis pair e1 with ab, e2 with ba,
and a with b, in both orders. Its Gram matrix is a permutation matrix,
hence nonsingular over every field, including characteristic two.
This proves that A is symmetric, in particular self-injective.

Put

    C1=k ab,  C2=k ba,
    L=Ae1A,  R=Ae2A,
    D=k ab + k ba=soc A,  J=rad A.

C1 and C2 are two-sided, nonzero, and square-zero.
The projectives have composition series

    P1: S1 / S2 / S1,     P2: S2 / S1 / S2

(read from top to socle). As right modules C1=S1 and C2=S2.
A/C1=(P1/soc P1) direct-sum P2 has socle consisting only of S2;
therefore Hom(C1,A/C1)=0. The vertex-swapped argument gives solidity
of C2. This already refutes 'solid ideals in a symmetric algebra are
idempotent'. In conormal terms C1/C1^2=C1 is nonzero, but the regular
B=A/C1 cannot detect this simple module by Hom.

L and R are idempotent ideals, hence solid. Explicitly,

    L=span(e1,a,b,ab,ba),  R=span(e2,a,b,ab,ba),
    C1+C2=D,              L intersect R=J.

A solid join of C1,C2 would have to be a two-sided ideal K with
D<=K<=J. Since J/D has the distinct bimodule components ka and kb,
left/right multiplication by e1,e2 isolates each component. The ONLY
two-sided ideals in that interval are

    D, D+ka, D+kb, J.

Each is nonsolid:

- A/D has socle S1 direct-sum S2, so Hom(D,A/D) is nonzero.
- D+ka=aA direct-sum kba. Its quotient contains
  e2(A/(D+ka))=span(e2,b), which is isomorphic to aA via
  a |-> e2 and ab |-> b. This yields a nonzero map into the quotient.
- Interchange the vertices and arrows for D+kb.
- J maps onto the semisimple A/J, because its top contains both simples.

Hence C1,C2 have no solid join. Likewise any solid meet of L,R must
lie in the same interval and cannot exist. No classification of all
ideals or all solid parts is needed, and none is claimed.

This is the regular-module obstruction with projectivity and injectivity
present simultaneously. Each of the two rigid socle ideals is an allowed
torsion part, yet their common possible bounds are not rigid; the two
projective-trace ideals give incompatible choices of upper bound.
Symmetry does not remove the choice.

## 6. Verification and evidence

A prescribed eight-ideal QPA check over QQ gives:

| I | dim Hom_A(I,A/I) | dim Ext^1_A(I,I) | dim Ext^1_A(A/I,A/I) |
| --- | ---: | ---: | ---: |
| C1 | 0 | 0 | 0 |
| C2 | 0 | 0 | 0 |
| L | 0 | 0 | 0 |
| R | 0 | 0 | 0 |
| D | 2 | 2 | 2 |
| D+ka | 1 | 1 | 1 |
| D+kb | 1 | 1 | 1 |
| J | 2 | 2 | 2 |

The all-field proof is Section 5, independently of this QQ calculation.
This is constructing-agent evidence, not a commissioned independent
mathematical audit. The QPA check tests one algebra and the prescribed
ideals; it is not a census. Backend qpa-rust 0.1.0 passed the standard
QPA preflight. See the [computation manifest](../../../results/ringel-brick-chain-filtrations/symmetric_regular_solid_obstruction.md)
for the exact replay command and certificate.

## 7. What remains for general M

The useful conclusion is negative and explanatory. Replacing arbitrary
torsion parts of the regular module by idempotent/projective-trace ideals
would discard genuine parts even for symmetric algebras. Replacing
projectivity by projective-injectivity does not guarantee latticehood.
The obstruction is not Ext^2: (*) is a degree-one computation over any A.

The conormal description explains WHY the classical TTF theory is too
strong, but is not itself a structural classification of Sol(A), much less
Sol(M). The original latticehood question for general M remains open here.
No new vanishing hierarchy, symmetric-algebra classification, or another
small-example campaign is recommended. Stop at this mechanism and boundary.

## Canonical implications

Add this nonhereditary regular-module mechanism and symmetric-generator
boundary to the main overview. Retain the classical attribution, all-field
agent proof, and bounded computational evidence separately. Existing
claims and their review levels are not upgraded.
