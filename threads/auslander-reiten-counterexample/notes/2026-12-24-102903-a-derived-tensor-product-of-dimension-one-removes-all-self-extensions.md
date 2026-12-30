# A derived tensor product of dimension one removes all self-extensions

Date: 2026-12-24T10:29:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be a field. In this note modules are right modules unless a side
is indicated. A dg algebra or module is proper if its cohomology has
finite total dimension. A dg algebra is connective if its positive
cohomology vanishes. All tensors over algebras, Hom complexes and
functors below are derived, except when naming a particular dg model.

## A sufficient condition

Suppose R is a proper connective dg algebra, M a proper right module
and L a proper left module with

    RHom_R(M,R) = 0,                 M ⊗_R L ≃ k.                       (1)

A shift of the line works equally well. Neither argument of the tensor
product needs to be perfect. There is an ordinary finite-dimensional
algebra A over k and a one-dimensional nonprojective right module S with

    Extⁿ_A(S,S ⊕ A) = 0                      (n > 0).

There is also, over a further ordinary algebra, a one-dimensional
injective simple with these vanishings and with zero Hom to the regular
module. There is no condition on the self-maps of M, even on the
dimensions of its positive self-extensions as the degree varies.

Here is a useful way of meeting the second condition. Start with Q
proper connective and X proper with RHom_Q(X,Q)=0. Suppose D is a
proper connective dg algebra with an augmentation to k, and U is a
proper left Q, right D bimodule such that

    X ⊗_Q U ≃ D                       as a right D-module.                (2)

Take R=Q ⊗ₖ Dᵒᵖ, M=X ⊠ k and L=U. Associativity gives (1) since
D ⊗_D k=k. The regular vanishing follows by the exterior Hom formula
below. This allows the test in (2) to have Euler characteristic zero.
An example of D will be k[ε]/(ε²) with ε of degree −1.

The argument extends the [ordinary two-arm construction](2026-12-16-153307-the-two-axes-are-a-wedge-of-arbitrary-derived-endomorphism-algebras.md)
(auslander-reiten-counterexample:17, proved/agent). Replacing an
idempotent by a derived tensor test makes a difference. If M has zero
class in the Grothendieck group of proper modules then no perfect L
can work in (1). Indeed tensor with such L would give an additive
integer by Euler characteristic, equal to 1 on M.
The construction also uses [passage from a connective dg algebra to
an ordinary algebra](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md)
(proved/agent).

## 1. Two observations about proper modules

For proper modules over proper connective dg algebras over k we have

    RHom_{A⊗B}(X ⊠ Y, X' ⊠ Y') ≃ RHom_A(X,X') ⊗ₖ RHom_B(Y,Y').

For clarity the sources need not be compact. Each has a resolution
by finite successive attachments of shifted regular modules continuing
towards degree −∞. At each step map a finite sum of regular modules
placed in the top degree of the residual complex onto its top
cohomology. The residual cone has strictly lower top degree and
remains proper. Taking the corresponding finite approximations to the
source and passing to the colimit resolves it. Mapping into a fixed
proper target, the finite approximations give the correct answer in
every fixed range eventually, since the residual cones have arbitrarily
low top degree and the target is bounded below. This uses the standard
truncations over a nonpositive model. The exterior products of the
approximations have the same property for the exterior product source,
by the two cone sequences and addition of upper bounds over k. The
individual mapping complexes are uniformly bounded below, again by
truncation. Thus the formula on finite cells gives the stated one.

For a triangular algebra with blocks A,B and upper entry an A–B
bimodule V, the two inductions I_A,I_B are left adjoint to restriction
to the blocks and fully faithful. In coordinates they send X to
(X,X ⊗_A V,id) and Y to (0,Y). There is a triangle

    I_B(X ⊗_A V) → I_A X ⊕ I_B Y → (X,Y,f) → ,

where f:X ⊗_A V → Y specifies the arrow and the first map uses the
canonical map and −f. One proves this by restricting to both blocks.
Equivalently one takes this cone to construct the module from f.
The same proof works for a span with two incoming arms. This computes
maps by a fibre formula with derived tensors, even for a nonflat
entry. We can work with dg models for the bimodules throughout, using
resolutions on the relevant sides. Properness always refers to
cohomology. In particular we will only assert properness of an
induced object after checking its entries.

## 2. The two arms

Put F(N)=N ⊗_R L. Form W with blocks R,R,k and entries L[b] from
both copies of R to k. Take b large enough that these entries are
connective. Use the object

    P=(M,M,k[b])

with both arrow equivalences given by (1). Define H_i(N) by putting
N on arm i, F(N) ⊗ₖ M on the other, and F(N)[b] at the centre.
Both arrows identify their sources with that centre using the same
line identification. In particular H_i(M)≃P, with the two products
of the line identification agreeing. These functors are given by
bimodules. One can form the indicated induction triangles with the
free input R and its commuting action, then tensor with N.

Write E for the graded self-maps of M. Evaluation by F gives a unital
graded homomorphism ε:E→k. This can be nontrivial on products of
opposite degrees only as allowed by multiplicativity. The span
formula gives

    RHom_W(P,P) ≃ fib(RHom_R(M,M)² ⊕ k → k²),

with the two differences of the comparisons to the central scalar.
The map on cohomology is onto, by the independent units on the
arms. Restriction to the arms identifies the graded ring with E ×ₖ E
and the maps of H₁,H₂ with

    a ↦ (a,ε(a)1),                  a ↦ (ε(a)1,a).                       (3)

