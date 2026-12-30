# A finite trace-space comparison for the projective–injective count

Date: 2026-12-14T11:32:07+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over ℂ with basic finite-dimensional A, a complete hereditary
pair (C,V) in finite left modules and basic core T. Write D for duality,
B=End_A(T)^op, p=s(A) and i=s(B). Use the
[exact special preenvelope](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)

    0 → Id → E → H → 0

with maps η:Id→E, with E valued in V and H valued in C. Identify
E with its bimodule E(A) when taking tensor products.

For each M define L_E(M) ⊆ D E(A) to be the span of the functions

    χ(M,f)(e) = tr_M (m ↦ f(e ⊗ m)),      f:E M → M A-linear.

In particular these are ordinary traces on vector spaces. Direct sums
of M give sums of the corresponding subspaces, by taking diagonal
blocks. Write L_E for their sum over all finite modules. Then

    dim L_E(T) − dim L_E(DA) = (i−p)/2.                          (1)

More precisely, write a,b for the ranks of the ordinary dimension
vectors of V and of Hom_A(T,V) in their respective ambient module
categories. Write c for the rank of the p-by-i dimension matrix of T.
Then

    codim in L_E of L_E(T)  = a−c,
    codim in L_E of L_E(DA) = b−c.                                (2)

Thus a universal inclusion L_E(T) ⊆ L_E(DA) would suffice for PIC,
by taking counterpart pairs. When C_A is nonsingular, L_E(T)=L_E
and the inclusion would have to be equality.

## Evaluation on the core

We prove the first formula in (2) using only the exact preenvelope.
The following cyclic relation follows by the rectangular matrix trace
identity. For u:M→N and f:E N→M,

    χ(N,u f) = χ(M,f E(u)).

In particular every character at X is also a character at E X, since
χ(X,g)=χ(E X,E(g)) for g:E X→X. Thus we can restrict to V.

For Y in V, H Y is in add T. Hence η_Y splits, since T is projective
in V. For any endomorphism q of Y choose f:E Y→Y with f η_Y=q.
Modulo L_E(T) this defines a linear function θ_Y(q) independent of f.
Indeed a difference factors through H Y, so cyclicity puts its
character in L_E(T).

For an exact sequence Y₁→Y→Y₂ in V and a compatible endomorphism q
with end terms q₁,q₂, one has

    θ_Y(q)=θ_(Y₁)(q₁)+θ_(Y₂)(q₂).

Choose a lift f₁ on E Y₁. Prescribe f on E Y₁ + η_Y(Y) by f₁
followed by inclusion and by q respectively. These prescriptions
agree on η_(Y₁)(Y₁), the intersection by exactness of H. The quotient
of E Y by this sum is H Y₂ in add T, so the map extends to E Y by
orthogonality to Y. The induced map on E Y₂ is a lift of q₂.
Taking traces on the invariant subspace and quotient proves the formula.

By naturality the sequence Y→E Y→H Y gives θ_Y(q)=θ_(E Y)(E q),
since H Y lies in add T. A nilpotent q on Y therefore has θ_Y(q)=0.
Indeed apply E to the filtration of Y by the kernels of powers of q
in the **ambient** category. This gives a filtration in V on which
E q acts by zero on the factors. No closure of V under these kernels
is required. Generalized eigenspaces and the same additivity show
that the classes θ_Y(1) span the quotient. For these classes a
composition series of Y in mod A gives

    θ_Y(1) = θ_(E Y)(1) = Σ_j [Y:S_j] θ_(E S_j)(1).

The map from dimension vectors of V onto L_E/L_E(T) thus kills the
span of the dimension vectors of T, proving the bound a−c.
For the reverse bound evaluate the characters at η_A(e_j) for the
primitive idempotents e_j. For lifts of identity this gives the
dimension vector of Y. For a character at T the evaluation is the
trace of an A-endomorphism on each e_j T, a linear combination of
the dimension vectors of the T-summands by generalized eigenspaces.
This proves the first formula.

## The corresponding preenvelope on right B-modules

