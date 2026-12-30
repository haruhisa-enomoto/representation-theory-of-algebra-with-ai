# Marking the start of an orthogonal orbit by a scalar vertex

Date: 2026-12-05T05:03:57+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner check.

Let B be a finite-dimensional algebra of finite global dimension over k,
let C=per B (left modules), and let F be a perfect derived bimodule
endofunctor of C with left adjoint G. Suppose E_j=F^j E for j≥0 are
pairwise totally Hom-orthogonal for different indices, the counit
GF E_j→E_j is invertible for every j≥0, and RHom(E,E) has k in
degrees 0 and h only, with the identity spanning degree zero. Here
h is a nonzero integer. There is a proper connective dg algebra Q and
a one-dimensional nonperfect simple X in its heart satisfying

    RHom_Q(X,X) = k,       RHom_Q(X,Q) = DX[−h−1].

In particular h=−1 suffices for an ordinary finite-dimensional ARC
counterexample over k. For h=1 this constructs a pure grade-two seed
at the dg level. There is no condition that G kill E, or even that
F fail to be a global autoequivalence. Pairwise orthogonality can be
replaced by orthogonality of E_j and E in both directions for j>0.

Shift E so that it has a finite projective representative in nonpositive
degrees. Form the proper smooth one-point extension B′ by E, whose left
dg modules have the diagram (W,V,φ:E⊗W→V). Put iV=(0,V), p=(k,E,1)
and X=(k,0), with triangle iE→p→X. The functor ρ evaluating V has
left adjoint i and right adjoint k_B(V)=(RHom(E,V),V,evaluation).
The functor π(W,V,φ)=Cone(φ) is left adjoint to i. It has a left
adjoint j by the Serre equivalences of the two smooth proper categories.
All these functors have perfect bimodule kernels. For instance, B′
has smooth diagonal by its triangular two-vertex resolution with
perfect gluing coefficient E, hence finite-valued diagram kernels
on its representables are perfect. Evaluation gives ρ k_B=id, and
π i=id. One has RHom(X,k_B V)=0 for every V, since ρX=0.

The kernel of π on perfect objects is thick(p); the triangle with
terms p⊗W, (W,V,φ), iπ(W,V,φ) proves this. Since i is fully faithful
and πi=id, π is a localization. Its other section j embeds its target
as the left orthogonal of p, and the cone of jπ Z→Z lies in thick(p).
Because RHom(p,p)=k, this cone is canonically p⊗D RHom(Z,p).
In particular jE_j=iE_j for j>0, since RHom(iE_j,p)=RHom(E_j,E)=0.
Likewise k_B E_j=iE_j for j>0 since RHom(E,E_j)=0.

Take L=k_B F π[t] on per B′. Its left adjoint is j G ρ[−t].
Choose t sufficiently large that the finite bimodule defining L is
connective, and denote it by J. All the data have dg enhancements.
The connective truncation of J is a dg subbimodule over the nonpositive
B′, so the square-zero extension Q=B′⋉J can be taken nonpositive.
It is proper. Inflate the one-dimensional X across this extension.
Now πX=E[1], and L^mX=iE_m[1+mt] for m≥1. Those objects have zero
derived Hom to X. The counit of the left adjoint of L followed by L
on each L^mX for m≥1 is invertible by the assumptions and the
description of jE_m. Its counit on X is jπX→X. For the cone D₀ of this
last counit, apply RHom(−,p) to iE→p→X. The map

    RHom(p,p)=k → RHom(iE,p)=RHom(E,E)

is the unit. Hence RHom(X,p)=k[−h−1], D₀=p[h+1], and
RHom(D₀,B′)=DX[−h−1]. For the last identity use the decomposition
of the new regular object as p⊕iB and RHom(p,iB)=0.

In the relative square-zero bar resolution, the unpaired regular target
is RHom(X,LB′)=0, by ρX=0. The remaining blocks are the duals with
regular target of the cones of the successive counits, shifted by their
bar lengths, as in [the even-grade necessity argument](2026-12-05-024743-even-grade-seeds-and-orthogonal-local-systems.md). Only D₀ contributes.
The self-target bar groups only have their length-zero term RHom(X,X)=k.
Connective resolutions make each relevant total degree locally finite;
equivalently use the bar sum in a resolution and its Hom product and the
separate contracting quasi-isomorphisms on the zero blocks. The
one-dimensional regular-target cohomology has right simple H⁰Q-action
dual to X: it already has this action over B′ and the square-zero ideal
acts by zero on a one-dimensional simple. A complex over a connective
dg algebra with cohomology in one degree is its shifted heart object.

Finally B′⊗ᴸ_Q X is the direct sum of the L^mX[m] since the relative
bar differential between lengths is zero after passage to B′.
Every length is nonzero. Its total cohomology is infinite dimensional,
whereas extension of scalars of a perfect Q-module is perfect over
the proper algebra B′. Thus X is nonperfect. For h=−1 [the ordinary realization of an ARC witness in the heart of a proper connective dg algebra](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md) applies with both positive vanishing conditions. This argument
marks an orbit and does not construct the required finite ambient orbit.
