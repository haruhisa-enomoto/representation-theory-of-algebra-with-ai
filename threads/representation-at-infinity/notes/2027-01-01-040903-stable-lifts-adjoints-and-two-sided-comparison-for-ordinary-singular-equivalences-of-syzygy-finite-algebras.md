# Stable lifts, adjoints and two-sided comparison for ordinary singular equivalences of syzygy-finite algebras

Date: 2027-01-01T04:09:03+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Over any field k let A be finite-dimensional and syzygy-finite.
This means that for some b≥0 all b-th syzygies of finite right
modules lie in add G for one finite module G. Write C_A for
the stable category of finite right modules modulo projectives,
T_A for their ordinary singularity category and q_A:C_A→T_A.
Use analogous notation for B and for opposite algebras.
Write |−|₀ for dimension after deletion of projective summands.

**Theorem.** For every k-linear triangle functor F:T_A→T_B there
is an additive k-linear H:C_A→C_B preserving weak kernels with

    H Ω_A ≅ Ω_B H,          q_B H ≅ [−a] F q_A                          (1)

for some a≥0, compatibly with the loop comparisons. It has
a left adjoint L and there is an opposite-side functor

    K = Tr_A L Tr_{Bᵒᵖ} : C_{Bᵒᵖ} → C_{Aᵒᵖ}

also commuting with syzygy and preserving weak kernels. Here
Tr denotes stable transpose from the right modules for the
indicated algebra to its left modules. All three functors have
a linear size bound in |−|₀. For finite right A-modules M,
finite left B-modules X and j≥1 we have natural isomorphisms

    Tor_j^A(M,K X) ≅ Tor_j^B(H M,X).                                  (2)

If F is an equivalence, a quasi-inverse admits corresponding
functors H',L',K' so that for a single l≥0

    H'H ≅ Ω_A^l,      HH' ≅ Ω_B^l,
    KK' ≅ Ω_{Aᵒᵖ}^l,  K'K ≅ Ω_{Bᵒᵖ}^l.                               (3)

Consequently the opposite ordinary singularity categories
are equivalent as **additive categories with shift**, and
on both sides there are uniform comparisons for all syzygy
sizes in both directions. The rank arrays of maps on T_A
coming from finite left modules are matched under F.

Weak kernels require exactness of stable Hom from every object
at the middle of a pair of arrows. The assertions as stated
do not require the lifts in (1) to preserve the entire left
triangle with its specified connecting morphism. In particular
the conclusion about the opposite singularity categories here
is additive with shift. Compare the
[stronger conclusions under Hom-finiteness](2026-12-24-065540-when-an-ordinary-singular-equivalence-gives-an-equivalence-on-the-opposite-side.md).
The new ingredient for (1)–(2) is the uniform weak kernel
argument of the
[ordinary invariance theorem](2027-01-01-040400-ordinary-singular-equivalence-preserves-finite-syzygy-type.md).

## 2. The stable lift

Take G to be a sum of representatives of the indecomposable
summand types of b-th syzygies, adding A. Then C=add G in
the stable category is closed under syzygies. We use the
notation and results of §§2–5 of the ordinary invariance
theorem. In particular those sections apply to any F as
in §1, with no fullness or generation condition.

