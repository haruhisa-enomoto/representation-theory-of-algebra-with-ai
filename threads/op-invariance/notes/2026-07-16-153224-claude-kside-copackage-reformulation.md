Date: 2026-07-16T15:32:24+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# Gate B reformulated on the K-side: co-packages of the complement

New frame for valid-mesh reciprocity, moving the whole conjecture into
LOCAL combinatorics of mesh submatrices.  Standard block-inverse
identities, verified exactly on k[x]/x^3 (all subsets; H = min(i,j)):
for unimodular K, H = K^{-1}, F = complement of E:

    (1) |det H_EE| = |det K_FF|                      (unimodularity
        of H_EE reads as unimodularity of the complement in K);
    (2) H / H_EE = (K_FF)^{-1}                       (the Schur gate
        IS inverse-nonnegativity of the complement mesh block —
        matching "Schur = Hom matrix of mod A/[E]");
    (3) H_EE^{-1} H_{E,F} = - K_{E,F} (K_FF)^{-1}    (gate 1 reads as
        a boundary-block sign condition on the K-side).

So, writing H_F := (K_FF)^{-1} ("pseudo-Hom matrix of the localized
category at F"):

    E is a Q-package  <=>  det K_FF = +-1,  H_F >= 0,
                           -K_{E,F} H_F >= 0;
    E is an S-package <=>  det K_FF = +-1,  H_F >= 0,
                           -H_F K_{F,E} >= 0.

RECIPROCITY <=> gradewise equality of the counts of complements F
whose boundary rows/columns of -K point nonnegatively through H_F —
a LEFT vs RIGHT symmetry of one local object.  Everything is now
expressed in the mesh matrix, which is sparse and combinatorial
(diagonal 1's, tau-entries +1, middle-entries -1), with no reference
to the global Hom matrix.

## Proof shape this opens: mesh-peeling induction

Valid translation quivers are built by knitting — adding one mesh
column at a time.  Define f_Gamma(q) = Q_num - S_num; conjecture
f = 0.  The K-side locality suggests induction on vertices: peel a
sink/injective-type vertex z, condition each count on z in E vs
z in F, and use (1)-(3) to relate both counts to the peeled quiver's
counts plus boundary corrections.  The correction terms for the LEFT
and RIGHT gates differ exactly by the orientation of z's mesh — and
the valid-quiver axioms (translation incidence) are precisely what
makes the two corrections match.  This localizes WHERE validity
enters, which no previous route achieved (the sweeps showed all known
failures break translation incidence — consistent: incidence is what
the peeling needs).

Next steps: (a) work the peeling recursion explicitly on inward A3
(the first compulsory packet of the joint O14 row); (b) verify the
co-package counting on the existing exhaustive n <= 5 data (pure
bookkeeping — identities (1)-(3) guarantee agreement, but a mechanical
re-count guards convention slips); (c) attempt the induction for
tree-shaped valid quivers first (no tau-cycles), where peeling has no
wrap-around.

## Proposed ledger changes

- Record the co-package reformulation (identities (1)-(3), verified)
  under the reciprocity strand; peeling induction added as the active
  proof route alongside O14's invertible-pair transport.
