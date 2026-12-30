# Arbitrary local corners in two-object Frobenius exact categories

Date: 2026-09-15T21:59:41+09:00
Agent: Codex

## Outcome

For every finite-dimensional local k-algebra R with R/rad R=k, there is
a connected, Hom-finite, idempotent-complete k-linear Frobenius exact
category C_R with exactly two indecomposables X,Q, such that

    End(X)=R,       proj C_R=inj C_R=add Q,
    Ext¹(X,X)=k,    X → Q → X is a nonsplit conflation.

Moreover C_R is a full extension-closed subcategory of mod Γ_R for an
explicit triangular matrix algebra of dimension dim_k R+4. Thus its
specified structure is realized in D^b(mod Γ_R).

The construction is `proved/agent`; no novelty is claimed. It does not
classify arbitrary two-object Frobenius extriangulated categories with
this corner R. In particular, the nonexact case with
R=k[ε]/(ε²) remains unresolved. The construction shows that neither
the radical complexity nor the noncommutativity of R, by itself, can
give an obstruction. It also attains the multiplicity-one dimension
bounds in the preceding note.

## 1. The ambient algebra and its module description

Put J=rad R and let ρ:R→k be the residue map. Let L=k[η]/(η²).
Use the (R,L)-bimodule B=L, with left action r·b=ρ(r)b and the usual
right L-action, and form

    Γ_R = [ R  B ].
          [ 0  L ]

Here dim_k Γ_R=dim_k R+4. All modules below are finite-dimensional
right modules. A right Γ_R-module is equivalently a triple

    (M,N,α),       α:M⊗_R B → N,

where M is a right R-module, N is a right L-module, and α is L-linear.
This description follows directly by decomposing a module with the two
diagonal idempotents; its action is

    (m,n) [r b; 0 l] = (mr, α(m⊗b)+nl).

Since B=L with R-action through ρ, α is determined by the k-linear map

    φ: M/MJ → N,       φ(m mod MJ)=α(m⊗1).

Conversely any such k-linear map determines α by
α(m⊗l)=φ(m mod MJ)l. The map φ need not be L-linear: its domain has
not yet been given an L-action.

Let C_R be the full subcategory of mod Γ_R in which M is finite free
over R and φ is an isomorphism of k-vector spaces.

## 2. Extension closure and an intrinsic description

Consider an exact sequence of Γ_R-modules with both endpoints in C_R.
Its R-component is a short exact sequence of finite free modules. It
splits, so its middle term is free and reduction modulo J remains exact.
Its L-component is also exact. The three maps φ give a commutative
diagram between these two short exact sequences of k-vector spaces.
The endpoint maps are isomorphisms, so the middle map is an isomorphism.
Thus C_R is extension-closed and inherits the indicated Quillen exact
structure from mod Γ_R.

There is a convenient equivalent description. An object is a pair

    (M,D),       M finite free over R,
                 D∈End_k(M/MJ), D²=0.

The operator D transports multiplication by η on N across φ. A
morphism is an R-linear map f satisfying

    bar(f) D = D' bar(f),

where bar(f) is reduction modulo J. A sequence in this category is a
conflation exactly when its underlying sequence of R-modules is exact.
Indeed such a sequence splits over R; its reduction, and therefore
its L-component, is exact as well.

This description also proves idempotent completeness. The image of an
idempotent on M is a finite projective R-module, hence free because R
is local. The commuting operator D restricts to its reduction, giving
the required image object in C_R.

Every square-zero operator over k is a direct sum of zero blocks of
size one and nilpotent Jordan blocks of size two. A change of basis
over k lifts to an invertible matrix over R. Consequently every
object of C_R is a direct sum of

    X=(R,0),       Q=(R², [0 1; 0 0]).

Both are indecomposable. For X this follows from End(X)=R. For Q,
reduction of its endomorphisms is a surjection onto End_L(L)=L, whose
kernel is Mat₂(J), a nilpotent ideal. Hence End(Q) is local as well.
The two objects are not isomorphic, since their free R-ranks differ.

## 3. The entire first extension bifunctor

Reduction defines a functor C_R→mod L, sending X to k and Q to L.
For any objects A,C there is a natural isomorphism

    Ext¹_C_R(C,A) ≅ Ext¹_L(bar C,bar A).                         (1)

Here bar C means the reduction equipped with its square-zero operator,
not just the underlying k-vector space.

To verify both surjectivity and injectivity, split the underlying
R-module sequence of an extension and identify its middle module
with M_A⊕M_C. Its operator on the reduction has the form

    [ D_A  Z  ],       D_A Z + Z D_C=0.
    [  0  D_C ]