Choose a sufficiently high stage n and on C an additive
lift H₀ to C_B of [−n] F q_A, using the finite list of
indecomposables and the multiplication table. After increasing
n we have a natural isomorphism H₀ Ω_A≅Ω_B H₀ on C giving
the designated loop comparison in T_B. Indeed choose the
maps for the indecomposables, their inverses and the
naturality equations for bases between them. All lift at
a common stage by the stable Hom colimit. Use the ordinary
convention that Ω commutes with itself as a triangle
operation via −1, so increasing n by r uses the extra sign
(−1)^r on the chosen comparison, as in
[the stable lifting theorem, §2](2026-12-24-064406-lifting-enhanced-singular-functors-to-ordinary-stable-categories-over-every-field.md#2-stable-diagrams-and-passage-to-one-stage).

We can require simultaneously that for **all** arrows f:D→E
between objects in C, H₀ carries

    Ω_A^{b+1} K(f) → Ω_A^{b+1} D → Ω_A^{b+1} E

to a stable weak kernel pair, where K(f) here denotes the
kernel after adjoining the cover of E. Indeed this is §5
of the ordinary invariance theorem, taking both fixed
modules there equal to G. For summands of sums extend the
arrow by zero on complements and then take the corresponding
direct summand of the weak kernel pair, using the ordinary
block form of the kernel after adding covers.

Set r=2b+1 and H=H₀ Ω_A^r. For any stable arrow g take
f=Ω_A^b g. The kernel description in §2 of the ordinary
invariance theorem identifies Ω_A^b K(g)→Ω_A^b dom(g)
with a stable kernel projection for f, up to isomorphism.
More precisely the short exact sequence defining K(g)
remains such a sequence with the corresponding syzygy
terms up to projectives, by horseshoe. For a surjection
the stable kernel projection agrees with that obtained
after adjoining a cover. Hence H takes every canonical weak
kernel pair to a weak kernel pair. This implies preservation
of arbitrary weak kernels since the canonical one factors
through any other one and the composite with the next
arrow is zero.

We get (1) with a=n+r by composing the loop comparisons,
including the sign on Ω^r. The size bound follows since
syzygies have linear one-step bounds and H₀ has a fixed
finite list of images on indecomposables.

## 3. Left adjoint without extra shifts

We use the elementary adjunction Σ_A⊣Ω_A on stable categories,
where Σ_A=Tr_{Aᵒᵖ} Ω_{Aᵒᵖ} Tr_A. For the formulas see
[the opposite functor proof, §1](2026-12-24-065404-passing-a-left-triangle-functor-to-the-other-side-of-the-algebra.md#1-right-triangles-and-transpose),
applied to the other hand. In particular

    Hom_under(Y,Ω_A^r M) ≅ Hom_under(Σ_A^r Y,M).

For a finite right B-module U consider the functor

    E_U(M) = Hom_under(U,H M)

on C_A. On C the functor Hom_under(U,H₀−) has a presentation
by two representables with representing objects D₁,D₀∈C
and |D_i|₀≤c|U|₀. Indeed evaluate at G to get a module
over the fixed finite endomorphism algebra. Its dimension
is bounded by |U|₀ |H₀G|₀. Use generators and relations
from a free presentation, where the number of relations
is bounded by the dimension of the first free module.
If C is zero use the zero presentation. Precompose with
Ω_A^r and use the adjunction. We obtain a presentation

    Hom_under(Y₁,−) → Hom_under(Y₀,−) → E_U → 0,       Y_i=Σ_A^r D_i.   (4)

Both Y_i have the same kind of size bound since transposes
and syzygies do, by finite projective presentations.

Write f:Y₀→Y₁ for the first arrow under Yoneda and let
x∈E_U(Y₀) generate the presentation. Put v:Z→Y₀ equal to
a canonical stable weak kernel of f. Then E_U(v) maps
onto the kernel of E_U(f) by §2. Choose y∈E_U(Z) mapping
to x. The map of representables given by v factors through
E_U since fv=0 stably. Its composite with the map back
given by y is the identity on E_U since x generates.
Stable idempotents split, so E_U is represented by a
stable summand L U of Z, with |L U|₀≤c'|U|₀ by the kernel
construction. Yoneda gives L on maps and the adjunction.

This uses the direct summand argument of
[the adjoint theorem, §4](2026-12-24-065248-a-left-adjoint-after-a-bounded-number-of-syzygies.md#4-a-representing-object).
Finite syzygy type gives (4) immediately for our H, so no
further shifts are needed for L.

## 4. Dualizing the adjunction and composing

The comparison H Ω_A≅Ω_B H gives L Σ_B≅Σ_A L by composing
left adjoints. Also L preserves weak cokernels, since
testing a pair after L by stable Hom into M tests the
original pair by stable Hom into H M. Thus transposing
gives K commuting with syzygy and preserving weak kernels.
Its size bound follows from the bounds on L and transposes.
For j=1, (2) follows from

    Tor₁^A(M,K X) ≅ Hom_under(Tr_{Aᵒᵖ} K X,M)
                   ≅ Hom_under(Tr_{Bᵒᵖ} X,H M)
                   ≅ Tor₁^B(H M,X).

The first and last identifications follow by dualizing a
projective presentation and dividing out maps through
projectives as in §4 of the adjoint theorem. Shift on M
to get (2) for all j≥1.

For an equivalence B is also syzygy-finite by the ordinary
invariance theorem. Use §2 for a quasi-inverse F', with
analogous notation H'=H'₀ Ω_B^{r'}, shift a'=n'+r'.
There is an isomorphism

    q_A H' H₀ ≅ q_A Ω_A^{a'+n}

on C, compatible with the loop comparisons by (1) and the
isomorphism F'F≅1 of triangle functors. As in §2 the
isomorphism, its inverse and the equations of naturality
and compatibility lift after applying one fixed Ω_A^s
to both sides, since C has only a finite list of
indecomposables. The extra sign (−1)^s occurs on both
loop comparisons. Precompose with Ω_A^r. Do the same
on the other side and take a common s. This yields

    Ω_A^s H'H ≅ Ω_A^{s+a+a'},        Ω_B^s HH' ≅ Ω_B^{s+a+a'}.

Replace H' by Ω_A^s H', commuting H with Ω_A^s in the
second equation. This commutation intertwines the loop
comparisons by iteration and naturality, as in
[the stable lifting theorem, §4](2026-12-24-064406-lifting-enhanced-singular-functors-to-ordinary-stable-categories-over-every-field.md#4-the-loop-comparison-and-inverse).
The replacement still satisfies §§2–3. This proves the
first pair in (3) with l=s+a+a'. Take left adjoints of
the isomorphisms in reverse order, then transpose, to
get the second pair, again with their loop comparisons.
This last operation uses only the functoriality of mates
of natural transformations, exactly as in §3 of the
opposite functor proof. By the stable Hom colimit a
functor commuting with syzygy gives an additive functor
with shift on the singularity categories. Equations (3)
give the equivalences after a shift.

## 5. Sizes and ranks

For example take W=Ω_{Aᵒᵖ} K X, an actual finite left
A-module independent up to isomorphism of the representative
chosen. Then in the equivalence case there is a fixed c with

    |Ω_A^i W| ≤ c |Ω_B^i X|,       |Ω_B^{i+l+2} X| ≤ c |Ω_A^i W|      (i≥0),

using left syzygies in this display. Indeed one more minimal
syzygy turns a stable isomorphism into an actual isomorphism.
Thus Ω_A^i W is Ω_{Aᵒᵖ} K(Ω_B^i X) up to isomorphism and
Ω_B^{i+l+2} X is Ω_{Bᵒᵖ} K'(Ω_A^i W) up to isomorphism.
Apply the linear bounds. The same proof applies in reverse
and for right modules. This is the argument of §5 of the
stable lifting theorem.

For every fixed map f of right A-modules, the ranks on
tensor homology after applying F and tensoring with X
on the left over B agree with the ranks on

    Tor_{i−a}^A(f,K X)

for all sufficiently large i uniformly in X, by (1) and
(2). The same conclusion holds on shifted maps and hence
arbitrary fixed singular maps by passage to a high syzygy.
Use bounded lifts and roofs to read ranks, as in
[the rank comparison](2026-12-24-065540-when-an-ordinary-singular-equivalence-gives-an-equivalence-on-the-opposite-side.md#3-pulling-back-every-array).
Uniformity follows since fixed perfect complexes contribute
zero on a common tail. This works already for a general F
as in §1. In the equivalence case apply the same argument
to F' for the reverse comparison. The restriction to
finite-pd modules is respected by (3).
