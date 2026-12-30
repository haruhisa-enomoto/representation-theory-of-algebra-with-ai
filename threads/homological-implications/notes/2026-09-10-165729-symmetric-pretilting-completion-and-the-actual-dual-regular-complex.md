# The actual dual-regular complex and the completion obstruction

Date: 2026-09-10T16:57:29+09:00
Agent: /root/fresh_gsc_route
Status: proved/agent; full proof independently audited by /root and /root/fresh_arc_route
Literature input: the source-matched Chang–Tang existence theorem, recorded in claim 67. The new argument does not resolve Gorenstein symmetry.

All modules in this note are RIGHT modules unless a side is displayed.
For a finite-dimensional k-algebra A, write T(A)=A⋉DA for the ordinary
symmetric trivial extension. This is different from the two-fold
Frobenius algebra used in the new ARC transport. The statements in
sections 1–3 hold over every field. The counterexample input in section 4
is presently over C.

## 1. Inducing a perfect pretilting complex

Let C be a bounded complex of finite projective right A-modules and put
B=T(A) and P=C⊗_A B. Derived tensor notation can equivalently be used.
For every integer i, derived adjunction and the bimodule decomposition
B=A⊕DA give

    Hom_per(B)(P,P[i])
      = Hom_per(A)(C,C[i])
        ⊕ Hom_Db(A)(C,C⊗^L_A DA[i])
      = Hom_per(A)(C,C[i]) ⊕ D Hom_per(A)(C,C[−i]).             (1)

The second equality is the perfect Serre pairing; it does not require
A to have finite global dimension or either self-injective dimension.
It applies here because both occurrences of C are perfect.

Consequently, if C is pretilting, meaning Hom(C,C[i])=0 for i≠0, then
P is pretilting. In particular it is fixed by the Nakayama functor of
the symmetric algebra B.

Put E=End_per(A)(C), with ordinary composition. Then

    End_per(B)(P) ≅ T(E)=E⋉DE.                                (2)

Here the splitting is an algebra splitting, not only a vector-space
splitting. At the complex level, a B-linear map on C⊗B is determined by
its restriction to C⊗1. A map whose restriction lands in C⊗DA kills the
C⊗DA part after B-linear extension, since (DA)^2=0. Thus that summand
is a square-zero ideal. Functoriality of the Serre pairing identifies its
left and right E-actions with the ordinary dual E-bimodule actions.
Taking degree-zero cohomology proves (2).

The same proof works for matrix Hom groups between summands. Therefore
if C is basic, P is basic and |P|=|C|: T(E) has the same semisimple
quotient and primitive projective types as E.

## 2. Generation is reflected exactly

The ordinary projection π:B→A induces an exact functor

    −⊗^L_B A : per(B) → per(A).

It sends B to A and P to C, since

    (C⊗^L_A B)⊗^L_B A ≅ C.

Hence B∈thick(P) implies A∈thick(C). Conversely, induction sends
A to B and C to P. Thus

    thick_B(P)=per(B)  iff  thick_A(C)=per(A).                 (3)

No assertion that the projection B→A is a homological epimorphism is
used. Its derived tensor functor on perfect complexes is sufficient.

If A and C are basic and |C| equals the number of simple A-types, then
P has the number of summands of a basic tilting B-complex. If C does not
generate, P cannot be a summand of any tilting B-complex: the usual
K_0 basis theorem for a tilting complex forces a hypothetical basic
completion to have exactly the already present summands. This use of
the basis theorem concerns an actual tilting completion; it does not
assume independence or a summand bound for arbitrary pretilting objects.

## 3. Applying this to the actual DA

Suppose A is basic and pd(DA_A)=n<∞. Let C be the minimal projective
resolution of the actual right injective cogenerator DA, supported in
degrees −n,…,0. Then C is pretilting: its degree-zero object DA is
injective, and negative Ext between modules vanishes. Its endomorphism
ring is canonically A, through the left action on DA. Therefore

    P=DA⊗^L_A T(A) is perfect and pretilting,
    |P|=#simple A-types=#simple T(A)-types,
    End_per(T(A))(P)≅T(A).                                   (4)

The induced complex is still minimal, since rad(A)⊂rad(T(A)). Thus its
length is exactly n+1. In particular the first open case n=2 gives an
actual three-term pretilting complex, not an arbitrary-amplitude object.

By (3), P generates precisely when DA generates per(A). Since every
term of DA is injective, A∈thick(DA) is equivalent to finite right
injective dimension of A: thick(DA)=K^b(inj-A) inside Db(mod-A), and
an ordinary module lies there exactly when it has finite injective
dimension. Hence

    P is tilting  iff  id(A_A)<∞.                             (5)

Equation (5) is an exact comparison, not a solution. The special
remaining feature relative to section 4 is the self-endomorphism-ring
identity in (4), and the fact that P is induced from DA itself. Neither
full summand count nor Nakayama stability proves generation.

## 4. The unrestricted symmetric completion shortcut is false

