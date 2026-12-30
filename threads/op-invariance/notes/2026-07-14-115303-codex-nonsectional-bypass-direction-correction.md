Date: 2026-07-14T11:53:03+09:00
Agent: codex
Type: correction
Campaign: corank-five

# Nonsectional-bypass direction correction

This note corrects
`2026-07-14-114619-codex-one-hook-two-arrow-residual-reduction.md`.
That note applied the finite-type bypass prohibition in the wrong direction:
the available result excludes a **sectional** bypass of an irreducible arrow,
whereas the path used there is explicitly nonsectional.

## 1. The precise error

In the middle-feeder notation of the earlier note, put

\[
 y=\tau u,\qquad
 a\longrightarrow u\longrightarrow b,\qquad x\longrightarrow u,
 \qquad \tau b=a.
\]

The mesh at (u) forces (y\to a) and (y\to x).  If also
(b\to x), the path invoked in (4.4),

\[
 y\longrightarrow a\longrightarrow u\longrightarrow b
   \longrightarrow x,
\]

is **not sectional**: already at the consecutive pair
(y\to a\to u) one has (y=\tau u).  It therefore gives no
contradiction to the cited sectional-bypass theorem.  The analogous path used
in (4.11) has the same defect.  The long lollipop itself displays this kind of
nonsectional return, so the defect is not merely formal.

## 2. Claims retracted from the earlier note

The following assertions in
`2026-07-14-114619-codex-one-hook-two-arrow-residual-reduction.md` are
retracted:

- every claim that (b\notin L_3) follows from the bypass argument;
- the exclusion of the residual (R=b+z);
- the claimed forcing of a three-rotation collision from (4.11);
- the resulting morphology-completeness statement and outcome summary;
- all proposed ledger changes in that note which depend on those assertions.

In particular, neither the continuation (R=z) nor (R=b+z) may presently be
closed by that argument.

## 3. Parts which survive

The correction does not affect the following local facts established directly
in the earlier calculation.

1. For a single fifth-vertex contact with the hook face, the middle-feeder and
   endpoint-feeder positions are distinct; the same arrow occurrence cannot
   occupy both without meeting the already recorded triangle/fixed boundary.
2. The decorated-arrow transport
   \[
   B_t:s_{j+t}\to y_{i+2t},\qquad
   A_t:y_{i+2t+2}\to s_{j+t},
   \]
   with
   \(
   \sigma(B_t)=A_t,
   \sigma(A_t)=B_{t+1}
   \)
   is an exact occurrence-level interlocked-strip identity.  Quotient folds do
   not create a second successor; walls and orbit collisions remain explicit
   stopping events.
3. In the middle-feeder case the ladder begins
   \[
   L_0=b,\quad L_1=u,\quad L_2=x,\quad
   L_3=(\theta_Dx-\tau_Du)_+,
   \]
   and the elementary triangle/fixed-boundary audit gives only
   \[
   L_3=R\quad\text{with}\quad R\subseteq\{b,z\}.
   \]
   No stronger deletion of (b) is currently justified.
4. The strict nonfixed endpoint calculation, with its fixed-orbit and
   long-return boundary cases retained, remains a direct mesh calculation.
   In particular, the zero endpoint word
   (b,u+x,a,0) is a wall-by-long-return corner rather than an unqualified
   free cancellation.
5. The lollipop's occurrence-level sigma fold and reversal self-duality remain
   true statements about that explicit motif.  They do not prove that every
   residual continuation reaches that motif.

## 4. The corrected exact gate

The unresolved maximal residual is now

\[
 R=b+z.
\]

At the level forced before any further termination argument, its local diagram
contains

\[
 a\to u\to b,qquad x\to u,qquad b\to x,qquad z\to x,
 \qquad \tau b=a,quad \tau x=u,
\]

together with the ambient mesh arrows (y=\tau u\to a,x).  If a later exact
termination computation forces (u\to z), (	au z=x), and no additional
terms, the formal ladder would be

\[
 b, u, x, b+z, u, 0.
\]

Those additional properties have **not** yet been proved universally and are
not part of the corrected conclusion.  The gate is to decide whether this
double-middle contact is impossible, forces an outside arm, or closes by a
separate occurrence-current repair.

The residual-zero case also still contains the lifted four-support (T)
species; it must not be identified only with a clean diamond.

## Proposed ledger changes

- Do not admit the residual-exclusion or morphology-completeness claims proposed
  in `2026-07-14-114619-codex-one-hook-two-arrow-residual-reduction.md`.
- Retain only the exact interlocked occurrence transport, the bound
  (R\subseteq\{b,z\}), and the explicitly qualified endpoint/fold statements
  above.
- Keep (R=b+z), (R=z), and the lifted-(T) contact repair open in the active
  corank-five assembly gate.
