# ARC below dimension 10,000

Date: 2026-10-09T16:35:34+09:00
Agent: /root
Status: resolved at proved/agent level; not independently audited or owner-checked

## Owner mandate

The owner asked: "I want you to attack to reduce algebra dimension less than
10k." This sharpens the authorized ARC minimization investigation in this
thread. It does not allocate a new conjecture, reopen other campaigns, or
authorize manuscript editing.

Construct a finite-dimensional algebra A over a suitable field and a finite
nonprojective module M such that

    dim A < 10000,
    Ext_A^i(M,M⊕A)=0 for every i>0.

The threshold concerns the ordinary algebra, not the witness module, an
auxiliary seed, a stable category, or a differential graded algebra. One
field suffices. Q is the current default, but changing the field or the
construction is authorized. Smaller algebra dimension takes priority over
immediate QPA materialization.

Completion requires a concrete finite construction, a justified dimension
below the threshold, nonprojectivity, and an all-degree proof of both Ext
vanishings. Finite computations support only their stated scope. Inherited
and new agent proofs retain proved/agent status; independent audits remain
deferred under standing research conventions.

Use Python QPA for algebra and module operations. The owner permits GAP
only if a defect in the Python version is found. No such defect has been
found in this investigation. Preserve concurrent work and commit coherent
durable checkpoints. No numerical runtime or token budget was imposed.

## Resolution

The [periodic quotient construction](notes/2026-10-09-160349-arc-below-ten-thousand.md)
gives a rational ARC algebra A and a displayed witness Z with

    dim A=9688,       dim Z=110,
    Ext_A^i(Z,Z⊕A)=0 for every i>0.

The algebra is split basic with eight simple modules. The witness is
nonprojective and Gorenstein-projective. An indecomposable nonprojective
summand has dimension at most 110 and endomorphism residue field Q.
The symmetric Tachikawa II consequence has algebra dimension 19376.

The new construction replaces the C-bimodule C by the two-term complex
[Ce tensor_(Q[x]/x²) eC→C]. Its action on the chosen f-simple is unchanged,
so the old branch lifts transport and preserve the all-degree cancellation.
Four projective-free right E-modules of dimensions 8,60,60,130 give a
10496-dimensional representative of the modified induction object shifted
by −2. Adding the two regular branches gives a connecting bimodule of
dimension 10896 and an ordinary triangular algebra of dimension 11296.
The factor-swap corner reduces this to 9688; a trace-independent upper
bound of 9900 already crosses the target.

The [finite certificate](../../results/auslander-reiten-counterexample/periodic-quotient-arc.md)
checks four rational projective prefixes and five minimal cosyzygies for
each, using Python QPA. The proof supplies the all-degree preservation
and the dimension deduction. This is a constructing-agent resolution,
not an independent audit or a finite-window inference.

The final action matrices and new arrow/relation counts are not expanded.
No minimum among all ARC counterexamples is proved. The earlier failed
seeds and the general relative quotient criterion remain useful records,
but are not obstructions to this different induction object. The exact
quantitative mandate is complete; further minimization is separate from
its completion standard.
