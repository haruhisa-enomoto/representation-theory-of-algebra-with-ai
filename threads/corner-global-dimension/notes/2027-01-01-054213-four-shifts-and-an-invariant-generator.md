# Four shifts suffice when the stable Auslander algebra has an invariant generator

Date: 2027-01-01T05:42:13+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Keep the assumptions and notation of
[the five-shift construction](2027-01-01-053723-five-shifts-over-a-radical-square-zero-two-cycle.md)
except that the stable Auslander algebra C of S may now have
infinite representation type. Instead assume C has a right
generator V satisfying

    gl.dim End_C(V) ≤ 3,             add σV = add V,

where σ is the automorphism induced on modules by the
cosyzygy on the stable category of S. Recall that A=S⊗L
for the radical-square-zero two-cycle L, and P is the sum
of pure modules. There is a generator G over A with

    Ω_A⁻² P ⊕ Ω_A⁻¹ P ⊕ Ω_A P ⊕ Ω_A² P ∈ add G,
    gl.dim End_A(G) ≤ 4.                                           (1)

In particular this still gives the
[two nested generators](2027-01-01-053820-a-square-zero-a-cubic-and-a-quartic-variable.md#two-nested-generators):
after shifting by Ω_A⁻² and adjoining projectives we have
exactly the needed powers 0,−1,−3,−4. Omitting the middle
power in (1) saves one step on the coefficient modules.

## Removing the isolated sources

Use R, 𝒟 and the intervals from the five-shift construction.
Only use the four intervals I_{j,a} with j=1,2. In the ordinary
four-cycle, a right approximation by these intervals and
projectives has kernel in their additive closure. The only
new case after pushdown to the Kronecker quiver is the isolated
source I₀. There the direct sum of two copies of I₁ maps to
I₀ by the two coordinate forms on the source, one on each
copy. This is a right approximation. All maps from I₂ factor
through it, since the two projections from the three source
coordinates to consecutive pairs give maps I₂→I₁. Its kernel
is I₂: the two pairs of source coordinates are constrained by
one common coordinate with opposite sign, and the sink is
unchanged. Equivalently choose the second coordinate of the
first pair minus the first of the second. The pullback argument
of the five-shift construction proves the assertion upstairs.

Take 𝒲 given by diagram-projectives and the four lists Z_I(M)
for M∈add V. This is a finite class up to additive closure.
In addition to (3) of the five-shift construction we have

    F_J(Z_I(M)) ∈ add V   for all four J and M∈add V.

The only further case is I at j=1 and J at j=2. The injection
Z_I(M)→I(T) on Hom from J, induced by the pushout with
copresentation 0→M→T→T′, identifies the image with sums of
twists of M. In detail, over the underlying ordinary quiver it
consists of maps into the copies of I with coefficient in M,
by the vector-space splitting of the copresentation and the
vanishing of Hom from J to projectives. The two consecutive-pair
projections downstairs give the basis of Hom from the longer
interval to the shorter one. Each lifts at exactly one placement
of the shorter interval, so for a fixed placement only the
corresponding projection occurs. On this coefficient the
C-action is the transported action along the interval, hence
a twist by a power of σ. This proves the assertion.

Take a right 𝒲 approximation in 𝒟. Its vertex maps split, and
on each F_I the resulting exact sequence is proper for V,
by (3). Thus after one step all four F_I of the kernel lie in
add V, by the generator-cogenerator bound three over C. At
the second step use the maps Z_I(F_I(X))→X realizing identities
for the current object X, supplemented by diagram-projectives.
These maps are proper by the same argument as before. The
kernel Y now has both F_I for j=1 zero, and both F_I for j=2
in add V. The underlying ordinary diagram of Y belongs to
the specified ordinary additive closure since I(C) is among
the tests. Only the j=2 intervals and projectives can occur
there. The splitting argument of the five-shift construction
therefore applies verbatim, proving Y∈𝒲.

## Lifting without the pure tests

We must check properness without using lifts of the omitted
intervals. In fact every map killed by R factors through

    𝒫 = add(A ⊕ P₀ ⊕ Ω_A⁻¹ P),

where P₀ consists of the pure S-projectives. As in the
five-shift construction, subtract maps through A to kill the
maps on both image modules Lᵢ. This operation does not change
the diagram. The remainder is therefore induced by two maps

    Uᵢ(X) → ker dᵢ(Y)

whose composites to Uᵢ(Y) are stably zero. These factor through
𝒫 by the two-term argument at the end of that construction:
factor the composite through a projective J, lift J to Yᵢ
and use J mapping onto its differential image. The remaining
part maps into Lᵢ(Y) and factors through its projective cover
viewed as a two-term module ending at i.

Take G from lifts of 𝒲, the four shifts in (1) and the objects
of 𝒫. These all have diagrams in 𝒲. Since the ideal killed by
R factors through 𝒫, every lift of an object of 𝒲 belongs to
add G by the retraction argument. Supplement each lifted
diagram approximation by a right 𝒫 approximation. This gives
properness over A by fullness and the factorization just proved,
and the additional diagrams are projective. For exactness on
the image modules it suffices that the maps on ker dᵢ be
surjective, which follows by the pure S-projective tests.
Splitting on the images uses the two-term modules in 𝒫.
The proof of exactness on diagrams is otherwise unchanged.
So two proper steps over A have kernel in add G, proving (1).
