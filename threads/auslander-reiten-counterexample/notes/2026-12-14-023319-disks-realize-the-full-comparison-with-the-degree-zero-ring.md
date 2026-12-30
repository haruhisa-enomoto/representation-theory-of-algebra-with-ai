# Disks realize any finite nonpositive dg algebra with its degree-zero ring

Date: 2026-12-14T02:33:19+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

This simplifies and extends the [one-dimensional realization](2026-12-14-013300-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness.md), claim 127. Define the ordinary algebra directly as an algebra of chain maps of disks. The maps into and out of the disks then determine **both** compositions at the marked object. In particular the composite through the old vertex is allowed to be nonzero. It records d:C⁻¹→C⁰. The other composite need not span a square-zero ideal. These observations are what permit the general case.

## Result

Let C be a finite-dimensional associative unital dg algebra in cochain degrees [−t,0], t≥0, over a field k. Write S=C⁰, and assume H⁰C≠0. Assume given a finite-dimensional algebra Δ with a finite right module N such that

    RHom_Δ(N,Δ)=0,               k→RHom_Δ(N,N) is a quasi-isomorphism.       (1)

These data exist over every field by [claim 1](../CLAIMS.md). In characteristic zero one can use the two-circle input of claim 127. There is a finite-dimensional ordinary algebra Γ with a quotient Γ→S such that M=S as a right module satisfies

    pd_Γ M=∞,           Ext^{>0}_Γ(M,M⊕Γ)=0,

and as an **arrow of dg algebras**

    (RHom_Γ(M,M) → S_Γ(M)) ≃ (S ↪ C).                                      (2)

Here S_Γ(M) is endomorphisms of a bounded-above finite-projective resolution modulo finite-support diagonals, and ≃ means a zigzag of strictly commuting squares with unital quasi-isomorphisms vertically. In particular End_Γ M→stable End_Γ M is exactly S→H⁰C. Nothing is assumed about this quotient or the separability of its target. The module has dimension dim S. One may keep any decomposition of 1 in C⁰ by orthogonal idempotents and their associated summands.

## The disk algebra and a terminal column

All disk modules are right dg C-modules. Degree-r maps of right modules are graded C-linear with no sign on right multiplication. The differential is d(f)=d f−(−1)^r f d. Denote degree-zero closed maps by [X,Y] (actual chain maps, before taking homotopy).

Let W_j have free generators x_j,y_j of degrees ℓ_j=t−j and ℓ_j+1, with d x_j=y_j, d y_j=0. The map h(y_j)=x_j, h(x_j)=0 is a contraction. Take W=⊕_{j=0}^t W_j and A⁺=[W,W] with composition. Write e_j for the disk projections. A map W_i→W_j is determined by the image of x_i, an arbitrary

    x_j b + y_j c,           b∈C^{j−i},        c∈C^{j−i−1}.                (3)

The image of y_i is its differential. This is the two-summand description of the letter algebra in claim 127, with no rewriting of ∂-words needed.

Make A by killing all entries with target W₀ and image in y₀ C. These form a two-sided ideal. Precomposition preserves the image condition. A map out of W₀ can reach only W₀ or W₁, maps y₀ to y₀ C in the first case and to zero in the second by (3) and dC⁰=0. **No other entries are killed.**

The two modules of interest are

    F=[W,C]=S,                 G=[C,W],         G_j=e_jG≅C^{j−t−1}.          (4)

Indeed a map f:W→C sends x_t to f∈S and the other generators to zero. A map C→W_j sends 1 to an arbitrary cycle of degree zero, uniquely written d(x_j g) with g∈C^{j−t−1}. To see this use the contraction on the cycle and read the coefficient of y_j. In particular G₀=0. Thus the right A⁺-action on F and the left one on G factor through A. On F this gives a surjection π:A→S taking the b entry at (t,t) in (3). Write p∈F for f=1.

Let u_i:W_i→W_{i+1} take x_i to y_{i+1}. Then

    0→e₀A → e₁A → ⋯ → e_t A → F →0                                     (5)

with arrows u_i by left multiplication and final arrow p is a projective resolution. In each column i, postcomposition by u_j carries the x_j component in (3) isomorphically onto the y_{j+1} component and kills the y_j component. We removed the kernel at the start. The only x_t component at the end is S in column t.

The map c:G→A sending g to g p is injective since p is surjective on underlying graded modules and the entries of G have targets j>0. Its image I is a two-sided ideal, since p a=π(a)p, and its right action is through π. Thus I e_i=0 for i<t. Put B=A/I. The two composites in the ordinary category are

    g f = c(g) f in A,            f g = f · (d g_t) in S .                (6)

