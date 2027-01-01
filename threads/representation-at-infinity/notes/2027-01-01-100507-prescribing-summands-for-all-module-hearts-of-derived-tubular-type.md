# Prescribing summands for all module hearts of derived tubular type

Date: 2027-01-01T10:05:07+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

**Theorem.** Let A be a finite-dimensional algebra over
an algebraically closed field k, derived equivalent to
coherent sheaves on a tubular weighted projective line.
Every finite list of right A-modules is contained in
add G for a generator-cogenerator G with

    gl.dim End_A(G) ≤ 3.                                          (1)

In particular rep.dim A⊗ₖ k[x]/(x³)≤4 by the
[cubic-variable theorem](../../corner-global-dimension/notes/2027-01-01-084605-prescribing-summands-at-representation-dimension-three-and-adjoining-a-cubic-variable.md).
Together with the
[Euclidean result](2027-01-01-091953-endomorphism-finitistic-bounds-and-completions-over-derived-euclidean-and-tubular-algebras.md)
this gives the same conclusion throughout the tame
weighted projective line cases.

The case where the regular object is a tilting sheaf
up to autoequivalence is the
[tilting sheaf theorem](2027-01-01-100328-prescribing-all-summands-at-representation-dimension-three-for-tubular-algebras.md).
Here we handle all remaining tilting complexes. The
proof uses two finite subcategories, one closed under
subobjects and one closed under quotients.

## Two finite subcategories

Let A be any finite-dimensional algebra. Suppose L,R
are finite modules such that

* add L is closed under submodules and add R under quotients,
* Hom(R,L)=0 and Extⁱ(L,R)=0 for all i>0.

Then

    gl.dim End_A(L⊕R) ≤ 3.                                        (2)

Indeed put B=End L, C=End R. For a right C-module X,
take a projective presentation corresponding to a map
R₁→R₀ in add R. The trace R₂ from R in its kernel belongs
to add R since it is a quotient of a finite sum of R.
Thus applying Hom(R,−) to

    K_X = [ R₂ → R₁ → R₀ ]              (degrees −2 through 0)

gives a projective resolution. In mod A this complex
has cohomology in [−1,0] since the first map is monic.
Dually a left B-module Y has a projective resolution
obtained by applying Hom(−,L) to

    J_Y = [ L₀ → L₁ → L₂ ]              (degrees 0 through 2)

with cohomology in [0,1]. In the dual construction L₂
is the largest quotient of coker(L₀→L₁) cogenerated
by L, formed using a basis of maps into L. In particular
the diagonal algebras have global dimension at most two.

For the two-block triangular algebra Γ=End(L⊕R), the
only remaining Ext test is from a right simple X of C
to the vector-space dual DY of a left simple Y of B.
By the two-block formula in
[§2 of the tilting sheaf proof](2027-01-01-100328-prescribing-all-summands-at-representation-dimension-three-for-tubular-algebras.md)
the dual of this Ext in degree d is

    H^{1−d}( X ⊗ᴸ_C Hom_A(L,R) ⊗ᴸ_B Y ).

With the projective resolutions above the complex is
the total Hom complex Hom_A(J_Y,K_X), by evaluation on
summands. This computes RHom_A(J_Y,K_X) by Extⁱ(L,R)=0
for i>0. For instance the comparison to derived Hom is
an isomorphism on single terms, and hence on the two
bounded complexes by their term filtrations. Its
cohomology vanishes below −2 by the cohomology bounds
on J_Y and K_X and the standard t-structure. Thus the
test vanishes for d≥4, proving (2), also when one of the
two subcategories is zero.

## At most one limit

Write 𝒟=Dᵇ(coh 𝕏), let 𝒜⊂𝒟 be the image of mod A and
T the image of its regular module. Use the lifted slopes
and facts of [§1 of the tilting sheaf proof](2027-01-01-100328-prescribing-all-summands-at-representation-dimension-three-for-tubular-algebras.md).
In particular t(X[n])=n+h(μ(X)) on shifted indecomposable
sheaves, with h strictly increasing from 0 to 1 and
h(∞)=1. For indecomposables in 𝒟 we have

    Hom(X,Y) ≠ 0   ⇒   t(X) ≤ t(Y) ≤ t(X)+1.                       (3)

Let pᵢ=t(Tᵢ) for the indecomposable summands of T, and
a=min pᵢ, b=max pᵢ. They cannot all be equal modulo ℤ.
Otherwise a telescope would take all Tᵢ to shifts of
torsion sheaves, which cannot generate 𝒟, as their thick
closure still has only torsion cohomology. By the tilting
sheaf theorem we can now assume

    b−a ≥ 1.                                                      (4)

All lifted slopes of indecomposables in 𝒜 belong to the
compact interval [a,b+1]. Consider a limit s along a
sequence of pairwise nonisomorphic indecomposables in 𝒜.
The sequence of lifted slopes is allowed to be constant.
We have the following restriction for each i.

    Either pᵢ ∈ [s−1,s] or pᵢ ≡ s modulo ℤ.                      (5)