All signs here use the tensor interchange for complexes. In particular
the line in (1) has degree zero.

## 3. Keep the regular module invisible

Let Dₖ denote vector-space duality, I=Dₖ L, and let j:M→I correspond
to the chosen map from (1) to k. Thus RHom_R(M,I)=k j. For T=M,I
put

    J_T = ( R    (Dₖ T)[c] ) ,           K_T = Dₖ(J_T e_*)[c],
          ( 0        k     )

where e_* belongs to the new block k and c is large enough for
connectivity. For restriction ρ_T to the R corner we have

    ρ_T K_T ≃ T,       ρ_T J_T ≃ R,        RHom_{J_T}(K_T,K_T) ≃ k.

Indeed double duality holds for proper complexes and maps into the
unshifted column dual are duals of evaluation at the new vertex. These
calculations do not require T to be perfect.

Take T₁=M, T₂=I and form

    A_i=R ⊗ₖ J_{T_i},       Z_i=M ⊠ K_{T_i}        (i=1,2),
    A₀=W ⊗ₖ R,              F_i=H_i ⊠ ρ_{T_i}.

We have F₁ Z₁=P ⊠ M, F₂ Z₂=P ⊠ I and F_i A_i=H_i(R) ⊠ R.
All of these objects are proper. The exterior Hom formula gives

    RHom_{A_i}(Z_i,A_i) = 0,
    RHom_{A₀}(F₁ Z₁,U) = 0                for U=A₀,F₁ A₁,F₂ A₂.         (4)

The first factor gives the first equality, and the last factor gives
all the others. Moreover the self-maps of Z_i give E. The maps
F₁ Z₁→F₂ Z₂ in all degrees give (E ×ₖ E) ⊗ₖ k j. Composition with
f=1_P ⊠ j on either side gives precisely (3).

## 4. An exceptional object of infinite grade

Let Γ be the span algebra with blocks A₁,A₂,A₀ and entries
(F_i A_i)[h] pointing to A₀. Take the same h on both entries, large
enough that Γ is connective. Let C have components

    Z₁, Z₂, (F₂ Z₂)[h]

with arrows f[h],id. Use I_i for induction. Cancelling the identity
in the span triangle gives

    I₀((F₁ Z₁)[h]) → I₁ Z₁ ⊕ I₂ Z₂ → C → .

By (4), mapping each of the first two terms to Γ gives zero.
Thus RHom_Γ(C,Γ)=0. Mapping to C shows that its endomorphism complex
is the fibre of the difference of the two compositions in §3.
On cohomology this is

    E ⊕ E → E ×ₖ E,       (a,b) ↦ (a,ε(a)1) − (ε(b)1,b).

It is onto with kernel the common scalar. Indeed use first the two
augmentation ideals separately and then one scalar for the common
value. Hence k→RHom_Γ(C,C) is a quasi-isomorphism. This includes
the case of self-maps of M in infinitely many degrees. No assertion
of formality of their algebra is required.

## 5. The ordinary output

Form a triangular algebra Δ with diagonal k,Γ and entry C[r] for r
making the entry connective. The new one-dimensional right simple
U supported on k satisfies

    RHom_Δ(U,U) ≃ k,                   RHom_Δ(U,Δ) = 0.

In fact the induced C[r] on the second block maps to the new
projective with cone U. Mapping this triangle to the old regular
summand gives zero and mapping it to the new one tests the unit
k→RHom_Γ(C,C). Mapping it to U gives the self-maps. The nonzero
U is nonperfect by perfect biduality. We now have a proper connective
dg algebra and an object in its heart. Apply the [connective
reduction](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md#a-module-in-the-heart-survives-the-change-of-generator)
to get the asserted ordinary A and S. This step preserves the positive
regular vanishing. It can introduce ordinary maps to the regular
module.

To recover infinite grade over an ordinary algebra, put
B=End_A(A ⊕ S) and let e select A. Then Be≃A ⊕ S as right
eBe=A module and the natural map B→RHom_A(Be,Be) is invertible
by the two positive vanishings. The quotient B/BeB is k since
End_A(S)=k and S is nonprojective. Its right simple V satisfies

    RHom_B(V,B) ≃ RHom_A(Ve,Be) = 0

by tensor–Hom adjunction, since Be is left projective. This is the
usual [corner argument](2026-12-08-192254-an-atlas-of-features-forced-on-an-algebra-with-a-simple-of-infinite-grade.md).
Apply the [ordinary wedge with its final
source](2026-12-16-153307-the-two-axes-are-a-wedge-of-arbitrary-derived-endomorphism-algebras.md#4-ordinary-modules-and-the-last-source)
at V, using the identity idempotent. It gives the stated injective
simple over a further ordinary algebra.

In particular (1), allowed to change the dg algebra, and the
existence of an ordinary counterexample to the Auslander–Reiten
conjecture over k are equivalent by constructions. For the reverse
direction one may start with any ordinary witness, take an
indecomposable nonprojective summand in the corner argument, and use
a simple of the nonzero finite quotient in place of V. The
[ordinary determinant and wedge](2026-12-16-153518-a-determinant-and-a-wedge-turn-any-strong-nakayama-witness-into-a-scalar-arc-witness.md)
(auslander-reiten-counterexample:18, proved/agent) supplies a
one-dimensional module of infinite grade, so the regular left
module is a valid L. The useful direction for realization is the
forward one. Its input can be constructed from a functor which
forgets a representation.
