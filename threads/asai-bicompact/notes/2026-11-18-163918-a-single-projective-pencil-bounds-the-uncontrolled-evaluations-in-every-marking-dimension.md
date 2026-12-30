# A single projective pencil bounds the remaining evaluations in every marking dimension

Date: 2026-11-18T16:39:18+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Use the [one-point coextension](2026-11-18-161954-the-marked-projective-quotient-and-its-stabilizer-compute-the-lower-boundary.md#the-ordinary-modules-and-the-faithful-quotient) with finite old algebra L, right mixed module W and marked subspace Q⊂W. Put H={l∈L:Ql⊆Q}, J=rad H and K={l∈L:J l=0}, a right ideal. Products QK denote their linear span in W.

**Theorem.** In a faithful geometric failure of marking dimension r>0 one has dim(W/QK)<r. In particular a faithful codimension-two failure with marks q,qj has dim(W/q ker(j|L))≤1. More generally any nonzero finite old module X which passes the incoming test with identity attachment gives a finite witness as soon as its tensor space modulo the evaluations on X[J] has dimension at least the number of linear evaluations sufficient to detect all maps X→S to the finite target. For a d-generated old module rd evaluations always suffice. The witness retains X as its entire old module.

In a faithful split local codimension-two failure the bound is an equality. With W=L/C, E=k·1+C and K=ker(j:L→L) it forces rad L=C⊕K as right ideals and jL=jE. The image of j spans the two-sided socle of the Frobenius quotient Δ=L/LC. In every generated normalized witness, the E-socle of its attachment kernel freely generates a left Δ-submodule.

## A finite old module and varying sink relations

Write T_X=W⊗_L X. The full common kernel of the marked evaluations on a triple (X,V,p:T_X→V) is an H-submodule of X. Since J is nilpotent, the common kernel vanishes exactly when its intersection with X[J]={x:Jx=0} vanishes. Thus it suffices to protect the subspace

    U_X=span_k{q⊗x : q∈Q, x∈X[J]} ⊂ T_X.

If the identity attachment on X passes the incoming test, quotienting T_X by any subspace disjoint from U_X still passes it. For the outgoing target N=(S,A,d_N), a map of triples from (X,T_X/B,quotient) is uniquely determined by an old φ:X→S such that the evaluation d_N(1⊗φ) kills B.

Let b be the minimum dimension of a subspace B₀⊂T_X on which these evaluations detect every nonzero old φ. This number is finite. For d old generators x₁,…,x_d, the tensors q⊗x_i from a basis of Q suffice: the target's joint injectivity forces φ(x_i)=0 whenever all the corresponding entries vanish. Thus b≤rd. If dim(T_X/U_X)≥b, choose a b-plane B₁ disjoint from U_X. In the Grassmannian of b-planes the incoming Hom-vanishing locus is open and contains B₁, and the outgoing Hom-vanishing locus is open and contains B₀. Their intersection is nonempty over the algebraic closure. Concretely, choose bases of the two planes and interpolate their vectors by a scalar pencil. Rank at B₁ gives incoming vanishing away from finitely many parameters and rank at B₀ gives outgoing vanishing away from finitely many parameters. For b=0 the identity attachment already suffices. This proves the finite witness assertion, including by finite scalar descent.

In a faithful failure the induced triple on L is the upstream projective (L,W,id) and passes the incoming test. Here X[J]=K and T_X=W, giving the bound dim(W/QK)<r. The same argument on L e for any idempotent gives a witness there if dim((W/QK)e) reaches the number of evaluations detecting the target maps on that summand. For a codimension-two mark q,qj with stabilizer radical k j, QK=qK. Thus W/qK has dimension at most one, throughout the old algebra. This also implies the central support concentration used in the [product reduction](2026-11-18-163644-two-independent-projective-summands-give-a-scalar-eigenvalue-witness-in-codimension-two.md#removing-the-other-central-blocks).

## The split radical and the regular-quotient socle

In a faithful split local failure W=L/C via q, with C⊂R=rad L a nonzero right ideal by the [regular quotient obstruction](2026-11-18-163205-codimension-two-tests-over-local-products-with-radical-cube-zero.md#the-quotient-on-which-the-coefficient-is-regular). Left multiplication by j is injective on C since c∈C and jc=0 imply both marks kill c. The right module W/qK identifies with L/(C+K), and left multiplication by j further identifies it with jL/jC. It is nonzero: if j=jc for c∈C then 1−c is a unit and j=0. The dimension bound makes jL=k j⊕jC=jE, and j acts injectively on E. Hence L=E⊕K as vector spaces, with C∩K=0. The elements of K cannot be units, so R=C⊕K as right ideals.

In Δ=L/LC the image j₀ is nonzero and generates a comparable left ideal, as in the regular quotient obstruction. The [radical tail and socle calculation](2026-11-18-162806-codimension-two-finite-detection-for-all-commutative-coefficient-algebras.md#the-local-quotients-where-j-survives) makes Δ split local Frobenius with one-dimensional left socle equal to its last nonzero radical power. Also j₀Δ=k j₀ by jL=jE. This one-dimensional right ideal belongs to the right socle, since the radical is nilpotent. The right socle is one-dimensional as well by Frobenius duality, and contains the same last nonzero radical power. Thus k j₀ is the common two-sided socle.

Retract the sink of an arbitrary faithful witness along its q-evaluation on ker j. Write Y for its old space and B for the kernel of the resulting surjective scalar attachment Y→V. Then CY⊆B and j is injective on B. Unless a finite simple quotient already suffices, Y=L B by the argument in the regular quotient obstruction. The right ideal decomposition gives Y=B⊕K B and K B=ker(j|Y). Moreover B₀=B[C] is the ordinary E-socle of B. Each element of B₀ is killed by LC, and the L-span L B₀ is a Δ-module since LC is two-sided. Multiplication gives a surjection Δ⊗_k B₀→L B₀ which is injective on its socle j₀⊗B₀, by injectivity of j on B. The regular Δ has simple socle and is finite, so the map is an isomorphism in arbitrary dimension. In particular B∩L B₀=B₀. This identifies a free Δ-submodule using the actual witness, even when j has no left socle lift in L.

## Canonical implications

A counterexample in any marking dimension has fewer remaining regular-projective evaluation dimensions than marked directions. In codimension two this leaves a right module of dimension at most one. For split local coefficients this forces the radical to decompose as two right ideals and identifies the marked element in the regular quotient with its two-sided socle.