Use the [counterpart pair](2026-10-08-195746-good-wakamatsu-equivalences.md)
(Y,Z) with Y=Hom_A(T,V) and Z=DT⊗_A C. Here Y is a category.
Write U=Hom_A(T,E(A)) as in the
[bimodule trace formula](2026-12-12-065537-trace-pairing-of-bimodules.md),
so E=T U and W=U T is left B-projective. Products denote balanced
tensors. The functor U takes all modules to Y and takes C to
projectives. We show that tensoring on the right by W gives an exact
special preenvelope for (DZ,DY) over B^op, with core T as a right
B-module.

Indeed μ:B→W is Hom_A(T,η_T) under the evaluation identifications.
It is a split injection on left B-modules since η_T splits over A.
Write K for its cokernel. The dual assertion on left B-modules is
that

    0 → Hom_B(K,L) → Hom_B(W,L) → L → 0

is a special Y-precover for all L. These functors are exact by left
projectivity. The middle term is Hom_A(T,U^R L) for the right adjoint
U^R, which takes all modules to V as proved in the
[adjunction argument](2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md).

For N=Hom_A(T,V₀) in Y, identify T N with V₀. Then W N identifies
with Hom_A(T,E V₀), and μ N is Hom_A(T,η_(V₀)). This follows by
applying naturality of η to maps T→V₀. Thus K N is the projective
Hom_A(T,H V₀). Moreover Tor₁^B(K,N)=0 by injectivity of μ N and
vanishing of Tor₁^B(W,N). The latter follows from right A-projectivity
of U and Tor₁^B(T,N)=0, dual to Ext¹_B(N,DT)=0. All higher Tor vanish
by syzygy closure of Y. Tensoring a projective resolution of N with K
therefore gives a projective resolution of K N. Adjunction now gives
Ext¹_B(N,Hom_B(K,L))=0, proving the claim.

## Rotation of the two tensor factors

For any endobimodule E the functions used above vanish on [A,E].
Hence they may be viewed on its vector-space quotient by commutators.
Rotation t⊗u ↦ u⊗t gives an isomorphism of these quotients for T U
and U T, with inverse the opposite rotation, since balancing on one
side is precisely the commutator relation after rotation.

Under this identification L_E=L_W, using left modules on both sides.
For f:T U M→M take U f:W(U M)→U M. The traces at t⊗u and u⊗t
are equal by rotating the two linear maps

    M → U M,   m ↦ u⊗m,        U M → M,   z ↦ f(t⊗z).

The converse uses T in the same way. Also L_W for right modules
equals L_W for left modules, with the test object exchanged by D.
Indeed a right action map M⊗_B W→M transposes to W⊗_B DM→DM,
by the pairing (w,λ,m) ↦ λ(f(m⊗w)), and ordinary traces are unchanged.

In particular evaluation on the right B-module T is evaluation on
the left module DT. It corresponds **exactly** to L_E(DA). In fact
DT belongs to Y and T⊗_B DT≅DA by the balanced property. Both DT
and W(DT) lie in Y, on which T⊗_B− is fully faithful into V.
Thus all maps E(DA)→DA come from maps W(DT)→DT, and conversely,
with equal characters by rotation.

Apply the first formula of (2) to the right B preenvelope. Its
ambient dimension rank for DY is b and the core dimension matrix
is the transpose of the original one. This gives the second formula.

Finally use the notation P,J,R,S of the
[Cartan kernel sequences](2026-10-21-013939-cartan-kernel-sequences.md)
with dual integral bases. Then a=rank P, b=rank R, and ker R identifies
with ker(Pᵗ) in the rank r=(p+i)/2 lattice. Consequently b−a=i−r,
proving (1). If C_A is nonsingular, both P and J have rank p.
The kernel sequences then give rank S=r, so c=rank(PᵗS)=p=a.

## Canonical implications

Only two finite trace spaces need to be compared. Their dimension
difference equals the defect up to the factor two, independently of
the choice of E. The proof determines the quotients, without proving
their equality in general.
