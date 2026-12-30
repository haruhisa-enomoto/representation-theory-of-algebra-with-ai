# Two Hochschild traces of approximation cokernels

Date: 2026-12-14T19:16:45+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over ℂ with a complete hereditary pair (C,V) over basic A, basic
core T and B=End_A(T)^op. Write D for vector-space duality. Choose
[exact special sequences](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)

    0 → Id → E → H → 0,         0 → G → F → Id → 0,

with E,G valued in V and F,H valued in C. On right modules the second
sequence dualizes to 0 → Id → E' → H' → 0 for (DV,DC), with E'=D F D
and H'=D G D. Use the same letters for the bimodules, with the original
A on both sides, so E'=D(F DA) and H'=D(G DA) as bimodules. Products
are over the intervening algebra. Put

    p=s(A),     i=s(B),     r=(p+i)/2,
    c=rank of the p-by-i matrix of dimension vectors of T.

For an endobimodule L write HH₀(A,L)=L/[A,L]. For H set

    δ(H)=dim HH₀(A,H) − tr₀(H),

where tr₀ uses the action on G₀ of left modules. Use right modules
for δ(H'). Then

    δ(H) + δ(H') = r − c.                                        (1)

Moreover with the [characters of E](2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md),

    dim HH₀(A,H) = dim L_E(T) − c.                              (2)

In fact precomposition with E → H identifies the dual of HH₀(A,H)
with the characters in L_E(T) vanishing on the image of A in E.
The same holds for the dual pair. Each δ is independent of the
choice of exact approximations.

By [normalization](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md)
it suffices for complex PIC to prove δ(H)≤0 for all pairs with
nonsingular ambient Cartan. In that case c=p and (1) gives (i−p)/2,
with both errors taken over algebras with nonsingular Cartan. No
smoothness hypothesis or graded algebra is required for (1) or (2).

## The two Hom spaces

Take dual bases of X=K₀(C) and Y=K₀(V) using the perfect Hom pairing.
Write P,J and R,S for the classes of projectives and injectives and
of the core in X,Y as in the [two presentations](2026-10-21-013939-cartan-kernel-sequences.md).
Thus

    C_A=JᵗP,    C_B=RᵗS,      dim x=Jᵗx,    dim y=Pᵗy.

Write h:ℤᵖ→X and g:ℤᵖ→Y for H and G on the simple basis. In particular

    tr₀(H)=tr(Jᵗh),          tr₀(H')=tr(Pᵗg).

We first have

    Ext^n_(Aᵉ)(H,G DA)=0      (n>0),
    b := dim Hom_(Aᵉ)(H,G DA) = tr(hᵗg C_Aᵗ).                   (3)

Indeed H' H is a projective A-bimodule. H' is left projective with
right restriction in DV, while H is right projective with left
restriction in C. Their positive Tor vanishes by orthogonality.
Testing the derived tensor product on the left with the right simple
D S_b and on the right with the left simple S_a gives

    (D S_b) ⊗_A^L H' ⊗_A^L H ⊗_A^L S_a ≅ D(G S_b) ⊗_A^L H S_a.

This is concentrated in degree zero by the same orthogonality. These
are the simple tests for projectivity over Aᵉ, since external products
exhaust the simples. Thus the multiplicity of A e_b ⊗ₖ e_a A in H' H
is dim Hom_A(H S_a,G S_b)=(hᵗg)_(a,b). For a projective bimodule
resolution Q of H, H' Q resolves H' H by projective bimodules, using
left projectivity of H'. Termwise Hom_(Aᵉ)(Q,D H') is dual to the
commutator quotient of H' Q by tensor adjunction. The quotient of
A e_b ⊗ₖ e_a A is e_a A e_b. This proves (3).

For the other space write

    E=T U,     E'=U' DT,

using the [preenvelope factorizations](2026-12-12-065537-trace-pairing-of-bimodules.md)
for A and A^op. Here U is B–A and U' is A–B, both projective on
each side. On left modules U takes C to projective B-modules and U'
takes all modules to C. For the latter assertion, for V₀ in V,
Hom_A(U',V₀)=D((D V₀) U') is injective over B by the dual factorization.
Apply the adjunction on projective resolutions. Thus U U' is projective
as a B-bimodule by lifting the projective simple columns.

Let u:X→ℤⁱ be U with projective coordinates, v:ℤⁱ→X the classes of
U' on left B-simples. Then

    R u = 1 + h Jᵗ,             S vᵗ = 1 + g Pᵗ.                (4)

The first formula evaluates E on C. For the second, the multiplicity
of the j-th indecomposable injective in Hom_A(U',V₀) equals the
Hom dimension from U' of the j-th simple to V₀, hence the j-th
coordinate of vᵗ[V₀]. Equivalently these are the right projective
multiplicities in (D V₀) U', which are the T-multiplicities in
F V₀ by E'=U' DT. This proves (4).

Since F DA=D(U' DT)=Hom_(B^op)(U',T), tensor adjunction and
Hom_A(T,T)=B with its regular bimodule structure give

    Hom_(Aᵉ)(E,F DA) ≅ Hom_(Bᵉ)(U U',B).

The projective multiplicities of U U' are u v, with left generator in
the row and right generator in the column. Consequently

    d := dim Hom_(Aᵉ)(E,F DA)
       = tr((u v)ᵗ C_B) = tr((R u)ᵗ S vᵗ)
       = r + tr₀(H) + tr₀(H') + b,                              (5)

by (3), (4) and rank X=r.

## Characters and the square

The image of Hom_(Aᵉ)(E,F DA) in Hom_(Aᵉ)(E,DA) under the precover
is exactly L_E(T), identifying a bimodule map to DA with evaluation
at 1. To see one inclusion, lift U U' → B across multiplication
B ⊗ₖ B → B by projectivity. In the adjunction above this factors the
map from E through

    T ⊗_B Hom_(B^op)(U', B ⊗ₖ B) ≅ T ⊗ₖ D U'.

The arrow to F DA here is induced by multiplication and evaluation.
Any composite E → T ⊗ₖ N → DA is a character at T. Indeed the second
map gives a right A-linear map N → DT by evaluation at 1. Thus the
composite factors through T ⊗ₖ DT with the ordinary evaluation
map to DA. Maps E → T ⊗ₖ DT correspond to A-maps E T → T and the
contraction at 1 is exactly their character. Conversely, that evaluation
T ⊗ₖ DT → DA lifts to F DA. Under adjunction it suffices to lift the
identity along F T → T, since Hom_(A^op)(DT,F DA)≅F T by right
projectivity of F. Such a section exists by T in C.

Now abbreviate bimodule Hom by parentheses. The square

    (E,F DA)  →  (E,DA)
       ↓            ↓
    (A,F DA)  →  (A,DA)

has composite of rank c. Indeed restriction of the characters at T
along A → E takes traces of endomorphisms of T. All endomorphisms
lift since T → E T splits. Generalized eigenspaces give just the span
of the dimension vectors of its summands. In the upper left space the
kernels of the two arrows are (E,G DA) and (H,F DA), intersecting in
(H,G DA). Their sum is the kernel of the composite. In fact a map in
this last kernel restricts to A → G DA and that restriction extends
to E by (3). Subtract the extension followed by inclusion.

The two kernel dimensions are b+dim(A,G DA) and b+dim(H,DA), again
by (3). The extra terms are the two Hochschild dimensions, by ordinary
duality. Subtracting the intersection from the sum gives

    d − c = b + dim HH₀(A,H') + dim HH₀(A,H).

Together with (5) this proves (1). The same diagram shows that the
part of L_E(T) killing A is precisely (H,DA) precomposed with E → H,
proving (2). Independence follows by applying (1) with a fixed sequence
on the other side.

Finally if C_A is nonsingular then P and J have full column rank and
S is onto by the two presentations. Hence c=rank(Pᵗ S)=p as asserted.

## Canonical implications

An unequal pair forces a positive excess of the degree-zero Hochschild
dimension over the ordinary trace for at least one of these cokernel
functors on a nonsingular-Cartan base. The upper bound on that excess
is still open.
