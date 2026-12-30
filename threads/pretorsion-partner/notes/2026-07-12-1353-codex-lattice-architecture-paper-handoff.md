Date: 2026-07-12 13:53 JST
Agent: codex
Type: handoff

# Lattice architecture and self-contained paper handoff

## Deliverable

The separate paper draft is
paper/pretorsion_lattices/main.tex.  It gives a self-contained synthesis of
the complete pretorsion lattice, the one-sided and image-closed closure
lattices, fixed-middle and fixed-half lattices, the torsion slice,
irreducibles/congruences, and the stable quotient.  Two independent agents
adversarially audited the mathematics and exposition; the final source
compiles to a 25-page PDF.

## Architecture

Put
\[
 \bot=(0,\operatorname{mod}A),\quad
 e=(\operatorname{mod}A,\operatorname{mod}A),\quad
 \top=(\operatorname{mod}A,0).
\]
Then
\[
 L_Q(A)\cong[\bot,e],\qquad
 L_S(A)^{\mathrm{op}}\cong[e,\top].
\]
For the boundary inclusions and coordinate projections,
\[
 \iota_Q\dashv\pi_Q,\qquad \pi_S\dashv\iota_S.
\]
Thus the boundary is the complete glued ordinal-sum sublattice
\(L_Q(A)\oplus L_S(A)^{\mathrm{op}}\).  The coordinate fibers are the
ambient intervals
\[
 [(\mathcal T,\operatorname{mod}A),(\mathcal T,\phi(\mathcal T))]
\]
and
\[
 [(\psi(\mathcal F),\mathcal F),(\operatorname{mod}A,\mathcal F)].
\]
The inclusion
\[
 PT(A)\hookrightarrow L_Q(A)\times L_S(A)^{\mathrm{op}}
\]
is only an order embedding; its lattice operations require the
least-compatible-partner corrections.

The lattice \(L_I(A)\) of image-closed subcategories is
\[
 \operatorname{Fix}(\operatorname{icl}),\qquad
 \operatorname{icl}(\mathcal C)
 =\operatorname{Gen}\mathcal C\cap\operatorname{Cogen}\mathcal C.
\]
It has the order-reflecting complete join-embedding
\[
 \Delta:L_I(A)\hookrightarrow L_Q(A)\times L_S(A),\qquad
 \mathcal Z\mapsto
 (\operatorname{Gen}\mathcal Z,\operatorname{Cogen}\mathcal Z),
\]
whose image is the set of tight pairs
\[
 \mathcal Q=\operatorname{Gen}(\mathcal Q\cap\mathcal S),\qquad
 \mathcal S=\operatorname{Cogen}(\mathcal Q\cap\mathcal S).
\]
The same-order product here contrasts with the \(L_S^{\mathrm{op}}\)
coordinate in \(PT(A)\).

The middle map
\[
 \mu:PT(A)\twoheadrightarrow L_I(A)
\]
is neither monotone nor antitone, and equality of middles is not a lattice
congruence.  The universal witness is
\[
 (0,\operatorname{mod}A)
 <(\operatorname{mod}A,\operatorname{mod}A)
 <(\operatorname{mod}A,0),
\]
whose middles are \(0,\operatorname{mod}A,0\).  Thus \(L_I(A)\) labels the
fixed-middle strata rather than being their lattice quotient.

In finite representation type, \(L_I(A)\) is a convex geometry with
\[
 \operatorname{JI}(L_I(A))
 =\{\operatorname{Gen}M\cap\operatorname{Cogen}M:
       M\in\operatorname{ind}A\}.
\]
The Gen and Cogen reflectors give bijections from this set to the
join-irreducibles of \(L_Q(A)\) and \(L_S(A)\).  The certified
equioriented-\(A_3\) witness in the 13:30 correction note shows that
\(L_I(A)\) need not be meet-semidistributive.

## Torsion and irreducibles

The zero-middle fiber is exactly
\[
 \operatorname{tors}A\xrightarrow{\sim}PT_0(A),\qquad
 \mathcal T\mapsto(\mathcal T,\mathcal T^\perp).
\]
It is a bounded complete, generally nonconvex sublattice of \(PT(A)\).
Inside \(L_Q(A)\), by contrast, it is the fixed-point lattice of
\[
 c_0(\mathcal U)={}^\perp(\mathcal U^\perp),
\]
and the inclusion need not preserve joins.

The paper separates three irreducible statements.

1. In finite type the lower boundary global irreducibles are
   \[
   (\operatorname{Gen}M,\operatorname{mod}A),
   \qquad M\in\operatorname{ind}A,
   \]
   with the dual upper-boundary completely meet-irreducibles.
2. For fixed \(\mathcal Z\), the candidates
   \[
   \mathbf j_M=
   \left(c_{\mathcal Z}\operatorname{Gen}(\mathcal Z\cup\{M\}),
   \alpha_{\mathcal Z}\operatorname{Gen}(\mathcal Z\cup\{M\})\right)
   \]
   must first be identified and then pass the exact survival condition
   \(M\notin\mathcal K_M\).
3. At \(\mathcal Z=0\), the survivors are
   \((\mathcal T(M),M^\perp)\), and their closure-equivalence classes have
   unique canonical brick representatives.

Fiber irreducibility does not imply global irreducibility; the
\(A_2\) brick-\(P_1\) torsion pair has two global lower covers with
different middles.  The full global irreducible classification remains
open.

## Proof audit

The paper writes out the binary and arbitrary partner-intersection
arguments, lifting calculus and global lattice proof, image-middle and
fixed-concept constructions, complete semidistributivity proof, exact
single-module survival criterion, dependency-length proof of
congruence-uniformity, and the stable image/preabelian universal
properties.  Literature attributions were checked against local primary
sources, including the algebraically closed-field scope of CFY's broader
completely join-irreducible theorem.

## Proposed ledger changes

- Add the boundary-spine adjunctions and fixed-half interval architecture.
- Record \(PT_0(A)\cong\operatorname{tors}A\) as a bounded complete
  ambient sublattice and distinguish this from its closure-fixed relation
  to \(L_Q(A)\).
- Add the tight-pair embedding
  \(\Delta:L_I\hookrightarrow L_Q\times L_S\), the nonmonotone middle map,
  and the one-sided irreducible-shadow bijections.
- Clarify that the fixed-middle irreducible theorem is fiberwise and does
  not classify global \(PT(A)\)-irreducibles.
- Cite paper/pretorsion_lattices/main.tex as the organized synthesis of the
  post-ledger complete-lattice, semidistributivity, stable-quotient,
  fixed-half, and irreducible results.
