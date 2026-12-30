# Eventual syzygy decomposition in the growing examples

Date: 2026-12-27T08:22:24+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Use either algebra A of the [growing construction](2026-12-26-185644-growing-crossed-marks.md),
finite left modules, X=X₁⊕X₂ and T_i(Y)=Tor_i^A(B,Y). Put

    E = {Y : Ext_A^n(Y,X)=0 for all sufficiently large n}.

By the [two-Tor criterion](2026-12-27-082224-two-tor-groups-for-the-growing-marks.md) membership amounts to
T₁,T₂∈add X. All syzygies below are minimal.

**Theorem.** For every Y∈E and sufficiently large n depending on Y,

    Ωⁿ Y ≅ Ωⁿ⁻¹ T₁(Y) ⊕ Ωⁿ⁻² T₂(Y).                               (1)

For the marks and sufficiently large n one has

    Ωⁿ⁺² X_i ≅ ⊕ⱼ (Ωⁿ X_j)^{Dᵢⱼ},       D=[[2,1],[1,2]].            (2)

In particular there is a finite list of modules whose additive
closure contains every sufficiently high syzygy of every Y in E,
with the starting index allowed to depend on Y. Also E is the
smallest thick subcategory containing A and X. No contravariant
finiteness is asserted.

## Maps between tails of complexes

Use bounded below homological complexes with finite-dimensional
terms, and write [r] for upward shift in homological degree by r.
For two such complexes P,Q write Hom_∞(P,Q) for the ordinary
cochain complex of Hom groups modulo maps with only finitely many
nonzero components. Thus its degree-zero cohomology consists of
chain maps on all sufficiently high degrees modulo chain homotopy
on sufficiently high degrees. Composition descends to this
quotient. Whenever P is termwise projective, Hom_∞(P,−) takes
termwise short exact sequences to exact sequences of cochain
complexes.

Here are two facts used over B.

* If C is termwise B-projective and L has zero homology in all
  sufficiently high degrees, Hom_∞(C,L) is acyclic. Indeed the
  complex of maps is the direct limit of Hom complexes with target
  the brutal quotient L_{≥m} obtained by deleting all terms in
  degrees below m. For large m this quotient has homology at m
  only. The projection L_{≥m}→L_{≥m+4} is zero in the derived
  category since B has global dimension at most three. Consequently
  all induced maps on cohomology of the Hom complexes are zero,
  by bounded below projectivity of C.
* For P a projective resolution of Y∈E and C=B⊗_A P, and for any
  list L_i∈add X, the complex Hom_∞(C,⊕_{i≥0} L_i[i]) is acyclic.
  In fixed degree j of cohomology, before taking the direct limit
  for the brutal quotients one obtains the product over i≥m of

      Hom_{D(B)}(C,L_i[i+j]) = Ext_A^{i+j}(Y,L_i).

  Indeed the shifted terms are degreewise locally finite,
  Hom becomes the product of complexes and products of vector
  spaces are exact. All these groups vanish once m is large.

The second fact continues to hold for shifts and finite sums of
the indicated resolutions in the source.

## A model over B

Let C be a bounded below B-complex with homology Z_n in add X
in sufficiently high degrees. Between such homology terms the
second extensions vanish, so we have the third truncation
classes ξ_n∈Ext³_B(Z_n,Z_{n+2}) as in the two-Tor calculation.
Choose a length-three projective resolution R(n) of each Z_n
for n≥N sufficiently large and representatives

    g_n:R₃(n)→R₀(n+2)

of −ξ_n, using the augmentation of R₀(n+2). There is a complex
with underlying graded object ⊕_{n≥N} R(n)[n], differential
given by the individual resolution differentials and the added
components g_n, and a chain map from it to C inducing isomorphisms
on all homology in degrees ≥N. We use unsigned translations
of the resolution differentials, which are isomorphic to
the signed shifts by changing signs on alternate terms.

Indeed the added components give a differential since they
start at the first term of a resolution in homological degree
three and end in the term of degree zero in another resolution.
The homology in each degree n≥N is Z_n via the cycles in R₀(n),
as is seen by filtering by starting index of the resolutions.
This filtration is finite in every degree, and its first page
has just the augmentation terms.

