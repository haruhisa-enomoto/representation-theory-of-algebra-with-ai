# Cycle components in the quiver of projective presentations

Date: 2026-11-18T13:11:37+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k. Let M=⊕M_i and N be finite right modules with Hom(M,N)=0. Fix a projective presentation f_i:P_i→Q_i→M_i→0 for each summand of M. Form a finite quiver G with a vertex for each nonzero f_i. Between vertices i and j use dim_k Hom_A(P_j,Q_i) arrows i→j, subtracting one when i=j. The omitted diagonal basis vector is f_i itself. Where f_i=0, an incoming-orthogonal W must satisfy Hom(Q_i,W)=0, and that index needs no arrows.

**Theorem.** Suppose each strongly connected component of G is an isolated vertex in its induced quiver or a single oriented cycle, including a single loop. An arbitrary-dimensional common orthogonal for M,N then gives a finite one over k. Over the algebraic closure a witness exists of total dimension at most
```
max( dim_k A,  max_C Σ_{i∈C} dim_k Q_i ),
```
with C ranging over the strongly connected components. The same conclusion holds if the quiver of projective presentations for the left module D_k N has this property. In particular a bicompact pair is functorially finite if a torsion generator admits a single projective presentation P→Q with dim Hom(P,Q)≤2, or if a torsion-free generator admits the dual copresentation. More generally the quiver test applies to arbitrarily many summands and arbitrary N.

The needed quiver is computed in the original finite algebra. Every minimum geometric witness gives a simple representation of it whenever some Hom(Q_i,W) is nonzero. In an arithmetic family of failing pairs, minimum geometric witnesses eventually require a component with at least two independent cycles on each of the two presentation quivers. Those components support the two simple representations just described.

## A simple quiver representation from a minimum witness

Take any right common orthogonal W, of arbitrary dimension for now. Each map Hom(Q_i,W)→Hom(P_i,W) induced by f_i is injective. Set F_i=Hom(Q_i,W) and choose a k-linear retraction r_i:Hom(P_i,W)→F_i. For u:P_j→Q_i set
```
T_ij(u): F_i → F_j,      v ↦ r_j(vu).
```
At i=j, T_ii(f_i) is the identity. Applying the T_ij to the chosen bases therefore makes F=(F_i) a representation of G. No relations in its path algebra need be assumed.

Suppose W is finite of minimum positive witness dimension. For a nonzero subrepresentation H=(H_i) of F put U=Σ_i Σ_{v∈H_i} im v ⊆ W. The evaluation from ⊕_i Q_i^{dim H_i} onto U is surjective. A map P_j→U lifts across it by projectivity, so is a sum of composites v u with v∈H_i and u:P_j→Q_i. Consequently r_j sends Hom(P_j,U) into H_j, whose maps take values in U. Exactness of Hom from both projectives gives an induced incoming retraction on W/U for every nonzero f_j. For f_j=0, Hom(Q_j,W/U)=0 by projectivity. The outgoing vanishing passes to W/U by precomposition with its quotient. Since U≠0, minimality now implies U=W. The preceding lifting statement gives F_j=r_j(Hom(P_j,W))⊆H_j for each j. This proves simplicity of F whenever it is nonzero. If F=0, every ordinary quotient of W satisfies both tests, so W is an ordinary simple module.

A finite simple representation of any quiver is supported on one strongly connected component: a terminal component of the induced quiver on its nonzero spaces gives a subrepresentation. On an oriented cycle over an algebraically closed field each simple representation has space of dimension at most one at every vertex. If any cycle arrow has a nonzero kernel, a line in that kernel supports a subrepresentation at its vertex, proving the assertion in this case. Otherwise the arrows are isomorphisms on a full supported cycle. An eigenline for the composite round the cycle propagates to a simple subrepresentation and hence is the whole representation. A proper support on the cycle reduces to one vertex. The same conclusion holds for a component of one vertex without a loop. Taking H=F in the evaluation onto W proves the displayed geometric size bound for minimum witnesses. The simple-module case has dim W≤dim A.

## The one-sided splitting algebra is PI even on an infinite witness

