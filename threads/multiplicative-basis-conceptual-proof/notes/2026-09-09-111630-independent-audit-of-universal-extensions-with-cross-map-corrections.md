Date: 2026-09-09T11:16:30+09:00
Original audit date: 2026-09-09T11:10:33+09:00
Agent: Codex /root/ext_submodule_audit

# Independent audit of universal extensions with cross maps

Audited candidate: [the proof](2026-09-09-111630-universal-extensions-with-cross-map-corrections.md).
The new maps, actions, and explicit algebra were checked directly. The
universal-extension compatibility argument and bounded subbimodule
construction were used at their previously checked elementary scope.
No computer algebra, literature classification, manuscript edit, or
canonical edit was used.

## Verdict and repairs

PASS. The cokernel injection with its actual endpoint actions, both
sufficient nonuniseriality tests, and the dimension-11 example are correct
in every characteristic. The projective identification of the universal
middle term and the calculation of the entire target Ext also pass.
No mathematical repair is required.

Two short clarifications would make the recorded scope explicit:

1. Before “There are two usable sufficient tests,” insert “Retaining the
   hypothesis Hom(X,Y)=0, …”. The tests establish nonuniseriality of C;
   the forward Hom vanishing is still required to obtain the pair W,Y
   as a detector. This is already explained immediately above the tests
   and is not contradicted by the proof.
2. To support the closing assertion that the example is not minimal
   representation-infinite, one can add: “Its nonzero ideal J_A² has a
   representation-infinite quotient, since that radical-square-zero
   quotient retains the separated four-cycle.” This follows from the
   displayed paths and the checked cycle criterion, as detailed below.

The result permits reverse maps under a stated cokernel condition. It
does not establish universal extraction or remove the forward Hom
obstruction.

## Universal extension and the bimodule structure

Let `P=D E_X` and `T_r:E_X→E_X` denote `e↦er`. The canonical tensor
`τ∈E_X⊗D E_X` has the compatibility property
`(id⊗a)τ=(T_r⊗id)τ` if and only if `a=D(T_r)`. Since E_X has a
right R-action, `T_(rs)=T_s∘T_r`, and dualization makes `r↦D(T_r)`
a left action on P. This verifies the relevant orientation without
assuming R commutative.

Every endomorphism of W preserves S⊗P because Hom(S,X)=0. The
compatible kernel action is uniquely determined by its quotient action
r, and every r lifts by Yoneda compatibility. The quotient map
`End(W)→R` is therefore surjective. Its kernel consists of maps
factoring `W→X→S⊗P→W`; products of two such maps vanish. R is local
because X is indecomposable, so End(W) is local and W is indecomposable.
Possible nonzero Hom(X,S) contributes only this permitted square-zero
kernel.

The identification
`D E_X⊗E_Y→Hom_k(E_X,E_Y)` sends `φ⊗e′` to the map
`e↦φ(e)e′`. Under this identification the action of r on the first
factor is precomposition by T_r, namely `(r·g)(e)=g(er)`.
The right T-action is postcomposition by the right action on E_Y,
namely `(g·t)(e)=g(e)t`. These actions commute and have the stated
left and right associativity, so they define the claimed R-T bimodule.

For `h:Y→X`, postcomposing h by `r:X→X` gives
`(r∘h)^*e=h^*(er)`. Precomposing h by `t:Y→Y` gives
`(h∘t)^*e=(h^*e)t`. Thus the image of ρ is stable under both actions.
No assumed vanishing of either cross Hom space enters this assertion.

## Cokernel injection and actual endpoint actions

In the long exact sequence obtained by applying Hom(Y,−), the connecting
map sends h to the pullback of τ. Written using a basis e_i of E_X and
its dual φ_i, this is `Σ φ_i⊗h^*e_i`, corresponding exactly to the
linear map `e↦h^*e`. Hence its image is im ρ, and exactness identifies
the induced map from `C_XY=coker ρ` into Ext^1(Y,W) as an injection.
No assertion of surjectivity onto all of Ext^1(Y,W) has been assumed.

An endomorphism of W restricts on its kernel as `id_S⊗D(T_r)`, where
r is its image in R. Naturality of pushout for the inclusion of that
kernel shows that the action on the injected cokernel is the left
R-action just calculated. The square-zero kernel of End(W)→R acts as
zero on it. Pullback by End(Y) gives exactly the right T-action.
The actual action on the image is therefore the same as its stipulated
R-T action, because the map to R is onto. In particular their submodule
lattices coincide.