The first formula uses the right S action on G when multiplying by f. The second reads the x_t coefficient of d(x_t g_t). In particular π(I)=dC⁻¹. If dC⁻¹=0 we recover the square-zero ideal. In general neither F nor G need descend to B.

## Removing higher maps to the regular module

Set U=B⊗ₖ N and

    Γ = [ A     U    ],          M=(F,0)
        [ 0    B⊗ₖΔ  ]

as a right-module triple with zero structure map. Use the [two-corner calculation](2026-12-13-230542-the-cone-of-the-structure-map-tests-bounded-duals-in-a-triangular-algebra.md), which does not require left flatness of U. The calculation in claim 127 uses only (1), (5) and the fact that I is supported on the right in the terminal column. More explicitly the regular target has two rows. For the bottom row one gets

    RHom_{B⊗Δ}((F⊗ᴸ_A B)⊗N, B⊗Δ)[−1]=0,

since (5) gives a finite complex of B-projectives after tensoring and RHom_Δ(N,Δ)=0. For the top row the result is the fibre of

    RHom_A(F,A) → RHom_{B⊗Δ}((F⊗ᴸ_A B)⊗N,B⊗N) ≃ RHom_A(F,B).

This map is induced by the projection on the second argument, since each map on (5) induces its base change tensored with the identity of N. Thus the fibre is RHom_A(F,I), concentrated in degree zero with value I by (5). For target M one gets RHom_A(F,F)≃S, again by (5). In degree zero, a map M→Γ necessarily has image in the annihilator I of U in the old row, since the B-action on B⊗N is faithful. All such maps are f↦g f for g∈G. This identifies Mᵛ=Hom_Γ(M,Γ) with the left column (G,0), including the composition rules (6). The image of maps factoring through projectives is dC⁻¹ in S. Thus M is nonprojective and has infinite projective dimension by positive regular vanishing.

## Multiplication without any formula for moving a differential

Use the [contracting word argument](2026-12-14-013300-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness.md) §§3–4. It applies to any M with these two positive Ext vanishings. The two-block relative bar removes all words visiting the bottom block since both endpoints use the top and a word cannot return. The singular algebra receives the ordinary algebra S and is represented by Q with

    Q⁰=S,          Q^{−r−1} = F⊗ A^{⊗r}⊗ G,
    f h a₁ h ⋯ h a_r h g,       |h|=−1,       dh=1.

Deleting h multiplies adjacent maps, with alternating signs beginning with plus, including fg from (6) for r=0. For products concatenate using gf′ at a joint. For the comparison arrow, in the proof in claim 127 take endomorphisms at the marked object both before and after adjoining h. Truncating to cycles in degree zero and keeping lower degrees is a quasi-isomorphism of the two-object category before adjoining h. The length filtration gives the same comparison after adjoining h. Projection modulo finite support on the resolution side kills h-words and restricts to the usual singular projection. Hence the zigzag respects the source of the arrow. If desired, to keep idempotents strictly use a resolution that is a direct sum on the indicated summands, or a functorial bar resolution.

First use A⁺ in place of A. Evaluate strings as actual composites of maps of dg C-modules using h(y_j)=x_j, h(x_j)=0 on W. This defines a unital dg algebra map Q⁺→End_C(C)=C, identical on S, since all letters except h are chain maps and dh=1_W. It descends to Q. Indeed after splitting into matrix entries, a killed letter has target 0 and we would need at least t more internal letters to its left to reach the nonzero component of f. No entry raises the index by more than one. The resulting word has degree below −t. We have only asserted descent of the composites at C.

Modulo S as a subcomplex the domain is the bar for F⊗ᴸ_A G one step to the left (up to the usual overall sign of a shift). Compare (5) with the right bar of F. At step r send the idempotent generator to

    p ⊗ u_{t−1} ⊗ ⋯ ⊗ u_{t−r} ⊗ e_{t−r}.

With differential sign (−1)^r on the r-th map of (5), this is a chain map lifting the identity, since the first and intermediate products are zero and only the last face survives. After tensoring by G it remains a homotopy equivalence. On the resulting smaller complex the evaluation modulo S reads

    p h u_{t−1} h ⋯ h u_{t−r} h g  ↦  g     for g∈C^{−r−1}≅G_{t−r}.

Indeed the rightmost h takes d(x_{t−r} g) to x_{t−r}g and each h u_i simply raises the subscript by one. This is a degreewise isomorphism to C/S. Since evaluation is the identity on S, it is a quasi-isomorphism. This proves (2), with no hypothesis dC⁻¹=0.
