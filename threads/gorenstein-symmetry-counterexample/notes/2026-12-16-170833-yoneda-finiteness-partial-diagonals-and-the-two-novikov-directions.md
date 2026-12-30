# Yoneda finiteness, partial resolutions of the diagonal and the two Novikov directions

Date: 2026-12-16T17:08:33+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional split directed algebra over a field k.
Let F=C⊗_A− be exact and fully faithful on finite left A-modules.
Assume C is a right projective generator, with the same property on
all tensor powers. Strictly positive multiplicities suffice. The main
examples also preserve first extensions. Use homological indexing for
resolutions, and write

    𝓗=colim(A-mod,F),     A_s=End_{right A}(C^{⊗s}),     E=colim_s A_s.

The first colimit is the abelian category of the union of the exact
stages. The other uses tensoring maps with C on the right. Write
R=Eᵉ=E⊗ₖEᵒᵖ, so R here is an enveloping algebra, unrelated to
the ordinary finite-dimensional algebra refuting Gorenstein symmetry.
For r≥0 say that E is FP_{r+1} over R if it has a projective
resolution as a bimodule with finitely generated terms in degrees
0 through r+1 inclusive.

**Theorem.** For every r≥0 the following are equivalent.

1. Ext^j_𝓗(X,Y) is finite-dimensional for all X,Y∈𝓗 and j≤r.
2. E is FP_{r+1} over R.
3. For some l>0 the canonical maps

       Tor_j^A(E,E) → Tor_j^{A_l}(E,E)                                  (1)

   vanish for 1≤j≤r. These are changes of the middle ring, keeping
   the two outer modules.

In particular the bounded derived category of the heart is proper
if and only if E is homologically smooth, as in the
[adjoint colimit theorem](2026-12-16-160906-iterating-adjoints-exchanges-smoothness-and-properness.md).
If F preserves first extensions the equivalent conditions through
r=2 reduce to the single vanishing

    Tor₂^A(E,E)=0.                                                      (2)

They hold for the original five levels, even though E is
[noncoherent on both sides](2026-12-16-162231-dimension-on-all-modules-and-failure-of-coherence-on-both-sides.md). The same vanishing
fails for some earlier wide self-embeddings including ones with
positive unimodular matrix. Thus preservation of first extensions
and unimodularity alone do not give the third finite step.