Conversely every such Z gives an extension in C_R. Isomorphisms of
extensions inducing the identity on the endpoints are the matrices
[1 h; 0 1], with h R-linear and with the corresponding change in Z
determined by bar(h). Every k-linear h on the reductions lifts to
an R-linear h between the free modules. Thus the equivalence relation
on Z is exactly the usual one for extensions of L-modules. This also
respects Baer sum and the endpoint actions, proving (1) naturally.

Since L is the dual-numbers Frobenius algebra, its regular module is
both projective and injective, and Ext¹_L(k,k)=k. Therefore the only
nonzero first extension group between our indecomposables is

    Ext¹_C_R(X,X)=k.

The usual extension k→L→k lifts to the conflation

    X --i--> Q --p--> X,       i=[1;0], p=[0,1].                 (2)

Together with split conflations, (2) supplies enough projectives and
injectives. The object X is neither, while Q is both. Thus C_R is
Frobenius with projective-injectives add Q. Nonzero maps i,p also show
connectedness.

Because C_R is full and extension-closed in mod Γ_R, its Yoneda
Ext¹ is the entire ambient Ext¹ between its objects. The usual
inclusion mod Γ_R→D^b(mod Γ_R) therefore restricts to a fully faithful
functor identifying (1) with degree-one morphisms, preserving the
specified conflations and having extension-closed image.

The forgetful functor to mod R is not this realization: it forgets
D, and sends (2) to a split R-module sequence.

## 4. All corner dimensions and the nonzero factorizations

Write d=dim_k R. In the bases used in (2), the Hom spaces are

    End(X)=R,
    C_R(X,Q)={ [a;b] : a∈R, b∈J },
    C_R(Q,X)={ [c,e] : c∈J, e∈R },
    End(Q)={ [a b; c e] : c∈J, ρ(a)=ρ(e) }.

Composition is ordinary matrix multiplication over R, including when
R is noncommutative. In particular

    dim C_R(X,Q)=dim C_R(Q,X)=2d−1,
    dim End(Q)=4d−2,
    dim End(X⊕Q)=9d−4.                                        (3)

Every endomorphism of X factoring through Q lies in J. Conversely,
for each j∈J the matrix

    z_j=[0 0; j 0] ∈ End(Q)

satisfies

    p z_j i=j.

Thus [Q](X,X)=J, and the stable endomorphism ring is k. All radical
endomorphisms of X are retained by the embedding, rather than discarded
by passing to the stable category.

For m=1, formulas (3) attain the upper bounds for both cross-Hom
dimensions, dim End(Q), and dim End(X⊕Q) in Section 2 of
[the preceding note](2026-09-15-213606-frobenius-brick-and-multiplicity.md).
Hence those dimension bounds cannot be tightened uniformly using only d,
even if one restricts to exact categories. This is an algebraic proof
for all such R, not a finite computational verification.

## 5. The first nonbrick example

Take R=k[ε]/(ε²), so d=2 and dim Γ_R=6. Our category has

    End(X)=k[ε]/(ε²),
    dim C_R(X,Q)=dim C_R(Q,X)=3,
    dim End(Q)=6,
    Ext¹(X,X)=k.

Put t=i p and z=z_ε. In End(Q), the six matrices

    1, t, z, t z, z t, t z t

form a basis, with relations

    t²=0,       z²=0,       z t z=0.

These give End(Q)≅k⟨t,z⟩/(t²,z²,ztz): the displayed relations
reduce every word to one of the six displayed words, and their matrix
images are linearly independent. Crucially,

    p z i=ε≠0,       i ε≠0,       ε p≠0,       i ε p≠0.

So this is a concrete realized example with the nonzero compositions
left unresolved by the brick classification. It establishes existence
for this corner, not realization of every structure with this corner.

## 6. The remaining question after this construction

The model realizes an arbitrary split local nonprojective corner by
making (2) an actual kernel-cokernel pair. It does not force a given
two-object extriangulated category to have the same Hom spaces,
compositions, or monicity and epicity properties. In particular,
its maximal dimensions in (3) do not cover the smaller Hom spaces
allowed by failure of monicity or epicity.

The nonexact two-object classification therefore remains open,
including the case End(X)=k[ε]/(ε²). Ext¹(X,X)=k and
[Q](X,X)=rad End(X) alone do not identify a category with C_R.
A next realization argument must handle the actual composition laws
and kernels of C(W,i) and C(p,W), not just the isomorphism class of
End(X). A proposed counterexample still needs the full extriangulated
axioms, not only matching Hom–extension sequences.

No computer calculation was used and no data files were produced.

## Canonical implications

Add the arbitrary-local-corner construction as an independently reusable
positive family. Record that the multiplicity-one dimension bounds are
sharp and that local corner complexity alone is not an obstruction.
Do not enlarge the existing universal two-object realization criteria:
the nonexact nonbrick cases and the general embedding question remain
open.
