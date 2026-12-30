# The algebra of a rank-one perturbation and its simple blocks

Date: 2026-12-29T17:37:36+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.
Provenance: The product uses the [transverse graph identity](2026-12-29-121842-transverse-graphs-and-radical-actions-on-marked-coefficients.md)
of the geometry agent. Related balanced quotients for localization
appear in the [one-inverse presentation](2026-12-07-045610-a-linear-presentation-of-a-presilting-localization.md).
The simultaneous identification on the balanced quotient, its
simple blocks and the spectral realization below are used here.

Work in the algebraically closed [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
with basic B, and take a sufficiently late primitive
[positive-side ray](2026-12-29-164622-attainment-at-real-weights-and-extreme-rays-with-one-sided-lists.md)
a. Write σ:P₁→P₀ for the minimal projective resolution of
G at a, as in the [three-brick description](2026-12-29-171105-three-bricks-and-a-single-epimorphism-source-at-an-extreme-ray.md).
Use the rank n−1 semistable category 𝒲 and its simples Y.
Fix a two-sided socle line kβ⊆rad B, from a vertex + to a
vertex −. Those vertices have the indicated signs by the regular
module tests, with corresponding ordinary simples S₊ and S₋.

Write Γ=End(G) with composition multiplication, a local algebra.
Use right Γ-modules

    V=Hom(G,S₊)=Hom(P₀,S₊),
    Z=Ext¹(G,S₋)=Hom(P₁,S₋).

The following describes a multiplication on the balanced quotient

    J = Z ⊗_Γ D V

of Homₖ(V,Z), where D means k-duality. In particular its semisimple
quotient, omitting blocks of size zero, is

    J/rad J ≅ ∏_{Y simple in 𝒲} Mat_(rank β_Y)(k).                 (1)

A Jordan–Hölder multiplicity in 𝒲 does not occur in the block size.
Here β_Y is the linear action on Y. We permit a nonunital algebra
and take its radical inside its unitization.

## The natural transformations and the multiplication

On 𝒲 use the functors

    L(X)=Hom(S₋,X),      R(X)=D Hom(X,S₊).

The socle action gives β_X:R(X)→L(X), since β kills the radical
on either side. In particular the quotient c_X:X→S₊⊗R(X)
is the indicated isotypic top quotient. For any w∈Z and f∈D V
define a natural transformation by

    T_(w,f),X(x) = (f⊗1) Hom(P₀,c_X) σ_X⁻¹ (x w),      x∈L(X),     (2)

where σ_X=Hom(σ,X) is invertible by semistability. This is
balanced by naturality with respect to chain endomorphisms.

The map T gives an isomorphism

    J ≅ Nat(L,R).

Use on the latter the associative product T_p β T_q. Its expression
on the balanced quotient uses just the
[socle lifting calculation](2026-12-20-090006-a-socle-lift-as-a-subspace-problem-on-a-single-extension.md).
For p=w⊗f, q=u⊗g choose endomorphisms b₁ of P₁ and b₀ of P₀
with

    b₀ σ − σ b₁ = β⊗(w g).

In this expression β⊗M means the map inducing M⊗β_X when
tested by Hom(−,X), using the top quotient of X at + and the
socle inclusion at −. Such lifts exist by the open orbit of σ.
Writing b₀ also for its dual action on D V, the product is

    p q = u ⊗ b₀ f − (u b₁) ⊗ f.                                (3)

Indeed on applying Hom(−,X) to the lifting equation and multiplying
on both sides by σ_X⁻¹ one obtains

    σ_X⁻¹ Hom(β⊗(w g),X) σ_X⁻¹
           = Hom(b₀,X) σ_X⁻¹ − σ_X⁻¹ Hom(b₁,X).

Use the output functional f on the top and input u on the
socle to get (3). Thus a product of two pure tensors has a
representative of tensor rank at most two.

### Proof that T is an isomorphism

Choose C∈𝒲 and c:C→S₊ representing maps to S₊ on 𝒲.
This is possible by the finite algebra description of 𝒲, or
by the right adjoint to restriction along its algebra map.
Yoneda gives

    D Nat(L,R) ≅ Hom(S₋,C).

Indeed the dual of R is represented contravariantly by C.
Explicitly the functional associated to x:S₋→C evaluates T_C(x)
at c.

On the other hand

    D J = Hom_Γ(Z,V) ≅ Hom(S₋,C),

by the [corner computation at a weight](2026-12-29-164622-the-common-weight-and-the-corner-after-deleting-its-semistables.md).
Here are details matching it to (2). Use H=L₀^⊥[1]∗L₀ for
L₀=T_(>0) at a. Its Serre subcategory 𝒲[1] is deleted by the
functor q=RHom_B(G,−), taking degree zero in this heart.
Indeed the projective at the one remaining simple is G.
The class L₀ contains DB at sufficiently late original rays:
all nonzero quotients of DB have strictly positive θ-value.
Thus this is a classical tilting heart. The object S₋[1] is in
H and q(S₋[1])=Z, while q(S₊)=V.

The cone C* of c is the right-adjoint image of V for q.
More explicitly, in H we have

    0 → S₊ → C* → C[1] → 0,

and Hom and first extensions from 𝒲[1] into C* vanish. For Hom
this follows from representability. For first extensions also use
injectivity of Ext¹(A,C)→Ext¹(A,S₊) along c for each A∈𝒲.
Indeed a splitting after pushout would give an extension of c
to the middle term in 𝒲, hence a retraction onto C by
representability. The right adjoint assertion follows by the
usual kernel and cokernel test for the unit of the corner
adjunction.

Consequently every Γ-map Z→V comes uniquely from a map
S₋[1]→C*, equivalently a map x:S₋→C by the displayed sequence
and the vanishing Hom(S₋,S₊)=0. For w:P₁→S₋ compose with
this map into the cone [C→S₊]. A homotopy with component
σ_C⁻¹(x w) removes the term in degree minus one and leaves the
map −c σ_C⁻¹(x w) in degree zero. This is exactly the dual
of (2) up to one global sign. It proves the desired isomorphism.

### Proof of (1)

The evaluations of Nat(L,R) at the simple objects of 𝒲 surject
simultaneously onto

    ⊕_Y Homₖ(L(Y),R(Y)).

Indeed take a representing object D₀ for L in 𝒲 by the left
adjoint to restriction. The map D₀→⊕ Y⊗D L(Y) obtained by
all evaluations is its semisimple top map. Apply the right
exact functor R and Yoneda. In particular T↦β T on the
images of β at the simples gives a surjection of algebras to
the product in (1).

The kernel is nilpotent. On each L(Y) a product of two maps
β_Y T_Y from the kernel vanishes, since the first lands in the
image of β_Y and the second kills it. By Yoneda such products
belong to the radical of End(L), identified with the opposite
endomorphism algebra of D₀, by the action on the semisimple top.
Thus sufficiently many products vanish in End(L), so adding
one factor gives vanishing in J itself. This proves (1).

## A simultaneous spectral test

For any p=Σ_{i=1}^r w_i⊗f_i in J use the rank-one perturbation
of the r-fold presentation

    σ(t) = diag(σ,…,σ) + t (β⊗(w_i f_j))_{i,j},

with the blocks indexed so that contravariant evaluation sends
the j-th top into the i-th socle. For each simple Y of 𝒲,

    det Hom(σ(t),Y) / det Hom(σ(0),Y)
          = det(1 + t ρ_Y(p)),

where ρ_Y is the block map in (1). Indeed after multiplication
by the inverse at zero the update factors through im β_Y. In
the opposite order the factors give Σ β_Y T_(w_i,f_i),Y
on this image by (2). Apply the determinant identity for the
two orders of a product. In particular one can prescribe the
matrices in all these determinant tests independently by
choosing p, and one may take r≤min(dim V,dim Z) for a nonzero
class by ordinary tensor rank. This conclusion concerns the
amplified test. It does not assert that a single unamplified
rank-one perturbation has that freedom.

## A rank bound preserved by the resolvent

For p∈J let ℓ(p) be its minimum tensor rank before taking the
balanced quotient. For all scalar t for which 1+t p is invertible
in the unitization,

    ℓ(p(1+t p)⁻¹) = ℓ(p).

Take an expression as above with r=ℓ(p)>0. All the determinant
tests pass by (1), so σ(t) is in the orbit of σ(0) by the
[principal-open assertion on rays](2026-12-20-044807-principal-open-orbits-on-presilting-rays.md).
Regard the list of w_i as one column and the list of f_i as
one row on the amplified presentation. Evaluating (2) with
this column and row and σ(t) in place of the original
presentation gives, on each X∈𝒲,

    T_p (1+t β T_p)⁻¹.

Indeed the full update is the product of the column, β and
the row. The identity follows by
multiplying by 1+t β T_p on the domain. The inverses exist by
the determinant tests on all the simple factors of X.
Equivalently this is the transformation of p(1+t p)⁻¹ since
the product uses β. On transporting the isomorphism of the
two presentations the column and row merely change by their
respective invertible transformations on simple multiplicities.
Consequently the result uses at most r pure tensors. Apply
the same argument with −t to get equality.

The slightly stronger estimate ℓ(p^m)≤m ℓ(p) for positive
integers m follows by working formally near t=0. Indeed the
isomorphisms of presentations in the preceding proof can be
chosen regular near zero and equal to the identity there.
Solve the linear equations for a chain map between σ(0) and
σ(t). Their rank is constant on a neighborhood by the orbit
condition, so a basis minor gives a solution extending the
identity. Shrink to keep both terms invertible. Taking the
coefficient of degree m−1 in the transported r pairs of
vectors now uses at most m r pure tensors, and the coefficient
in the resolvent is (−1)^(m−1) p^m. This argument avoids any
closedness assumption on images of fixed-rank tensors.
