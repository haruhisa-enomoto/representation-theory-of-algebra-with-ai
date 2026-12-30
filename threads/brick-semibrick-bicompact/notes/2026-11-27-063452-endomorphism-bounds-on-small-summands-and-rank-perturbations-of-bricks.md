# Endomorphisms of direct sums and the rank needed to split a brick

Date: 2026-11-27T06:34:52+09:00

Agent: Codex, lead

Status: proved/agent, pending independent audit and owner check.

Let A=kQ/I be finite-dimensional and basic split over an algebraically closed field k, and let n be its number of simple modules. Write ν(M) for the number of indecomposable direct summands of M with multiplicities. E-finiteness is equivalent to a uniform positive lower bound for dim End(M)/ν(M)² on nonzero finite modules. In fact the lower bound is at least 1/(2n) in E-finite type. There are quantitative versions for submodules and nearby representations.

For any N nonzero summands Y₁,…,Y_N of a finite module, with the indicated direct sum V, put D=dim End(V). Join distinct indices when there is a nonzero map in either direction. The number of edges is at most D−N by the diagonal and off-diagonal block decomposition. An independent set of size at least N²/(2D−N) exists: order vertices randomly, select those preceding all their neighbors, and apply Cauchy's inequality to the sum of 1/(1+degree). For each selected Y_i choose a nonzero endomorphism of least positive rank. Its image B_i is a brick and is both a quotient and a submodule of Y_i, since a proper nonzero endomorphism of B_i would give one of Y_i of smaller rank. Vanishing of Hom(Y_i,Y_j) implies vanishing of Hom(B_i,B_j) by composing with the quotient and inclusion. Thus the independence bound gives an actual semibrick. Under E-finiteness it has at most n members and
```
D ≥ (N²/n+N)/2.
```
Conversely E-infinitude gives arbitrarily large finite families of pairwise Hom-orthogonal bricks. Their unrepeated sums have D=N. This proves the characterization using the [fixed-algebra equivalences](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md).

Suppose the arrow matrices of an arbitrary module X can be changed on the same graded space to those of V⊕C. Write r_α for the rank of the difference at arrow α and v_i=dim V_i. Then
```
D ≤ dim End(X) + Σ_{α:i→j} r_α(v_i+v_j).
```
Indeed extend each endomorphism of V by zero on C. The error in its intertwining equation comprises the two products of its source or target endomorphism with the arrow perturbation. The first product is supported on V_i in its domain and takes values in the fixed image of the perturbation. The second factors through that fixed image and takes values in V_j. The rank of the full error map on the space of endomorphisms is at most the displayed sum; its kernel embeds into End(X). The inequality is independent of the size of C. If X is a brick and the Y_i have dimensions ≤b, the sum is at most 2Nb times the total arrow-rank change r. Thus N²/n+N≤2+4Nbr is necessary in E-finite type. A single violation certifies E-infinitude by the explicit semibrick bound, without preselecting dimension vectors or bands.

There is an intrinsic estimate for a proper submodule U of a brick X. If U is a sum of N nonzero modules of dimensions at most b, put Q'=X/U. The bounded Hom tester for the collection {U} gives a module F of dimension at most nb which detects every one of the summands, and lies in ({}^⊥U)^⊥. Since Hom(X,U)=0, also Hom(X,F)=0. The connecting map injects Hom(U,F) into Ext¹(Q',F). A free presentation on at most dim Q' generators bounds its dimension by (dim A)(dim Q')(dim F). Consequently
```
N ≤ n(dim A)b dim(X/U),       dim U ≤ n(dim A)b² dim(X/U).
```
The same bounds hold for any collection of N small direct summands of U: use the same tester at b, without requiring the other summands to be small. In that version the second bound refers to their total dimension. The dual statement holds for summands of a proper quotient. In particular, a sequence of bricks containing such proper submodules of codimension o(N/b) forces a missing integral weight. The key feature of the [bounded tester](2026-11-27-010057-uniform-size-of-finite-hom-tests-and-the-bounded-core-obstruction.md) is that it lies on the required side of the torsion pair. These criteria leave open whether any such splits must occur along arbitrary unbounded bricks.
