# Resolving approximations, finite injective cogenerators, and the counting question

Date: 2026-10-08T19:38:56+09:00
Agent: /root

The owner authorized an attack on the contravariantly finite resolving
restriction of AUS-037, and asked whether such categories have injective
cogenerators, with particular attention to Gorenstein-projectives. This note
records a reduction and examples, not a resolution of the counting question.

Throughout, A is an Artin algebra, mod A denotes finite left modules, and
X is full, additive, summand-closed and resolving. Exact structures are inherited
from mod A. A finite injective cogenerator I means that every X in X fits into
0 → X → I_X → X' → 0 with I_X in add I and X' in X, and that I is
Ext-injective in X. An ordinary module embedding into a power of I without
the cokernel condition is not sufficient.

## Contravariant versus functorial finiteness

Status: proved/literature.

For resolving X, contravariant finiteness implies covariant finiteness.
Consequently contravariant and functorial finiteness coincide here. The dual
statement concerns covariantly finite **coresolving** categories. It does not
provide the reverse implication for merely covariantly finite resolving ones.

Source: H. Krause and Ø. Solberg, *Applications of cotorsion pairs*, J. London
Math. Soc. 68 (2003), 631–650, Corollary 2.6, printed p. 638,
DOI https://doi.org/10.1112/S0024610703004757.

Original: `[local literature archive: kl/krause-solberg/applications-of-cotorsion-pairs.pdf]`.
Derivative: `references/derived/text/krause-solberg-applications-cotorsion-pairs-2003.txt`,
lines 495–509. The original PDF p. 8 was visually checked.

This corrects the preceding chat's suggestion that contravariant finiteness
might be a strictly weaker target hypothesis in the resolving case.

## Finite injective cogenerators

Status: proved/agent, using the literature inputs below; no novelty claim,
independent audit, or owner check.

**Proposition.** Every contravariantly finite resolving subcategory X of
mod A has a finite injective cogenerator. Its injective objects are
ω = X ∩ X^perp, where the perpendicular uses all positive Ext degrees.

Two results of Auslander–Reiten are the inputs:

1. Proposition 3.4: ω is self-orthogonal, and for every X in X there is
   0 → X → W → X' → 0 with W in ω and X' in X.
2. Proposition 3.8: if X_i → S_i are minimal right X-approximations of
   representatives of the finitely many simple A-modules, every object of X
   is a direct summand of an object filtered by the X_i.

Choose sequences 0 → X_i → W_i → X_i' → 0 from the first result and put
I = direct sum_i W_i. All terms are finite modules. We prove that add I
cogenerates X in the exact sense.

Let C be the class of objects U in X admitting an exact sequence
0 → U → J → U' → 0 with J in add I and U' in X. Each X_i belongs to C.
The class C is extension-closed: given 0 → U → V → W → 0 with U,W in C,
push out U → V along U → J_U. The resulting sequence
0 → J_U → E → W → 0 splits because Ext_A^1(W,J_U)=0. Thus E is
J_U ⊕ W. Composing V → E with J_U ⊕ W → J_U ⊕ J_W gives a monomorphism
whose cokernel Q fits into 0 → U' → Q → W' → 0. Hence Q belongs to X.

The class C is also summand-closed. If V = U ⊕ Z belongs to C and
0 → V → J → V' → 0 is a chosen sequence, the cokernel of U → J fits
into 0 → Z → J/U → V' → 0. All end terms belong to X, so J/U belongs
to X. The filtration theorem now gives C = X.

Finally, every relative injective J in X belongs to add I: its sequence
0 → J → I_J → J' → 0 splits. Conversely add I consists of relative
injectives. Since X is resolving, dimension shifting identifies relative
Ext-injectives with X ∩ X^perp. This proves the proposition.

The same proof gives a reusable exact-category observation: an
idempotent-complete extension-closed category with enough injectives and a
finite set of objects generating it under extensions and summands has a finite
injective cogenerator. This argument proves finiteness, not a bound by the
number of chosen filtration generators.

Source inputs: M. Auslander and I. Reiten, *Applications of contravariantly
finite subcategories*, Advances in Mathematics 86 (1991), 111–152,
https://doi.org/10.1016/0001-8708(91)90037-8, Propositions 3.4 and 3.8,
printed pp. 125 and 128–129. Original PDF pp. 15 and 18 were visually checked.
Local derivative:
`references/derived/text/auslander-reiten-applications-contravariantly-finite-1991.txt`,
lines 1445–1467 and 1690–1730.

