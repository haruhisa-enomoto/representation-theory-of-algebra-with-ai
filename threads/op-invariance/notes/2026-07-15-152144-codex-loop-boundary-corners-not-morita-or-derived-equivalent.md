Date: 2026-07-15T15:21:44+09:00
Agent: codex
Type: proof

# The loop boundary corners are neither Morita nor derived equivalent

## Outcome

The ring-theoretic common-core identities distinguish the row shadows
\(UJ_R\), the column shadows \(J_RV\), and their fixed sandwich \(UJ_RV\).
A natural way to exchange the first two would be an invertible boundary
bimodule, or more flexibly a two-sided tilting complex carrying the
\(a\)-boundary to the \(b\)-boundary. The loop with two exits rules out such a
uniform mechanism.

For its costable Auslander algebra \(H\), the boundary idempotents are

\[
        a=\{0,1,2\},\qquad b=\{8,9,10\}.
\]

The exact corner Cartan matrices are

\[
C_a=
\begin{pmatrix}
1&0&0\\
1&1&0\\
1&0&1
\end{pmatrix},
\qquad
C_b=I_3.
\]

Thus \(\dim aHa=5\) and \(\dim bHb=3\). The first corner is the hereditary
path algebra of an \(A_3\) fork: its radical consists of the two displayed
off-diagonal one-dimensional spaces, and there are no composable radical
factors. The second corner is \(k^3\).

Both algebras are basic, so a Morita equivalence would force them to be
isomorphic. Their dimensions already rule this out.

They are not derived equivalent either. For finite-global-dimension algebras,
a derived equivalence conjugates the Coxeter transformation on \(K_0\), hence
preserves its characteristic polynomial. With the sign-free Cartan transform
\(N=C^{-1}C^t\), the two characteristic polynomials are

\[
 \chi_a(t)=(t-1)(t^2+1),\qquad
 \chi_b(t)=(t-1)^3.
\]

Equivalently, under the conventional extra minus sign they are
\((t+1)(t^2+1)\) and \((t+1)^3\). They differ.

Consequently:

- no invertible \(H\)-bimodule can carry the \(a\)-corner to the \(b\)-corner;
- no two-sided tilting complex can carry
  \(\operatorname{thick}(Ha)\) to \(\operatorname{thick}(Hb)\);
- the canonical Nakayama bimodule \(DH\) cannot repair this, since \(H\) is
  not self-injective and the already computed dimension vectors

  \[
  \underline{\dim}D(aH)=(3,1,1,0,4,2,2,3),\qquad
  \underline{\dim}Hb=(3,2,2,2,0,1,1,1)
  \]

  are unequal.

This is a universal-mechanism obstruction only. In the crossing control the
two corner Cartans transpose, while in hereditary D4 and D5 they agree. The
loop counterexample therefore does not deny special-case corner equivalences;
it denies a theorem valid for every representation-finite algebra.

## Relation to the common-core shadow theorem

For a common core \(K\), the exact ring theorem identifies

\[
\#Q_K=\#\{UJ_R:R\in j^{-1}(K)\},\qquad
\#S_K=\#\{J_RV:R\in j^{-1}(K)\},
\]

with \(UJ_RV\) fixed throughout the raw fiber. The corner obstruction says
that these row and column shadows cannot be exchanged uniformly by Morita or
derived boundary duality. The fixed-sandwich formulation remains useful and
tool-bearing, but its conservation must use a noninvertible, signed, or
otherwise nonlocal mechanism.

## Reproduction

The corner calculation and asserted characteristic polynomials have been
added to:

    experiments/op-invariance/annihilator_flag_duality_obstruction.py
    data/op-invariance/annihilator_flag_duality_obstruction.json
    results/op-invariance/annihilator_flag_duality_obstruction.md

Run:

    bash tools/uv-run python experiments/op-invariance/annihilator_flag_duality_obstruction.py

## Proposed ledger changes

- Add under the row/column shadow opportunity, proved/agent: a universal
  Morita or derived boundary swap is impossible. For loop_two_exits,
  \(aHa\) is the hereditary \(A_3\)-fork algebra and \(bHb=k^3\); their
  Cartan-transform characteristic polynomials differ.
- Keep the fixed-sandwich reformulation active as a tool-bearing
  OP-equivalent statement. The obstruction rules out invertible corner
  transport, not signed or nonlocal conservation.