The path algebra of G and every fixed matrix amplification of it satisfy a polynomial identity under the stated component hypothesis. Indeed the ideal spanned by paths changing components is nilpotent, since the component quiver is acyclic. The quotient is a product of the internal path algebras. For a cycle of length c its path algebra embeds into Mat_c(k[t]) by sending the vertex idempotents to diagonal units and the arrows to consecutive matrix units, multiplying one of the arrows by t. Distinct paths with the same endpoints have different powers of t. A one-vertex component without a loop just gives k. The same embeddings into larger matrix rings work after fixed amplification. An alternating polynomial on more than the module rank of each matrix algebra over k[t] vanishes there by multilinearity. A product of sufficiently many such polynomials in disjoint variables vanishes on the amplification of the original path algebra by nilpotence. It is a nonzero polynomial in the free algebra.

Let U₀ be the sum of the images of all maps in all F_i. On W consider the operator algebra S generated by the right A-action and the entries of all r_j; equivalently use the opposite operator algebra for matrices acting on right modules. To describe entries without a splitting-field assumption choose finite projective dual bases of P_j and Q_j. An entry of r_j has the form
```
w ↦ r_j(p ↦ w φ(p))(q'),      φ∈Hom_A(P_j,A), q'∈Q_j
```
with φ and q' drawn from those fixed bases. It takes values in U₀. The entries together give precisely the retraction of the extended projective map, as may also be seen by choosing complementary summands of finite free modules.

On Z=⊕_i F_i⊗Q_i use the evaluation onto U₀. Native right multiplications by A lift to right multiplication on each Q_i. The displayed entry of r_j lifts on a pure tensor v⊗q from the i-th summand to
```
T_ij(u)v ⊗ q'      in the j-th summand,      u(p)=q φ(p).
```
Evaluation gives the required value on v(q). After choosing bases of the Q_i, all lifts are matrices over the image of kG (up to the common opposite convention), acting on copies of ⊕_i F_i with the corresponding vertex projections. Thus the algebra of lifts satisfies a polynomial identity by the previous paragraph. It preserves the kernel of evaluation, so its action on U₀ does also. On W/U₀ the entries of r_j vanish and only the image of A acts, which is finite-dimensional. In S the ideal of operators acting as zero on both U₀ and W/U₀ has square zero. Taking products of the identities for these two actions and then of two disjoint copies gives a polynomial identity on S.

We may convert projective presentations to free ones by adjoining complementary finite projectives. For f:P→Q choose a complement Q' making Q⊕Q' free, adjoin the identity of Q' to f, and then a zero source summand making its source free. The new retraction uses the given one on Hom(P,W), the identity on the added target complement, and zero on the remaining input coordinates. In free bases its entries belong to the algebra generated by A and the projective retraction entries. The same argument handles direct sums and zero f_i. The [one-sided PI theorem](2026-11-18-130703-one-sided-polynomial-identities-give-finite-common-orthogonals.md#ordinary-projective-presentations-and-closed-fibres) therefore supplies a finite-dimensional witness. Its scalar extension and the minimum-witness argument give the bounded geometric dimension. Conversely a geometric finite witness descends to a finite extension of k, and restriction of scalars preserves both Hom vanishings. Duality of arbitrary witnesses follows from finite presentation of M,N, or from the tensor formulation over the opposite algebra, giving the assertion from D_k N. [Duality of common orthogonals](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md#1-elementary-facts)

Finally suppose the original pair fails Asai. Spread the presentations as summands of fixed free modules and preserve their ordinary ranks, the finitely many Hom dimensions between projectives, and the nonzero f_i. Over a dense arithmetic open all the finite data used in G are constant. Finite common orthogonals exist at the closed points, and their least geometric dimensions exceed any prescribed bound after shrinking the open for that bound. The first part of the proof applies to every choice of retractions on each minimum geometric witness. Its supporting component therefore cannot be a single oriented cycle or a vertex without a loop once the dimension exceeds the displayed bound. A finite strongly connected directed multigraph outside those cases has more edges than vertices, hence at least two independent cycles. Apply the dual argument on the same open. [Closed-fibre witnesses of unbounded dimension](2026-11-18-130524-normalized-matrix-ranks-detect-functorial-finiteness.md#finite-fibres-and-the-ring-of-matrices)
