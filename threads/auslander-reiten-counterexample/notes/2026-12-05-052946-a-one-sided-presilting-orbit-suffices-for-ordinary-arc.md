# A one-sided presilting orbit suffices for ordinary ARC

Date: 2026-12-05T05:29:46+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner check.

Let B be finite dimensional of finite global dimension over k. Write
C=per B and let F be a perfect derived bimodule endofunctor with
left adjoint G. Suppose E is a nonzero presilting object, that is
Hom(E,E[n])=0 for all n>0. Suppose that for E_j=F^jE the counits
GF E_j→E_j are isomorphisms for all j≥0, and that RHom(E_j,E)=0
for every sufficiently large j. These hypotheses suffice for an
ordinary finite-dimensional counterexample to ARC over k. In particular
one can use an autoequivalence F. No hypothesis on End(E), negative
self-Hom, RHom(E,E_j) or G(E) is required. The same-field conclusion
is unconditional as an implication; the requisite orbit over a finite
field is not constructed here.

Replace F by a sufficiently large positive power. Its left adjoint is
the corresponding power of G and its counits on the remaining orbit are
composites of the stated isomorphisms. Now RHom(E_j,E)=0 for every
j>0. Use the scalar extension B′, the projective p, simple X, fully
faithful embedding i, and adjunctions j ⊣ π ⊣ i from [the scalar-vertex marking](2026-12-05-050357-marking-an-orthogonal-orbit-by-a-scalar-vertex.md). We shift E to have a nonpositive finite projective representative.
In this proof take L=i F π[t], with the left adjoint j G π[−t]. Thus
the target embedding is i here. For every m≥1,

    L^m X = i E_m[1+mt],   RHom(L^mX,X)=0,   j E_m=i E_m.

The second identity is automatic from the triangular orientation. For
the third one uses RHom(iE_m,p)=RHom(E_m,E)=0. The successive counit
cones vanish on every L^mX with m≥1. On X the counit identifies with
jπX→X and its cone is p⊗D RHom(X,p). Put

    U=RHom_B(E,E),      V=RHom_{B′}(X,p)=Cone(k→U)[−1].

The identity of E makes k→H⁰U injective. Since E is presilting,
sup V≤1, allowing an arbitrary endomorphism algebra in degree zero.
Because RHom(p,B′)=DX, the regular dual of this initial cone is V⊗DX.

Choose t such that the finite bimodule J giving L is connective and
RHom(X,i F π B′)[t] is concentrated in degrees ≤1. Both unshifted
complexes are bounded by smoothness and properness; t may be made as
large as needed. For the nonpositive proper square-zero extension
Q=B′⋉J, the bar contributions to RHom_Q(X,Q) are just this unpaired
term and V⊗DX. Thus its cohomology vanishes in degrees ≥2.
RHom_Q(X,X)=k in degree zero. The infinitely many nonzero terms of
B′⊗ᴸ_Q X again show that X is nonperfect.

It remains to use the degree-one regular bound. In [the ordinary realization of a heart witness by scalar vertices](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md), each shortening step
takes X to a heart object of the same dimension, preserves all self-Hom
and nonperfection, and preserves the vanishing of regular Ext in degrees
≥2. Indeed RHom((X,0),w)=DX[d−1] for the auxiliary vertex, concentrated
in degrees ≤0. In the triangle w^m→W→u→w^m[1], both the w and u targets
then have zero cohomology in degrees ≥2, whence the same holds for W.
Iteration ends at an ordinary finite-dimensional algebra with a
one-dimensional simple S of infinite projective dimension and
Ext^i(S,S)=0 for i>0, Ext^i(S,A)=0 for i≥2.

Use [simple deletion](2026-11-18-095710-the-cone-of-a-polynomial-self-extension.md) at the primitive vertex f of S after replacing the algebra by its
basic algebra. The residue division algebra at f is k. For every
other projective Be the adjunction across e=1−f identifies regular
maps on its summands with maps into eB=eBe⊕eBf on the corner. The
minimal resolution of S contains no Bf in positive degree since it
has no positive self-Ext. Applying e to its positive tail therefore
gives an infinite minimal resolution of eBf. The adjunction yields
Ext^h_{eBe}(eBf,eB)=Ext^{h+1}_B(S,B)=0 for h>0. This is the
ordinary nonprojective module and both required vanishings. The
deletion argument requires no splitting at the other vertices.

Conversely, [the weight truncation theorem](2026-12-05-023650-auslander-reiten-for-square-zero-extensions-with-a-hereditary-derived-base.md) for a counterexample over a
split square-zero extension of a finite-global-dimension base already
gives precisely such a one-sided orbit of presilting objects with the
required counits. The present result turns this previously necessary
tail condition into a sufficient condition for failure of ARC, allowing
a different ordinary algebra over the same field.
