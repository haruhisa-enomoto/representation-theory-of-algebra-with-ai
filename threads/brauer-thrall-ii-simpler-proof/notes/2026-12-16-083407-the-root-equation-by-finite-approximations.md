# The root equation from finite approximations

Date: 2026-12-16T08:34:07+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

This replaces [Section 4 of the grading proof](2026-12-16-035030-brauer-thrall-by-grading-one-subspace-at-a-time.md#4-why-the-multiplicity-vector-has-value-one). We keep the idea of separating projective predecessors from Bongartz's criterion. Everything takes place in the category of matrices. The proof constructs the one almost split sequence it needs at each step.

## 1. The matrix category

Transpose the rows. We have objects M=(L,U,f) with f:G(L)→U, where L belongs to the opposite of the effective lower category, G is the tuple of dual fibres and U a tuple of vector spaces at the upper vertices. Maps are commuting squares. Exact sequences split on both components separately. The projectives

    P_i=(i,G(i),1),           P_v=(0,k_v,0)

for lower i and upper v cover all objects, using the identity on L and adding the upper spaces of M. For M′=(L′,U′,f′) we have

    Ext¹(M,M′) = Hom(G(L),U′) / { b f − f′ G(a) }.

Indeed extensions are given by an off-diagonal block modulo changes of splittings. In particular this functor in M′ sends every map surjective on upper spaces to a surjection. The Euler form q(x)=dim End M−dim Ext¹(M,M) at the multiplicity vector x is the dimension of the acting group minus that of the matrix space. By discreteness the latter has a dense orbit. Common scalars give q(x)≥1 for x≠0. Thus q is strictly positive on the nonnegative real cone off zero. Rational approximation gives nonnegativity. Any zero off the origin would be a minimum on its support face, giving a positive kernel vector for the rational matrix there, hence a rational one. In particular there are only finitely many nonnegative integral roots of value one.

Call a finite set of indecomposables initial if it admits an order in which nonzero radical maps go forward and it contains the domain of every nonzero map into it from an indecomposable. In a nonsplit extension of one indecomposable by another, some middle summand receives and sends nonzero radical maps from the subobject and to the quotient. Indeed a summand with either component zero would split off one end. Thus within an initial set all endomorphism rings are division rings and there are no self-extensions.

## 2. Enlarging an initial set

Suppose an initial set contains the projectives and misses some indecomposable. Write D for its additive closure. For each outside indecomposable X take a minimal right D-approximation

    0 → K_X → E_X → X → 0.

It is onto and split on both components since a projective epimorphism onto X factors through it. Its kernel is in D by initiality. The inclusion is radical by minimality. All finite approximations here exist by taking bases of maps and removing redundant summands.

Choose the earliest K occurring among the K_X. Every summand of every E_X is strictly later since it must receive a nonzero map from K_X or split off X. Therefore all maps K→X lift to radical maps K→E_X, since Ext¹(K,K_X)=0 by the order.

Take a minimal left approximation h:K→E for radical maps into D. It now factors every nonsection out of K. It is a split monomorphism on both components because the inclusion K→E_X for a chosen occurrence factors through h. Put Y=coker h.

Every nonretraction T→Y factors through E→Y. Indeed if the pullback were nonsplit, its kernel inclusion would factor through h. This gives an endomorphism of E fixing h, invertible by minimality, and hence a section of T→Y. Thus Y is indecomposable, since otherwise its summand inclusions would lift, splitting E→Y.

Also Y lies outside D. Otherwise the map Y→X induced by E→E_X would lift to E_X. Subtracting this lift composed with E→Y would factor the split inclusion K→K_X through h, a contradiction. Now every nonzero radical map from an indecomposable to Y starts in D since it factors through E. This appends Y to the initial set.

## 3. Starting the list

Induct on the number of lower labels. Take any source i in the original row operations. Thus in the opposite lower category there are no maps from i to other labels. Deleting i gives a finite directed category by induction, since [the grading and separation conclusions](2026-12-16-035030-brauer-thrall-by-grading-one-subspace-at-a-time.md#3-split-an-object-until-the-grading-equations-force-separation) persist. With no lower labels the assertion is immediate.

Take a minimal right approximation p:J→i for radical maps of lower objects. Then

    T=(J,G(i),G(p)) → P_i

with components p and 1 factors every nonretraction to P_i. Indeed a section on the lower component lifts to a section from P_i. The object T belongs to the deletion.

There is at most one indecomposable summand of T in each connected component of the deletion. In fact an idempotent (a,b) on T acts on G(i) by zeros and ones. Postcomposition by b preserves every space G(rad(j,i)), since its maps factor through G(p). On a paired operation the two scalars must agree, likewise on all three coordinates of a plane. By separation these equalities connect all positions of i meeting the same component. If b vanishes there, p a=0 there by faithfulness, so a vanishes there by minimality of p. Apply the same argument to the complementary idempotent when b is one.

Let D₀ consist of the summands of T and their predecessors under nonzero maps in the deletion. For every Y in D₀, Ext¹(Y,T)=0 by directedness and the component assertion. For any indecomposable M using i, write L=iᵐ⊕L′ and I=f(G(iᵐ)). Quotienting by W=(iᵐ,I,f|) gives an object of the deletion through which every map from M to the deletion factors. No summand Y of this quotient belongs to D₀. Indeed the composite Tᵐ→P_iᵐ→W is onto on upper spaces, so Ext¹(Y,W)=0 and Y would split off M. Thus M has no nonzero map into D₀.

Consequently D₀ followed by P_i is initial, by the factorization through T. Take the union over sources and include the simple upper projectives, each initial by itself. Finite unions of initial sets are initial since any cycle ending in a constituent would lie entirely in it. This includes every projective, since a path from a source to j yields a chain of nonzero projective maps from P_j back to that source projective.

Repeated enlargement must stop since each listed object has q(x)=1 over an algebraically closed field and there are only finitely many roots and finitely many classes at each vector. This proves directedness and the root equation.

## 4. Unequal fields

In the [weighted setting](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md#6-the-grading-proof-with-weights) use dimensions over K and duality over the respective fields. For the orbit count use the density of the K-points of the matrix space. The proof requires only that all summands of T in a given component be isomorphic. At an equal label nothing changes. At an unequal label i there is a single incidence with G(i)=Hom_D(E,D) carrying the field L of the label. The image of End T there contains L since endomorphisms of i lift along p. The kernel is radical by minimality as above. If L⊂D the image is a field. If D⊂L then G(i) has dimension one over L and is faithful simple for the image, which is therefore simple Artinian. This gives the required isotypy.

For a listed indecomposable the Euler value is the K-dimension of its endomorphism division algebra. This algebra acts on each head multiplicity space, so its dimension is bounded linearly in the size. Positivity gives a quadratic lower bound. Again the list terminates. We get exactly the dimension and divisibility conditions for [the two-restriction proof](2026-12-16-082936-two-restrictions-of-a-graded-subspace.md).

## Canonical implications

Sections 2–3 of the grading proof, this argument and two restrictions suffice to prove the classical subspace theorem. The weighted version uses the same finite approximation construction. No ambient almost split existence theorem, mesh induction or classification of prinjective categories is needed.
