Date: 2026-09-09T12:10:30+09:00
Agent: Codex /root

# The bridge-two family gives an exact representation embedding

Proved/agent; independently audited. Work over an algebraically closed
field k, including characteristic two. Let A=A(4,4,2) have two loops a,c,
one arrow b:1→2, and relations a⁴=c⁴=0, ab=bc, a²b=0. Use the eight
graded spaces and maps in 2026-09-09-121030-bridge-two-graded-family.md.

For a finite-dimensional k[z]-module (W,T), replace each scalar space k
by W, H=k² by W⊕W, and λ by T in the last map. Thus the final source
map is (u,v)↦Tu−v. All other matrices have scalar entries 0,1,−1.
For a k[z]-linear map κ:(W,T)→(W′,T′), use κ on every displayed copy.
This defines an exact k-linear functor F into graded A-modules. Exactness
is tested on each vertex and degree.

The same square, incoming-flag, and outgoing-kernel equations as in the
scalar family prove

    Hom_gr(F(W,T),F(W′,T′)) ≅ {κ:W→W′ : κT=T′κ}.

Indeed the square forces diag(h,α),diag(h,β); the incoming flag forces
h=diag(β,γ); the first outgoing kernel {(w,w,w)} forces α=β=γ.
The remaining arm maps are this common κ, and the last map imposes the
displayed intertwining equation. Thus F is fully faithful as a graded
functor. The ungraded functor is exact and faithful. It preserves
indecomposables and reflects isomorphisms, as proved next.

## An elementary finite-grading lemma

Let D be a finite-dimensional Z-graded algebra over an infinite field,
with identity in degree zero. If D₀ is local, D is local.

Put J=rad D. The automorphisms sending x_d to λ^d x_d preserve J for
every λ∈k*. An invariant subspace under these automorphisms is graded:
on the finite set of degrees involved, the distinct Laurent monomials
are linearly independent as functions on the infinite set k*, so choose
finitely many evaluations with invertible evaluation matrix and recover
each homogeneous component as a linear combination. Thus J is graded.

The semisimple algebra Q=D/J is Z-graded and Q₀ is a quotient of D₀,
hence local. Every graded left ideal L⊂Q has a graded complement.
Indeed semisimplicity supplies an ungraded Q-linear retraction Q→L;
its degree-zero component remains Q-linear and is a retraction on L.
A nonzero proper graded left ideal would therefore give a nontrivial
idempotent in End_gr(Q)=Q₀^op, impossible for a local ring. Consequently
the graded left regular module Q has no proper nonzero graded submodule.

For a nonzero homogeneous x∈Q, right multiplication by x has graded
kernel and image, so is bijective. Thus x is a unit. A homogeneous
element of nonzero degree in a finite-dimensional Z-graded algebra is
nilpotent, so no such x exists. Therefore Q=Q₀, and its left regular
module is simple. Q is a division ring. This proves that D is local.

## Indecomposables and isomorphism reflection

Every indecomposable finite-dimensional k[z]-module is J_r(λ), with
endomorphism ring k[ε]/ε^r. The degree-zero endomorphism algebra of
F(J_r(λ)) is therefore local. Its full endomorphism algebra is finitely
Z-graded: vertex preservation bounds all homogeneous degrees by [−3,3].
The lemma proves that its full endomorphism algebra is local. Hence
the ungraded A-module F(J_r(λ)) is indecomposable.

Suppose f:F(J_r(λ))→F(J_s(μ)) is an ungraded isomorphism, with inverse g.
Equality of total dimensions gives r=s. The degree-zero component of
gf is Σ_d g_(−d) f_d=id. For d≠0, if g_(−d) f_d were a unit in the
local degree-zero endomorphism ring, f_d would be injective and therefore
bijective by equal dimensions. A homogeneous isomorphism of nonzero
degree is impossible: these modules have the same bounded nonempty
graded dimension vector. Hence all terms with d≠0 lie in the radical
of the degree-zero ring. Their sum does too. Thus g₀f₀ is a unit,
and f₀ is a graded isomorphism. Graded full faithfulness implies
J_r(λ)≅J_s(μ). By Krull–Schmidt and additivity this proves isomorphism
reflection for all finite-dimensional k[z]-modules.

Consequently the ungraded F is an exact faithful representation embedding.
For every r≥1 its modules F(J_r(λ)), λ∈k, form a polynomial affine
family of pairwise nonisomorphic indecomposables of composition length 16r.

## The broader extension construction exhibited here

Put L_i=k[t]/t^i and B=L₄⊕L₃⊕L₁. The source and target vertex modules
of F(W,T) are each isomorphic to B⊗W. At the source one can choose the
length-four generators (0,−w) and length-three generators (w,Tw) in
degree two, and the length-one generators (w,w,w) in degree three.
Their loop strings give the claimed direct sum, naturally in (W,T).
At the target choose the length-four generators w in degree zero,
the length-three generators (0,w) in degree one, and the length-one
generators (0,0,w) in degree two. Their strings give the same direct
sum naturally in W; its successive loop ranks are 5 dim W, 3 dim W,
dim W.
The bridge image is L₂^(2 dim W).

Thus the construction consists of extensions with fixed decomposable
pure endpoints (0,B) and (B,0), each repeated dim W times. The kernel
and quotient have Hom vanishing in that order, but neither endpoint is
indecomposable. The family shows that matrix interactions among their
cyclic summands can carry a parameter even though every Hom-separated
indecomposable endpoint pair has uniserial Ext, as established separately.
This gives a concrete broader construction after failure of the corrected
two-indecomposable-endpoint proposal. It asserts neither a universal
extraction theorem nor consecutive-length existence.

No covering, standardness, multiplicative-basis, no-gap, or BT theorem is
used. This proof is elementary and creates no computational certificate.
