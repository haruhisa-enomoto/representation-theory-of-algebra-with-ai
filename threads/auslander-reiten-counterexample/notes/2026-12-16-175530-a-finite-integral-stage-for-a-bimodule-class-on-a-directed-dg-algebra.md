# A finite integral stage for a bimodule class on a directed dg algebra

Date: 2026-12-16T17:55:30+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

This gives the part of the [ordinary lifting construction](2026-12-16-161808-lifting-through-an-ordinary-finite-stage-for-a-hochschild-class.md) needed for a directed dg base over ℤ. Only the first differential of the filtration is needed. We state the sign information for the case of a single surviving summand, where it suffices. Use left modules and cohomological shifts.

Let B be a nonpositive dg algebra on a finite ordered set of vertices with scalar diagonal, all other arrows strictly increasing and all complexes bounded finite free over ℤ. Let F be a B-bimodule represented by a bounded nonpositive complex of finite free abelian groups and

    η:B → F[3]

a derived bimodule morphism. Write F also for its derived tensor functor. Then there is a finite free ordinary algebra A over ℤ with a quotient onto H⁰B. For H⁰B-modules X,Y finite free over ℤ, inflated to A, there is a cohomological spectral sequence with first page

    (j,n) term     H^(n−2j) RHom_B(FʲX,Y),              j≥0,                       (1)

where n is total degree, converging to Extⁿ_A(X,Y). Its first differential (j,n)→(j−1,n+1) is the sum, with tensor and shift signs, of precomposition with the j maps

    Fᵃ η Fᵇ,             a+b=j−1.

Each insertion occurs once with coefficient ±1. All assertions hold after extension to any commutative k. The construction is fixed independently of X,Y. A line at a specified vertex of X is still a line at a specified vertex after inflation.

## 1. A dg extension with only one change to the differential

Use the relative bar-cobar resolution P→B over the vertex ring D. It is the tensor dg algebra on letters given by strings of nonidentity entries, a string of length r placed with degree the sum of its degrees minus r−1. The differential uses the internal differential, composition of a consecutive pair, and a cut into two strings. Thus P is nonpositive, directed and finite free. For the resolution assertion, filter by total number of original nonidentity entries. Composition lowers this number, and for a fixed string of length ≥2 the complex of choices of cuts is contractible by toggling the first cut, with the usual tensor signs. Only lengths 0 and 1 remain, mapped identically to B in the associated filtration. The same proof works after base change.

Pull F and the class back to P with its augmentation to B. A bimodule resolution of P is given by the triangle

    Ω¹_P → P⊗_D P → P → Ω¹_P[1].

Here Ω¹_P is the kernel of multiplication, graded free relative to vertices on differentials of the generators, by cutting a word at each possible letter. Its differential is the cut derivative of the differential of P. Filtering the generators by their original lengths shows this is a projective cell module, since the part at fixed length uses just the internal differential on the bounded free coefficient complex. The middle term has no maps to F[3] nor F[2] in the derived category, by the degree bound. The class is therefore represented by a map Ω¹_P→F[2], or equivalently a closed D-linear derivation δ of degree two from P into F. The rule is to apply the map to the universal differential of a word.

Use the dg algebra

    T = P ⋉ F[1]

with the ordinary square-zero product and the additional differential from P to F[1] given by δ. The shift signs in the left action make the degree-one Leibniz rule exactly the degree-two derivation rule for δ. Closedness gives square zero of the differential. The quotient T→P induces an isomorphism on H⁰ since F[1] is strictly negative. All terms remain bounded finite free.

## 2. Counting letters of the ideal

For clarity take the two-sided relative bar for P⊗ᴸ_T P. The internal entries consist of suspended reduced P entries and F[2] entries. Call an entry of the latter kind a mark. At fixed mark count j, ignoring the parts increasing that count, the complex is

    D_P ⊗_P ( F[2] ⊗_P D_P )^⊗_P j,                                     (2)