Historical caution: the same paper's printed p. 145 poses a finiteness question
for Ext-injectives in a contravariantly finite perpendicular category. That
page was visually checked too. We have not located a later published statement
of the proposition above; its evidence is the displayed construction, not an
assertion that the source explicitly states it or that its historical question
was already answered there.

## Gorenstein-projective and cotilting examples

For every Artin algebra A, Gproj A (finite modules admitting totally acyclic
complexes of finite projectives) is resolving and Frobenius, with

    Proj(Gproj A) = Inj(Gproj A) = proj A = add A.

In particular A is a finite injective cogenerator whether or not Gproj A is
approximating in mod A. The two sequences furnished by a complete projective
resolution give enough projectives and enough injectives; projectives are
Ext-injective by total acyclicity. Conversely, splitting such sequences
identifies all relative projectives and injectives with proj A.

Relevant approximation cases:

- If A is Iwanaga–Gorenstein, Gproj A is functorially finite. Here A is a
  classical cotilting left module and Gproj A = left-perp A.
- More generally, if A is virtually Gorenstein, Gproj A and Ginj A are both
  functorially finite.
- If Gproj A has only finitely many indecomposable objects, it is add G for a
  finite G and is automatically functorially finite. This includes CM-free
  algebras, for which Gproj A = proj A, without requiring finite global dimension.
- In general Gproj A need not be contravariantly finite.

For the second and fourth assertions, see A. Beligiannis and H. Krause,
*Thick subcategories and virtually Gorenstein algebras*,
https://arxiv.org/abs/math/0608710v1, §§4.2–4.3;
local `references/items/arxiv/math-0608710v1/source/arxiv-source.tex`,
lines 689–704 and 752–780. The latter uses Yoshino's example where the simple
module has no right Gproj approximation. This is literature evidence, not a
new computational counterexample constructed here. Non-virtual-Gorensteinness
alone must not be substituted for failure of finite Gproj approximations.

For a general exact approximation criterion, Auslander–Reiten Proposition 3.7
says a resolving X is contravariantly finite iff every simple A-module admits
a right X-approximation. Thus this criterion also characterizes functorial
finiteness for Gproj A. No general assertion about covariant finiteness alone
is established in this note.

Another broad family is X = left-perp T for a classical cotilting module T.
It is functorially finite resolving, with projectives add A and injectives
add T, and |T| = |A|. See Auslander–Reiten Theorem 5.5 and Corollary 5.10.

## The remaining counting problem

For resolving X, its relative projectives are exactly proj A: a projective
cover of an object of X has kernel in X, so it splits if that object is
relative projective. Combining the preceding results reduces the owner's
question to the following statement without a separate cogenerator assumption:

    If X is contravariantly finite resolving in mod A, and
    add I = X ∩ X^perp, must |I| = |A|?

Here |M| counts nonisomorphic indecomposable summands. This remains unresolved
by this investigation. It is a restriction of
[AUS-037](../../auslander-questions/status/AUS-037.md), not a claimed new
full-scope formulation equivalent to that question.

The construction of I gives no equality: the finitely many W_i can decompose
and share summands, without a bijection to the simple A-modules. Likewise,
the AR translation bijects nonprojective and noninjective indecomposables, but
one cannot subtract these potentially infinite sets to count their finite
complements.

Positive classes include finite representation type of X; Frobenius X such as
Gproj A; classical cotilting perpendiculars; and contravariantly finite resolving
X contained in the modules of finite projective dimension (the corresponding
Ext-injective cogenerator is a classical tilting module). Finite ambient
X-resolution dimension is another formulation of the cotilting case.

The GP example therefore verifies the numerical equality automatically and
serves to test approximation hypotheses, rather than supplying unequal counts.
The known infinite-dominant-dimension Wakamatsu example has unequal counts but
fails contravariant finiteness, as recorded in thread Claim 1.

## Canonical implications

- Correct the one-sided distinction: contra = functorially finite for resolving
  subcategories of finite module categories over Artin algebras.
- Record the finite injective cogenerator construction as proved/agent.
- Keep the equality target unresolved; neither the GP examples nor the
  filtration construction prove the equality in general.
