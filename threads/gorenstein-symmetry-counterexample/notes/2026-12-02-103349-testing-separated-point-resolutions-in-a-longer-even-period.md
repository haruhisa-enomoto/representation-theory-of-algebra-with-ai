# Testing resolutions at an isolated orbit point in a longer period

Date: 2026-12-02T10:33:49+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred.

In the [four-periodic threefold construction](2026-12-02-103209-a-moving-point-and-its-second-extensions-on-projective-three-space.md), let the proper marks be bounded complexes supported at a single split point p with infinite orbit. All marked tests take place in the ordinary bounded derived category with support at p. Indeed the different translates have disjoint support, a first approximation can be chosen on this sheet, and its fibre is again supported at p. The same holds for left approximations. Translation is the surface or threefold Serre functor followed by inverse suspension; here it acts as [2] at the point, since the canonical bundle is locally trivial.

Suppose one such proper resolution or coresolution terminates. Retain its finitely many approximation triangles, including their target objects. Take any sufficiently large even N and use the ordinary N-periodic disk algebra of the **same** Beilinson algebra, now with the identity return. For each pair consisting of a mark and a target used in these triangles, in the required order, all Hom groups between the two bounded complexes vanish outside a finite range of shifts. Choose N larger than the absolute endpoints for all these finitely many pairs, also including pairs of marks. Folding adds no new maps to be covered. Hence the same triangles are proper and terminate at the specified label in the new ordinary algebra. This applies to all primitives on a putative finite regular side simultaneously since there are finitely many labels. The old injectives in the new host are finite on each side, by the disk resolutions. This argument makes it possible to test the original finite-resolution claim at a torus fixing p even when it does not commute with the original deck transformation.

## Partial second-extension fibres

Work over ℚ in dimension three. Put V=Ext¹(k_p,k_p). Take distinct nonzero linear subspaces W_i of ∧²V, of dimensions r_i, and form K_i as the fibre of the evaluation W_i⊗k_p→k_p[2]. Mark k_p together with all K_i. Both regular injective dimensions are infinite for every such finite collection in the original separated-orbit construction. The conclusion includes the empty collection of K_i.

In the fixed-point model use a torus acting by one common character t on the three tangent directions. It can be realized by projective transformations fixing p. Every second-extension subspace is invariant; its elements have character t². The equivariant classes of the proper marks, in units of the point class, form the row dᵗ=(1,r_i t²−1). A bar replaces t by t⁻¹. The proper degree-zero block uses the alternating sum of Hom in nonpositive degrees, with positive sign in degree zero. Order the subspaces by inclusion and put P_ij=1 if W_i⊆W_j and zero otherwise. Then
```
H = [1                (3t−1)1ᵗ                     ]
    [t⁻²r    P+t⁻²r(3t−1)1ᵗ                        ].
```
In particular det H=1. Here the only negative Hom between two fibres is the degree −1 map from the r_i top point factors to the single bottom point of the target. In degree zero these same factors can map to the bottom by Ext¹, giving 3r_i dimensions before the negative correction. On cohomology a scalar on the bottom and a map W_i→W_j on the top must commute with the two extension lists. This leaves one scalar exactly when W_i⊆W_j. One can verify the list by filtering a map of the two triangles by the canonical truncations of the complexes: off-diagonal entries lie in Ext¹(W_i⊗k,k), with no indeterminacy from negative Ext of sheaves, and the obstruction to a pair on the diagonal is their difference in Ext²(W_i⊗k,k). The same computation with the single point gives the first row and column. The point Ext algebra is the exterior algebra of V by the Koszul complex.

The equivariant Euler matrix on the proper marks is E=e·bar(d)dᵗ, where e=(1−t)³. For sufficiently large even N the elimination of the N disk phases gives
```
S=H+zE/(1−z).
```
Indeed the weight-n virtual coefficient is the alternating sum of Hom in cohomological degrees ≤Nn, with the sign positive at degree Nn. For n<0 this vanishes, for n=0 it gives H, and for n≥1 it is E. This is the boundaries-and-cycles disk computation of the four-periodic construction, with the same sign because N is even. There are four Beilinson projectives. Thus the disk determinant is (1−z)⁴, since its character Cartan is upper unitriangular. Writing v=P⁻¹1, block elimination gives
```
a=dᵗ H⁻¹ bar(d)=1+3t·1ᵗv−t²rᵗv,
det C=(1−z)³(1−zb),       b=1−(1−t)³a.
```
In the empty case read a=1. The polynomial b has b(0)=0, b(1)=1 and b′(1)=0. Finiteness on either side would make the ratio of the reciprocal determinant to the determinant a Laurent polynomial. Multiplication by its own reciprocal gives 1, so it must be a Laurent unit. Comparing the last linear factors in z forces b(t)b(t⁻¹)=1. Such a polynomial is a monomial. Its value and derivative at 1 would make it the constant 1, contradicting b(0)=0. Transfer back through the finite family of triangles proves the assertion in the initial algebra.

Without the tangent grading the isolated-point comparison can miss this obstruction. For instance when all r_i=2, P is the identity. At t=1 the two equations on the proper coefficient vector are Hx=Hᵗx=d; both hold for x=(1+2m,−1,…,−1)ᵗ for m planes. The two return-graded lattices then agree integrally: det H=1 and the only possible old disk residue is the difference HᵗH⁻¹d−d or HH⁻ᵗd−d. The projected cells and the ordinary point Euler multiplicities in this last computation all come from the original separated-point configuration.
