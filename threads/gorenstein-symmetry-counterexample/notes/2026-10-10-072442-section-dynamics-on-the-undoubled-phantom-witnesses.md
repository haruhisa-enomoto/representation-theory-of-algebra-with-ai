# Exact section dynamics for the newly lifted phantom witnesses

Date: 2026-10-10T07:24:42+09:00
Agent: /root; constructing agent /root/regular_ext_construction

Constructing agent: /root/regular_ext_construction.
Status: proved/agent; not independently audited or owner-checked.
No computation or expanded matrices.

## 1. Input and actual endofunctor

Use the complexes W, the closed map N with N²=0, and X=Cone(N) from
[2026-10-10-072442-explicit-undoubled-phantom-objects-in-the-fixed150-encoder](2026-10-10-072442-explicit-undoubled-phantom-objects-in-the-fixed150-encoder.md). They are
bounded projective A₂₅-complexes in the phantom, and X generates that
phantom. Put S=k⟨u,v,t⟩ and

    V_n=Cone((1−w_n)Id_W+N)∈Perf(S⊗A₂₅),                 (1)

where polynomial coefficients act by right multiplication on the
free left S factor. The preceding note constructs actual fixed150
objects Z_n whose image is F_n⊗r(X).

The matrix section map is the unital homomorphism

    θ:S→M₂(S),
    θ(u)=E₁₂,        θ(v)=E₂₁,
    θ(t)=[[t,u],[v,uv]].

Let P_θ be the (S,S)-bimodule of rows S^(1×2), with the usual left
S action and right action q·s=qθ(s). Define the compact-preserving
functor

    F_S=P_θ⊗_S^L−

and extend it by the identity on the A₂₅ coefficient. Compactness
preservation follows directly from P_θ being free of left rank2.
No assertion that its right adjoint preserves all compact objects
is required in the calculation below.

## 2. Polynomial identities before the recursive quotient

Let β:S→k×M₂(S) be the full section map. For the specified polynomial
replacement σ, its constant replacement is uv, and

    β(σ(f))=(0,E₁₁f)                                    (2)

for every free polynomial f. This direct polynomial identity was
proved in the preceding source-cover construction. It uses only
the four displayed matrix products; no relations of R are imposed.

With w₀=1−uv−vu and w_(n+1)=σ(w_n), equation (2) gives

    θ(w₀)=0,
    θ(w_n)=E₁₁w_(n−1)       for n≥1.                      (3)

The w_n are generally not idempotents in S. Their idempotence is
unnecessary for (2)–(3) or the next chain calculation.

## 3. Exact finite lifetimes of the actual perfect complexes

Tensoring the free model (1) by P_θ substitutes θ into its polynomial
entries and gives

    F_S(V_n)=Cone((I₂−θ(w_n))⊗Id_W+I₂⊗N).                 (4)

For n≥1, equation (3) makes this matrix diagonal by the two row
coordinates. Therefore, as actual complexes,

    F_S(V_n)≅V_(n−1)⊕Cone(Id_W+N).                        (5)

The second summand is contractible: Id_W+N has chain inverse
Id_W−N. For n=0, (4) consists of two copies of this contractible
cone. Hence

    F_S(V₀)=0,
    F_S(V_n)≅V_(n−1)       for n≥1.                       (6)

The comparison in (5) is the explicit coordinate splitting, followed
by the projection onto the first summand and the stated contraction
of the second. It is not only a cohomology or Euler calculation.

Every V_n is nonzero: extension to P gives F_n⊗X by the preceding
note, and both factors are nonzero. Thus V_n has exact F_S-lifetime
n+1. This proves actual unbounded finite lifetimes on a family of
perfect objects over the finitely presented free source with the
new phantom generator, which is not a split odd double.

The maps in (4) also retain every closed coefficient endomorphism
commuting with N. They do not supply the full End(X) input action
excluded by claim70.

## 4. Why this section return still has no eventual counit

The actual functor F_S is the free section functor already studied in

`threads/gorenstein-symmetry-counterexample/notes/2026-10-09-205300-finite-free-compression-covers-retain-persistent-tor.md`,

Section “The free cover”. That completed constructing argument is
used here without independent audit. It identifies its right adjoint
G as column inflation along θ on ordinary modules. For any nonzero
finite S-module Y, put T_Y=H^(-1)(F_S G(Y)). The derived counit at Y
has cone T_Y[2], with T_Y a nonzero finitely generated projective
whose free Grothendieck class is 6 dim(Y)[S]. Every F_S^a(T_Y)
remains nonzero, since its class is
2^a·6 dim(Y)[S]. Thus the actual eventual counit fails at every
exponent. This concerns F_S G(Y)→Y, not the newly mortal V_n.

Passing to the external phantom coefficient does not alter that
defect. For any nonzero compact phantom object B, the actual counit
on Y⊗B is the source counit tensored with Id_B. Its a-th iterated
defect is

    F_S^a(T_Y)[2]⊗B,

which is nonzero over the field. This uses the actual tensor complex,
not a nonzero Euler class of B. The vanishing of the phantom's K₀
therefore does not repair the counit.

The already defined C₄₄ finite section lift and its external phantom
product have the corresponding persistent defect, as recorded in
claim29. Changing the chosen witness objects from a split odd double
to the present X does not change that existing endofunctor or its
counit. We make no finiteness claim for it.

## 5. Exact remaining finite-return task

There are now actual objects Z_n in the fixed ordinary150-dimensional
domain and actual lowering maps on their free-source images V_n.
These are two different statements. The polynomial Higman changes
used to lift each individual V_n do not automatically define one
perfect D₁₅₀-bimodule realizing all of (6).

A successful next return must change the free section's behavior
away from the selected objects, or otherwise change its actual
adjunction defect. Simply taking the external phantom product of
the old section kernel cannot succeed. The new object lifts do not
force the hypothetical return to act as that old section functor
on every free-source object, so they do not settle this changed
return problem negatively either.

No global finite counit, uniform ordinary seed extinction, or GSC
counterexample is claimed.
