# What point-supported marks and horizontal transport flags can detect

Date: 2026-12-02T15:36:28+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred.

Use the [16-vertex rational coefficient B, trace-bound objects and cubic transfer F](2026-12-02-152123-a-finite-coefficient-with-a-trace-bound-and-no-affine-predecessor.md). The eight V-type vertices occur in four twist pairs. Write K_i,J_i for the two induced projectives in the [two-phase species Θ](2026-12-02-152542-projective-stalk-markings-descend-to-scalar-two-vertex-algebras.md). The arrow given by F has degree one and the reverse identity arrow has degree zero.

## A rank condition on any graded enlargement

Take an endomorphism algebra of the sum of all K_i,J_i with finitely many graded Θ-module marks. Include every indecomposable summand with its grading. Give K_i its first component in degree zero and its second in degree one; both components of J_i have degree zero. For a marked object Y=(U,W;a,b), let U(z),W(z) record its two graded B-module components. A necessary condition for either finite regular dimension is that the eight-dimensional columns
```
eval at z=1/3 of  (dim U_i(z) − dim W_i(z))_{i of type V}
```
span ℚ⁸. The same holds with the [one-point source](2026-12-02-152542-the-new-source-and-its-terminal-frame-tests.md) after including its corresponding column.

Indeed the K_i and J_i rows of the Hom matrix evaluated at z give respectively the graded components of their target. At z=1/3 their differences on all old K_j,J_j are zero for these eight i. If a nonzero coefficient row t on the eight differences also killed the extra columns, it would annihilate the full matrix there. At the reciprocal value 3 the corresponding signed **column** sum has on the J_j rows the vector with entries (3r_j−1)(Ct)_j for C_{ji}=dim Hom(Q_j,Q_i), extending t by zeros to the other indices. It is nonzero since C is unimodular and r_j≥1. Thus t fails to kill the reciprocal transpose at 1/3, contradicting the [graded Cartan image criterion](2026-12-02-054400-the-two-graded-cartan-image-tests-are-equivalent-even-for-singular-matrices.md). Replacing the algebra by its basic version or opposite leaves the two conclusions intact, using graded indecomposables and their shifts. Additional induced K(T),J(T) with the standard gradings give zero columns at 1/3 for this difference, as for projectives.

A sheaf complex supported at finitely many base points has equal Euler evaluations at both twists in each pair. Thus **any finite number of gradable marks whose phase components are point-supported**, together with arbitrary induced objects, leaves both regular sides infinite. This applies equally to modules on multiple fibres or thickened fibres. Indeed each homogeneous summand is again supported there. For a general mark, subtracting the two entries in each V twist pair gives, up to a common sign, the difference of the generic Euler ranks of its phase components at that V layer, with their homogeneous multiplicities evaluated at 1/3. This follows by the Euler sequence on P¹ (or Riemann–Roch) applied to its derived vertex evaluation. Consequently the marks with nonzero generic rank differences must supply **four independent** such four-component vectors. This necessity is compatible with the independent failure of every marking solely by coefficient projective stalks.

## Precisely which inputs have proper raw cuts for all horizontal transport flags

Let Q_{i,c,h} denote the projective attached to ℬe_{i,c}⊗O(−i+h) in the projective-line construction. For each color c, each i=0,1,2 and each h=0,1 include the flag W_f=(Q_{i,c,h},Q_{i+1,c,h}; a=0,b=f), where f:Q_{i+1,c,h}→Q_{i,c,h} is given by the horizontal identity transport multiplied by s₀. These twelve flags are actual ordinary Θ-modules. Put S(Y)=(0,Y), L(Y)=(Y,0). The canonical short exact sequences ending in S(Y) and L(Y) have middle terms J(Y) and K(Y), respectively. The first is proper for W_f precisely if Hom_B(f,Y) is onto. A map W_f→S(Y) is an arbitrary map Q_{i+1,c,h}→Y, and lifting to J(Y) is factorization through f. The second is proper precisely if Hom_B(f,Y) is injective: a map to L(Y) is a map Q_{i,c,h}→Y vanishing on f, and every composite via K(Y) has first component zero by faithfulness of F. Ordinary projectives pose no further properness condition.

Thus both raw cuts at Y are proper for all twelve flags exactly when Y is a finite-dimensional affine object of the trace chart. To prove necessity, transport Y through tilting to a bounded coherent ℬ-complex with vertex complexes M_{i,c}. For fixed c,i, evaluation at both twists says that the map of complexes
```
s₀e: M_{i,c} → M_{i+1,c}(1)
```
is a quasi-isomorphism. Indeed both consecutive line bundles have zero derived Hom to its cone: RHom from the projective summands to Y is concentrated in degree zero, and both maps on that degree are precisely the two prescribed isomorphisms. The consecutive pair generates on P¹. At the point s₀=0, surjectivity on coherent cohomology stalks of a map divisible by a uniformizer forces the target stalk to vanish by Nakayama's lemma, hence the source too. Each resulting coherent cohomology sheaf is supported on a finite set in the affine chart. Global sections there are exact and faithful on such sheaves, and the tilting heart condition now implies there is only degree-zero cohomology at each vertex. Every e is invertible on this support. Identifying the four horizontal layers gives exactly the finite-dimensional affine trace category, including its modules at generalized characters. In the other direction both maps are invertible on every such object, proving sufficiency.

The positive orbit therefore has proper cuts at every iterate. Any input Y for which these two cuts are proper is already excluded as a possible backward source, in every ordinary coefficient Ext degree, by the trace theorem applied to FᵐY against X₁. The assertion concerns the two specified sequences at the same input. A general relative extension can pass through other modules, so the argument gives no finite injective-dimension bound for the source projective.