To construct the map, choose maps f₀(n), f₁(n), f₂(n) to C
representing the identities on Z_n and compatible with differential
up to there, as in the comparison calculation in the two-Tor
note. With d₃ the top differential of R(n), the cycle

    f₂(n)d₃ + f₀(n+2)g_n

has class zero in Ext³_B(Z_n,Z_{n+2}). Its image in Z_{n+2}
is therefore a map factoring as d₃ followed by a map
R₂(n)→Z_{n+2}. Lift the latter into cycles and subtract the
lift from f₂(n). The displayed cycle now lands in boundaries.
Lifting to the next term of C gives f₃(n) and the required
chain map. None of the adjustments changes the chosen f₀ maps.

In particular, if C itself has projective terms then this model
is homotopy equivalent to C on the tail. Its cone is termwise
projective with only low homology, so applying the first fact
to the cone as both arguments makes the identity nullhomotopic
on the tail. Alternatively apply the first fact with either
projective complex as source and this cone as target.

For C=B⊗_A P as above, the third classes on the tail are
exactly ±η_{Z_n} under the isomorphisms Z_{n+2}≅Φ Z_n by
[the third truncation identity](2026-12-27-082224-two-tor-groups-for-the-growing-marks.md), with one
fixed sign convention. The classes for Φ C vanish because
Φ is exact and kills all third extensions between marks.
Thus the model just constructed for Φ C uses g_n=0.
Its augmentation to ⊕_{n≥N}(Φ Z_n)[n] is a quasi-isomorphism.

## Full faithfulness on the tails

Let P,P' be resolutions of objects of E, or finite sums of their
shifts. Put C=B⊗_A P and C'=B⊗_A P'. The reduction map

    Hom_∞(P,P') → Hom_∞(C,C')                                     (3)

is a quasi-isomorphism. Indeed the two facts and the model above
give acyclicity of Hom_∞(C,Φ C'). To see this explicitly, use
the split model of Φ C' with its maps to Φ C' and to the
sum of shifted homology modules. Both comparison cones have
zero high homology, so the first fact applies to both of them.
Now apply Hom_∞(P,−) to the two short exact sequences making up

    0 → Φ C' → Ae⊗_{eAe} eP' → P' → C' → 0.

The first term gives Hom_∞(C,Φ C') by adjunction. The second
term is contractible on the tail. Indeed eP' has projective
terms since eA is projective over eAe, and the auxiliary
algebra has finite global dimension. Its bounded homology
therefore makes eP' homotopy equivalent to a bounded projective
complex. Tensoring preserves the contracting homotopies. The
last term gives Hom_∞(C,C') by adjunction. This proves (3),
including compatibility with the ordinary reduction of maps.

## Comparing the resolutions

For any two such complexes P,P', suppose their T_n agree at
two successive sufficiently high starting indices. Continue
these identifications by the natural recurrence
T_{n+2}≅Φ T_n on each side. The third truncation classes are
identified by the universal formula and naturality of η.
Hence C,C' admit the very same model on the tail, by taking
the same resolutions and the same representatives g_n. The
argument also applies to shifts of the resolutions. In that
case one can take unsigned differential translations of the
entire complexes when comparing third classes and connecting
maps. Thus (3) makes P and P' homotopy equivalent on the tail.
When both are minimal, the maps between corresponding high
terms are isomorphisms. Indeed the two compositions induce
the identity on tops since the differentials are radical,
so Nakayama gives the result. Their high syzygies agree as well.

For a sum of marks L, its odd Tor groups vanish, and its even
Tor groups of index 2j are Φʲ L. This follows from the first
Tor sequence since eL=0. A resolution of Y and the direct
sum of the resolutions of T₁(Y)[1] and T₂(Y)[2] therefore have
the required matching Tor on their tails. This gives (1).
For (2) compare a resolution of X_i with the resolution of
(Φ X_i)[2] in the same way.

Finally E is thick by the long exact sequence. Every thick
subcategory containing the projectives and the marks must
contain all objects in (1), by passing from sufficiently high
syzygies back through the projective resolutions. This gives
the last assertion.
