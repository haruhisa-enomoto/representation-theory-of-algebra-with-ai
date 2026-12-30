Date: 2026-09-19T20:36:57+09:00
Agent: Codex (GPT-6)
Status: proved/agent for the two dependency deletions and the coefficient reductions below; a uniform lifting proof omitting the one-sided local restrictions remains open

# Selected modules suffice, and only scalar cycles can obstruct lifting

Two arguments can be omitted from the multiplicative-basis proof. The
selected module lifts need not first be shown to exhaust the deformed
module category, and their prime-field models need no separate realization
theorem. We give the replacements, then isolate the part of the coefficient
problem which remains when only lifting modulo four is required.

Use right modules and left-to-right path composition. Let A be basic,
finite-dimensional and representation-finite over an algebraically closed
field k, let C be its categorical radical grading, and let A₀=kP be the
normalized opposite projective corner. The full setting and its initial
realization are in [the assembled proof](../SIMPLIFIED-PROOF.md).

## 1. Recover the algebra from the selected projectives

For a positive filtered deformation B of A₀, nonnegative Ext vanishing
lifts the fixed normalized modules M_i and their maps. Let E_B be the
finite full category on these selected lifts. The Hom-lifting argument,
before any completeness theorem, gives

```text
gr E_B=C.
```

At the projective labels choose the actual regular B-projectives. Their
opposite corner is B. Mesh normalization needs only a finite filtered
category with associated grading C. Consequently it gives a presentation
and residual coordinates for E_B directly.

In the indicator family the polynomial construction of these coordinates
also uses only the selected lifts. The independent fine characters still
give F_i(t)=a_i t_i with a_i≠0. At the binary point with the original
zero pattern, the same-support mesh isomorphism identifies E_B with the
original category E, preserving its labelled objects. Restricting to the
projective labels gives B≅A. The assertion that the selected lifts exhaust
mod B is unnecessary for this conclusion.

There is also a direct basis check. Every indicator is supported on
active zero pairs. Their factors are whole and nonidentity, hence
nonlocal: the whole local ray is the identity. Thus the family changes
no product with a local input. For every scalar fibre B:

* the corner rings e_xBe_x are the original local rings of A₀;
* their left and right actions on e_xBe_y are unchanged;
* the endpoint subbimodules and local-unit ray orbits are unchanged.

If I is any two-sided ideal of B, each e_xIe_y is a subbimodule of the
same uniserial endpoint bimodule, so it is a tail of the displayed ray
chain. The ray vectors therefore form a basis adapted to I. Each e_x
is primitive because its local ring is unchanged. At a binary point,
the displayed product coefficients are zero or one. This proves the
normed multiplicative ray-basis assertion, including all ordinary radical
powers, without knowing representation-finiteness of that fibre in advance.

These two observations delete the generator-cogenerator/global-dimension
argument from the basis proof. They do not refute the stronger completeness
theorem or change its proof in the
[earlier record](2026-09-19-171534-direct-grading-descent-and-deformation-density.md).
Initial realization of C remains necessary for the normalization and
Ext-vanishing arguments.

## 2. Obtain the prime-field modules by evaluation

Assume char k=2 and put F=F₂. Normalize the mesh coefficients to one
and let C_F be that presentation over F. Faithful scalar extension gives
`k⊗_F C_F=C`; in particular C_F is finite. Its opposite projective corner
is FP. Indeed every nonzero homogeneous projective Hom line has dimension
one, and every nonzero structure coefficient over F is one, with the
same zero pattern as after extension to k.

Define the required FP-modules by evaluation:

```text
M_i^F e_x=C_F(P_x,X_i).
```

Their scalar extensions are the normalized modules M_i. Evaluation
`C_F(X_i,X_j)→Hom_{FP}(M_i^F,M_j^F)` becomes an isomorphism over k and
therefore is an isomorphism over F. For the same reason, in every fine
weight and categorical degree,

```text
k⊗_F Extⁿ_{FP}(M_i^F,M_j^F)
    ≅ Extⁿ_{kP}(M_i,M_j).
```

One proves this by taking a graded projective resolution with finitely
generated terms, applying Hom, and extending scalars. Tensoring with a
field extension is exact. Hence all the nonnegative Ext groups needed
for the single Z/4 lift vanish by the known result over k.

The modulo-four argument requires this selected family, its Hom spaces,
the actual projectives and these Ext groups. It requires no classification
of all FP-modules and no realization of add C_F as a module category.
Thus a separate prime-field application of the realization theorem can
also be omitted.

## 3. The coefficient graph maps its cycles into H₁ of the centralizer

Return to any characteristic and fix a positive primitive fine character
χ. Put q_x equal to the local generator when it has character χ and
zero otherwise. The successor types L,R,B and their product masks are
as in Sections 7–8 of the assembly. Retain only the elementary endpoint
facts, the masks and the
[centralizer quotient](2026-09-19-175008-two-sided-successors-as-a-finite-type-quotient.md),
so that Q=Q_χ is a representation-finite ray category and W=W(Q) is free.
The active-zero-pair description is retained when the zero-product
equations are added in Section 5. The one-sided contour and proper-product
restrictions are not used in Sections 3–5.

Let C₀ be free on the supporting vertices of Q, and define

```text
∂:W→C₀,          ∂[b]=e_target(b)−e_source(b).
```

The nonzero-composition complex gives `ker ∂=H₁(Q;Z)`. Moreover im ∂
is free, so H₁ is a direct summand of W. Denote it by H below.

