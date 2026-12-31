# Enough projectives among the maps inverted by a semibrick

Date: 2026-12-31T18:44:49+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over an algebraically closed
field k. Use finite right modules. Given a sincere module S let
D(S) consist of the two-term complexes of finite projectives

    F = (P ─f→ Q)      in degrees −1,0

for which precomposition f(S):Hom(Q,S) → Hom(P,S) is invertible.
Work up to homotopy. Use triangles with all three terms in D(S).
The category is extension-closed since the test is vanishing
of derived Hom to all shifts of S. It is a hereditary extriangulated
category by the two degrees. No hereditary assumption is imposed
on A. Here D(S) denotes a category, as opposed to the cone of
multiplicities in the [rank argument](2026-12-31-182128-finding-the-missing-end-by-evaluating-maps-between-projectives.md).

Write J(f) for all modules inverting f. This is a wide category by
the snake lemma. Assume S is a finite direct sum of distinct bricks
Sᵢ with pairwise zero Hom and that for **some one** F in D(S)
the Sᵢ are simple in J(f). This is exactly the kind of S obtained
in [§2 of the rank argument](2026-12-31-182128-finding-the-missing-end-by-evaluating-maps-between-projectives.md#2-choosing-the-first-modules-to-invert).

Put C_F=coker f and write T for closure under quotients, finite
sums and extensions. Define

    U = T({C_F | F in D(S)}),       V = {}^⊥ S.

We use Hom for perpendiculars.

**Theorem.** The following are equivalent.

1. V is functorially finite.
2. D(S) has enough projectives.
3. D(S) has one projective generator under deflations from sums.
4. U is functorially finite.

When these hold U=V. If A → E is a minimal left V-approximation,
then a minimal projective presentation of E gives the generator
in (3). Dually D(S) has enough injectives exactly when T(S) is
functorially finite.

Thus one can ask about both ends of a **single category determined
by the inversion test**. The two ends are exchanged by projective
duality together with taking the dual of S. The proof below uses
no weights, rank cones, generic matrices or stability.

## 1. The cokernel of a projective generator

For maps F,G of projectives there is an elementary formula in the
bounded homotopy category K

    Hom_K(F,G[1]) = coker f(C_G).

Indeed a map P → C_G lifts to the degree-zero term of G, and
the choices of lift and compositions with f are precisely the
homotopies. Moreover F → G in D(S) is a deflation exactly when
C_F → C_G is onto. In its shifted cone the term in degree one
can be removed exactly then, by splitting the surjection onto
that projective. The inversion test holds automatically on this
cone. Every map C_F → C_G lifts to the two presentations.

Consequently a projective generator F gives U=Fac C_F, where
Fac allows quotients of finite sums. Indeed all the C_G are
in Fac C_F. And f(C_F) is onto by projectivity in D(S). This
surjection persists on quotients of sums, giving
Ext¹(C_F,Fac C_F)=0 by continuing the presentation to a
resolution. Hence Fac C_F is extension-closed by lifting maps
across an extension. This proves (3) ⇒ (4).

To see (2) ⇒ (3) the projectives have only finitely many
indecomposable types. Here is the [usual independence proof](2026-12-29-030646-one-extra-vertex-over-a-compact-perpendicular.md#2-a-finite-list-with-no-positive-self-maps).
Their minimal representatives have no common projective
summand in opposite degrees, since the identity component would
survive modulo homotopies in a map to the shift. A dependence
of their classes would therefore give two different sums with
the same terms. Each differential has open orbit under changes
of bases since its maps to the shift vanish, so the two orbits
meet, contrary to Krull–Schmidt. To avoid any orbit theorem,
for a differential d solve v d=d′ u in the two endomorphisms
u,v near d′=d. At d the linear system has full row rank by the
vanishing and a solution given by identities. Keep free entries
fixed and solve by that same minor nearby, so both maps remain
invertible.

## 2. What one approximation does to the shifted simples

For a functorially finite torsion class B let

    H(B) = B^⊥[1] ∗ B

be the tilted heart, with the subobject first. It has finite
length by [bicompactness](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
Take a minimal left B-approximation A → E. Then B=Fac E and
Ext¹(E,B)=0. Indeed any epimorphism onto E with kernel in B
splits by lifting the approximation, factoring the lift through
it and using minimality.

Let f:P → Q be a minimal projective presentation of E. Then

* f(Y) is onto for all Y in B,
* every X with X[1] simple in H(B) belongs to J(f) and is
  simple there.

For the second assertion X is in B^⊥ and all its proper
quotients belong to B. A nonzero B-free quotient would give
a quotient in the heart after shifting. Also Ext¹(E,X)=0.
Indeed a nonsplit extension would give a nonzero map E → X[1],
hence an epimorphism in the heart. Its kernel is the ordinary
middle term and lies in B, forcing the same splitting by
minimality.

Thus for either kind of module Y we have Ext¹(E,Y′)=0 on all
quotients Y′ of Y. This implies f(Y) is onto. Given h:P → Y
put L=h(ker f). Modulo L the map extends across f by the Ext
vanishing. Lift this extension from Q to Y and subtract its
composite with f from h, leaving h′ with image in L. But
h′(ker f)=L and ker f lies in rad P. Hence L ⊆ rad L and
h′=0. This proves surjectivity. For X as above, Hom(E,X)=0
also gives injectivity. No nonzero proper quotient of X can
belong to J(f), since it is generated by E. This gives simplicity.

Now take B=V if V is functorially finite. The Sᵢ[1] are simple
in H(V). Indeed a nonzero quotient must be Y[1] from a map
Sᵢ → Y with cokernel in V. Some nonzero map Y → S exists
since Y is V-free and cannot kill the image. This makes Sᵢ → Y
split monic with complement in both halves of the torsion pair.
Thus S inverts f, and f(C_G) is onto for every G in D(S)
since C_G belongs to V. By §1 this F is projective and its
sums deflate onto all G since V=Fac E. This proves (1) ⇒ (3).

## 3. Separating one more simple

We need the following elementary fact, compare [the separation
argument for perpendiculars](2026-12-31-123619-a-perpendicular-category-in-which-admissible-submodules-split.md#4-two-different-simples-give-tests-with-no-common-solution).
If S₁,…,S_d and X are distinct simples of J(f), some other
projective map g is inverted by every Sᵢ but has g(X)
noninjective.

Append the identity of A to f so that P,Q are projective
generators. On Hom(Q,Y) for Y in J(f) use the operators

    f(Y)⁻¹ h(Y),         h:P → Q.

These include the action of End(Q) by taking h=u f. Thus
a common invariant subspace is Hom(Q,L) for an ordinary submodule
L ⊆ Y by the generator equivalence. Applying all h(Y) to this
subspace spans Hom(P,L) by projectivity. Consequently f(L) is
onto, and it is injective as a restriction. Conversely if L
belongs to J(f) the subspace is invariant. Thus our listed
simples give simple representations of the operators. They
are distinct already on restriction to End(Q).

On their direct sum the algebra of operators is finite-dimensional
and its semisimple quotient has a separate factor for each of
these simple types. Take a polynomial in the operators acting as
identity on the Sᵢ and zero on X, using a lift of the corresponding
central idempotent. Encode it as one square linear system on copies
of Hom(Q,Y), with equations in copies of Hom(P,Y). Each operation
on an input z introduces a new variable y and the equation
f(Y)y=h(Y)z. For the last equation set the prescribed linear
combination equal to zero after applying f(Y). The system, with
one initial variable, has one equation per variable and is the
evaluation g(Y) of a map between equal numbers of copies of P,Q.
Eliminating the new variables gives the asserted separation.

## 4. Why U cannot be a smaller functorially finite class

Every proper quotient Z of an Sᵢ belongs to U. Use the one F
of the hypothesis. Evaluation on each nonzero quotient of Z
is onto but cannot be invertible, since Sᵢ is simple in J(f).
Thus every such quotient receives a nonzero map from C_F.
Successively remove the images to see Z in T(C_F).

We have U ⊆ V and each Sᵢ[1] is simple in H(U). Indeed as
before take a nonzero quotient represented by Sᵢ → Y with Y
in U^⊥ and cokernel in U. The map is injective by the preceding
paragraph. Any map from any C_G to its cokernel lifts to Y,
because Ext¹(C_G,Sᵢ)=0 follows from inversion. Hence the
cokernel is also in U^⊥ and vanishes.

Suppose U is functorially finite but properly contained in V.
The U-free quotient of some member of V is then nonzero.
Take a simple quotient of its shift in the finite-length
heart H(U). It has form X[1] with X in U^⊥ and is different from
every Sᵢ[1], since the original module has no maps to S.

Apply §2 with B=U. All the Sᵢ and X are distinct simples
in J(f) for one f. Section 3 gives G in D(S) with
Hom(C_G,X) nonzero. This contradicts X in U^⊥ and proves
(4) ⇒ (1).

Finally F ↦ F* with the degrees reversed identifies D(S)ᵒᵖ
with D(DS) for the opposite algebra. Indeed evaluation becomes
dual evaluation. The same duality takes J(f) to J(f*) and
preserves the simplicity hypothesis. The torsion-free half
of the left perpendicular to DS is the dual of T(S).
Functorial finiteness passes between the two halves, proving
the assertion about injectives.

## Canonical implications

For the S used in the [missing-end proof](2026-12-31-182128-finding-the-missing-end-by-evaluating-maps-between-projectives.md)
the two-term category D(S) lacks enough projectives. This
characterization itself is categorical. The argument producing
the many compatible labels from the obstruction still uses
the choice of projective terms in that proof.
