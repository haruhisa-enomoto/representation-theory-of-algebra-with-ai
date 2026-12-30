Date: 2026-07-16T15:34:50+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# The peeling recursion and the PEELING LEMMA target

Working out the mesh-peeling induction (note 163310) exactly, for a
FINAL SINK z (no arrows out, tau^{-1}z undefined): then ROW z of K is
the unit row e_z^T, det K = det K', and Gamma' := Gamma minus z is
again valid unimodular (meshes of other vertices never involve z's
row).  Write, for F' = F minus z resp. F' = F:

    C1(F')      :=  -H_{F'} K_{F',z} >= 0          (z's mesh column
                    through the localized pseudo-Hom H_{F'} = K_{F'F'}^{-1});
    C2(E, F')   :=  K_{E,F'} H_{F'} K_{F',z} - K_{E,z} >= 0.

Block-triangular bookkeeping (row z unital) gives EXACTLY:

    Q_Gamma(E), z in E:   <=>  Q_Gamma'(E minus z)        [no extra]
    Q_Gamma(E), z in F:   <=>  Q_Gamma'(E) and C1 and C2
    S_Gamma(E), z in E:   <=>  S_Gamma'(E minus z) and C1
    S_Gamma(E), z in F:   <=>  S_Gamma'(E) and C1

(The asymmetry — Q free on the z-in-E side, S paying C1 twice — is the
left/right asymmetry of the boundary gates.)  Assuming reciprocity for
Gamma' (induction), gradewise reciprocity for Gamma is equivalent to:

    PEELING LEMMA:  #{S-packages of Gamma', grade k-1, FAILING C1}
                  =  #{S-packages, grade k, C1}
                   - #{Q-packages, grade k, C1 and C2}.

This is a LOCAL matching statement about z's mesh vector against the
package families of the peeled quiver — precisely the shape of the
swap-avoid canonical bijection (complete on inward A3, 11/11).  The
peeling thus explains WHY a violation-swap-type bijection is the right
object, and localizes where translation incidence enters (it is what
ties K_{F',z} to K_{z-adjacent rows}).

Scope: final sinks exist in directed valid TQs (trees/preprojective
shapes); periodic parts (tubes) need an orbit-peeling variant — same
staging as gate A (directed first, periodic second).

Next: (a) mechanically verify the four decomposition equivalences and
the PEELING LEMMA counts across all sink-peelable valid TQs of the
n <= 5 exhaustive sweep; (b) prove the lemma on trees (no wrap);
(c) orbit-peeling for tubes.

## Proposed ledger changes

- Record the peeling recursion (four equivalences) and the PEELING
  LEMMA as the reciprocity strand's active target; connects the
  swap-avoid bijection to the induction step.