A map W→Y kills S⊗P by Hom(S,Y)=0 and factors uniquely through X.
This proves the exact identification `Hom(W,Y)≅Hom(X,Y)`. Thus the
additional hypothesis Hom(X,Y)=0 is both necessary and sufficient for
this particular pair to have the required Hom vanishing. If its
injected cokernel is nonuniserial, the ambient Ext is nonuniserial as
well, since a uniserial module cannot contain a nonuniserial submodule.
Both endpoints are then nonzero indecomposables satisfying all detector
hypotheses. The defining sequence gives
`length(W)=dim(E_X) length(S)+length(X)`, yielding the claimed family
lengths after adjoining length(Y).

## The two sufficient tests

The dimension of the cokernel is exactly
`dim(E_X)dim(E_Y)−rank ρ`. The endpoint algebras R,T are local with
residue k. A uniserial module over their tensor bimodule algebra is
uniserial, hence cyclic, on at least one side. Its dimension is
therefore at most `max(dim R,dim T)`. The stated strict reverse
inequality proves C nonuniserial. It is legitimate to use R here,
rather than the possibly larger End(W), because the actual action on
C factors through R and is equivalent to that R-action.

For the second test, duality makes D E_X uniserial on the left if
E_X is uniserial on the right. With both endpoint modules of dimension
at least two, the first radical layer of
`M=D E_X⊗E_Y` is the direct sum of its tensor filtration pieces
of degrees (1,0) and (0,1). Both have dimension one, so
`dim(JM/J²M)=2`. This is an equality for sums of ideal-product
subspaces and does not lose the mixed term in characteristic two.

If `N=im ρ⊆J²M`, then N is a submodule by the verified stability,
and
`J(M/N)=JM/N`, `J²(M/N)=J²M/N`.
It follows that `J(M/N)/J²(M/N)≅JM/J²M`, still two-dimensional.
Thus C=M/N is nonuniserial. This proof permits N to be nonzero,
as the example below realizes. Both tests give detector conclusions
under the retained forward Hom vanishing, not without it.

## The dimension-11 presentation and its independent model

The relations imply `ah=hc`, `hδ=aβ`, and
`ahδ=a(hδ)=a²β=0`; hence `hcδ=0` as well. All paths of length
three vanish. The displayed diagonal and off-diagonal corner vectors
span, with two vectors in each nonzero corner except the scalar
corner at vertex 3, giving the upper bound eleven.

The proposed triangular model proves independence. Let
`B=k[t]/t² ⊗ k(1→2)` and let X0 have R2 at each vertex, with
right loop actions t and arrow action multiplication by t.
These actions commute, so it is a right B-module. Its dual D X0 is
a left B-module, on which h maps the component at 2 to the component
at 1 by the dual of multiplication by t. The triangular algebra
with blocks B, D X0, and k has dimension `6+4+1=11`.

To make the displayed relations explicit, identify R2 with D R2
using the nondegenerate pairing
`(x,y)↦coefficient of t in xy`. It identifies dual multiplication
by t with multiplication by t. Choose β and δ to be the basis vector
1 in the respective dual bridge components. Then left action by h
sends δ to tβ=aβ and cδ to zero, while the B block gives ah=hc.
Thus the triangular algebra satisfies the claimed presentation and
is generated by these idempotents, loops, and arrows. The spanning
bound and its dimension prove that all eleven listed vectors are
independent. This model works in characteristic two as well.

Every listed corner has a chain of endpoint subbimodules. In A12 the
two loop actions both send h to ah and ah to zero. The bridges A13
and A23 are regular length-two modules for their source loop ring;
their target action is scalar. The diagonal corners are dual-number
rings or k. Taking primitive ideal components preserves sums and
intersections and recovers an ideal, so the ideal lattice embeds as
a sublattice of a product of chains. The claimed distributivity
therefore follows directly.

## The endpoints, reverse maps, and Ext identifications

The quotient on vertices 1 and 2 is exactly B. The inflated modules
X and Y are its indecomposable right projectives e1B and e2B, hence
have dual-number endomorphism rings. The right-projective Hom formula
is `Hom_B(eiB,ejB)≅ejB ei`. Thus Hom(X,Y)=0, while Hom(Y,X) has
basis h,hc. More concretely, the map called h sends the generator
e2 of e2B to h in e1B, and the second map sends it to hc. This
reversed projective-map direction is consistent with the forward
arrow h:1→2 in the algebra. All maps from S3 to X or Y vanish by
vertex support.