Use a vertex for every one-sided shiftable ray, with coordinates
c_r=d_r for L rays and c_r=−d_r for R rays. Its controlling vertex
κ(r) is the source for L and the target for R. The nonzero-product
equations give the following labelled edges; an edge v→w with label
λ means c_w−c_v=λ in W.

| Product | Edge | Label |
|---|---|---|
| rs=t, with r,t L | r→t | 0 |
| rs=t, with r B and s,t L | s→t | [r] |
| rs=t, with s,t R | s→t | 0 |
| rs=t, with r,t R and s B | r→t | −[s] |
| rs=t, with r L, s R and t B | s→r | [t] |

Call this graph Γ₀. Every edge v→w satisfies

```text
∂λ=e_{κ(v)}−e_{κ(w)}.
```

For example in the B,L row, r:x→y and the controlling vertices of
s,t are respectively y,x, giving exactly ∂[r]=e_y−e_x. The other rows
are immediate or dual. Signed labels around a closed walk therefore
sum to an element of H.

Let Λ₀⊂H be the subgroup generated by all these cycle labels. Eliminating
one-sided variables along a spanning forest gives the exact presentation

```text
G_χ ≅ (W/Λ₀) ⊕ Z^{c₀},
```

where c₀ is the number of components of Γ₀, including isolated vertices.
Thus any torsion relevant to partial lifting is confined to H/Λ₀.
The scalar boundary summand im ∂ and the graph-component parameters
cannot contribute such torsion.

In particular, **if H₁(Q;Z)=0, then W→G_χ is split injective with free
cokernel using only the masks and the centralizer construction**. No
one-sided local diagram is needed in that case.

## 4. A direct lift for coefficient data coming from vertices

Suppose a derivation D̄ of FP of character χ has B coefficients of the
form

```text
d̄_b=a_source(b)−a_target(b)        (a_x∈F).
```

The inner derivation determined by `u=Σ_x a_x q_x`, namely
`r↦ur−ru`, has exactly these B coefficients. Its L coefficient is
a_source(r) and its R coefficient is −a_target(r).

Subtract it from D̄. All B coefficients now vanish, so all edge labels
in Γ₀ evaluate to zero. The signed one-sided coefficients c_r are
constant on each connected component. Lift each constant arbitrarily
to S=Z/4, assign its value to L coefficients and its negative to R
coefficients, and give B rays coefficient zero. The product masks
show directly that these coefficients satisfy every nonzero-product
Leibniz equation over S. Finally add the inner derivation obtained by
lifting the a_x to S.

This constructs the required partial lift of D̄. Its zero-product
defect may be nonzero over S, as permitted and needed by the Bockstein
construction.

The hypothesis is equivalently that the B coefficient functional W→F
vanishes on H. A functional on im ∂ extends to C₀ because
`C₀/im ∂=H₀(Q;Z)` is free; changing signs gives the displayed vertex
values. Thus only the scalar-cycle part of the B data requires further
work.

## 5. The exact remaining condition for lifting modulo four

For an active zero pair r,s of types R,L, the equation for an actual
derivation is d_r+d_s=0, or c_s−c_r=0. Add the corresponding zero-labelled
edge r→s to Γ₀, obtaining Γ₁. Both ends have the same controlling
vertex, the middle object of the pair. The boundary formula therefore
still holds. Let Λ₁⊂H be the subgroup of all cycle labels of Γ₁;
it contains Λ₀.

A scalar tuple b̄:W→F extends to an actual derivation over F exactly
when it vanishes on Λ₁. This is the spanning-forest solution of the
entire labelled graph. A lift b:W→S extends to the nonzero-product
equations exactly when it vanishes on Λ₀; its component constants can
be chosen to lift any prescribed one-sided mod-two solution.

Define the subgroup

```text
H_even={h∈H:2h∈Λ₀}.
```

Then every actual F-derivation has a partial S-lift if and only if

```text
H_even ⊂ Λ₁+2H.                                           (5.1)
```

Indeed a functional on W/Λ₀ with values in F lifts to S exactly when
it kills the image of (W/Λ₀)[2] in (W/Λ₀)/2. This follows on the
cyclic summands of a finitely generated abelian group: a Z/2 summand
forces even images in S, whereas a Z/2^a summand with a≥2 permits odd
images. The two-torsion classes in W/Λ₀ have representatives w with
2w∈Λ₀. Applying ∂ shows w∈H, so they are precisely the images of
H_even. All functionals annihilating Λ₁ kill these representatives
exactly when `H_even⊂Λ₁+2W`. Since H is a direct summand of W, this
is equivalent to (5.1).

This makes the
[earlier modulo-four criterion](2026-09-19-175008-modulo-four-coverage-criterion-and-finite-test.md)
entirely a statement about scalar cycle labels. The direct crown proof
establishes the stronger Λ₀=0 using the retained one-sided restrictions.
A proof of (5.1) using fewer restrictions would suffice for the basis
theorem, but is not supplied here. Merely knowing W is free, or solving
the graph modulo two, does not establish (5.1): an even nonzero cycle
label can carry a constraint invisible modulo two.

## Canonical implications

The assembled proof now uses selected module lifts and projective corners,
with direct preservation of the endpoint actions in the indicator family.
It omits module completeness for positive deformations and prime-field
realization. The stronger previously established theorems remain valid
separate results.

The remaining lifting investigation has a direct solution when the B
data vanish on H₁(Q), and in particular when H₁(Q)=0. In general
the weaker universal target is exactly (5.1). This is a reduction and a
settled subcase, not a replacement for the current general crown proof.
The one-sided local restrictions therefore remain in the assembly. No
independent audit, new computation, data output or live-manuscript edit
is part of this checkpoint.
