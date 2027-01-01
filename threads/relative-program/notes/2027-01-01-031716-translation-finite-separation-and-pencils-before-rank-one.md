# Translation, finite separation and pencils before rank one

Date: 2027-01-01T03:17:16+09:00
Agent: OpenAI Codex /root and /root/wall (finite separation and representatives), /root/translate (projection)
Status: proved/agent. No independent audit or owner check.

These observations isolate what the algebraic approach to [weight
selection](2027-01-01-031716-a-shortest-quotient-exposes-the-missing-weight.md)
already supplies. They do not assume any simple endomorphism division algebra to
be commutative except where the ground field is explicitly algebraically closed.

## The translation suggested by the owner

Over an Artin algebra B let W be sincere, F=Filt Sub W, V={}^⊥W and X=F^{⊥₁}.
Assume B belongs to F, as after [reduction by the torsion
radical](2027-01-01-025906-lifting-through-an-annihilator-and-a-missing-end-without-bricks.md).
Then objects in X have injective dimension at most one by dimension shifting,
since every first syzygy belongs to F. The ordinary transpose dual induces

    τ : V ≃ X/[inj B].

Indeed Hom(V,B)=0, so passing to the stable category changes no maps between
members of V. For a minimal projective presentation P₁→P₀→N of N in V,
apply ν=D Hom(−,B). The kernel is τN and νP₁→νP₀ is onto since Hom(N,B)=0.
Evaluation on W is surjective by duality from Hom(N,W)=0, giving τN∈X.
Conversely take M∈X without injective summands. Apply ν⁻¹ to its minimal
injective copresentation. Its cokernel N lies in V by the same W test,
since surjectivity on W follows by lifting through the injective resolution.
The projective presentation is minimal by radicality and absence of an
injective summand in M. Hence M=τN. Full faithfulness is the usual stable
transpose equivalence, also seen by lifting maps to presentations and dualizing.
This identifies objects and morphisms modulo injectives. The splitting question
still concerns actual inclusions, which the quotient can lose, even the inclusion
of M into its injective envelope.

## Finite tests at a semibrick

Use an algebraically closed field and the notation of the [separation
proof](2027-01-01-031716-a-shortest-quotient-exposes-the-missing-weight.md).
In the next observation assume the lower-dimensional endpoint assertion only for S
inside length semistable categories at extreme rays, whenever the internal problem
has smaller cone dimension. The observations below are supplementary to that proof.

Let V be the left perpendicular of the sincere semibrick S. Work on its common cone D. Assume
there is no pencil with middles of class b[S]. Use the induction hypothesis only internally at
extreme rays of D.

**Every finite list A in V with A⊆Tₓ for some nonzero x∈D has A⊆tᵤ for some rational u∈relint
D.** In the quotient of class space by span[Sᵢ] consider all nonzero quotients of members of A,
together with the proper nonzero quotients of individual Sᵢ. All belong to V by
Hom-orthogonality. If there is no strict separator a positive integral relation among some of
these finitely many vectors gives a nonzero direct sum B in V with [B] in span[Sᵢ]. Its
summands are x-semistable by the quotient tests and their total weight zero.

Take an extreme ray a of the common cone making S and B semistable. Every functional
nonnegative on Jₐ killing S kills B and all tight submodules of S and B, so is proportional to
a. Hence [S] is interior in the cone of Jₐ-classes inside a=0. Absence of pencils forces Hₐ
length by the rank-one pencil construction. Its independent semistable simple classes therefore
all occur in S and span a=0. Thus a was already extreme in D. The induction hypothesis for S in
Jₐ now gives a weight vanishing on the Sᵢ and strictly positive on B, impossible. Here Jₐ is a
finite module category of rank n−1, where n is the number of ordinary simple types. S is
sincere there and its common cone has dimension dim D−1 by restriction. An internal pencil
lifts by adding a large multiple of a since the only tight submodules are internal.

## Infinite endomorphisms supply both representatives, without rank one

At a rational weight x write t,F,J for its strict torsion, free and semistable classes and
H=F[1] ∗ t. Any simple of L=H/J[1] has a pure representative by the two-piece filtration of H.
A simple of L with infinite-dimensional endomorphisms has representatives of both kinds.

Take a shortest ordinary V∈t representing it, when available. No nonzero J[1] maps to V in H.
Subobjects V′⊆V unchanged in L are ordinary surjections V′→V with kernel in J. Thus if
Hom(J,V)=0 all maps V′→V factor through that surjection and End in L is finite-dimensional.
Choose a nonzero J-object mapping nontrivially to V. The kernel lies in F and cokernel in t. In
K₀(L) the class of V is the sum of the shifted kernel and cokernel classes. A nonzero cokernel
would give a shorter representative of the same simple, impossible. The shifted kernel
therefore represents the simple.

