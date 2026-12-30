# Two adjoints for a one-sided sequence give the symmetric construction over every field

Date: 2026-12-26T12:09:08+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The starting Kronecker point of [the one-arrow proof](../ONE-ARROW.md)
uses a unit of infinite order. **The same proof from its §3 onward
works over every field** using the existing one-sided sequence on
the projective line. There is no need to solve the reverse extension
calculation by modifying the relations, nor to bound how many
negative degrees might matter.

Here is the point. Taking a sequence and its dual in a tensor
product gives orthogonality in both directions. To use this one
needs two lifts of the successor, with different adjunction
properties. At each stage of forgetting a homotopy the two rules
in the [four-cone construction](2026-12-25-162711-four-evaluation-cones-give-the-successor-on-the-two-kronecker-blocks.md)
also work in the opposite category. We explain the resulting formula
on ordinary algebras. In particular the proof still uses the
projective-line input at the end of this note. Its construction
and verification are substantial. The new argument is the passage
from one ordering of the weights to a single ordinary module having
all the properties needed for the symmetric conclusion.

Use finite left modules over finite-dimensional algebras over k,
cochains, derived operations unless otherwise indicated, D for
k-duality, O for RHom and [−,−] for its graded cohomology. For
an algebra R put I_R(M,M)=O_R(M,R)⊗ᴸ_R M. All cited results of
the repository have status proved/agent.

## 1. The criterion

Take finite modules L_i over B for i≥0, with L₀ perfect and
one-dimensional at an idempotent. Use two derived tensor functors
F,G over B given by bounded finite bimodule complexes, having
a left adjoint Fᴸ and a right adjoint Gᴿ respectively. Assume

    [L₀,L_i]=0  for i>0,               F L_i ≃ G L_i ≃ L_{i+1},
    Fᴸ F L_i → L_i and L_i → Gᴿ G L_i invertible    for all i≥0.       (1)

The last maps are counit and unit. Assume moreover that the dual
L₀ over the opposite algebra is perfect, and D G D on the opposite
category is given by a bounded finite bimodule complex with left
adjoint D Gᴿ D. These additional finiteness conditions are automatic
on our split directed algebras, by their finite bimodule resolutions.

**Conclusion.** From these data one obtains an ordinary algebra R and
an ordinary module M with a line at an idempotent and

    [M,M]=k in degrees 0 and 1 only,    [M,R] bounded,    I_R(M,M)=0.   (2)

