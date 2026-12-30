# Projectives in a category with pure heart subquotients

Date: 2026-12-22T02:40:52+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over a field k and I=[u,s] a maximal proper
wide interval of corank at least two. Fix t∈I, (𝒯,ℱ)=(Gen t,t^⊥)
and let H_t be the large HRS heart. Put B=B_s(t), the
[hereditary category with pure heart subquotients](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md)
from the family of infinite almost torsion bricks with finite
annihilator s. Write κ=|k|^{ℵ₀}.

## Dichotomy

The finitely presented objects of B are exactly its finitely
generated projectives. Here both finiteness conditions are
**internal** to B. Exactly one of the following holds.

* B has no nonzero projective and no nonzero finitely presented
  object.
* B is equivalent to the module category of a simple von Neumann
  regular k-algebra R of countably infinite dimension. The algebra
  is locally finite-dimensional, and its center is the finite
  [field L of the family](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md). Every nonzero finitely
  generated projective of B is a generator. One can take R to
  be the opposite of the endomorphism algebra of any such object.

For all M,N∈B of at most countable k-dimension with N≠0,

    dimₖ PExt¹_A(M,N) = dimₖ Ext¹_B(M,N)
        = 0    if M is projective in B,
          κ    otherwise.                                      (1)

In particular a **single simple target** detects projectivity
on countably dimensional sources. In the first case the lower
bound κ holds with arbitrary nonzero source and any such target.
The choice between the two cases is independent of t∈I by
[transport](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md).

## A projectivity test

Finite generation in B coincides with finite generation in H_t
after shifting. This follows from subobject closure and the same
directed unions. Every nonzero object contains a nonzero finitely
generated one, and each such object has countable dimension.
Use the modules P_t(V) and the subobjects K_X of
[uniform detection](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md).

Suppose M is nonzero finitely generated in B. Choose a finite
submodule V₀ of M with M/V₀∈𝒯, and exhaust M by finite modules
V_i starting there, with V_{i+1}/V_i∈t. This is possible by
[the trace argument](2026-11-25-224654-endomorphisms-of-finitely-generated-objects-in-tilted-hearts.md).
Every V_i[1]→M[1] is epic. For any nonzero N∈B of at most
countable dimension consider

    U_i=Hom_A(V_i,N),     U_{i+1} ↪ U_i

with injective restrictions by torsion orthogonality. By the
[telescope calculation](2026-12-22-004054-the-quiver-of-pure-extensions-of-an-infinite-semibrick.md) the pure extension group
in (1) is the cokernel of

    ∏ U_i → ∏ U_i,       (x_i) ↦ (x_i−x_{i+1}|_{V_i}).

If the system does not stabilize its cokernel has dimension κ.
For clarity the completion of U₀ for this filtration contains a
copy of k^ℕ by using one vector at each strict drop and forming
convergent sums. Modulo U₀ this still has dimension κ, since U₀
has at most countable dimension. Summing coordinates in the
completion modulo U₀ gives a surjection from the displayed
cokernel, by successive approximation, and the upper cardinal
bound follows from the product.

Otherwise every V_i→N extends to M for some i. Thus the kernel
of V_i[1]→M[1] is contained in K_{V_i[1]}, computed by testing
against N[1]. The reverse inclusion holds by testing against
M[1]. It follows that

    M ≅ P_t(V_i).                                               (2)

Conversely whenever P_t(V)∈B, the functor Hom_A(P_t(V),−)
on B is Hom_A(V,−), which is exact by purity and preserves
filtered colimits by finite presentation over A. If P_t(V)≠0
it is also faithful. Indeed every nonzero object receives a
nonzero map from V by uniform detection, and an exact functor
detecting nonzero objects is faithful. Thus (2) makes M a
finitely presented projective generator. This proves (1) for
finitely generated sources and characterizes the nonzero
finitely generated projectives as the nonzero P_t(V) in B.

## Internal finite presentation

If M is finitely presented in B then it is finitely generated.
Suppose M is nonprojective. Choose N simple and use a nonzero
cokernel class in the telescope calculation. For each j≥0
choose a representative of this class with the first j terms
zero. Changing finitely many coordinates does not affect the
class, by backwards substitution. Use all these representatives
as the columns of a matrix. Each row has finite support, so
this gives a class in

    Ext¹_B(M,N^{(ℕ)}) = PExt¹_A(M,N^{(ℕ)})

with every coordinate projection nonzero.

This is impossible. In an extension of M by N^{(ℕ)}, quotient
the middle object by the finite initial sums of the kernel.
The resulting directed system has colimit M. By finite
presentation the identity of M lifts at some finite step.
The extension modulo that finite sum splits, contradicting
the coordinate projections. This proves the characterization
of finitely presented objects.

## The two categories

If B has any nonzero projective, a nonzero finitely generated
subobject is projective by heredity. We now have a finitely
presented projective generator P. With R=End(P)ᵒᵖ the functor
Hom(P,−) is an equivalence to left R-modules. Indeed use
presentations by sums of P and exactness with preservation of
coproducts. Every finitely presented left module is projective.
This implies von Neumann regularity since R/Rx projective makes
Rx a direct summand for every x.

Every simple left R-module is faithful. Under the equivalence
the action of R on Hom(P,J) for J simple is by precomposition.
In (2) the maps from P to **any one** J separate elements of
P by uniform detection. Thus no nonzero element of R acts as
zero. A proper two-sided ideal lies in a maximal left ideal
and kills the corresponding simple, proving simplicity of R.
The center assertion is categorical, and local finite
dimensionality and the countable upper bound follow from
[the finitely generated object bound](2026-12-22-012311-module-categories-with-all-subobjects-in-a-large-tilted-heart.md). The
algebra cannot be finite-dimensional since B has κ simple types.

Finally if M contains a finitely generated nonprojective
subobject U then the extension restriction to U is onto by
heredity. This gives the lower bound κ in (1). It proves
the arbitrary-source assertion in the first case. For the
upper bound on countably dimensional sources use the telescope
on any finite submodule exhaustion, or count the ordinary
extension classes. In the second case, a countably dimensional
M with all finitely generated subobjects projective is a union
of a sequence of such subobjects. One can enclose each finite
part in one of them by taking sums of images of generators.
Each inclusion splits because its cokernel is finitely presented
over R. Hence M is a direct sum of projectives and is projective.
This finishes (1).
