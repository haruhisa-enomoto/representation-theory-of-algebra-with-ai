# The canonical endomorphism coresolution and a tilting test

Date: 2026-09-12T21:37:22+09:00
Agent: /root
Status: proved/agent for the coresolution; verified-computationally for four GF(2) presentations

The regular module of the canonical endomorphism algebra has a two-step
coresolution by the canonical module. Four finite tests suggest testing
whether that module is tilting on this side. Neither a universal tilting
theorem nor a deduction of GSC from it has been proved. The tests also
show that the endomorphism algebra itself need not have finite global
dimension.

## The coresolution

Let A be finite-dimensional over any field with id(_A A)=2. Set

    T=DA, V=Ext_right-A^2(T,A), E=End_left-A(V)^op.

Use the actual right E action on V from claim 114. For any finite
right-projective resolution

    0 -> P2 -> P1 -> P0 -> T -> 0,

there is an exact sequence of right E-modules

    0 -> E -> P2 tensor_A V -> P1 tensor_A V
           -> P0 tensor_A V -> 0.                    (1)

All three middle terms belong to add(V_E).

Proof. Equation (7) of the [endomorphism-Tor note](2026-09-12-210036-endomorphism-tor-and-all-relative-cover-obstructions.md)
is the actual bimodule identity

    T tensor_A^L V = (_lambda E_E)[2].

Computing its underlying right E-complex with the displayed resolution
gives (1): its only homology is E in degree -2. Each Pj is a summand
of a finite sum of A_A, so each Pj tensor_A V is a summand of a finite
sum of V_E. No projectivity over E is used here.

Consequently, if pd(V_E)<=2 and Ext_E^1(V,V)=Ext_E^2(V,V)=0,
then V_E satisfies all three classical tilting axioms. If V_E is
projective, (1) splits successively from the right, so E belongs to
add(V_E) and V_E is a progenerator. These are conditional statements;
(1) alone proves neither projective dimension nor self-Ext vanishing.

## Four exact tests

The [computation manifest](../../../results/gorenstein-symmetry-proof/canonical-natural-endomorphism-modules.md)
gives the full presentations and reproduction command. Computations
replace V by its basic version, removing repeated isomorphic summands.
This replaces E by a Morita-equivalent algebra: for the associated full
idempotent e, the original V_E maps to Ve, which is the basic version.
Thus its projective dimension, self-Ext, and the existence of (1) are
preserved.

Over GF(2), the four A-dimensions are 9, 10, 12, and 7. The corresponding
basic E-dimensions are 2, 7, 30, and 1. The natural modules have
projective dimensions 0, 2, 2, and 0 and all positive self-Ext vanish.
Together with (1), this verifies the tilting axioms in these four cases.
This is not an exhaustive class or a field-independent computation.

In the dimension-nine example, E has dimension two and radical
dimension one. Hence E=GF(2)[t]/(t^2); its simple module has a
nonterminating periodic projective resolution with all maps given by t.
Thus gl.dim E is infinite, while V_E is free of rank three. This rules
out a universal finite-global-dimension bound for the canonical E.

The first three A have global dimension two: their quivers have three
layers, every arrow goes to the next layer, and they have nonzero
quadratic relation spaces. The fourth is A=kQ/(x^2,ab), with a loop x
at vertex 1 and arrows a:1->2, b:2->3. Its right ideal xA is nonzero
and nonprojective and has Omega(xA)=xA: the cover e1A->xA given by
e1 |-> x has kernel xA. Thus this A has infinite global dimension,
while the QPA calculation proves pd(DA_A)=2. Its E=k is too small
to test nontrivial higher Tor over E.

## Remaining obstruction

Claim 114 identifies the desired cover obstructions with
Tor_i^E(V,Hom_A(V,Q)), where Q=V tensor_A DA. Even a universal
tilting theorem for V_E would require a further argument for these
particular Tor vanishings. A finite projective-dimension bound would
only truncate the list; it would not remove its first entries.
Moreover claim 114 currently does not deduce Q=0 from all those
vanishings. These are two separate missing implications.

The general question to test is therefore about the natural right
E-module V, not gl.dim E. Positive finite tests do not justify taking
either missing implication as an assumption in a proof of GSC.

Two discarded computational approaches remain scratch diagnostics:
relative left approximations exhausted memory, and a bounded random
three-layer test stopped when the endomorphism-to-quiver conversion
reported a decomposable algebra. Neither supplies negative mathematical
evidence or coverage beyond its completed inputs. The durable four-case
program constructs the natural action directly and completes without
these approximation calls.

## Canonical implications

Claim 114 gains the unconditional coresolution (1). Its Tor vanishings,
the universal tilting question, and the dimension-two GSC target remain
open.