There is a topological interpretation of the **whole** obstruction.
Use the ordinary [orbit algebra](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md#3-the-two-gradings)
𝒟=L_A(Q), Q=Hom_{right A}(C,A), assuming strictly positive
multiplicities for this part. Use the ring

    S=⊕_{a∈ℤ} 𝒟_a ⊗ₖ (𝒟_{−a})ᵒᵖ,            S₀=R,

acting on E by left and right multiplication. It is strongly
ℤ-graded. Use S⁺ for series bounded below in this grading and S⁻
for series bounded above, with multiplication by convolution.
Then E is always **perfect over S**, and

    S⁺ ⊗ᴸ_S E = 0,          S⁻ ⊗ᴸ_S E = 0  ⇔  Dᵇ(𝓗) is proper.        (3)

The first equality holds unconditionally. At an individual
positive degree j the obstruction in (1) is exactly the failure
of invertibility of a single difference on series of Tor groups,
as specified in §5. In the three-vertex example in §6, homology
over S⁻ is nonzero exactly in degree three.

## 1. A finite-stage comparison in a range

Set G=Q⊗ᴸ_A−, so G is left adjoint to the derived F. On A-bimodules
use ΓZ=Q⊗ᴸ_A Z⊗ᴸ_A C, and U_i=Γ^i A. Consider

    ⋯ → U₂ → U₁ → U₀=A,

with U_{i+1}→U_i given by Γ^i applied to the counit. Everything is
connective in homological grading, meaning homology in degrees ≥0.
Write [−]_r for truncation to degrees 0,…,r on these objects.
The operation Γ preserves lower bounds on homology. Hence it acts
on these truncations by applying Γ and truncating again. Let J_s
be Morita transport from A to A_s in both variables followed by
derived induction from A_s to E on both sides. It also preserves
lower bounds. We have

    J_s Z ≃ J_{s+1} ΓZ,          P_s=J_s A ≃ E⊗ᴸ_{A_s} E.             (4)

Indeed the Morita functor on the left from A to A_s is C^s⊗_A−,
where powers here denote tensor powers. Restriction from A_{s+1}
to A_s is F in the Morita coordinates. Induction is its left
adjoint G and on the other side tensor by C. This proves (4).
The P_s have natural maps P_s→P_{s+1} induced by changing the
middle ring, precisely the maps in (4) given by the counit. Their
colimit is E, by the two-sided bar construction.

For finite connective perfect A-bimodules Z,Z′,

    Hom_R([J_s Z]_r,[J_s Z′]_r)
      = colim_i Hom_{Aᵉ}([Γ^i Z]_r,[Γ^i Z′]_r).                      (5)

The maps are in derived categories. Truncation on the source may
be omitted against these targets. Use adjunction from A_s, and
write the induced target as the colimit over A_{s+i} before the two
outer inductions to E. On restriction this computes the same
complex by tensor and filtered colimits. Truncation commutes with
restriction and these colimits. The source at A_s is compact,
so another adjunction and the Morita coordinates give (5).
All finite objects appearing on the right are perfect because the
finite directed base is smooth.

## 2. Two equivalent finite splittings

The first condition of the theorem can be tested on A,D A at stage
zero, D denoting k-duality. Indeed any pair can be represented at a
common stage where the same tests apply by translation. At a stage,
take a projective surjection onto the source and an injective
embedding of the target. The long exact sequences in the heart
reduce finiteness, by induction on degree, to the test on projective
and injective pairs. For A,D A the test gives the groups of

    colim_i D [U_i]_r,                                                 (6)

by adjunction. The computation of Ext by the colimit of the finite
stages follows by representing the finite diagrams for Yoneda
extensions and their equivalences at a common stage.

On the other side [P_s]_r is compact for filtered colimits within
the range 0,…,r, by perfectness of P_s and truncation on the
source. Condition 2 is equivalent to the projection [P_s]_r→E
having a section in the derived category for some s. To see this,
FP_{r+1} is equivalent to compactness of E for such filtered
colimits in the range. A resolution through r+1 realizes E as
the truncation of a finite projective complex, proving sufficiency
of the finiteness of its terms. Conversely compactness gives
commutation of Ext_R^j(E,−) with filtered colimits for 0≤j≤r.
For degree zero this is finite presentation. Explicitly take a
presentation as a filtered colimit of finitely presented modules
by finite generators and relations, and factor the identity to
get a retract. Start with a finite free surjection. For r≥1 the
kernel has this same commutation property through r−1 by the
long exact sequence, including Hom by the segment through Ext¹.
Induction gives FP_{r+1}. Now compactness factors the identity
through some [P_s]_r by (4), and a section conversely realizes a
retract of a compact object in the range.

For clarity we give the finite-diagram argument relating (6)
to these sections. It is the [two-summand argument](2026-12-16-160906-iterating-adjoints-exchanges-smoothness-and-properness.md#3-when-a-single-summand-survives)
in a bounded homology range. It uses additive categories of
truncated objects, not a claim that truncation is triangulated.
The common witness is a decomposition

    [U_i]_r = X ⊕ Y

for which the transition from i+l to i, l>0, is invertible
from [Γ^l X]_r to X, with all other blocks zero. If such a
decomposition exists, dualize and take every l-th term in (6).
This gives D X. In (4) write [P_s]_r=[J_{s+i} U_i]_r. Taking
every l-th term gives an isomorphism and a zero block on the
corresponding summands, so the colimit E is a retract.

Conversely if (6) has finite homology it is a perfect A-bimodule.
Split its projection from some D[U_i]_r and transport the section
forward by D Γ D, with the truncations. This transports the
colimit to itself by removing initial terms. The functor here
commutes with filtered colimits on the fixed range: extend the
finite dual conjugate by colimits, or use perfect kernel
duality and truncate. Compactness of the chosen stage ensures
that after l>0 steps the transition kills the complementary
summand. Dualizing gives a block matrix [α β ; 0 0] from i+l
to i with α invertible. At i+l keep the first summand and change
the second to the graph of −α⁻¹β. The next transition, obtained
by applying the truncated Γ^l, then has the required form.

If instead a section exists on [P_s]_r, translate the section
forward as in (4), using the autoequivalence on the colimit under
G. Here translation on E-bimodules is t-exact: the advance by one
stage is tensoring on the left and right with mutually inverse
projective Morita bimodules. For completeness, without strict
positivity the same description works under the generator
assumption. The two bimodules are the colimits of the rectangular
maps C^m→C^{m+1} and back. Their pairings by composition are
inverse Morita pairings at every level since both right modules
are finite projective generators. The colimit pairings have the
same property. Tensoring with them in the two slots carries
[P_s]_r to [P_{s+1}]_r and the projection to the next projection.
This follows by cancelling the matching Morita factors, as
spelled out for positive multiplicities in §4.

Again some transition kills the complementary summand. The maps,
projectors, inverse on the image and all equations hold at a
common finite stage by (5). Choose that stage i steps later for
the first projector and i steps later again relative to the
translated one, so the former at the latter stage is its
truncated Γ^l translate. The finite transition [U_{i+l}]_r→[U_i]_r
has matrix [α 0 ; β 0] with α invertible. Replace the first
summand of the target by the graph of βα⁻¹. The corresponding
domain change only adds entries in the column killed by the map.
This gives the witness and finishes 1 ⇔ 2.

## 3. When the errors die

The map H₀(P_s)→E is invertible by the ring epimorphism at every
stage: in Morita coordinates this is full faithfulness of the
substitution at all higher stages. Full faithfulness on finite
modules suffices here. Indeed for A→A_m it gives the multiplication
isomorphism by applying the counit to the finite regular A_m-module.
For E pass to the colimit, or use the compatible full restrictions
as in [the ordinary predecessor calculation](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#1-the-limit-category).

Write Z_s for the fibre of [P_s]_r→E. It has homology only in
1,…,r, namely the positive Tor groups in that range. If the
projection admits a section, a long enough transition kills the
complement as in §2, proving (1) by translation. Conversely (1)
and translation give transitions Z_s→Z_{s+l} zero on homology
for all s. A composite of r such maps is zero in the derived
category. Indeed a map zero on homology sends the truncation
in degrees ≥b through the target truncation in degrees ≥b+1,
by applying the t-structure orthogonality at degree b. Iterate
starting at b=1. Hence [P_s]_r→[P_{s+rl}]_r factors through E,
and on H₀ this gives a section of the latter projection. For
r=0 the section is automatic. This proves 2 ⇔ 3.

If F also preserves first extensions, Tor₁^A(A₁,A₁)=0 by testing
the projective and dual regular A₁-modules. Equivalently the
counit U₁→A has fibre in degrees ≥2. The same holds with E in
place of A₁ by the [ordinary predecessor argument](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md).
By (4), P_s→P_{s+1} then has fibre in degrees ≥2. Its map on H₂
is therefore **surjective**. Consequently (1) for degree two forces
that group itself to vanish by translation, proving (2). In the
five levels the fully faithful dg enhancement already bounds all
second extensions by the injective comparison with degree-two maps
in the proper union. This gives (2) without doing calculations over
infinite-dimensional modules.

## 4. The diagonal on a strongly graded ring

Now take the stated positive multiplicities. The strong grading of
𝒟 follows already from its scalar graph, and gives that of S.
Work on the left over S. The multiplication action on E is
(a⊗bᵒᵖ)x=a x b. In the notation of (4),

    S_s⊗_R P₀ ≃ P_s,                s≥0.                            (7)

Indeed the outer factors are 𝒟_s on the left and 𝒟_{−s} on the
right. There are identifications

    E⊗_{A_s} C^s ≃ 𝒟_s,              Q^s⊗_{A_s} E ≃ 𝒟_{−s}.

At stage m≥s the first follows from
A_m⊗_{A_s} C^s ≃ C^m⊗_A Q^{m−s}, by the finite Morita pairing
Q^s⊗_{A_s} C^s≃A. They are compatible with inserting the next
dual basis. The second is the reversed formula. Both are derived
identifications by projectivity on the A_s sides. Cancelling
C^s⊗ᴸ_A Q^s≃A_s proves (7). The same contractions identify the
transition with S_s tensored on the left over R with the first
transition

    a:P₀ → S₁⊗_R P₀.

To see this on derived maps use J_{s+1}(U₁→A) as in (4) and
the same Morita identifications for J_{s+1} on a general
bimodule. The projections to E in (7) are multiplication.

Choose a bounded finite projective representative P for P₀ and
a chain map representing a. Extend a by S-linearity to t on
S⊗_R P. It raises the summand index by one. Then

    E ≃ cone(1−t : S⊗_R P → S⊗_R P)                 in D(S).           (8)

Indeed there is a map to E induced by multiplication, since the
two composites agree in D(S), by adjunction and the compatibility
of the projections above. On restriction to R the cone computes
the telescope over all integers. Nonnegative indices are cofinal,
giving E by (4). This proves (8), in particular perfectness over S.

This is a finite domination question of the kind studied by
[Hüttemann–Steers](https://arxiv.org/abs/1602.02573v2), local
arxiv-source.tex lines 177–190, extending Ranicki's criterion.
Their main theorem uses a bounded complex of finitely generated
free modules over a strongly ℤ-graded ring. One can add elementary
contractible pairs to (8) to make its terms free: it is a cone on
the same finite projective complex twice, so for each projective
summand in that complex add its free complement in the two adjacent
degrees. We give the argument directly for (8) to locate the
obstructions by homological degree.

## 5. Completing the two directions

After extension to S⁺ the series 1+t+t²+⋯ is an inverse of 1−t.
After extension to S⁻ use the following precise test. Put

    V_{s,j}=H_j(S_s⊗_R P),           t:V_{s,j}→V_{s+1,j},
    M_j={sequences (v_s) with v_s∈V_{s,j}, bounded above in support}.

The homology in degree j of S⁻⊗_R P is M_j, since P consists of
finite projectives and products and filtered colimits of modules
are exact. Thus the degree j homology of S⁻⊗ᴸ_S E is an extension
of the kernel of 1−t on M_{j−1} by its cokernel on M_j. For j=0
the transitions are isomorphisms, so 1−t on M₀ is invertible by
summing in the decreasing direction. For every j>0,

    1−t is invertible on M_j   ⇔   (1) holds in degree j
                                      for some l>0.                    (9)

In fact (1) is equivalent to t^l=0 by (7) and translation. The
forward implication from nilpotence to invertibility is immediate.
For the other direction fix j>0. Omit j and consider the descending
images L_i in V₀ of V_{−i} under t^i. If they stabilize at a
nonzero space, their translates at each index are stable images
and t takes one onto the next. This follows from the same assertion
at every index by invertible bimodule translation, applied to the
stabilized finite-step images. Lift a nonzero vector compatibly
backward and propagate it forward. The resulting sequence lies
in M_j since every element dies eventually in the forward colimit
by (8). This gives a nonzero kernel.

If the L_i do not stabilize, map M_j onto lim_i V₀/L_i by taking
the partial sums v₀+t v_{−1}+⋯+t^{i−1}v_{1−i} modulo L_i.
Surjectivity follows by lifting the successive differences.
The image of 1−t goes into the image of V₀ in this limit, by
telescoping. But V₀ has at most countable k-dimension, since E
does. The limit has uncountable dimension: choose a strictly
decreasing subsequence of L_i, and a vector at each strict drop
in the earlier subspace outside the later. All infinite linear
combinations converge in the inverse limit and give a copy of
the countable product of k. This has uncountable dimension over
every field by taking characteristic functions of the sets of
finite prefixes of distinct infinite binary sequences. Thus the
cokernel is nonzero. This proves (9).

Together with §§1–3 this gives (3), since all the P_s lie in a
fixed finite homological range. Alternatively the heart has
global dimension bounded by that of A by taking finite Yoneda
diagrams to a common stage. This last bound refers to Yoneda
vanishing and does not assert existence of projectives in 𝓗.

## 6. The first examples separated

The [three-vertex wide embedding](2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md)
preserves first extensions and has exponentially growing second
extensions on iterates of a simple. Because the images are wide
and extension closed, the second-extension transitions are
injective. For instance a two-extension is zero if its second
one-extension lifts across the first middle term, and such a lift
descends by the first-extension isomorphism. Thus the union has
infinite-dimensional second extensions. In this case E is FP₂
and fails FP₃, and Tor₂^A(E,E) is nonzero. The same conclusions
hold for the [positive unimodular examples with growing second
extensions](2026-12-12-152133-a-proper-wide-self-embedding-with-a-positive-unimodular-multiplicity-matrix.md).

For the three vertices A has global dimension two. Thus j=2
is the only possible positive row of §5. Its maps are surjective
by §3, so 1−t is surjective on M₂ by solving the equations from
the largest index downward, and has nonzero kernel as in §5.
This proves the exact degree-three assertion. The five levels
instead have E of type FP₃. Whether every higher obstruction
vanishes there remains open in this calculation.
