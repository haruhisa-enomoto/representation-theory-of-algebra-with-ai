Date: 2026-12-23T11:07:12+09:00
Agent: Codex /root
Type: literature

# Chen–Xing–Zhang on simple-minded systems and the stable simple count

## Research claim and verdict

**Exact match for a split selfinjective biserial source** (`proved/literature`).
Write s_np(A) for the number of isomorphism classes of nonprojective simple
modules. If A is a finite-dimensional split selfinjective biserial algebra
over any field k, every Artin algebra with an additively equivalent stable
module category has the same s_np. No split, selfinjective or biserial
hypothesis is needed on the partner. Every finite weakly simple-minded
system of A generates by extensions, has s_np(A) members and has stable
endomorphism field k at every member.

The proof checks out. The most delicate points are descent of the detection
bound, strict positivity of cycle weights and the upper bound on endpoints.
Below I give a second argument for the last step, and a
[deduction for Frobenius parts](#frobenius-parts) (`proved/agent`).
The latter gives the count for k-linear stable equivalences from all split
biserial algebras, including the nonselfinjective ones. Both unrestricted
C5 and the general finite weak generation conjecture remain open.

## Bibliographic identity and locators

Pengyun Chen, Bohan Xing and Zhen Zhang,
[*Simple-minded systems over self-injective biserial algebras*](https://arxiv.org/abs/2612.34085v1),
arXiv:2612.34085v1, submitted 21 December 2026. I checked the versioned
source `finite-weak-sms-biserial-261221.tex` in
`references/items/arxiv/2612.34085v1/source/`. Line numbers without another
source refer to that file. The statements and diagrams used here are
unambiguous in the TeX. No OCR or visual reconstruction is involved.

| Result | Source lines |
| --- | --- |
| Scope, two questions, main statements | 85–183, 233–257 |
| Weak generation and Nakayama stability | 261–385 |
| Lemma 3.1, Theorem 3.2, Proposition 3.3 and Theorem 3.4 | 388–648 |
| Morita reduction, Lemma 4.2 and Proposition 4.4 | 668–790 |
| String and band conventions, Lemmas 5.1, 5.3, 5.4 and Theorem 5.5 | 793–834, 844–1176 |
| Example 5.6 outside selfinjectivity | 1181–1223 |
| Lemmas 6.1–6.4, Theorem 6.5 and Corollary 6.6 | 1226–1485 |

## Match of conventions

The authors use finite-dimensional right modules and paths in traversal
order. Apply their results to the opposite rings on **both** sides for the
thread's left modules. This requires no duality on a possibly
nonselfinjective partner. Split means A/rad A is a product of matrix
algebras over k. Biserial means that for every indecomposable projective,
on both sides, its radical is a sum of two uniserial modules with zero or
simple intersection. A branch may be zero. These conditions survive the
passage to a basic algebra. No symmetry, domesticity, perfection or
algebraic closure assumption enters the main conclusion.

Write H(X,Y) for stable Hom, and always measure dimensions on representatives
without projective summands. An orthogonal system 𝒮 has H(S,S′)=0 for
distinct members and D_S=H(S,S) a division algebra. It is weakly
simple-minded if each nonzero stable X has H(X,S)≠0 for some S. It is
simple-minded if its closure F under finite **unshifted** extensions in
the stable category is the whole category. Write F_m for at most m factors.
Dugas, [arXiv:1207.7338v3](https://arxiv.org/abs/1207.7338v3),
`arxiv-source.tex` 158–221, gives the two filtration facts used here.
A nonzero map to or from a member removes a factor by taking the fibre or
cone respectively, and the filtration classes are summand closed.
The argument uses invertibility of nonzero maps between members and works
with division rings.

For selfinjective A the Serre functor is Ων, with ν the Nakayama functor.
Consequently the two directions of weak detection are equivalent, by
applying Serre duality and letting X vary over the whole category. This
matches Zhen Zhang's [Conjecture 5.18](https://arxiv.org/abs/2509.24184v2),
`sms_s_over_Brauer_graph_algebras-8.tex` 221–249, 2252–2254, which uses
H(S,X) and scalar bricks. The [earlier internal boundary](../../../results/homological-implications/campaign-28-boundaries/papers/wsms-mixed-trivial-extension-boundary.md)
concerns that conjecture. Finiteness here is essential. The assertion does
not concern infinite weak systems.

## Generation tests

The standing hypothesis at 115–118 matters for Theorem 3.2. Work in one
nonsemisimple selfinjective block, with 𝒮 nonempty. On products the shift
test must be applied on **every** nonsemisimple block. A family confined
to one block can pass the shift inclusions without generating the other
blocks. Weak detection and the dimension tests already detect an omitted
block. Semisimple factors contribute nothing.

**Preliminaries.** Any epimorphism from a projective-free module to a
nonzero module survives stably. A factorization through the target's
projective cover would surject onto that cover by superfluity of its
kernel, splitting off a projective. In particular maps to simples have no
projective ambiguity. For selfinjective A, projective-free is equivalent to
annihilation by soc A. A nonzero action of the socle gives a map from an
indecomposable projective nonzero on its simple essential socle, hence a
split injection. A generating system is weak by exactness and finite
because filtrations of the finitely many ordinary simples use finitely
many members. An omitted member would have no stable map to any simple,
contradicting the quotient argument.

The Nakayama argument at 354–385 works even for an infinite weak system.
For nonzero f from T to νS with S,T members, apply H(U,−) to the fibre
triangle for each member U. Postcomposition with f is injective on H(U,T).
Postcomposition with Ωf onto H(U,ΩνS) is surjective since its dual is
precomposition with f on H(νS,νU), again injective by orthogonality.
Thus the fibre receives no maps from members and is zero. Weak detection
in both directions supplies such maps for every target and every source,
so ν permutes the family.

**Shift criterion.** For finite 𝒮 use left D_S-bases of H(X_j,S) to form
the simultaneous left approximation X_j → T_j, starting at X₀=X. In the
triangle X_{j+1} → X_j → T_j → Ω⁻¹X_{j+1}, the first map induces a
surjection on H(−,ΩS) because H(T_j,S) → H(X_j,S) is an isomorphism.
The composite X_m → X has cone in F by the octahedral axiom. It kills
every map X → V with V in F_m by peeling off the last factor at each
step. Hence H(X_m,ΩS)=0 whenever ΩS belongs to F_m.

For ν-stable 𝒮, rotate a nonzero Serre map S → ΩνS. Its cone is also the
fibre of a nonzero map Ω⁻¹S → νS. The filtration facts and extension
closure give ΩνS in F exactly when Ω⁻¹S is in F. Thus either one of the
two shift inclusions gives both. Now F is thick and Serre invariant, so
its two perpendiculars coincide. Choose one m working for all ΩS. Then
Ω⁻¹X_m belongs to that perpendicular, and the composite triangle splits
because the connecting map starts in F. This decomposes the stable category
as F plus its orthogonal complement. The ordinary simples are indecomposable
stable objects and cannot be separated between these summands since their
Ext¹ quiver is connected. They generate by extensions, so the nonzero F is
the whole category. The converse follows from the preliminaries.

**Dimension criterion.** Put h_S(X)=dim_{D_S} H(X,S). For a generating
system, filter each ordinary simple L by m_L factors. Exactness and the
multiplicities of the projective cover give

    dim_k X ≤ (Σ_L m_L dim_k P(L)) (max_S dim_k D_S) max_S h_S(X).

Conversely suppose dimensions are bounded whenever every h_S(X)≤1. This
test includes decomposable X. Sums of distinct members force finiteness,
and repeated copies of an undetected object force weak detection. If
generation fails, choose ΩS outside F by the shift criterion and start
the tower there. No X_j can vanish. Rotation puts Y_j=Ω⁻¹X_j in F,
starting at Y₀=S. The surjections above give the same stable Hom dimensions
to the members as S itself, since weak detection prevents the only
nonzero entry from disappearing. The Y_j are indecomposable for the same
reason. The maps Y_{j+1} → Y_j are nonisomorphisms since each approximation
is nonzero, yet every composite down to S survives stably. On ordinary
representatives this contradicts Harada–Sai if lengths are bounded.
This proves the converse, including the stronger obstruction in
Proposition 3.3. The linear bound implies the boundedness test immediately.

## From detection to a uniform bound

For fixed projective-free T put d_T(X)=dim_k H(X,T). Theorem 5.5 assumes
only d_T(X)>0 for all nonzero projective-free X and proves dim_k X≤C d_T(X)
with C independent of X. No orthogonality of the summands of T is used.

**Change of field.** Passing to a split basic algebra preserves d_T and
changes dimensions by at most the largest simple dimension. For a split
basic algebra, scalar extension preserves the radical (nilpotent ideal
with split semisimple quotient), the socle (its annihilator), and the
one-dimensional layers and intersections of the uniserial branches.
Selfinjectivity follows also by extending a Frobenius form. Stable Hom
commutes with field extension since the projective ideal is the image of
the composition map through the regular module, and tensoring is exact.

Lemma 4.2 gives equality of the **sets of ratios** d_T(X)/dim X before and
after extending to an algebraic closure K. In the reverse direction a module
over (A/soc A)_K descends by its finitely many coordinates to Y over a
finite F/k in K. Restriction to A stays projective-free by the socle test.
Extension to F is also right adjoint to restriction. Any nonzero
k-functional λ on F gives a perfect pairing (x,y) ↦ λ(xy), even in the
inseparable case. The adjunction descends to stable Hom since both functors
preserve projectives. Thus restriction multiplies both the numerator and
denominator by [F:k]. This step transports detection by T. Transport of the
individual bricks waits until their endomorphism algebras have been shown
to be k.

**The socle quotient.** Put B=A/soc A and R=rad B. Proposition 4.4 equates
biseriality, stable biseriality and B being a string algebra for basic
selfinjective A over an algebraically closed field. The following checks
expand the two short citations. The construction at 1236–1331 also gives
the string presentation directly over the original split field, which is
important for the endpoint argument.

* For biserial A, choose at each vertex e a decomposition eR=W₁⊕W₂ into
  uniserial modules by reducing the branches modulo the simple essential
  socle. Let Ŵᵢ be the preimage in e rad A. The pairing Re × eR → k from
  a Frobenius form on products of lifts is perfect. Indeed, a radical
  element on the left pairing to zero multiplies e rad A into a right
  ideal in the kernel of the form, so kills e rad A and belongs to the
  socle. The other side works by left ideals. Thus the annihilators Lᵢ
  of Ŵᵢ in Re are perpendiculars to Wᵢ, with Re=L₁⊕L₂. They are uniserial
  since submodules correspond in reverse order to submodules containing Wᵢ.
* Choose generators of the nonzero summands supported between fixed
  vertices. Modulo R² the two choices give two bases for each arrow space.
  A nonzero determinant term matches them with nonzero coefficients.
  Project the generator ζᵢ of Lᵢ at the target onto its matched outgoing
  summand at the source. The result bᵢ generates that summand and still
  kills Wᵢ by right linearity. These projections give all arrows. At each
  vertex index the outgoing ones by Wᵢ=aᵢB, allowing zero for absent
  arrows. Then bᵢaᵢ=0. There is at most one allowed continuation in each
  direction. For a given first arrow a each nonzero path of length m
  spans the layer aR^{m−1}/aR^m, which cannot vanish by nilpotence.
  Directness of the outgoing summands now makes all surviving paths a
  basis. This gives a string presentation for **any prescribed** such
  decompositions. Moreover ζᵢ−bᵢ lies in the other outgoing summand.
* Lift the arrows of B to A and complete by arrows from the socle.
  There are at most two incoming and outgoing arrows by biseriality.
  Each arrow has at most one successor and predecessor with product outside
  the socle, which suffices for stable biseriality. This also follows from
  the bisection description cited at 776, since bad products are killed
  on further extension (Külshammer, [arXiv:1004.3943v1](https://arxiv.org/abs/1004.3943v1),
  `publication.tex` 154–168, with the reverse path convention).
* For the converse from stable biseriality, compare Antipov–Zvonareva,
  [arXiv:1711.05021v1](https://arxiv.org/abs/1711.05021v1),
  `stab.tex` 107–145, 1304–1312, and Ariki–Iijima–Park,
  [arXiv:1311.4677v2](https://arxiv.org/abs/1311.4677v2),
  `arxiv-source.tex` 2595–2611, 2704–2737. By Definition 4.3 each row
  and column of the arrow product table has at most two slots, and in B
  at most one product ab per row or column lies outside aRb. To kill a
  nonzero ab=arb with r radical at the intervening vertex, replace
  a by a(1−r). Products of the form cd in cRd stay of this form under
  these changes, since the inserted factors are units congruent to one.
  Indeed for c′=cu, d′=dv we have c′Rd′=cRd·v, and c′d′−cdv lies
  in that space. The row of a must have **two** nonzero entries before
  the change. Otherwise aR=abB would give ab=arb in abR, impossible
  by nilpotence. Thus no zero can be lost in this row. Other rows
  keep their zero entries since a as second factor only changes by a
  unit on the right. The argument includes a=b. Iteration strictly
  decreases the number of nonzero pairs until each arrow has at most one
  surviving successor and predecessor.
* To check monomiality here, discard socle arrows. When e soc A is not
  contained in e(rad A)² the essential simple socle forces e(rad A)²=0
  and e rad A=e soc A. Thus the remaining arrows form a basis modulo R².
  Each first arrow generates a uniserial right ideal by the layer argument
  above. If two such ideals at a vertex met, their simple socles would
  agree, giving proportional nonzero paths p,q in B with distinct first
  arrows. Both have length at least two by independence modulo R².
  For their lifts choose an arrow c with pc≠0 in A, possible since p is
  outside the socle. Then qc is proportional to pc in A. The last
  two-arrow products of pc and qc lie outside the socle, since otherwise
  their nonempty prefixes kill them. Unique predecessors in B force the
  last arrows of p,q to coincide and then one path to be a suffix of
  the other. A proper radical prefix cannot act by a nonzero scalar by
  nilpotence. This proves directness and hence the path basis assertion.
* Finally, when B is a string algebra, lift its two uniserial radical
  summands to each projective. Both preimages are uniserial since every
  nonzero submodule contains the simple socle. Their intersection is that
  socle. The argument applies on both sides.

**Weighted paths.** Use the classification by strings and bands over fields
(Crawley-Boevey, [arXiv:1308.6410v2](https://arxiv.org/abs/1308.6410v2),
`arxiv-source.tex` 300–322, 352–366, passing to opposites as needed).
Over K the band parameter is an invertible Jordan block. From the cover
P → T one has

    d_T(X) = dim Hom_B(X,T⊕ΩT) − dim Hom_A(X,P).

The second term is additive on short exact sequences since P is injective.
For the first, retain the terminal vertex, a suffix of length at most q−1
for relations of maximum length q≥2, and the space of possible last values
in T⊕ΩT with the last zero conditions relaxed. Appending a letter requires
kernel intersections, followed by an image or preimage. In a fixed
string and band decomposition each arrow partially permutes the occurrence
spaces by isomorphisms. One uses the **whole space** at a band occurrence.
Hence only finitely many sums of these spaces arise, over an infinite
field too. Evaluation on the old last position and on the new last two
positions has the same kernel by appending zero. The difference of the
image dimensions is determined by the state and letter. This verifies the
integer weights of Lemma 5.1. In Example 5.2 the target is the simple,
so a weight is the change in top dimension. It is one when an inverse
letter follows a direct one and zero otherwise, including the first step.

**Positive cycles.** A reachable cycle with word u and weight a permits
arbitrarily many repetitions. Its word has both signs by nilpotence.
Rotate to a sink v, so the word begins inversely and ends directly.
An entry path w is nonempty and ends in that same direct letter by the
state definition. Gluing the two sink vectors gives the exact sequence

    0 → S_v → M(w) ⊕ M(u^m) → M(wu^m) → 0.

Thus d_T(M(u^m))≤ma+d_T(S_v). For invertible H of size m with cyclic
vector z, map the positions in copy j to H^j z in the corresponding
spaces of M(u,H), starting at j=0 and sending the final sink to H^m z.
The kernel is one-dimensional at the sink. The resulting triangle gives

    d_T(M(u,H)) − d_T(Ω⁻¹S_v) ≤ d_T(M(u^m)) ≤ d_T(M(u,H)) + d_T(S_v).

Over K take m distinct nonzero diagonal entries. Their matrix admits a
cyclic vector, and M(u,H) is a sum of m nonzero modules even if u is a
proper power. Therefore m≤ma+d_T(S_v)+d_T(Ω⁻¹S_v) for every m and a≥1.
This is the step that rules out cycles of weight zero.

For N states, deleting t shortest closed subpaths removes at most Nt
letters. The remaining path has at most N−1 letters and still represents
a detected string. Thus dim M(w)≤N d_T(M(w)). Apply the other side of
the displayed inequality to an indecomposable band, using the cyclic
vector of its Jordan block. The extra d_T(S_v) is absorbed since the
band is detected. Thus N(1+max_v d_T(S_v)) works in the basic case over K.
Additivity and the field reduction give the general bound. For T the sum
of a finite weak system,
d_T(X)=Σ_S (dim_k D_S) h_S(X), so Theorem 3.4 applies.

## Counting endpoints

**Excluding bands.** Theorem 5.5 now permits use of the dimension test.
Over the original k, a band member X with parameter k[t]/(f), for f a
power of an irreducible with nonzero constant term, would give indecomposable
bands X_j with parameters k[t]/(f^j). Multiplication by f^{j−1} gives
nonsplit sequences 0 → X → X_j → X_{j−1} → 0 for j≥2. Every restriction
H(X_j,Y) → H(X,Y) to the submodule vanishes for a member Y. For Y=X a
nonzero restriction would be a stable unit, hence an ordinary unit by
locality of End(X), splitting the inclusion. Exactness makes
H(X_{j−1},Y) → H(X_j,Y) surjective. Thus h_Y(X_j)≤1 for every Y
despite unbounded dimensions. This contradiction excludes bands in **any**
string presentation of B.

For a string member X the dimensions of X and each arrow image Xa are
multiples of dim_k D_X. They are modules over the local End(X) with residue
division algebra D_X. The difference dim X−Σ_a dim Xa is one, by counting
letters. Hence D_X=k. This proves Lemma 6.3 without any assumption of
absolute indecomposability.

**Lower bound.** With the presentation above, let Uᵢ=eA/Ŵᵢ at a vertex v.
Evaluation on the generator gives

    H(Uᵢ,X) ≅ ker(Xe → X, x ↦ xaᵢ) / Xζᵢ.

Indeed a map into the regular module sends the generator into (rad A)e
since it kills e soc A. Its possible values modulo the socle are exactly
Lᵢ=Bζᵢ. This accounts for all factorizations through projectives. For
a string X, grade its successive basis vectors so that bᵢ has degree one
and the other arrows have degree two. Every nonzero zbᵢ for a basis
vector z is the lowest homogeneous term of zζᵢ, and these terms are
distinct basis vectors. Thus dim Xζᵢ≥dim Xbᵢ, including the zero slots.
Consequently

    Σ_i dim H(Uᵢ,X) ≤ 2 dim Xe − Σ_i (dim Xaᵢ + dim Xbᵢ) = m_v(X),

where m_v counts endpoints at v, a simple counting twice and a loop
contributing at both incidences. Both Uᵢ are nonzero B-modules. Detection
gives Σ_{X in 𝒮} m_v(X)≥2, even if the two test modules coincide.

**Upper bound in the source.** At 1459–1471 the members extend to K
with stable endomorphism field K and all cross stable Hom spaces still
zero. Lemma 4.2 for their sum gives detection there, and Theorem 5.5
gives generation.
A string retains its endpoints. For a local Nakayama algebra any two
nonprojective indecomposables admit a nonzero stable map from the longer
onto the shorter, so the size is one. In the remaining connected case
Chan–Liu–Zhang, [arXiv:1909.04440v1](https://arxiv.org/abs/1909.04440v1),
`arxiv-source.tex` 335–348, Corollary 2.3, supplies the exclusion of
τ-period one required by Antipov–Zvonareva (`stab.tex` 185–203,
1314–1403, Lemma 7). The lifted arrows above give the requisite stably
biserial presentation. Their upper bound is two endpoints per label.

### A direct check of the upper bound over k

This alternative argument is `proved/agent`. It uses the common initial
segment argument of Antipov–Zvonareva and the grading of Chen–Xing–Zhang.
It avoids both the period condition and a case analysis of the products
in the socle. Fix a string presentation of B with the given idempotents.

If the simple at v occurs, any other endpoint there gives a nonzero stable
map to or from that simple, by the epimorphism observation or its dual.
Consider only nontrivial strings. Call an endpoint a top if the incident
arrow points away from it, a sink otherwise. Two tops at v cannot use the
same arrow. Orient the two words starting there. At the first divergence,
for each sign at most one continuation is possible, so one can project
onto the common prefix on the side ending or continuing directly, then
include it on the side ending or continuing inversely. The discarded tail
on the first side and the prefix on the second are submodules. Identical
whole words are excluded by distinctness, or, for two ends of the same
string, by the impossibility of a nonempty reduced word equal to its
own inverse. The map sends the initial top vector to the other top vector.
A map from a projective-free module through projectives is zero on tops,
as its components into indecomposable projectives land in their radicals.
This contradicts orthogonality, or scalar stable endomorphisms for two
ends of one member. Duality excludes two sinks using the same arrow.
Duality is valid here since A is selfinjective and interchanges the two
directions of detection.

It remains to rule out two tops x₁,x₂ using distinct arrows a₁,a₂ and
a sink y of a member M, all at v. The reverse case follows by duality.
Take Wᵢ=aᵢB and form Lᵢ as above. The rank-one map sending xᵢ to y,
zero on all other basis vectors, factors through the simple. It is zero
stably by orthogonality, or by square-zero nilpotence if the source is M.
In a factorization through a free module, every coordinate of the image
of xᵢ lies in (rad A)e and kills Ŵ_{3−i}, since xᵢ does. Therefore
y belongs to both ML₁ and ML₂.

Apply Lemma 6.2 to the opposite algebra with the prescribed decompositions
Re=L₁⊕L₂ at each vertex. This gives a second string presentation with
incoming arrows cᵢ generating the Lᵢ as left ideals. A zero Lᵢ is already
impossible. Match the new arrows bijectively with the old ones by nonzero
coefficients modulo R² between each pair of vertices, and rescale. For
each match c=b+h, grade the original string M with b of degree one and
all other arrows of degree two. Every term of h has degree at least two.
As before, the vectors zc for zb≠0 have independent lowest terms zb.
Thus dim Mc≥dim Mb. Summing over the matching gives equality since M is
a string in **both** presentations and each sum is dim M−1. There is
equality for each pair, so these zc form a basis of Mc. In any nonzero
combination the lowest homogeneous part lies in Mb, since the lowest
terms of smallest degree cannot cancel. In particular an original string
basis vector belonging to Mc belongs to Mb.

Now MLᵢ=Mcᵢ. The vector y would lie in the images of two distinct original
incoming arrows. A sink endpoint has only one incident edge and each arrow
image is spanned by the corresponding string positions. This is impossible.
This argument allows parallel arrows, loops and repeated occurrences of v.

### Stable partners

The bounds force exactly two endpoints per vertex for the presentation
used in the lower bound. Summing gives 2|𝒮|=2s_np(A), block by block.
For any Artin partner Λ the ordinary nonprojective simples form a finite
weakly simple-minded system. Indeed a nonzero projective-free module
has a simple quotient, necessarily nonprojective, and the quotient map
survives stably. Orthogonality and the division rings are immediate.
Any additive stable equivalence transports all these properties, so
Theorem 6.5 gives Corollary 6.6 directly. No triangle compatibility is
required. For a k-linear equivalence the nonprojective simples of Λ
also have endomorphism ring k. Compare Koenig–Liu,
[arXiv:1009.1427v1](https://arxiv.org/abs/1009.1427v1),
`arxiv-source.tex` 693–697, 1461–1476, and Chen–Xing,
[arXiv:2611.05889v1](https://arxiv.org/abs/2611.05889v1),
`QM-stable-closure.tex` 1228–1266. Only weak detection needs transport.

## The nonselfinjective example

For A=k[x,y]/(x³,xy,y²), T=A/soc A, the socle is spanned by x²,y.
Maps from a projective-free X into A land in xA⊕yA. The quotient to T
kills yA and on xA≅T induces multiplication by x. Thus H(X,T) is the
cokernel of x on Hom(X,T), of dimension equal to the kernel dimension
dim Hom(X,soc T)=dim top X≥dim X/4. In particular H(T,T)=k.

Example 5.6 uses the Artin definition of Koenig–Liu (arXiv:1009.1427v1,
`arxiv-source.tex` 256–302, 345–385, 1461–1476). The class of T is 2
in the stable Grothendieck group ℤ/4. For a direct check, the simple
cannot be a node. Its nonsplit inclusion into T as the socle cannot factor
through projectives since soc A kills T, ruling out a projective middle
term in its left almost split sequence. The extra terms allowed at each
generation step therefore have even length. In a step with middle Y⊕P
and P projective the new indecomposable Y still has even length, by
induction. Additive closure then retains only such indecomposables by
Krull–Schmidt. The simple is missed. This example limits the generation
test outside selfinjectivity and is consistent with both conjectures.

## Frobenius parts

**Deduction for this thread (`proved/agent`).** Let A and Λ be
finite-dimensional algebras over a field k with a k-linear equivalence
of stable module categories. If the Frobenius part of A is split biserial
then s_np(A)=s_np(Λ). It even suffices that the Frobenius part of the
node-free model of A be split biserial. In particular every split biserial
A satisfies C5 with every such partner.

Here the Frobenius part is the selfinjective endomorphism algebra of a
basic sum of the indecomposable projectives P for which every positive
Nakayama iterate νⁱP is projective. Work with left modules again. Use
Changchang Xi and Jinbi Zhang, [arXiv:2207.10848v5](https://arxiv.org/abs/2207.10848v5),
`arxiv251013.tex` 217, 256–262, 487–531, 853–869, 885–887. The v5 TeX
title at 124 is *New invariants of stable equivalences and Auslander–Reiten
conjecture*. The abstract page retains *New invariants of stable equivalences
of algebras*. The field restriction in their Frobenius-finite
theorem enters at the last
representation-finite step, which we replace here. See also the
[earlier audit of Claim 11](2026-08-05-221636-representation-finite-and-frobenius-finite-audit.md).

1. **Corners.** If C is split biserial and e an idempotent, eCe is
   split since rad(eCe)=e(rad C)e by nilpotence and the split semisimple
   quotient. For a primitive summand f of e write f rad C=U+V as in the
   definition. Then f rad(eCe)=Ue+Ve. Every eCe-submodule H of Ue
   satisfies H=(HC)e, so these submodules form a chain. Similarly for
   Ve. Their intersection is (U∩V)e, simple or zero by the same argument.
   Apply this also on the left. This proof works over the given k.
   Compare Külshammer, `publication.tex` 116, 183–194, for the corner
   theorem over an algebraically closed field. The Frobenius part of a
   split biserial algebra is itself such a corner up to opposite and
   Morita equivalence, by the choice of projectives.
2. **Nodes.** Xi–Zhang replace A and Λ by node-free models A′ and Λ′
   preserving stable equivalence and each s_np. Their proof at 516–531,
   especially the equality of endomorphism algebras at 530, identifies
   the Frobenius part of A′ with a corner of that of A for basic choices.
   This assertion is stronger than preservation of representation
   finiteness. To see the relevant point, write I for the trace of the
   nodes in A and J for its left annihilator. In their triangular model,
   ν permutes the finitely many ν-stably projective indecomposables by
   injectivity on projective isomorphism classes. A projective
   (P,I⊗_{A/I}P) goes under ν to (ν_{A/I}P,0). Subsequent iterates stay
   supported on A/I, and periodicity forces this for the starting module
   too. A projective (0,Y) on the A/J side cannot be injective because
   its injective envelope has first component Hom_{A/J}(I,Y)≠0. Here
   A/J is semisimple and I contains each of its simple types.
   Thus the sum has the form (U,0) with U projective over A/I and
   I⊗_{A/I}U=0. Lift U to an A-projective Q with U=Q/IQ. Since I²=0,
   I⊗_{A/I}U≅I⊗_A Q≅IQ and hence U=Q. Its socle avoids the nodes
   since the trace in U is IU=0.
   Its top has the same simple labels by the Nakayama permutation, so
   Hom_A(U,I)=0. Hence Hom_A(U,A)=Hom_{A/I}(U,A/I) under the quotient
   map, and ν_A U≅ν_{A/I}U≅U. This gives the claimed corner.
3. **Transfer.** By Xi–Zhang at 853–869 the two node-free Frobenius
   parts are stably equivalent, and equality of their nonprojective
   simple counts implies equality for A′ and Λ′. The part on the A′
   side is selfinjective and split biserial, so Corollary 6.6 applies.
   If this part is zero or semisimple both stable categories of parts
   vanish and both counts are zero. Transfer back through the models.

This deduction concerns the **count**. It asserts no generation theorem
for the nonselfinjective A, as Example 5.6 illustrates.

## Canonical implications

* [Claim 94](../CLAIMS.md#94-generation-tests-for-orthogonal-systems)
  records the two general tests, including the unbounded obstruction.
  The realization assertion of Claim 57 and the singleton information in
  Claim 41 remain separate.
* [Claim 95](../CLAIMS.md#95-simple-counts-for-split-selfinjective-biserial-algebras)
  records the split selfinjective theorem and arbitrary Artin partners.
  Together with Proposition 4.4 it includes the old local stably biserial
  count in Claim 20. Claim 20 retains the identification of the modules
  in its other cases. The Galois character statement in Claim 32 for
  nonsplit forms goes beyond this theorem.
* [Claim 96](../CLAIMS.md#96-simple-counts-from-a-split-biserial-frobenius-part)
  records the Frobenius-part deduction separately. The general conjectures
  remain open in the ARS and paper-conjecture catalogs.