where D_P denotes the two-sided bar of P. Indeed strings of ordinary entries occur in each of the gaps. At the sides of a gap the bar differential acts by the corresponding module actions. Adjacent marks multiply to zero, and neither endpoint acts on a mark by sending it to the quotient. Thus the complexes (2) represent the derived powers Fʲ[2j]. For j=0 the power means the identity.

The only remaining differential replaces a single reduced P entry by δ of that entry, introducing one mark. In one gap this is the class η. More explicitly, after applying the two bar augmentations on its output it is the length-one bar cochain obtained by applying δ to the sole reduced entry. This is the representative of η from §1. The comparison to the resolution there takes a length-one bar symbol to its universal differential and positive lengths above one to zero, with the chain condition in length two given by Leibniz. In a word with j−1 marks there are j gaps. In the derived category the insertion is consequently the sum of the j indicated tensorings of η. One can check this by applying the gap comparison in the chosen gap and using the bars in the remaining gaps for the outer derived tensors. The map in the chosen gap has target the two bars around the new mark, a resolution of its coefficient, which is why augmentation there detects the class. All resulting signs are the ordinary ±1 from shifting suspensions.

Apply the resulting functor to X and then derived Hom into Y over P. Adjunction computes RHom_T(X,Y) this way. To justify the filtration with no completion issue, use the bar itself tensored on the right with X, retaining the left free P. This complex has a filtration by number of marks at least j. Its j-th piece starts in cohomological degrees ≤−2j, and the remaining intervals have nonpositive degrees. It has projective cell models over P, explicitly the residual bar words with left P free and coefficients free over the vertices. Equivalently for the derived Hom calculation take the normalized T bar resolution of X with target Y. Both endpoints act through P. The same word count after dualizing gives the indicated first page. The cochains in any one degree see only finitely many lengths since each suspended internal entry has degree at most −1. Thus the increasing mark filtration on cochains is finite in each degree. Taking the differential that decreases the mark count by one proves (1) for T. Restriction from B to P preserves the entire calculation by the quasi-isomorphism in §1.

## 3. The ordinary quotient

Use the [ordinary line and its right adjoint](2026-12-16-103232-the-finite-line-is-a-semiorthogonal-extension-by-disks.md#1-the-top-and-the-bottom) for T on an interval [−m,0] containing its support, m≥1. Its ordinary algebra A has the homogeneous T actions and a differential arrow from each level to the next, with Leibniz and square-zero relations. In the column with source zero the surviving basis is that of T. In a column with source j<0 use b and ∂ₘ b for each homogeneous basis entry b of T^(i−j), −m≤i≤j, where ∂ₘ denotes the differential arrow of the module. Indeed before cutting there are the two normal forms b, b∂ₘ or b, ∂ₘ b, related by a triangular change. The lower cut in those columns just removes the pairs with lower entry below −m, and the top cut in column zero leaves precisely the regular dg module. This proves finite freeness even with a differential in T. In particular all non-top columns totalize to contractible complexes.

Place a module over H⁰T at the top only. This is inflation along the quotient A→H⁰T. Ordinary derived maps between these modules agree with those over T. Here is also the argument for arbitrary base rings. For any line module V and top module Y, ordinary maps V→Y and maps in degree zero from the totalization to Y both identify with maps from H⁰ of the totalization to Y over H⁰T. Negative maps vanish by connectivity. For a projective V the comparison is an isomorphism in all positive degrees by the column description. Totalization is exact on short exact sequences into triangles and the long exact sequences therefore extend the comparison by dimension shifting to every V. In particular the top vertices, including any specified line, are preserved.

The constructions in §§1–3 can be made once over ℤ. All bar arguments use free terms and bounded filtrations in each relevant degree. The projective cell models used for bimodule maps are finite over the directed base. Nonpositive models have H⁰ commuting with arbitrary base change by right exactness. This proves the assertion.
