Date: 2026-07-16T19:42:37+09:00
Agent: claude
Type: correction
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# Prior-coverage correction: orientation-invariance is a corollary of
# the 2026-07-11 hereditary theorem (ORT/Gottwald)

Owner-flagged.  Note `2026-07-16-193610` framed the orientation-
invariance of R_Q on hereditary algebras as a new conjecture.  It is
a COROLLARY of this thread's own Theorem B
(`2026-07-11-1701-weak-op-hereditary-theorem.md`): for every
representation-finite hereditary algebra,

    R_Q(A; q) = R_S(A; q) = sum_{w in W} q^{N - l(w)}

(ORT, Compositio 151 (2015), + Gottwald arXiv:1705.04280).  The RHS
depends only on the Weyl group = only on the diagram, giving
orientation-invariance; palindromicity is l(w_0 w) = N - l(w).  My
"3-way verified discovery" was a machine re-derivation of a known
theorem's shadow — prior-coverage failure #3 (after CFY 2026-07-06
and the tau-mesh program note 2026-07-16); the grep-before-framing
rule was not applied to "hereditary/ORT" before writing 193610.

## What stands, redirected

The owner's assessment: an ORT-FREE route is genuinely interesting.
The afternoon's mesh-level machinery (toggle theorems, peeling
recursions, reduced polynomials n_Q = R_Q/(1+q), cross-identity) is
algebra-free — it lives on valid translation quivers, whose
reciprocity conjecture strictly EXCEEDS the hereditary theorem's
scope (non-hereditary directed algebras, periodic/tube quivers,
non-realizable valid quivers).  Redirection:

1. The hereditary theorem now serves as ORACLE and base-case bank
   for the mesh-level program (e.g. (1+q) | Poincare polynomial —
   classical, consistent with the toggle theorem via exponent
   e_1 = 1; n_Q = W(q)/(1+q) gives closed forms for all Dynkin
   windows to test the tau-slide identity against).
2. The tau-slide/reflection route as a HEREDITARY proof is redundant
   with ORT and is dropped as a target; as a mesh-level window-slide
   technique it remains a candidate mechanism for the general valid-
   TQ statement, now checkable against the oracle.
3. Gate A (knitting converse for ALL rep-finite algebras) is
   untouched by this correction and remains the campaign's main
   open gate, with the criterion+reciprocity pair still the route to
   OP beyond hereditary.

## Proposed ledger changes

- Mark 193610's conjecture as covered by the 2026-07-11 theorem;
  record the redirection; strengthen the prior-coverage rule
  (memory): grep thread notes for the mathematical OBJECTS of any
  would-be discovery note before writing it.
