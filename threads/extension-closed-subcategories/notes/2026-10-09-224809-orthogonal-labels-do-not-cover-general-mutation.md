# Orthogonal labels do not support a general cover theory

Date: 2026-10-09T22:48:09+09:00
Agent: Codex /root
Status: proved/agent for the cogenerator obstruction. The previous conditional
uniqueness question remains open and is retired from active allocation.
Not independently audited or owner-checked.
Question: cover-labels

## Assessment requested by the owner

The four preserved D₂ censuses each have 357 covers without a left
Hom-orthogonal upper-simple label out of 384 covers. These are finite-field
counts, not an algebraically closed-field census. They nevertheless ask the
right research-allocation question: would proving uniqueness where the
label exists give a general labelling theory?

It would not. The following obstruction applies directly over algebraically
closed fields and does not extrapolate the census.

## An entire unlabelled interval

Let A be a finite-dimensional algebra over an algebraically closed field k,
and let I be the direct sum of its indecomposable injective left modules.
For every nonzero finite module X,

    Hom_A(X,I) ≠ 0.

Indeed I is an injective cogenerator: X embeds in a finite sum of copies
of I, and some component of this embedding is nonzero. Consequently if
C contains add I, then {}⊥₀C=0. No cover C⋖D above C admits any
nonzero X with Hom(X,C)=0, irrespective of intrinsic simplicity.

The category add I is itself extension-closed, since an extension with
injective submodule splits. If A is nonsemisimple, add I is a proper
subcategory of mod A: otherwise every simple would be injective, every
composition series would split, and A would be semisimple. In finite
representation type the interval [add I,mod A] is therefore a nontrivial
finite interval, and **every cover in it lacks the proposed label**.
The same argument works over any field; the main-case assertion above
already suffices for the present decision.

This leaves conditional uniqueness as a valid special-case question, but
does not give it a route to labelling all covers. No new uniqueness claim
or counterexample to uniqueness is asserted.

## Replacement question

For a closed support C, use the complete actual binary extension rules
from claim 4. On indecomposables outside C put an arrow X→Y when a rule
forces Y using only C and X: its endpoints lie in C∪{X}, at least one
is X, and Y is a middle summand outside C. Self-extension rules are included.

A natural mutation proposal is to identify minimal mutually forcing groups
through the sink strongly connected components of this graph. This uses
all modules, including those with nonzero maps into C. It avoids the
orthogonality obstruction, but may miss a rule that first activates when
two distinct new modules have been added. The next question tests exactly
that issue rather than assuming the graph is complete.

## Canonical implications

Retire cover-labels as insufficiently general for the current objective,
preserving its open uniqueness problem and existing proofs. Add
unary-cover-mutation to test the replacement above. Record the owner's
algebraically closed-field priority and instruction to record field effects
without developing them. No new data output or computation is used here.
