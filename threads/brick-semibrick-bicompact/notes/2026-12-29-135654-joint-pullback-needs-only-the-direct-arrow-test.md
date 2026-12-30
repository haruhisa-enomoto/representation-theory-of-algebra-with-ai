# Joint pullback needs only the direct arrow test

Date: 2026-12-29T13:56:54+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent, pending owner check. No independent audit.

Use the [joint pullback result](2026-12-29-134258-joint-pullback-away-from-strict-successors.md)
and its notation at a sufficiently late finite stage. The argument for
[immediate successors of a nonlinear map](2026-12-29-135654-positive-filtrations-over-a-negative-stage-simple.md) by the ring discovery
subagent also works for the entire joint pullback.

More precisely it suffices in (1) there to require N_ki=0. In the dual
assertion it suffices to require M_ls=0. No condition on longer paths
is needed.

Indeed retain the lift b:U_i→W in that proof. It is epic in H₋ with
kernel containing L_i, so factors through an epimorphism Y_i→W in H₋.
This is also an ordinary epimorphism. The ordinary image lies in t
because Y_i does. A t-submodule of an S-module is an S-submodule by
the stage tests, and the ordinary cokernel belongs to J by the heart
sequence. An S-module in J is zero.

Now the kernel belongs to V by the opposite of the quotient lemma of
the [filtration theorem](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md),
since Y_i∈t and W admits S. It also belongs to J^⊥ by subobject closure.
Thus this is a deflation in ℰ and

    e_k = u(W) ≤ u(Y_i) = N e_i.

This proves the improved assertion by contradiction. Dualize for the
other sign.
