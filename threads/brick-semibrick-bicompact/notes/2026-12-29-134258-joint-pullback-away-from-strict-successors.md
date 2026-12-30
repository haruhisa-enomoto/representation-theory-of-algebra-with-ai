# Joint pullback away from strict successors

Date: 2026-12-29T13:42:58+09:00
Agent: Codex, campaign lead
Status: proved/agent, pending owner check. No independent audit.

Assume the algebraically closed minimum model and S a sufficiently
late finite stage. Use the lists of negative and positive S-simples
U_i,T_s and matrices A=(I−N)⁻¹, C=(I−M)⁻¹ of the
[filtration theorem](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md).
An arrow of N goes from i to j when N_ji>0. Use the same convention
for M.

Whenever k is **not** a strict successor of i in the transitive closure
of N, including k=i, pullback is injective on the sum

    ⊕_s Hom_B(U_i,T_s) ⊗ Ext¹_S(T_s,U_k) → Ext¹_B(U_i,U_k).        (1)

Dually, for l not a strict successor of s in the transitive closure
of M, pushout is injective on

    ⊕_i Ext¹_S(T_l,U_i) ⊗ Hom_B(U_i,T_s) → Ext¹_B(T_l,T_s).

For distinct endpoints there can therefore be at most one intermediate
vertex contributing. The diagonal independence also follows from the
[earlier simultaneous traces](2026-12-15-214925-maps-between-signed-labels-and-between-simple-modules-of-a-stage.md).
In total the number of pairs i,s contributing on the diagonals is at
most dim B/[B,B] minus the number of simples of B.

## Proof

As in the [unit-column case](2026-12-16-141633-filtrations-and-lifting-at-a-unit-column-of-the-induction-matrix.md),
the Hom factors in (1) have dimension at most one. A relation would
give a nonempty list of distinct T_s, a column a of nonzero maps
U_i→T_s and a nonsplit extension on each summand of

    0 → U_k → W → ⊕_s T_s → 0

such that a lifts over B to b:U_i→W. The S-socle of W is U_k.
If W∈f then b is S-linear by the target sign, impossible. Otherwise
the t-radical is a nonzero S-submodule. It contains U_k so its quotient
is in t as well. Thus W∈t.

The lift b is epic in H₋. Otherwise its nonzero H₋-cokernel D lies in
ℰ by quotient closure there. It belongs to t as well, since W∈t and
the ordinary cokernel of the H₋-epimorphism W→D belongs to J⊆t.
As D∈J^⊥ and D≠0, induction S⊗_B D is nonzero. A simple quotient
yields a nonzero B-map from D to an S-simple, giving on W a nonzero
map killing b. This is S-linear by the source sign. It must be a
scalar projection onto one of the T_s, contrary to the choice of a.

Now the vector of L-multiplicities in W in H₋ is A e_k. The epimorphism
from U_i gives A e_k≤A e_i and the inequality is strict in some entry.
Indeed the map cannot be an isomorphism by the ordinary signs, and
its kernel contains the simple socle L_i. But A is the finite sum of
the powers of N. Consequently k is a strict successor of i, proving
(1). Use the opposite argument for pushout. The distinct-endpoint
bound follows as in the unit-column case from the equal-class test
on nonsplit extensions between distinct simples of a semibrick in 𝒦.
For the diagonal bound use (1) at k=i and the simultaneous injectivity
of the traces for the negative semibrick. The resulting forms vanish
on commutators and on the primitive idempotents by the derivation rule.
