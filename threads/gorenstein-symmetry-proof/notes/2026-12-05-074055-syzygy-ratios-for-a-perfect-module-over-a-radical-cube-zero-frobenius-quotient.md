# Ratios forced by a perfect module over a local radical-cube-zero quotient

Date: 2026-12-05T07:40:55+09:00
Agent: Codex
Status: proved/agent

Let A→Q be a quotient onto a split local Frobenius algebra with radical J, J³=0, J²≠0 and h=dim J/J². Write k for the residue module. Suppose an inflated nonzero finite right Q-module K is right-perfect over A. If the A-Betti numbers of k are unbounded, one of the following holds.

* Q_A is perfect and every inflated right-perfect Q-module is Q-free.
* Q_A is not perfect. There is an integer 2≤d<h such that the right A-Betti numbers of k multiply by d in every sufficiently high degree. Every nonzero right-perfect inflated module has Loewy length two, with radical dimension d times its top dimension. For some n the stable isomorphism Ω_A^(n+1)k ≅ (Ω_A^n k)^d also holds.

Here Betti numbers are measured by b_i=dim Ext_A^i(k,A/rad A), and stable isomorphism permits adding projective summands. This dichotomy in particular applies at a primitive localization head with finite-CM-type Gorenstein complement and Q of the stated form: a failure has a nonzero perfect inflated module, and bounded Betti numbers of k would give symmetry by [corner approximation](2026-12-05-070319-a-one-loop-deletion-over-a-corner-of-finite-cohen-macaulay-type.md).

Every nonprojective indecomposable Q-module is killed by the one-dimensional socle J². For an inflated right-perfect nonzero Y with J² acting by zero, let s=dim YJ and t=dim top Y. The exact sequence with submodule k^s and quotient k^t gives

    t b_(i+1) = s b_i    for i≫0.

Thus if b_i is unbounded, its eventual ratio d=s/t is an integer at least two. Indeed positivity at one sufficiently high degree propagates to the whole tail, and iteration of a reduced fraction forces every power of its denominator to divide a fixed positive integer. The same ratio works for all such Y. There are at most h radical generators per top generator, so d≤h.

If Q_A is not perfect, no such Y can have a projective Q-summand. Equality d=h would make every nonzero inflated perfect Y a sum of copies of Q/J². A nonsplit self-extension of Q/J² exists and contradicts this description exactly as in [the two-loop test](2026-12-05-073620-eventually-vanishing-self-extensions-and-the-four-dimensional-frobenius-quotients.md): stable syzygy identifies Q/J² with Ω_Q^(-1)k and Ext¹_Q(k,k) has dimension h. This gives d<h. The same short exact sequence, with middle term of finite A-projective dimension, identifies high syzygies of k^s and the next syzygies of k^t up to projectives. One can see this by lifting a projective resolution of k^t to the extension (or by the horseshoe lemma on the extension), and taking syzygies past the projective dimension of Y. In detail the horseshoe sequences then have a projective middle term and compare with the projective cover of the quotient by Schanuel's lemma. Cancelling powers of t using Krull–Schmidt gives the displayed stable isomorphism.

If Q_A is perfect and any nonprojective indecomposable right Q-module Y is right-perfect over A, all its positive Q-syzygies are also right-perfect over A. The simple k cannot be A-perfect under the unboundedness hypothesis, so none of these syzygies contains a simple summand. They also have no projective summands by self-injectivity and minimality. Their top and radical dimensions t_j,s_j satisfy s_(j+1)=t_j and t_(j+1)=h t_j−s_j, by the [socle calculation](2026-12-05-073620-eventually-vanishing-self-extensions-and-the-four-dimensional-frobenius-quotients.md). Applying the common ratio s_j/t_j=d≥2 to consecutive syzygies gives 1=d(h−d), which is impossible. This proves the first alternative.
