# Assignment axioms, submodule closure, and syzygy/GP recovery

Date: 2026-09-14T00:13:51+09:00
Agent: /root
Status: proved/agent, with GP background separately checked in literature

## What is being axiomatized

The owner asks about assignments A↦C(A), including mod, ref, Sub,
syzygies and GP, rather than a further reformulation of the reconstruction
of an already selected algebra. The minimal common hypotheses are:

- C(A) is a full additive summand-closed subcategory of mod A containing
  proj A.
- Morita equivalences carry C(A) onto the corresponding C(B).

These are hypotheses on a module-subcategory assignment. They imply
the common reconstruction with the regular object specified. For
E=C(A) and I_A=D E(A,−), claim 43 gives

    copres(I_A) ≃ mod A,
    R(N)=Hom_A(−,N)|E,
    R(X)=P_X for X∈E.

All assignments listed by the owner satisfy these hypotheses, taking
Sub A to mean submodules of finite projectives and taking the syzygy
category to be the additive summand closure of all modules occurring
in exact sequences 0→X→P_{n−1}→⋯→P₀→N→0. In particular projectives
are included; this is not the image of the minimal syzygy functor
without adjoining projectives.

These common hypotheses do not intrinsically distinguish the object A
inside C(A). They therefore do not imply Morita recovery, a canonical
minimum, or invariance under every generator enlargement. The proofs
below separate actual additional results from that formal common layer.

## Submodule closure gives intrinsic Morita recovery

**Theorem.** Suppose E_A⊆mod A and E_B⊆mod B are full additive
subcategories containing all projectives and closed under submodules.
Every k-linear equivalence E_A≃E_B restricts to an equivalence
proj A≃proj B, and hence implies Morita equivalence of A and B.
Each E has all categorical kernels and cokernels. Its categorical
cokernel maps are exactly ordinary module surjections between its
objects. Ordinary projectives are precisely the objects projective
with respect to these categorical cokernels.

**Proof.** For any finite A-module Z set

    t_E(Z)=⋂{ker f : f:Z→Y, Y∈E},       L_E(Z)=Z/t_E(Z).

Finite dimensionality of Z makes this intersection equal to one using
finitely many maps. The resulting diagonal map embeds L_E(Z) into a
finite direct sum of objects of E. Submodule closure gives L_E(Z)∈E.
Every map from Z to E factors uniquely through Z→L_E(Z), so L_E is
a left adjoint to inclusion and its unit is surjective.

Ordinary kernels lie in E. The categorical cokernel of f:U→V is

    V → coker_mod(f) → L_E(coker_mod(f)),

which is an ordinary surjection. Conversely, an ordinary surjection
between E-objects is the cokernel of its ordinary kernel, also in E.
Ordinary projectives have the lifting property for these maps. If X
has that lifting property, a projective cover P→X is a categorical
cokernel and splits, so X is projective. This proves the theorem.

The argument generalizes the earlier torsionless theorem, claim 23.
It applies uniformly to mod A and Sub A; extension-closure is not
needed. It uses categorical cokernels, not all categorical epimorphisms.

## Higher syzygies and GP do not determine the Morita class

Let R=k[ε]/(ε²), S=R/(ε), and Γ=End_R(R⊕S). The algebra R is
self-injective and has one simple; Γ is its Auslander algebra, with
global dimension at most two and two simples. Thus they are not
Morita equivalent. Nevertheless

    GP(R)=mod R=add(R⊕S) ≃ proj Γ=GP(Γ).

The equality GP(Γ)=proj Γ follows because a Gorenstein-projective
module is an arbitrarily high syzygy, while sufficiently high syzygies
over an algebra of finite global dimension are projective.

For the syzygy convention above and every n≥2, the same example gives

    Ωⁿ(mod R)=mod R ≃ proj Γ=Ωⁿ(mod Γ).

Over the self-injective R, embed successively into projective-injectives
to make each finite module an nth syzygy. Over Γ, global dimension at
most two makes every nth syzygy projective. Thus neither additive GP
equivalence nor additive nth-syzygy equivalence for n≥2 implies Morita
equivalence. These are equivalences of ordinary additive categories,
not stable categories.

The dual-numbers algebra calculations were already recorded in
[the finite corner note](2026-09-13-162603-finite-corner-criterion-and-dual-numbers.md).

## The reflexive minimum need not preserve GP

GP(A) lies between proj A and ref A. Consequently claim 24 implies
that every additive GP(A)≃GP(B) extends to an equivalence ref A≃ref B.
However one cannot simply replace A by its reflexive minimum and
expect its GP category to be preserved.

The [seven-dimensional symbolic example](2026-09-13-181451-degree-truncations-and-cover-minima.md#degree-2-does-not-give-3-torsionfree-equivalence)
already supplies a counterexample. Write Λ for the path algebra of
1→2→3→1, with arrows a,b,c and relations ab=ca=0 (paths concatenate
left to right), and e=e₁+e₂. The note proves:

- B=eΛe is the radical-square-zero two-cycle and is self-injective;
- K₁(Λ)={1,2}, so B is its reflexive minimum;
- TF₃(Λ)=proj Λ, with three indecomposables;
- mod B has four indecomposables.

Since proj Λ⊆GP(Λ)⊆TF₃(Λ), it follows that GP(Λ)=proj Λ has
three indecomposables. In contrast GP(B)=mod B has four. Therefore
GP(Λ) and GP(B) are not equivalent. Reflexive minimum recovery does
not already solve the minimum problem for the GP assignment.

## Exact recovery and the remaining assignment problem

With its inherited exact structure GP(A) is Frobenius and its
projective-injectives are exactly proj A. Thus an exact equivalence
GP(A)≃GP(B) implies Morita equivalence. In the dual-numbers example,
the transported nonsplit Frobenius exact structure on proj Γ differs
from its inherited split exact structure. The additive equivalence
does not preserve these structures.

Checked source: Ringel–Zhang, *Gorenstein-projective and
semi-Gorenstein-projective modules*,
[arXiv:1808.01809v4](https://arxiv.org/abs/1808.01809v4), local source
`references/items/arxiv/1808.01809v4/source/arxiv-source.tex`, lines
121–133 (complete resolutions), 179–188 (Frobenius structure and
projectives), and 367–371 (reflexivity and dual Ext vanishing).
The source uses left modules; apply it to the opposite algebra for
the right-module convention here. Enomoto's
[arXiv:1705.02163v4](https://arxiv.org/abs/1705.02163v4), local
`arxiv-source.tex` line 1417, also states the Frobenius structure with
projective generator in the Iwanaga-Gorenstein setting.

The substantive additional issue for a general assignment is a rule
for changing the regular generator. For mod and Sub the theorem above
forces every equivalence to preserve its additive class. For ref the
proved enlargement theorem allows every reflexive generator, and the
two-sided support theorem supplies the minimum. The corresponding
generator-change and minimum theorems for additive GP or higher
syzygy assignments have not been established here. The reflexive
minimum counterexample shows why a separate transport theorem is
required. Submodule closure is a proved sufficient recovery axiom;
the common module-subcategory hypotheses alone are not a minimum theorem.

## Canonical implications

Claim 23 is strengthened to arbitrary submodule-closed full module
subcategories containing projectives. The higher syzygy and GP examples
separate marked copresentation recovery from Morita recovery, and the
seven-dimensional example separates reflexive minimum recovery from
GP minimum recovery. This bounded comparison does not initiate a
general assignment-classification campaign.