Indeed if pᵢ is outside that interval then Hom(Tᵢ,−)
vanishes on the tail of the sequence by (3). Hom from Tᵢ
in all other degrees vanishes by the heart condition.
The perpendicular finiteness assertion in §1 of the
previous proof gives (5), since Tᵢ is exceptional.
Some pᵢ thus belongs to (s−1,s), since the residues are
not all equal. In particular s is a lifted slope. In
fact (4) forces some pⱼ to be outside (s−1,s), giving
s≡pⱼ modulo ℤ.

There is at most one such limit. Suppose s<u were two.
They cannot be congruent modulo ℤ, since a pᵢ with
different residue would have to lie in both open unit
intervals. Write δ=u−s. Every pᵢ must lie in at least
one of the closed unit intervals by (5). Hence

    s−1 ≤ a ≤ s,           u−1 ≤ b ≤ u.

If a≥u−1, then b−a≤1, forcing a=u−1, b=u by (4).
But then b>s and b is not congruent to s, contradicting
(5). Thus a<u−1 and a≡u. Similarly b>s and b≡s.
It follows that b=s+floor δ, so δ>1. The intervals
are disjoint. The only possibilities for pᵢ are then

    a=u−ceil δ,             b=s+floor δ,

by the residue condition at the opposite limit.
These differ by more than one. The summands of T at
the two slopes are therefore mutually orthogonal in
all degrees by (3) and tilting. This would decompose
𝒟 as a product of two nonzero categories. To see why
this is impossible, every nonzero bundle maps to a
fixed simple at an ordinary point and every nonzero
torsion sheaf receives a map from some bundle, for
example by the canonical tilting bundle and the
vanishing of Ext¹ from bundles to torsion. Thus all
indecomposables, being shifted sheaves, lie in one
factor. This proves uniqueness.

## Finite closure at the limit

If there is no limit then 𝒜 has finite representation
type by compactness. Its additive generator gives (1)
by taking L to be that generator and R=0 in (2).

Otherwise send the unique limit to 1 by a telescope
and shift. This preserves (4) and unique convergence,
by the increasing homeomorphism of lifted slopes
commuting with translation by one. Thus every closed
bounded interval avoiding 1 contains only finitely
many indecomposables in 𝒜 up to isomorphism. By (5)
we now have

    T = V ⊕ ⨁ⱼ Eⱼ[j]

with V a nonzero bundle and Eⱼ torsion. At least one
Eⱼ for j≠−1 is nonzero by (4), since V has slopes in
(0,1). For any bundle X in 𝒜 we have Hom*(Eⱼ,X)=0 for
this j. Indeed maps Eⱼ[j]→X vanish by hereditariness
and torsion, and maps in the remaining degrees vanish
by the heart condition. Perpendicularity to a nonzero
indecomposable summand of Eⱼ bounds the ranks of all
such indecomposable X, as in the left-end argument
of [§4 of the tilting sheaf proof](2027-01-01-100328-prescribing-all-summands-at-representation-dimension-three-for-tubular-algebras.md).

Include all indecomposable projectives and injectives
with the prescribed list. Write W for the sum of the
indecomposables on the list with t≤1, and W₁ for the
part at 1. The category of submodules of finite sums
of W has finite representation type. Here is the
argument. A candidate indecomposable X has t(X)≤1
by (3). Only candidates with t arbitrarily near 1
need consideration. There, Hom(X,W)=Hom(X,W₁).
If X is a bundle, then dim Hom(X,W₁) is bounded by a
constant independent of X. In fact for each torsion
simple S one has

    dim Hom(X,S) ≤ rk(X) deg(S)

by the averaged Euler form and Ext¹(bundle,torsion)=0,
so use the rank bound and a composition series. At
t(X)=1 only the finitely many tubes occurring in W₁
are possible. Again the Hom dimension is bounded, here
by the total length of W₁, since Hom to a simple from
an indecomposable in a tube has dimension at most one.

For a submodule of a sum of W the evaluation using a
basis of Hom(X,W) is injective. Thus these candidates
have bounded A-length. At t=1 their tube lengths are
bounded as well, since degree is positive and integral
on torsion simples and is bounded in absolute value
on bounded A-length by additivity in K₀. At t<1 the
same degree bound rules out a sequence of bundles
tending to 1, which would require their ordinary slopes,
hence degrees, to go to infinity. This proves finite
representation type of the submodule category.

Take L to be its additive generator. Take R to be the
sum of all indecomposables in 𝒜 with t≥d, where d>1 is
chosen below the lifted slopes of all remaining labels
on the list, using any d>1 if there are none. This is
a finite sum, closed under quotients in the sense of
add R by (3). The strict slope separation implies both
Hom(R,L)=0 and Extⁱ(L,R)=0 for i>0 by (3), since the
Ext are computed in 𝒟. Thus G=L⊕R satisfies (1) by
(2) and contains all required summands. This completes
the proof.