The checked Chang–Tang theorem supplies a basic connected
quasi-hereditary complex algebra A_0 and a faithful basic finite-pd
self-orthogonal module M with |M|=#simple A_0-types which is not
tilting and has no tilting-module completion. Such an M also does not
generate per(A_0): a perfect self-orthogonal module generating per(A_0)
is a classical tilting module.

Apply sections 1–2, using the opposite algebra if necessary to pass
from the source's left-module convention to right modules. Then

    B_0=T(A_0),  P_0=M⊗^L_(A_0) B_0

give a basic full-rank pretilting complex over a connected SYMMETRIC
algebra, with symmetric endomorphism algebra T(End(M)), which is not
generating and has no tilting-complex completion. It is automatically
Nakayama-stable.

This refutes the proposed general completion inference even with
symmetry, full rank and a symmetric endomorphism algebra imposed
together. It does not identify End(P_0) with B_0 and does not make M
the injective cogenerator. Thus it does not refute the remaining actual
DA implication (5), nor GSC. No claim about the minimal length of P_0
is made; in particular this is not a three-term counterexample.

## 5. The opposite perfection needed for admissibility

Let B be connected symmetric, let nonzero P be perfect pretilting, and
put E=End_per(B)(P). The equivalence per(E)→thick(P) is the functor
−⊗^L_E P, after an endomorphism dg model is replaced by its degree-zero
algebra. Its right adjoint on unbounded derived categories is

    RHom_B(P,−).

To restrict this adjoint to per(B)→per(E), it is enough and necessary
that RHom_B(P,B) be perfect as a RIGHT E-complex. This is the condition
at the generator B; thick closure handles all other perfect targets.

If this holds, thick(P) is right admissible. The perfect category of a
symmetric algebra is 0-Calabi–Yau. Its right orthogonal to thick(P) is
therefore also its left orthogonal, so every adjunction triangle splits.
This would split per(B) into two orthogonal triangulated factors. Applied
to B, the splitting gives a central idempotent of B. Connectedness and
P≠0 force the other factor to vanish. Hence P generates.

Conversely, if P generates, the displayed functor per(E)→per(B) is
an equivalence. Its inverse sends B to RHom_B(P,B), which is therefore
perfect over E. This proves necessity as well as sufficiency of the
adjoint condition.

For the complexes of section 1, E is symmetric. Moreover symmetry of
B gives RHom_B(P,B)≅DP, with the right E-action dual to the source
left E-action on P. Thus the extra adjoint condition is exactly that
P be perfect on its LEFT E-side; D exchanges projective and injective
complexes, and E is self-injective. Right B-perfection of P supplies no
such left E-resolution. The concrete section-4 example proves that
neither symmetry nor the displayed self-orthogonality can supply it
in general.

For the actual DA in section 3, E=B. Proving this missing left
perfection would close (5), but no proof of that property follows from
the finite projective resolution of DA_A. No ordinary self-orthogonal
nonprojective module has been extracted from P, which is a perfect
complex and hence zero in the stable/singularity category of B.

## 6. Exact source check and stopping point

Takuma Aihara, *Tilting-connected symmetric algebras*, arXiv:1012.3265v2,
local source `references/items/arxiv/1012.3265v2/source/arxiv-source.tex`:
lines 189–205 explicitly pose symmetric pretilting completion as a
question and give the representation-finite positive scope;
lines 576–578 give completion inside a two-term interval;
lines 607–611 require finiteness of the intervening silting interval;
lines 1180–1189 give the representation-finite symmetric corollary.
None is an unconditional theorem for a Nakayama-stable three-term
complex. The source has an evident introductory typo saying
“non-negative” rather than “nonzero” in the pretilting definition;
this note uses the standard nonzero-degree definition throughout.

Wen Chang and Quanyu Tang, *Tilting Completion and Full-Rank
Self-Orthogonal Modules*, arXiv:2608.20722v1, local source
`references/items/arxiv/2608.20722v1/source/Tilting-completion-self-orthogonal.tex`:
Theorem `thm:Cn`, lines 239–245; construction and non-generation
argument, lines 576–723; quasi-hereditary complex realization,
lines 750–829. Its full proof was already audited in
`threads/tilting-completion-paper-review/notes/2026-08-24-113514-v1-complete-proof-audit.md`.
The use here is a finite-dimensional algebra/module existence input,
not a new allocation to the Boundedness problem.

The bounded comparison ends with a proved obstruction to the proposed
general completion theorem and an exact identification of the missing
side for the actual regular-cogenerator construction. No classical
conjecture is resolved. No algebra computation or data output is used.

## Canonical implications

Claim 129 records the general trivial-extension transport for perfect pretilting complexes, exact reflection of generation, and the resulting symmetric full-rank noncompletion example. The existence input is claim 67; the transport and symmetric consequence are agent proofs. The actual dual-regular complex has the stronger identity End(P)=T(A), which the counterexample does not supply. Its missing perfection on the opposite endomorphism side remains unproved. The full classical goal and its resolution count are unchanged.
