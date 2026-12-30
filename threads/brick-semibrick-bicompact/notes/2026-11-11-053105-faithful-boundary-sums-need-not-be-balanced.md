# Faithful canonical boundary sums need not be balanced

Date: 2026-11-11T05:31:05+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

This note tests a possible route to the uniform witness bound in Claim 170.
The endomorphism algebra of the sum of the canonical boundary bricks is
hereditary. Even when that sum is faithful, however, its double centralizer
need not recover the original algebra. The failure persists for nonsimple
rigid labels, with no projective in the torsion class and no injective in
the torsion-free class. It occurs over every field in Dynkin type A5.
It is not a counterexample to Asai's conjecture.

All A-modules below are finite-dimensional right modules. Endomorphism rings
in the mathematical statements use ordinary composition. For G_A put
R=End_A(G), acting on G on the left. The comparison map is
A^op -> End_R(G). Balanced means that this map is an isomorphism when G is
faithful. The computational encoding uses the opposite endomorphism algebra
so that both module inputs have right actions.

## The hereditary endomorphism algebra

Over an algebraically closed field, let D={D_i} and U={U_j} be finite
semibricks with Hom(D_i,U_j)=0 for all i,j, and set G=direct-sum(D union U).
This applies to the canonical labels of a bicompact torsion pair. The
diagonal endomorphism spaces of the labels are k, all off-diagonal spaces
within each semibrick vanish, and the only remaining spaces are
Hom(U_j,D_i). No two such maps compose. Hence R, up to the choice of
opposite convention, is the path algebra of the bipartite quiver with
dim Hom(U_j,D_i) arrows from U_j to D_i. In particular R is hereditary
and its radical has square zero. Faithfulness of G gives injectivity of
the comparison map, but not its surjectivity.

## An explicit canonical pair

Let k be any field and let A=kQ for

```text
0 <-a- 1 -b-> 2 <-c- 3 -d-> 4.
```

There are no paths of length two, so dim A=9. For an interval of this
underlying path, use the thin module with k on its vertices and identity
maps on its arrows. Define

```text
D0=[0,1], D1=[1,2], D2=[2,3], D3=[3,4], U=[0,4],
M=D0 direct-sum D1 direct-sum D2 direct-sum D3,
G=M direct-sum U.
```

The D_i are pairwise Hom-orthogonal bricks, and U is a brick. For any X,
the equations for a morphism from an edge module give

```text
Hom(D0,X) = ker b_X,    Hom(D1,X) = ker a_X,
Hom(D2,X) = ker d_X,    Hom(D3,X) = ker c_X,
```

where the identifications send a morphism to its source-vertex vector.
Thus M^perp is exactly the class of representations with all four arrow
maps injective. This class equals Sub(U), the submodules of finite sums
of U. One inclusion is immediate. For the other, form the vector-space
pushout of X0 and X2 over X1, then its pushout with X4 over X3. Since all
four maps are injective, each of the five vertex spaces embeds in the
resulting finite-dimensional space W. These embeddings identify vectors
along every arrow and give X -> U tensor_k W, a monomorphism of modules.

The injective-arrow condition is closed under submodules and extensions,
so F(U)=Sub(U)=M^perp. Consequently (T(M),F(U)) is a torsion pair. It is
functorially finite: Sub(U) is a finitely cogenerated torsion-free class
(or use that A is representation-finite). The finite semibrick
correspondences identify D={D0,D1,D2,D3} and {U} as its exact canonical
lower and upper label sets. No additional label is being omitted.

All five labels are nonsimple and rigid. Indeed each has endomorphism
dimension one, and the hereditary Euler form on its dimension vector
has value one. Also Hom(D_i,U)=0 and the Euler pairing of D_i with U
is zero, so Ext^1(D_i,U)=0. Rigidity gives an open orbit over an
algebraically closed field. The module U is faithful: the five vertex
idempotents and four arrow operators act by nine distinct matrix units.

Every indecomposable projective belongs to F: they are
S0, [0,2], S2, [2,4], S4, all submodules of U. Thus A belongs to F and
T has no nonzero projective. Every indecomposable injective belongs to T:
they are D0, S1, [1,3], S3, D3, and each has no nonzero map to U. For
[1,3], the equations at a and d force both source components of any map
to vanish, and those at b and c force its middle component to vanish.
Thus DA belongs to T and F has no nonzero injective.

## The double centralizer

The only nonidentity maps between distinct labels are the two
one-dimensional spaces Hom(U,D0) and Hom(U,D3). Their generators qL,qR
are the projections onto the coordinates {0,1} and {3,4}, respectively.
Every nonzero map from the upper label to a lower label is therefore
epic. The algebra R has dimension 7 and, up to opposite convention, is
the path algebra of the fork U -> D0, U -> D3 and two isolated vertices
D1,D2.

An R-linear endomorphism of G preserves its five label summands, because
R contains the five summand projections. On D1 and D2 there are no further
conditions; these contribute 4+4 dimensions. On U,D0,D3, the maps on
D0,D3 are determined by the map on U, which must preserve both kernels
of qL and qR. Write the underlying space of U as L direct-sum C direct-sum V,
where L=<u0,u1>, C=<u2>, V=<u3,u4>. The kernel conditions are exactly

```text
L maps into L+C, C maps into C, V maps into C+V.
```

They give 4+2+1+2+4=13 dimensions. Hence

```text
dim End_R(G) = 4+4+13 = 21 > 9 = dim A.
```

There is also a direct witness to nonsurjectivity: the projection onto
D1, zero on every other summand, commutes with R. If it came from A,
it would act as zero on the faithful summand U and so would be zero
on G, a contradiction. This establishes the failure over every field
without a finite-field extrapolation.

## Verification and consequence for the proof route

The [fixed-witness verifier](../../../experiments/brick-semibrick-bicompact/verify_boundary_double_centralizer.py)
checks the full label Hom matrix, self- and cross-Ext^1 vanishings,
faithfulness, the projective and injective tests, and both centralizer
dimensions over GF(5). Its [manifest](../../../results/brick-semibrick-bicompact/boundary-double-centralizer.md)
records the local certificate and regeneration command. The all-field
assertion is supported by the preceding symbolic argument, not by that
one finite-field computation.

Hereditary methods for R cannot be transferred to A by asserting that
the faithful boundary sum is balanced. This obstruction already satisfies
the nonsimple, open-orbit, joint-faithfulness, cross-Ext, and ordinary
projective/injective exclusions used in the restricted Asai test.
It does not say these conditions are sufficient for a counterexample;
the displayed pair itself is functorially finite.

Claim 78's double-centralizer statement concerns a different module: the
injective cogenerator E of the large HRS heart. Its proved comparison
cannot be replaced by the sum G of boundary labels. That claim is unchanged.
The present result is a route obstruction and is not added as a new
conjecture-resolution claim.
