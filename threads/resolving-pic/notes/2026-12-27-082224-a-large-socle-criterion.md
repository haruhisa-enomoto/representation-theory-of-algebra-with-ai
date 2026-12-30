# A large socle in the right class suffices

Date: 2026-12-27T08:22:24+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Use finite modules over a finite-dimensional algebra A and a complete
hereditary pair (C,V) with core add T. Suppose A/rad A and
End_A(T)/rad End_A(T) are separable over the field. Write P_j
for the indecomposable projective covers of the vertex simples.

**Criterion.** Suppose Y∈V has

    0 < dim Hom(P_j,Y) ≤ 2 dim Hom(P_j,soc Y)

for every j. Then resolving PIC holds for C. This permits any
finite sum of objects in the right class. Dually a module X∈C
with 0 < dim Hom(X,I_j) ≤ 2 dim Hom(top X,I_j) at every ambient
indecomposable injective I_j suffices as well.

In fact write h(−,−) for the dimension of Hom and P_Z for
the minimal projective cover of Z∈C. Every map P_Z→soc Y
factors through Z. Hence

    h(P_{ΩZ},soc Y) ≤ h(ΩZ,Y)
      = h(P_Z,Y) − h(Z,Y)
      ≤ h(P_Z,Y) − h(P_Z,soc Y)
      ≤ h(P_Z,soc Y).

The equality uses orthogonality. Iteration bounds all projective
multiplicities along each minimal resolution since the weights
h(P_j,soc Y) are strictly positive. Apply
[the bounded syzygy theorem](2026-12-27-082224-specializing-bounded-syzygies.md).
Dualize the whole complete pair to obtain the second test.
The core has the same count and its endomorphism algebra is
replaced by its opposite.

In particular over a split local algebra in this scope a
counterexample would require every nonzero Y∈V to have dimension
strictly greater than twice its socle dimension. Every nonzero
X∈C would likewise have dimension strictly greater than twice
its top dimension.