Conversely take a shortest U∈F with U[1] representing it. No nonzero J[1]-subobject exists,
since its ordinary quotient would be a shorter representative. If Hom(U,J)=0 no proper
subobject of U[1] is unchanged in L, since its quotient map would be U[1]→J[1]. This again
forces finite-dimensional endomorphisms. Choose a nonzero map U→J₀ with J₀∈J, kernel K and
cokernel C. In K₀(L) the class of U[1] is the sum of the classes of K[1] and tC since C∈T. If
K[1] survives it gives a shorter representative, so tC represents the simple instead.

Two independent maps between the two representatives now give a pencil as in [the quotient
argument](2027-01-01-025906-two-simple-objects-for-the-missing-end.md#1-preparing-a-single-simple-object).
When J=Filt S its middles pad to class b[S] by adding copies of the Sᵢ. Thus Hₓ has length if
Jₓ=Filt S and no such pencil exists.

## A variant using internal induction only at extreme rays

This is a tradeoff. Keep the lower endpoint of each proper face and the original
[boundary argument](2027-01-01-025906-two-simple-objects-for-the-missing-end.md#2-finding-the-weight).
The top estimate extending q off Jₚ can be avoided by projecting a convex set of weights.
Suppose the upper endpoint fails and there is no pencil, as in the separation proof.

For each proper nonzero face G use a rational p∈relint G with length tilt, Tₚ=Filt Fac B, where
B denotes stable factors of S there. Write Oₚ for the relatively open region of strict
positivity on nonzero tₚ. It contains relint G by filtration and is given by finitely many
rational tests on quotients of a generator.

For x∈Oₚ, replace x by x−εp and renormalize on a fixed compact rational slice, normalizing every p there too. This stays in D
and enlarges M(x) by inclusion. Indeed x−εp remains positive on tₚ. In any member of Tₓ split
off the tₚ-radical. Its quotient still lies in Tₓ and has nonpositive p-value since it lies in
Fₚ. Hence all of Tₓ remains weakly positive. This includes S and its quotients, while the
perturbed weight still kills S.

Let C consist of all representatives for one maximal M, equivalently all normalized y∈D with
M⊆Tᵧ. Then C is compact convex. If C meets the boundary, choose the face G of least dimension that it meets.
For y∈C∩relint G distinct from p, continue the preceding move on the ray from p through y until
reaching the relative boundary of G, using closedness of C. If y=p then every point of G
preserves Tₚ by filtration. Thus C contains a vertex of D's slice. At a vertex a, induction
inside Jₐ gives a weight q making each Sᵢ strictly stable and uniformly positive on V∩Jₐ. Then
a+εq after arbitrary extension of q is uniformly positive on M(a) by splitting off the
tₐ-radical. It belongs to relint D by lifting. This case gives the upper endpoint as usual.

Let E be the complement of all Oₚ in the slice. If E is empty take any maximal M and its C.
Otherwise use the facet proof of the separation lemma for the list of generators of the tₚ.
The dual intersection there is proper since E is nonempty. Its facet normal x normalized
on the slice belongs to E. Take M maximal containing M(x). Even though we no longer know
that all maximal weights belong to E, the same shortest-quotient calculation gives C∩E⊆{x}.
Indeed a z in this intersection is nonnegative on the dual intersection and dominates M(x).

**The affine hull of C is generated by C∩E together with those p for which C meets Oₚ.** In
fact such p lie in aff C by the move above. Conversely if C is not in the claimed affine space,
maximize distance to it on C. Any maximizer lies in some Oₚ, and moving away from p strictly
increases its distance, a contradiction. This also works when C∩E is empty since then at least
one p is available.

Consequently C contains a rational relative interior point. If C misses the boundary apply the
argument below. This use of projection avoids uniform extension of the internal weight to all
of V∩Fₚ. The induction on lower endpoints of faces remains.

Let M=V∩Tₓ be maximal among nonzero x and K={y∈D:M⊆Tᵧ}. Suppose relint K contains a nonzero
rational weight z in relint D. Then J_z=Filt S. Indeed every object of V∩J_z belongs to M and
its class vanishes throughout K by relative interior. Conversely, every functional v vanishing
on Sᵢ and nonnegative on these objects is nonnegative on all J_z since every stable type
outside S belongs to V. So z+εv lies in K by one-sided perturbation. Therefore v vanishes on all V∩J_z. The cone of
their classes modulo the Sᵢ thus has closure a vector subspace by separation, hence equals that
subspace by relative interior. Any nonzero object would yield a finite positive relation,
excluded by finite separation above. This proves the assertion.

Thus H_z has length by the preceding two-representative lemma. Since M=t_z,
the uniform margin contradicts failure of the upper endpoint as in the separation proof.
