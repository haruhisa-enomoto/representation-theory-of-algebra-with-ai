# Transporting ARC witnesses through graded twists

Date: 2026-10-27 10:18:30 JST
Agent: Codex, constructing agent

Status: `proved/agent`, using the literature and existing agent inputs
identified below. Not independently audited or owner-checked. No novelty
claim is made. The commutative Artinian ARC campaign remains unresolved.

## A transport theorem without a Gorenstein hypothesis

Let k be any field and B a finite-dimensional Z^r-graded k-algebra.
Let χ:Z^r×Z^r→k× be a bicharacter, meaning that it is multiplicative
in each argument. Define B^χ on the same graded vector space by

    a * b = χ(g,h) ab       (a∈B_g, b∈B_h).

**Theorem.** B satisfies ARC if and only if B^χ satisfies ARC.
More concretely, an ARC counterexample module over either algebra
can be transported to a finite nonprojective module over the other
with all positive self-Ext and regular-target Ext zero. The transport
may replace the starting module by a finite direct sum of copies
before twisting. Neither algebra is required to be Gorenstein.

This is a possible return step from a noncommutative intermediate
algebra to a commutative final algebra. It requires an actual
multigrading and bicharacter identification; merely changing
commutation relations does not establish the hypothesis.

## One twisting step

First let B be Z-graded and σ a grading-preserving automorphism.
Use the left-module convention of Xia:

    a * b = σ^t(a)b         (b∈B_t),
    b * m = σ^s(b)m         (m∈M_s).

Write F(M) for the resulting graded B^σ-module. The functor F is
an exact equivalence on graded module categories. It preserves and
reflects projectivity of the underlying ordinary modules. For the
shift convention M(d)_s=M_{s+d}, write σ^dM for the module whose
action is b·m=σ^d(b)m. The shift relation is

    F((σ^dM)(d)) = F(M)(d).

Xia proves the following ordinary self-Ext formula:

    Ext^n_{B^σ}(F(M),F(M))
      ≅ ⊕_d Ext^n_gr-B(M,(σ^dM)(d)).                    (1)

The same argument with the regular module as target gives

    Ext^n_{B^σ}(F(M),B^σ)
      ≅ ⊕_d Ext^n_gr-B(M,(σ^dB)(d))
      ≅ ⊕_d Ext^n_gr-B(M,B(d))
      ≅ Ext^n_B(M,B).                                   (2)

For the middle isomorphism use the degree-preserving B-module
isomorphism σ^dB→B given by σ^(-d). Thus regular-target Ext is
preserved for every graded module, with no rigidity hypothesis.
All these decompositions use finite graded projective resolutions
degree by degree; each fixed cohomological degree involves only
finitely many nonzero internal-degree summands.

If σ^dM≅M as ordinary modules for every d, then self-Ext vanishing
transfers as well: Ext_B^n(M,σ^dM)=0 implies that each graded
summand on the right of (1) is zero. This is exactly the orbit
condition needed for an ARC witness. It is not enough to know only
that graded degree-zero self-Ext vanishes.

## Rigidity, grading and descent

Over an algebraically closed field, every rigid finite module over
a finite-dimensional Z-graded algebra admits a compatible grading
(Amiot–Oppermann). Also, every automorphism in the identity
component of the algebraic automorphism group fixes the ordinary
isomorphism class of a rigid module. We use the latter agent lemma
from the resolving-PIC thread with its original provenance; its
proof uses the classical open-orbit implication of rigidity.

For use over an arbitrary field k, two descent observations avoid
asserting that every rigid module itself is gradable over k.

1. Let M be rigid over B. Extend to an algebraic closure K. A finite
   matrix description of a grading on K⊗M is defined over a finite
   extension L/k: choose a homogeneous basis and include its change
   of basis entries and inverse entries in L. Restricting scalars
   gives a graded B-module whose underlying ordinary module is
   M^[L:k]. Thus a finite direct sum of M is gradable over k.
2. If σ_K lies in Aut_K(B_K)^0, rigidity gives an isomorphism
   σ_K M_K≅M_K. It is defined over some finite extension L/k.
   Restricting scalars gives (σM)^[L:k]≅M^[L:k]. Krull–Schmidt
   cancellation gives σM≅M over k itself. Iteration gives the
   corresponding isomorphisms for every integer power of σ.

Ext commutes with these field extensions, using a resolution by
finite projectives. A direct sum of copies of an ARC witness still
has both required Ext vanishings and is nonprojective. Apply (1)
and (2) to the graded direct sum in observation 1 and use observation
2. We obtain the following one-step implication: if σ becomes an
element of the identity component after algebraic closure, an ARC
witness over B gives an ARC witness over B^σ over the original
field k. This does not assume an equivalence of ungraded categories.

## Factoring a bicharacter twist

Put q_ij=χ(e_i,e_j), where e_i are the standard basis vectors of Z^r.
For each j define a multigrading automorphism

    σ_j(a_g) = (∏_i q_ij^(g_i)) a_g.

