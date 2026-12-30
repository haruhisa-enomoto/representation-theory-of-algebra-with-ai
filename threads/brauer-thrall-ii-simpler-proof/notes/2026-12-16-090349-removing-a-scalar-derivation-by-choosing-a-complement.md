# Removing a scalar derivation by choosing a complement

Date: 2026-12-16T09:03:49+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

This replaces Sections 3–5 of [the Artin companion](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md). A scalar derivation on three rows affects only the choice of a complement in a short exact sequence of vector spaces. We can change that complement by an automorphism of the column space. All other labels stay in the problem, including those with unequal residue fields.

We use the local description and passage to subfunctors from [Tang](https://hexagonmath.org/2612.00327v2) and the matrix methods of [Roiter–Sergeichuk](https://arxiv.org/abs/0709.2455v1). The Hexagon submission declares no human author. See [the source details and flag test](2026-12-16-033453-two-shifts-and-normalization.md).

## 1. Setting

Let K be separably closed and D/K finite. Work with a finite list of nonzero D-spaces F(i), called the fibres of the labels, and K-subspaces of D-linear operations, closed under composition and including the identities. These form the effective category from [Section 1 of the Artin companion](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md#1-where-the-field-changes). The labels are pairwise nonisomorphic and have local endomorphism rings. Take finite sums. Assume discreteness, meaning finitely many isomorphism classes of matrices U→F(X) under changes of U and X for fixed X and dim_D U.

We recall the [small fibre calculation](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md#2-the-small-fibres). The residue division algebra L of each label is a finite purely inseparable field over K, since its center is separably closed. Put E=LD in an algebraic closure. The unique simple L–D-bimodule is E since the kernel of multiplication L⊗_K D→E is nilpotent. Write l=[L:K]/[D:K] and f=[E:D]. If the layers of the fibre for the radical of the endomorphism ring have lengths m_j as bimodules, then

    f² Σ m_j² < 4l.

Indeed in each layer of n copies choose an arbitrary D-subspace of half its dimension, for even n. Lift their direct sum in a splitting of the filtration. Isomorphisms induce simultaneous equivalences under GL_n(L) on the layers. The product of the Grassmannian cells has K-dimension [D:K] n² f² Σ m_j²/4, strictly less than the dimension of this group by density of K-points and the common scalar stabilizer.

Since f²/l=[E:L][E:D], for L=D we get up to three one-dimensional layers, called positions. Otherwise there is just one position E and the own ring is L by effectiveness. One field contains the other with index p=2 or 3, the characteristic. Operations between such an unequal position and ordinary positions are full independent D-linear entries on a segment. For L⊃D both E and its D-dual are lines over L. For L⊂D use the scalar lifts at the ordinary end to get every coefficient at the leading position. In either case shifting and subtraction give all entries on the segment.

For L=D use the cyclic basis of [the split proof](2026-12-16-084514-discrete-subspace-categories-by-finite-cyclic-gradings.md#1-rows-and-operations). The residue a acts by a on each layer. On three positions multiplication by scalar lifts gives all multiples of the last unit and a D-linear space of adjacent entries. Thus the only possible failure of ordinary scalar action is at a triple t with tied shift. There the own ring is

    a 1 + b N + c N² − δ(a) T,       N=E₂₁+E₃₂,       T=E₃₂,       a,b,c∈D.

Indeed the unique lift of a with first column a e₁ is multiplicative by uniqueness, so δ is a K-derivation.

**Proposition.** At t replace δ by zero, leaving every other operation space unchanged. The isomorphism classes before and after the change are in a direct-sum preserving bijection at every matrix shape. Corresponding classes admit a common representative. In particular discreteness and finite type transfer. The replacement can be iterated.

## 2. Two facts about other positions

The rectangle argument of [the split proof, Section 1](2026-12-16-084514-discrete-subspace-categories-by-finite-cyclic-gradings.md#1-rows-and-operations) still applies. In a cross space H between ordinary labels every entry strictly below or to the left of a supported entry is independently available with arbitrary coefficient. Only two tied ends need comment. Both NH and HN admit arbitrary D-multiples in H, by using respectively the target lift a 1+δ(a)E₂₁ and the source lift a 1−δ(a)E₃₂. Thus the shifted rows in that proof still give all the strict entries. The diagonal test on triangular matrices sees only the heads. Multiplying by scalar lifts now gives D-linearity of H since the error is on strict entries.

In particular, for any operation g from another label into t, or h from t to another label,

    T g and h T are available operations.

Consequently the replacement defines a category. Products returning to t through another label lie in the unchanged radical.

We need a second fact. For each position q of any other label at least one of the following entries is available separately with every D-linear coefficient.

    first position of t → q,           q → last position of t.

If q is comparable with the middle of t, shift the comparison. Every position of another triple is comparable with that middle by the four-line test of the split proof. At a single position, any comparison suffices. If there were none, use n copies of t, m of the single label and source dimension 2n. The acting group dimension less the parameter dimension, divided by [D:K], is

    n² + l m² − 2 f nm.

Taking m=fn/l after clearing denominators contradicts strict positivity since f²≥l.

On a double, a first position incomparable with the middle must be comparable with the last, and a second position incomparable with the middle must be comparable with the first. This suffices by the order on t and the corner entries. Here is why a position q of a double cannot be incomparable with two positions u<v of t. Use multiplicity D⁴ on t and D²⊕D² on the double. At u and q put the graph of a surjection from a hyperplane of D⁴ onto the first D². Do the same at v and q using the second D². In separate column blocks put the sum of two lines on the other double position and a plane on the unused triple position.

In any isomorphism the input on the second graph has zero output at u by incomparability and triangularity. Thus its column map into the first graph is zero. Reading at q forces the double head to preserve the second D². Reading the graph equations on the diagonal blocks, and the lines by intersection and projection, shows that the triple head respects both flags

    kernel ⊂ preimage of the line ⊂ hyperplane.

Choose these full flags opposite, leaving only diagonal transformations. The remaining plane has a varying cross ratio of the restrictions of the four coordinate forms, a contradiction.

## 3. Forget one complement

Put W=U*. A matrix records a system of K-subspaces M_i⊆F(i)⊗_D W by taking the subfunctor generated by its rows, using all operations. Every stable system occurs by choosing generators at the finitely many labels. Isomorphisms of systems are given by linear changes of W over D. We return to the multiplicities of X in Section 4.

Write M=M_t⊆W³. In place of M record only

    M⁻ = M ∩ T⁻¹M,           M⁺ = M + TM.

Both spaces are stable under both scalar actions. Indeed T commutes with either lift and the lifts differ by a multiple of T. The image NM⁺ lies in M⁻ since NT=0 and TN=N². By Section 2 every incoming map takes the other subspaces into M⁻, and every outgoing map takes M⁺ into the other subspaces.

Put C={z : (0,0,z)∈M} and let I⊆W/C consist of the classes y+C of middle entries of M. These are D-spaces. For **either** scalar action we have an exact sequence of D-spaces

    0 → I → M⁺/M⁻ → I → 0,
        z+C ↦ [(0,0,z)],          [(x,y,z)] ↦ y+C.

Indeed the left image is TM modulo TM∩M, and M⁻ consists of the elements of M with y∈C. On the middle space T is the projection to I followed by the inclusion from I. Thus M/M⁻ is a complement to the left copy for the original action. Conversely take the inverse image of any D-linear complement for either action. It is stable by the incoming, outgoing and radical conditions just proved. It recovers exactly the same two bounds since T maps the complement isomorphically onto the left copy.

**All choices for a fixed action are isomorphic.** Write A for the first projection of M. Since N²M⊆M, we have A⊆C. There is a surjection

    u:A→I,       x↦y+C   for (x,y,z)∈M.

It is well-defined since N(0,y,z)∈M when (0,y,z)∈M. It is D-linear and depends only on M⁺. For any linear s:W/C→A let π:W→W/C be the quotient and act on W by 1+sπ. This is invertible since (sπ)²=0. At every other position the correction either kills the input or lands separately in the required subspace, by the second fact of Section 2. In detail, a pure entry to the last position puts all input coordinates in C. A pure entry from the first supplies the whole tensor product with A at that position.

On M⁺/M⁻ the correction sends [(x,y,z)] to the class of (0,s(y+C),0), since x and the last correction lie in C. This is exactly the left copy of

    −u s(y+C),

by applying N to a lift of s(y+C) in the first position. In particular the correction preserves both bounds. Every difference of two splittings is obtained this way because u is onto. This proves the assertion.

Thus the isomorphism class of the recorded data determines that of the system for either action. Indeed a change of W carrying the data to each other transports a splitting, after which the displayed automorphism suffices. Taking direct sums commutes with recording the data. This gives the claimed correspondence on systems. We can also record both bounds simultaneously at several triples. A map h from one to another takes the upper bound into the lower one, since h, hT, Th and ThT are all available. The correction at one triple fixes the subspaces at the others.

## 4. The matrix shape and a common representative

For each label j write L_j for its residue field and put

    Z_j = Σ_i rad(i,j) M_i.

The minimal multiplicity of j in X is dim over L_j of M_j/Z_j. Indeed the matrix gives a surjection Hom(X,−)→M. Lifting bases of these tops gives a projective cover by nilpotence of the radical. Every such surjection is equivalent to this cover plus a zero map on extra representables, by projectivity and minimality. By Yoneda these changes are exactly the changes of X. This also proves that the system and the extra pure lower summands classify the matrix.

All Z_j stay unchanged. For j=t, the own radical kills TM and the incoming spaces are unchanged, so Z_t⊆M⁻ is fixed. For j≠t the maps h from t are radical and hT is again such a map. Thus the span of their images is the same on M as on M⁺. The two choices of M have the same K-dimension, proving equality of all multiplicities.

In fact use the same top generators. In M⁻/Z_t take a basis adapted to the image of (0,0,C). Both D-actions agree on that image and on the quotient by it, so the same basis works. Add common lifts in M⁺ of a basis of the right copy of I, taking their respective D-spans modulo M⁻ as the two splittings. Use the same generators elsewhere, and add any extra pure summands on both sides. This proves the proposition. A common representative can be chosen for simultaneous removal at several labels since the choices use separate rows and all Z_j stay unchanged.

## 5. Finishing the subspace theorem

After applying the proposition to all tied triples, use Sections 2–5 of [finite cyclic gradings](2026-12-16-084514-discrete-subspace-categories-by-finite-cyclic-gradings.md). Here are the changes over K.

1. An unequal label has one position, with row into E⊗_L V for its multiplicity space V over L. It participates in no paired operation. Nonzero comparison spaces have spanning images and zero common kernel by simplicity, so comparisons compose. A comparison through it between ordinary positions gives an independent entry. Choose the root of unity in K. Primary decomposition in the cyclic argument works since each irreducible polynomial has just one distinct root.
2. Use [finite approximations, Section 4](2026-12-16-083407-the-root-equation-by-finite-approximations.md#4-unequal-fields) at unequal projectives. Endomorphisms of a listed indecomposable form a division algebra acting on the multiplicity spaces. Its dimension over K divided by [D:K] is the normalized Euler value. The coefficients of the form are as in [the weighted calculation](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md#6-the-grading-proof-with-weights).
3. Apply [two restrictions, Sections 1–3](2026-12-16-082936-two-restrictions-of-a-graded-subspace.md). The unequal vertices are leaves and the normalized Euler values lie in {1,p,1/p}. Three successive restrictions suffice to use the same form for all three roots. This proves the discrete subspace theorem over K.

## Canonical implications

The Artin proof now uses the same finite cyclic grading and finite approximations after changing a complement at each tied triple. This route dispenses with normalization of paired coefficients, reduction to constants, the affine comparison and the separate comparison after restriction to equal labels. It gives common representatives at each shape without requiring their entries to lie in a field of constants.
