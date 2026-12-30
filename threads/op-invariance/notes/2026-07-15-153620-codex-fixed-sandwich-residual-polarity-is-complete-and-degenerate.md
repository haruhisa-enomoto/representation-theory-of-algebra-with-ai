Date: 2026-07-15T15:36:20+09:00
Agent: codex
Type: counterexample
Strand: full-colon-conservation
Related strands: annihilator-flags, common-core-pascal-current

# Fixed-sandwich residual polarity is complete and degenerate on realized shadows

## Outcome

The ordinary ideal-residual polarity for a fixed sandwich does not pair the
realized row and column shadows. It fails for a structural reason stronger than
a sporadic counterexample: every realized left shadow is incident with every
realized right shadow under the containment relation.

For a common core \(K\), write

\[
\mathcal L_K=\{UJ_R:jR=K\},\qquad
\mathcal R_K=\{J_RV:jR=K\},\qquad
W=UJ_KV.
\]

Then for all \(L\in\mathcal L_K\) and \(R'\in\mathcal R_K\),

\[
        LR'\subseteq W.
\]

Consequently the formal context is complete. On the full ideal lattice the
standard residual Galois connection survives, but realized pairs give only the
tautological inclusions

\[
        R\subseteq L^\perp,\qquad L\subseteq{}^\perp R.
\]

After restriction to the finite shadow semilattices, both residual maps are
constant at their maxima. Thus the only closed restricted pair is the top
pair, and no bijection between the nontrivial Q and S shadows results.

## 1. Ambient ideal residuals

Fix a ring \(H\), ideals \(W,L,R\), and define

\[
 L^\perp=\{x\in H:Lx\subseteq W\},\qquad
 {}^\perp R=\{x\in H:xR\subseteq W\}.
\]

These are two-sided ideals and satisfy the standard residuation equivalence

\[
 IX\subseteq W
 \quad\Longleftrightarrow\quad
 X\subseteq I^\perp
 \quad\Longleftrightarrow\quad
 I\subseteq{}^\perp X.
\]

Hence the two antitone maps form a Galois connection on the full lattice of
two-sided ideals, with double-residual closure operators

\[
 I\longmapsto{}^\perp(I^\perp),\qquad
 X\longmapsto({}^\perp X)^\perp.
\]

Now let \(J\) be a coordinate ideal and put

\[
        L=UJ,\qquad R=JV,\qquad W=UJV.
\]

Coordinate ideals are idempotent, so \(LR=UJ^2V=W\). More importantly,

\[
        LV=UJV=W,\qquad UR=UJV=W.
\]

It follows immediately that

\[
        V\subseteq L^\perp,\qquad
        U\subseteq{}^\perp R.                         \tag{1.1}
\]

Since \(R=JV\subseteq V\) and \(L=UJ\subseteq U\), an ambient formal-concept
identity

\[
        R=L^\perp,\qquad L={}^\perp R
\]

can hold only if \(R=V\) and \(L=U\). These necessary conditions are not
asserted to be sufficient.

## 2. Cross-products make the realized incidence complete

Take two arbitrary raw coordinates \(A,B\) with the same common core \(K\).
Associativity of ideal multiplication and the elementary containment
\(J_AJ_B\subseteq J_A\) give

\[
\begin{aligned}
 (UJ_A)(J_BV)
   &= UJ_AJ_BV\\
   &\subseteq UJ_AV\\
   &= W.
\end{aligned}                                                   \tag{2.1}
\]

Thus every member of \(\mathcal R_K\) lies in the residual of every member of
\(\mathcal L_K\), and dually. This does not depend on the exact shape of the
fiber, representation type, or field.

The same argument is even global for a fixed left shadow: every coordinate
right shadow \(J_BV\), regardless of its common core, is contained in
\((UJ_A)^\perp\) relative to \(W_A=UJ_AV\). Ordinary containment residuals
therefore forget the coordinate matching rather than recover it.

## 3. Restricting to shadow ideals still collapses

The fixed-sandwich theorem makes \(\mathcal L_K\) and \(\mathcal R_K\) finite
join-semilattices. Since \(R\subseteq K\) for every raw \(R\) with \(jR=K\),
their maximum elements are

\[
        L_K=UJ_K,\qquad R_K=J_KV.
\]

Define the natural restricted residuals by taking the join of all compatible
realized shadows:

\[
\rho_K(L)=
\bigvee\{R'\in\mathcal R_K:LR'\subseteq W\},
\]

\[
\lambda_K(R)=
\bigvee\{L'\in\mathcal L_K:L'R\subseteq W\}.
\]

Equation (2.1) yields the exact formulas

\[
        \rho_K(L)=R_K\quad\hbox{for every }L\in\mathcal L_K,
\]

\[
        \lambda_K(R)=L_K\quad\hbox{for every }R\in\mathcal R_K.   \tag{3.1}
\]

Hence both double-residual closures send every individual shadow to the top
shadow. The only individually closed restricted shadows are \(L_K\) and
\(R_K\).

Equivalently, if one uses the standard formal-context convention with
\(\mathcal L_K\) as objects, \(\mathcal R_K\) as attributes, and incidence
\(LR\subseteq W\), the incidence relation is the complete bipartite relation.
Its unique formal concept is

\[
        (\mathcal L_K,\mathcal R_K),
\]

whose join representatives are precisely \((L_K,R_K)\). This is not a pairing
of the individual row and column shadows.

## 4. First exact counterexample and mandatory controls

The first mandatory exact counterexample is the maximal loop core
\(K=1991\).

The S-exact rank-five state \(B=199\) satisfies

\[
        dB=B,\qquad cB=K.
\]

Therefore

\[
        UJ_B=UJ_K=U,\qquad J_BV\ne J_KV=V.
\]

The inequality of right shadows follows from full recovery:
\(dB=B\ne K=dK\). But (1.1) gives

\[
        V\subseteq(UJ_B)^\perp.
\]

Thus

\[
        J_BV\subsetneq V\subseteq(UJ_B)^\perp,
\]

so \(R=L^\perp\) fails exactly. Dually, the Q-exact rank-five state
\(A=1984\) has \(cA=A\), \(dA=K\), whence

\[
        UJ_A\subsetneq U\subseteq{}^\perp(J_AV).
\]

The same two-sided audit is supplied by the existing exact controls:

| control/core | Q non-top left shadow | S non-top right shadow |
|---|---:|---:|
| loop \(1991\) | \(1984\) | \(199\) |
| hereditary D4 \(1800\) | \(1792\) | \(1544\) |
| hereditary D5 \(519186\) | \(491520\) | \(24594\) |

In each row, the Q state is c-fixed with d-closure equal to the displayed
core, while the S state is d-fixed with c-closure equal to that core. Full
shadow recovery therefore certifies the strict inclusions without a new
matrix computation. The exact states are already preserved in

    data/op-invariance/annihilator_flag_duality_obstruction.json

and in the notes establishing the D4 and D5 witnesses.

## 5. Weakest surviving residual statement

The full ideal-lattice Galois connection is valid and may still organize
arbitrary factorizations \(IX\subseteq W\). For a realized coordinate pair it
gives only

\[
        JV\subseteq(UJ)^\perp,\qquad
        UJ\subseteq{}^\perp(JV).
\]

These inclusions are strictly weaker than the full-colon recovery theorem and
carry no Q/S enumeration: all coordinate shadows lie in the relevant
residuals. The induced restricted polarity is the constant top closure (3.1).

A future polarity mechanism would therefore have to retain information lost
by containment, for example exact product equality \(LR=W\), a quotient defect
measuring the gap from \(W\), or signed incidence data. Product equality is
not itself an antitone Galois relation, so it requires an additional
independent construction.

## Adversarial audit

- The counterexample is not based on unequal Q/S counts; the general
  absorption identity (2.1) proves degeneration before counting.
- No Frobenius, self-injectivity, or boundary equivalence is assumed.
- Ambient residuals and residuals restricted to realized shadow ideals are
  distinguished explicitly.
- The loop, hereditary D4, and mixed-sign hereditary D5 controls are audited
  through previously certified exact states.
- The valid full ideal-lattice Galois connection is retained. Only the proposed
  identification of its formal concepts with individual coordinate shadows is
  refuted.
- The fixed-sandwich theorem remains tool-bearing despite being OP-equivalent;
  this no-go concerns ordinary containment polarity only.

## Proposed ledger changes

- Add under the fixed-sandwich opportunity, proved/agent: ordinary
  containment residuals do not pair realized left and right shadows. Every
  cross-product \((UJ_A)(J_BV)\) with \(jA=jB=K\) is contained in the common
  sandwich \(W\), so the realized formal context is complete.
- Record that the restricted residual maps are constant at
  \(J_KV\) and \(UJ_K\); only the top restricted pair is closed. Cite loop
  states \(199/1984\), D4 states \(1544/1792\), and D5 states
  \(24594/491520\) as exact witnesses.
- Keep the ambient ideal-lattice residual Galois connection as a valid but
  non-enumerative structure. Any useful refinement must retain exact product
  or defect data rather than mere containment.