In particular the construction of [one cone](2026-12-26-110646-deleting-both-ends-moves-the-reduced-self-extensions.md)
gives an exceptional bounded object of bounded regular dual whose
singular endomorphism space is k in degrees 0 and −1 only. A high
syzygy induces a nonprojective self-orthogonal module over the
symmetric trivial extension. Alternatively (2) also supplies both
inputs for [a construction with just the singular identity](2026-12-26-114637-lifting-complexes-of-class-zero-and-the-role-of-an-even-cycle-in-auslander-reiten.md#5-applying-a-single-ordinary-operation).

To see why both lifts occur, set

    C=B⊗Bᵒᵖ,       X_i=L_i⊠D L_i,          T=F⊠(D G D).

Then X=X₀ is perfect, with a line, and T X_i≃X_{i+1}.
The external product of the specified left adjoints gives the
return on X_i. More precisely the comparison

    T : [X_i,C] → [X_{i+1},T C]                                        (3)

is invertible, by the two adjunction maps in (1) and the product
formula for Hom. This formula follows by tensoring projective
resolutions over the field with bounded targets. We also have

    [X_i,X]=[X,X_i]=0    for i>0,

since each contains the test [L₀,L_i] in one factor. These statements
do not assume [L_i,L₀]=0 or calculate [L₀,L₀]. Only the initial module
has to be perfect for the next step.

## 2. An ordinary algebra retaining the zero tensor

Choose a bounded finite bimodule complex W giving T. Shift it to
degrees [0,w], then put J=W[d] with d>w, and form the dg algebra
S=C⋉J with square-zero ideal. The new iterates Y_i=(J⊗ᴸ_C−)ⁱX
are shifts of X_i, so (3) and both vanishings hold with these
shifts. Write a bar for inflation to S.

Use the ordinary algebra A whose modules are complexes of C-modules
in degrees −d through 0 with one chain map

    J⊗_C V → V

using ordinary tensor. The composite on two copies of J must be
zero. We may and do take d>2w so it is automatically zero for
degree reasons. This describes finite modules over an ordinary
finite-dimensional algebra by repeating the graded actions at the
layers and adjoining the differential, as in
[the line construction, §§1–2](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md).
Let H be X in degree −d with zero extra map.

We give the zero-tensor assertion since a finite negative bound
alone would not justify the symmetric conclusion. First over S,

    [bar X,bar X]=[X,X],         Res O_S(bar X,S) ≃ O_C(X,J),
    I_S(bar X,bar X)=0.                                                  (4)

Here Res takes right C-complexes. Recall the
[regular-dual argument](2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md#1-what-to-ask-of-the-orbit).
The triangles

    bar Y_{i+1} → S⊗ᴸ_C Y_i → bar Y_i →

tested into bar X have no middle maps for i>0. Dimension shifting
gives the self calculation since the Y_i have nonpositive upper
bound. For maps into S project to J after restriction, writing c_i
for this projection on the test out of bar Y_i. The map from the
middle test to the left test followed by c_{i+1} is

    O_C(Y_i,C) ⊕ O_C(Y_i,J) → O_C(Y_{i+1},J)

by tensor with J on the first and zero on the second. Its first
component is invertible by (3). In degrees below −d all c_i are
injective on cohomology by the common bound. If they are injective
in degree j−1, the map from middle to left is onto in that degree.
Thus the right-hand test injects into the middle one in degree j
and its image has zero first component. This proves injectivity
of c_i in all degrees by induction. It also shows that the entire
second summand is the image, since c_{i+1} is injective.
This proves the dual statement in (4), including the right C-action.

Since X is perfect, tensoring its regular S-dual with the middle
induction at Y_i now gives O_C(X,Y_{i+1})=0. Iterating the triangles
identifies I_S with O_S(bar X,S)⊗ᴸ_S bar Y_j[j] for all j.
Its upper bound tends to −∞, by the common bound on Y_j and
connectivity of S (resolve downwards by free cells). This proves (4).

Let U be the totalization of the left regular A-module, with its
commuting right A-action. For a finite A-module V totalization
is U⊗ᴸ_A V, since U is a bounded complex of right layer projectives.
As a left S-module U is perfect. Indeed its column at the top is
S and all lower columns are acyclic. The
[comparison out of the bottom](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#2-maps-out-of-the-bottom)
gives

    O_A(H,V) ≃ O_S(bar X[d], U⊗ᴸ_A V).

Recall that in degree zero this is just maps from X to bottom cycles.
It extends by resolving the target by injectives. Coinduced
injectives away from the bottom totalize to acyclic modules, and the
bottom coinduction from the dual regular C-module gives DS[d].
These assertions follow by dualizing the column calculation on
the opposite line. Both sides have zero negative cohomology by
the degree bounds. The comparison is the derived tensor map on
morphisms, so for V=A it is a quasi-isomorphism of right A-complexes.

It follows that [H,H]=[X,X] and [H,A] is bounded. Moreover

    I_A(H,H) ≃ O_S(bar X[d],U) ⊗ᴸ_A H
             ≃ O_S(bar X[d],S) ⊗ᴸ_S U ⊗ᴸ_A H
             ≃ I_S(bar X,bar X)=0.

The middle evaluation is valid since U is perfect on the left,
by the thick closure of S, and is natural for the right A-action.
H retains the line of X.

## 3. Supplying exactly one first extension

For clarity, apply [the two parallel arrows](2026-12-25-194938-two-arrows-give-the-same-first-extension-for-any-bounded-self-ext.md#1-the-two-arrows)
with two copies of H. On A⊗A put N=H⊠H. For the second arrow
take the space at the chosen idempotent in the second position,
move the first action to the second, and tensor in H at the first.
Call this exact functor R₂. We have R₂(N)=N. Take the algebra R
of diagrams

    V→V',        R₂(V)→V'

and M with N at both ends and both maps the identity.

Let E=[H,H] and ε be evaluation on the line. The usual two-term
presentation by induction from the vertices computes [M,M] using

    E^{⊗2} ⊕ E^{⊗2} → E^{⊗2} ⊕ E^{⊗2},
    (b,c) ↦ (b−c, φ b−c),        φ(u⊗v)=ε(v)1⊗u.

The square of φ projects onto the identity. Thus 1−φ has just one
kernel and one cokernel, both scalar in degree zero, proving the
self part of (2) by the long exact sequence. The presentation
uses only N at the input and two copies of N in the relations.
Regular tests reduce to N against A⊗A or R₂(A⊗A), bounded since the
latter is a sum of H⊠A. In the corresponding calculation for I,
the two diagonal terms and the first arrow use I_A(H,H) in each
position. The second arrow uses it in one, and O_A(H,H) in the
other. Hence every test is zero, proving (2) by the triangles.
The chosen pair of idempotents at the source gives the line.

## 4. The two lifts over every field

Use the [diagram of powers of z](2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md#1-the-diagram)
with its [ordinary algebra B on six vertices](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#4-the-input-over-every-field-consists-of-ordinary-modules).
This is a split directed algebra of global dimension at most two.
The modules L_i have a scalar line at each of the two central
vertices. Their other two blocks are the Kronecker preinjective
and preprojective of dimensions (i+1,i) and (i,i+1). The two
sections of the graph are Xⁱ and Yⁱ in homogeneous coordinates.
The [ordinary presentation by binary forms](2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md)
specifies all remaining actions.

The input uses [one direction of the comparison](2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md#3-why-introduce-a-third-point).
At the pair 0,i with i>0, after eliminating the graph and its
cotangent relation, the map of polynomials from degrees ≤i, ≤i−1
and two scalars into degrees ≤2i+1 is

    (C,V,g,h) ↦ (1−z)(C(z²)−(1+zⁱ)C(z)−z^{i+1}V(z)) + g−zⁱh.

Inside the parentheses V fills the degrees i+1,…,2i, and zʲ in C
for 1≤j≤i has pivot −1 at j after ignoring higher degrees. The image
therefore consists of all polynomials vanishing at zero before
multiplication by 1−z. Evaluation at 0 and 1 on the two extra
columns gives (g,g−h), so the final map is onto. The remaining
kernel is exactly the one root change of basis, detected by the
difference 1−zⁱ. This is [L₀,L_i]=0. The reverse groups are nonzero.

Here are the new choices to make in the construction of the successor.
The [ten steps on the two endpoint fibres](2026-12-25-162711-four-evaluation-cones-give-the-successor-on-the-two-kronecker-blocks.md#3-the-four-cones)
factor insertion of X and Y into an equivalence followed by ten
forgetful operations. Each operation forgets a chosen nullhomotopy
of a natural map C₀→D₀ between functors represented by finite
projective complexes S₀,T₀. At the marks, in each row one indicated
functor vanishes. This follows from the two evaluations at the
**positive** weight. At zero the two nonzero graph coefficients
are p₀=q₁=1 and q₀=0. At infinity p₁=1, q₀=−1, q₁=0, and the
covector is zero. All three root arrows are one.

Let U₀ forget the homotopy and V₀ be the cone rule of
[§1 of the same proof](2026-12-25-162711-four-evaluation-cones-give-the-successor-on-the-two-kronecker-blocks.md#1-forgetting-a-nullhomotopy).
Namely use the homotopy to evaluate
cone(T₀→S₀)⊗ₖC₀(Y)→U₀Y and take its cofiber. Use this table
in the order of forgetting.

    vanishes on the marks          for G            for F
    D₀                             U₀               dual cone rule
    C₀                             V₀               U₀

The G column is exactly the right-adjoint construction in that proof.
For F apply that proof to the **opposite** free homotopy extension
and dualize back. Indeed the additional operator on a dual object
is a nullhomotopy from D D₀(Y) to D C₀(Y), by transposing with the
cochain signs. The representing complexes on the opposite side are
the projective duals of T₀,S₀ in that order. For a finite projective
complex S₀ this follows from
D O(S₀,Y) ≃ O_{op}(Hom(S₀,regular),D Y).
Reversing the order of the vertices leaves the extension directed,
and the free differential is the transposed defining map. Thus the
two hypotheses of the cone rule are interchanged. Duality turns the
returning unit into the returning counit. Each replacement still
agrees with the forgetful operation on every indicated mark, so
the comparisons compose. This gives (1) on the same sequence.
In particular we are not claiming that one chosen functor works
for both adjoints.

All these operations have finite kernels on the ordinary model,
by the [generator construction](2026-12-25-162711-four-evaluation-cones-give-the-successor-on-the-two-kronecker-blocks.md#4-the-successor-and-the-ordinary-algebra).
Duality on the finite directed models and finite cones preserve
this property. Equivalently use induced finite projective cells
for the two opposite algebras and evaluate a tensor operation
on their regular generator, retaining the other action. This
completes the application of (1) over every field. We make no
claim here about the smallest growth rate, or about a particular
integral model.