Apply the one-step twist using the j-th coordinate grading and
σ_j. Its multiplier on a_g b_h is ∏_i q_ij^(g_i h_j).
The product of these multipliers over all j is χ(g,h). All the
intermediate algebras retain the multigrading. Each σ_j belongs,
after algebraic closure, to the connected torus of multigrading
scalings, on both the original and the twisted algebra.

The one-step construction therefore transports an ARC witness
through every factor, without changing the ground field. Use the
inverse scalars for the reverse direction. This proves the theorem.
Only a finite number of grading descents and finite direct sums are
needed. No bound on their sizes is claimed.

## Why the known triangular witness cannot be untwisted directly

The transport theorem supplies a valid operation, but not a twist
presentation of a known counterexample. There is a concrete
obstruction to a direct Zhang-twist realization of the recorded
5,376-dimensional example.

**Lemma.** Over an algebraically closed field, every connected
algebra obtained by a single Z-graded automorphism twist of a
finite-dimensional commutative algebra has indecomposable left
projectives of equal dimension.

**Proof.** Write R=∏_i R_i with primitive central idempotents e_i.
They have degree zero: the grading torus acts on the finite set
of central idempotents, so its connectedness fixes each of them.
The radical is homogeneous and stable under every automorphism.
The quotient R/rad R is k^n in degree zero. Its multiplication is
unchanged by the twist, and the same radical vector space remains
a nilpotent ideal after twisting. Hence e_i remain a complete set
of primitive idempotents of the twisted algebra.

Let p be the permutation of the factors induced by σ. The sum of
the e_i over a p-orbit is still a central idempotent after twisting:
it is homogeneous of degree zero and fixed by every power of σ.
If the twisted algebra is connected, p must therefore be transitive.
All R_i then have equal dimension since σ maps them isomorphically
to one another. Finally R^σ e_i has the same vector space as R e_i,
because multiplying on the right by e_i uses its degree zero. These
are the indecomposable left projectives, proving the assertion.

The existing rational example is split basic and connected, has
eight simples and dimension 5376, and is

    Λ = [[A,0],[F,A]],    dim A=188,    dim F=5000.

If its indecomposable left projectives all had equal dimension,
that dimension would be 5376/8=672. But the projectives from the
second diagonal copy have form (0,Ae_i) and dimension at most 188.
Thus they are not all equal. The connectedness is also visible
in the recorded admissible quiver: each four-vertex layer is
connected and the sixteen connecting arrows join the two layers.
These properties persist under algebraic closure. The lemma
therefore excludes a direct Zhang untwisting of this algebra to
a commutative finite-dimensional algebra, over Q as well.

This conclusion concerns a single final twisting step applied to
that fixed algebra. It does not exclude intervening endomorphism
algebras, corners, dg constructions, or a differently engineered
counterexample. No such intervention is asserted to preserve ARC
without its own proof.

## Inputs and provenance

- Weiheng Xia, *The Auslander–Reiten conjecture for quantum complete
  intersections*, [arXiv:2609.24007v1](https://arxiv.org/abs/2609.24007v1).
  The arXiv page was checked on 2026-10-27 and still lists v1.
  Local TeX: `references/items/arxiv/2609.24007v1/source/ARCforqci.tex`,
  lines 266–270 (gradability input), 312–387 (twist equivalence and
  shift relation), 388–451 (ordinary self-Ext transport). These
  statements were read with their hypotheses; their status is
  `proved/literature`. The regular-target formula, field-preserving
  descent and general bicharacter application are the agent argument
  above, extending this proof method rather than a claim that Xia
  states our full theorem.
- Claire Amiot and Steffen Oppermann, *The image of the derived
  category in the cluster category*,
  [arXiv:1010.1129v1](https://arxiv.org/abs/1010.1129v1).
  Local TeX: `references/items/arxiv/1010.1129v1/source/arxiv-source.tex`,
  lines 478–497, especially the rigid-module gradability corollary.
- The connected-automorphism lemma is taken from
  [rigid hearts and connected Nakayama automorphisms](../../resolving-pic/notes/2026-10-21-021058-rigid-hearts-and-connected-nakayama-automorphisms.md#connected-automorphisms-fix-rigid-modules),
  agent /root, 2026-10-21, status `proved/agent`. It was not subjected
  to an independent audit in this turn.
- The facts about Λ and its witness retain the provenance of the
  existing independent agent audit.
  Its bound quiver
  gives the connectivity used here. No new audit of the counterexample
  or numerical computation was performed.

## Canonical implications

Bicharacter twisting is now an established witness-transport operation
for this campaign, including the regular-target condition and arbitrary
ground fields. It gives a conditional route back to commutativity.
The recorded triangular example cannot be its input via a direct
single Zhang untwisting. A successful use of this operation requires
a compatible grading and twist presentation at an earlier construction
stage, or a different intermediate witness. ARC for commutative
Artinian rings remains open here.