The A-projective covers P1=e1A→X and P2=e2A→Y have kernels
`K1=span(β,aβ)` and `K2=span(δ,cδ)`, each supported at vertex 3.
The Hom spaces from P1 or P2 to S3 are zero. Consequently
`E_X=Hom_k(K1,k)` and `E_Y=Hom_k(K2,k)`.
These are the double duals of the two components of X0 and are
naturally the regular R2 modules. Pullback by a or c is dual to
the corresponding left loop action on the bridge, hence acts as
multiplication by t under this identification.

The map h:Y→X lifts to the right-A-linear map P2→P1 given by
left multiplication by h. On the kernels it sends
`δ↦aβ`, `cδ↦0`. Under the preceding identifications, precomposition
on the dual spaces is multiplication by t from E_X to E_Y. The
map hc instead has zero restriction to the kernel, so its pullback
is zero. Thus ρ has rank one, with image exactly the line spanned
by `m_t:x↦tx`. This checks both the nonzero correction and its
direction.

## The corrected tensor space and the universal projective

Use the basis (1,t), with indices 0,1. The multiplication operator
is g10. Left t on M=Hom_k(R2,R2) is precomposition by that operator,
and right t is postcomposition. Acting on g01 gives g00 on the
left and g11 on the right. Acting once on each side gives g10.
These four maps are independent and span M, verifying
`JM=span(g00,g11,g10)`, `J²M=k g10`, and `J³M=0`.

Since im ρ equals J²M, C has dimension three, its radical has
dimension two, and its radical square is zero. Its whole top has
dimension one. The radical is a nonuniserial semisimple subbimodule,
so the corrected detector survives exactly as claimed. The numerical
test also applies here, since dim C=3 exceeds the two endpoint
endomorphism dimensions, both equal to two.

The projective-cover sequence `0→K1→P1→X→0` is the universal
extension. Indeed, `E_X=Hom(K1,S3)` and `K1≅S3⊗D E_X` canonically.
The class of this sequence, under the projective-cover Hom
description, is represented by the identity of K1; equivalently
it is the canonical tensor in `E_X⊗D E_X`. Therefore its middle
term is isomorphic to the specified universal W, not merely to a
module of the same dimension.

Directly, P1 has vertex bases `(e1,a)`, `(h,ah)`, and `(β,aβ)`.
The maps h and β are identity in these bases, while δ sends h to
aβ and ah to zero, hence is multiplication by t. This is exactly
the claimed representation of W. Its total composition length is
six, and Y has length two, yielding length-8q families. Also
End(W)=e1Ae1≅R2 and Hom(W,Y)=Ye1=0.

Finally `Ext^1(Y,X)=0`: the kernel K2 of P2→Y is supported at
vertex 3, whereas X has zero space there, so Hom(K2,X)=0 and the
projective-cover Hom sequence gives the vanishing. The long exact
sequence for the universal extension therefore identifies its
cokernel with all of Ext^1(Y,W). The one-dimensional whole top and
two-dimensional radical describe this entire Ext bimodule, with
the actual two dual-number endpoint actions.

## Nonminimality and characteristic

For this algebra,
`J_A²=span(ah,aβ,cδ)` is nonzero. Its radical-square-zero quotient
retains the Gabriel arrows a,c,h,β,δ. Its separated graph contains
the four-cycle
`1+ — 2− — 2+ — 3− — 1+`,
using h,c,δ,β. The previously checked cycle construction proves
that this proper quotient is representation-infinite. Thus the
closing statement that the example is outside the minimal-infinite
class is correct, and can be made explicit using this argument.

All presentation coefficients, the dual pairing, the projective
maps, and the matrix-unit calculations remain valid in
characteristic two. No division by 2 or sign-sensitive distinction
is used. The family lengths follow from composition-length
additivity; the general theorem does not assume S is simple or A
basic. The explicit example is basic, so its vertex-dimension sums
give those lengths directly.

The audit establishes the stated bounded criterion and example.
It leaves universal extraction and the forward Hom obstruction
unchanged.

## Lead disposition

The durable proof incorporates both scope clarifications. The lead checked
the actual cokernel actions, the projective-cover tensor, and the proper
quotient used to establish nonminimality. The verdict remains proved/agent.
