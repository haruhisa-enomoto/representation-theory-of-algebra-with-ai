# Two lengths of equations suffice to store the coefficient matrices directly

Date: 2026-12-12T17:40:28+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Work over 𝔽₂ or any extension of it. This is a simpler version of the [expanding matrix construction](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md) for [Gorenstein symmetry](2026-12-12-164804-a-finite-dimensional-counterexample-to-gorenstein-symmetry-over-every-field.md). Keep the [presentation in the guide](2026-12-12-170353-reading-the-gorenstein-symmetry-construction-over-the-two-element-field.md#the-single-ordinary-presentation-to-use) with the changes below. There is no division into indexed and scalar equations, no need to construct a circuit describing its own coefficients and no restriction on which tags are used for the names. The same argument works with any further defined letters as in the path construction there.

The point of having two lengths is as follows.

* Only relations of length two have to be evaluated letter by letter on a general incoming column. Write the data for that evaluation literally in the longer list.
* For **every** length, the two equations killing the ends of a step are imposed on an entire column of arrows. Thus a long relation tested on an extra input or output can be handled with its actual coefficient operator left in place.
* The numerical data of the long list and of all dependencies can consequently be set after both lists are complete.

We describe the change in detail since retaining a requirement to expand a long coefficient operator in matrix units would reintroduce the problem.

## The two lists

Use s=8 positions per tag, short length 2 and long length l=4s. Fix a sufficiently long line first, with D steps, then m sufficiently large depending on D. Use

    H = ⨂_{a=1}^D (Wₐ ⊗ W′ₐ),         Wₐ=W′ₐ=(kᵐ)^{⊗s}.

Here the factors W are active, the factors W′ auxiliary. Changing from two successive halves to these pairs is just a permutation. Continue to write Pₐ for first-tag projection on Wₐ and P_* for the first basis projector on H. The G variables, the extractors gₐ(y), the rows Bₐ, the column C and the [definitions for the required paths](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#producing-the-paths) are unchanged. Write d for an outside matrix unit and also for the scalar letter representing its old arrow. A scalar letter for a°, bₐ or d acts as identity on H times the old arrow.

For an interval I of length 2 or l write q_I for the matrix on its active slots with one row for each equation of that length, padded as usual by the identity letter u. Use distinct row indices and fill the other rows by zeros. Column indices are words read in chronological order. The constant Q_I is prescribed by

    Q_I = q_I ⊗ projection to the first auxiliary vector on I,

extended by the identity off I. Impose the test Q_I G_I=0 as before. Omit all row projectors R_I. For every interval J, use the quadratic laws

    ∑_{I⊆J} N_{t,J,I} Q_I = 0,                                       (1)

with I ranging over the two lengths and equality allowed. Take the N blocks on **all** active slots, tensored with first-vector projection on **all** auxiliary slots. Their rows, read as tuples over I, span the kernel of

    (v_I) ↦ ∑ v_I q_I

on the active row spaces, with q_I extended by identity on the other active slots. A number of block rows t equal to the number of eligible I suffices by dimension. These prescriptions make (1) true. Even the entries of q_I need not be known when writing (1).

Replace the tests for the two old relations yₐ(a−1)°=0 and bₐ yₐ=0, formerly separate for each tag y, by

    Gₐ (a−1)° = 0,                 bₐ Gₐ = 0.                         (2)

They are equivalent on the specified matrices since the tagged arrows occupy the individual rows of a column. Retain the individual gₐ(κ) in the tests against B for a uniform constant κ, and similarly for vertex letters. Use both lengths on every placement, with the same slides and outside equations as before.

## A constant on a set of paired slots

Use the following one construction on the paired slots in I for Q_I, and on all paired slots for N. For a prescribed zero-one matrix M on their active coordinates introduce a constant Z, diagonal on the indicated paired slots, whose value at (x,y) is M_{yx}. Include Z²=Z and commutation with the diagonal units of these positions. Include commutation with every single-position unit outside these paired slots. Give the numerical prescription by the incoming columns as for the other uniform constants.

The desired operator with the auxiliary projection is obtained by

    (x,0) ↦ ∑_y (x,y) ↦ ∑_y M_{yx}(x,y) ↦ ∑_y M_{yx}(0,y) ↦ ∑_y M_{yx}(y,0),

with other auxiliary inputs killed on the first step. The first and third operations are products of single-position sums of units. The last is a product of exchanges ∑ E_{ij} E′_{ji} on corresponding positions. Name products by binary equations and use ordinary sums of units. All these equations on constants are short. The first auxiliary projection on the chosen slots may be named by binary products too. Include the short equations saying the resulting operator is unchanged by this projection on either side.

Include commutation of G_J with each such mask Z for a Q_I with I disjoint from J. Here and below singleton J means a single step. Use the long list for these commutations. The other required commutations with G_J follow from the product definitions on I. Keep the long commutations of vertex letters Z_v and scalar letters d with all uniform constants, and include these also for the scalar letters bₐ and a°. The short laws of Z_v on the position units and P_* are retained.

There is only **one more equation per short interval**. If Z is the mask of its Q_I, impose in the long list

    Z = ∑_{x,y} (q_I)_{yx} E_{xx} E′_{yy},                            (3)

where each factor on the right is written out in single-position units, 4s letters altogether. The mask of a long interval and the N masks have no such equation.

For specificity, take the single-position controls used in the paths as sums of units with their prescribed entries. Leave room for the additional defined letters in the paths and all their intermediate definitions. For fixed D and the exchange size d of the path construction, all names other than the individual position units and the unused tags can be chosen in number bounded independently of m. In particular (3) uses no intermediate names. The position units use O_D(m²) tags. Take m large and a multiple of the exchange size. The lists fit. Indeed slides and unused tags have O(mˢ) rows, the unit laws and their commutations O_D(m⁴), and the remaining families have at most O_D(mˢ) rows, including the tests indexed by one tag. Even the short row space has size m^{2s}. An arbitrarily large sum is one equation.

Thus first choose all names and write the short list. Its coefficients are independent of the numerical mask values. Compute its q_I. Write the long list, including (3), and compute its q_I. Then compute (1) by ordinary row dependencies over 𝔽₂. Put these data in the incoming column equations. Their internal tests use the names of the constants, so neither list changes. Over an extension field the same dependencies still span by base change.

## Why the new equations have zero normalized values

Use the [same partial dependencies](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#partial-consistency-and-normalization), in particular **all** dependencies within the line. Keep the comparison with an incoming common column just for short equations on constants, including their slides. Normalize the outside equations, slides, short constant laws, support conditions, ordinary position intertwinings and G_J splits by the [line calculation](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#normalization-at-the-inverted-maps) and the [outside normalization](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md#normalization-on-the-new-representation). None of these steps uses an expansion of Q_I. We explain the additional zeros.

Use the following observation on the common blocks. If an assigned value V commutes with the single-position diagonal units on a mask's slots and

    V = Z V + V Z,

with Z acting on target and source respectively, then V=0. Indeed V is block diagonal in these coordinates. Each block sees the same scalar 0 or 1 on its two sides.

For any of the imposed commutations of a mask with a scalar letter, a vertex letter or a G_J on disjoint slots, take V to be the value on the commutator. Commuting through the mask's diagonal commutations gives the diagonal condition and commuting through Z²=Z gives the displayed equation. All other values in these comparisons have already been normalized to zero. This proves the required zero, and the product rule gives zero for the corresponding commutations with the named binary products. When using the latter as consequences, one can impose the commutations with the intermediate products on the long list and normalize them one definition at a time. Only products off J are needed for G_J. In particular moving Q_I through a later disjoint G_J costs a bounded number of letters.

In (3) call the right hand polynomial T. In the position-unit laws it is an idempotent commuting with the indicated diagonal units. Commuting (3) with the diagonal units shows its value V is diagonal there. Using

    Z²−T² = Z(Z−T) + (Z−T)T

and the two idempotences gives the same equation on V since T and Z agree on the prescribed representations. Thus (3) has value zero too. As a result, for **short** I the binary definitions and (3) give the literal matrix-unit expression of Q_I with zero assigned error. This follows also by expanding the four operations on basis units. All positions involved are among the 4s positions of I.

## Reading the assignments

Write Λ_I for the normalized value on Q_I G_I=0. As before, the endpoint projectors and input first tags follow from support and splits, and outside the paired slots of I the value commutes with every position unit. On the auxiliary slots of I both sides are supported on the first vector, by the projection equations for Q_I and the auxiliary intertwinings of G_I.

For J containing I, write J₊ and J₋ for the later and earlier remainders. Splitting at most twice and commuting Q_I through G_{J₊} gives the value

    G_{J₊} Λ_I G_{J₋}

on Q_I G_J. Here the external factors use the old target and source representations. Apply (1) to G_J and read on first auxiliary vectors. We get exactly the row dependence argument of the [line calculation](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#the-induced-old-assignment). It kills every unassigned row already for J=I, by the dependency supported on that one row. On taking first tags for the active inputs it gives all line dependencies, since each row outside I fixes the earlier and later tag words in its context. Hence Λ_I has exactly the shape of the substitution of the old assigned values on the equations of I.

The values on (2) have the input first tag on slot a and commute with every position unit off that slot. Their endpoints are the declared old ones. Thus they read one old value per tag and have exactly the required column shape. Multiplication by a tag extractor gives the value of the former individual tests. For the second equation one commutes bₐ with the extractor, with zero value. This gives the same comparisons as before for a single step with outside arrows, including bₐ yₐ(a−1)°.

Consider the remaining comparisons on a line relation f on I with first step a and last step z. For the extra input, evaluate

    Q_I G_I (a−1)°

first by the test Q_I G_I and then by splitting off Gₐ and using (2). Read the given row of Q_I on first inputs. On the second calculation Q_I is a **left context of a relation**, so its numerical action gives exactly the coefficients of f with the later arrows acting on the target. This proves the old identity comparing f(a−1)° with killing its first arrows. For the extra output use

    b_z Q_I G_I,

commuting b_z past Q_I with zero value and splitting off G_z. The second equation of (2) gives the comparison with killing the last arrows. Neither calculation extracts a polynomial expression for Q_I.

For a short constant equation f applied to the common incoming columns, the literal replacement from (3) is available. Multiply by the extractor for its row. Using the split and position intertwinings gives the sum of the two-step products of g's with the coefficients of f, with first projections on the two auxiliary slots as well. On the right multiply by the corresponding B, appending an outside unit if a Z_v occurs. The projections fix the output of B. Move the two g's successively through B using the individual incoming tests. The result is B at the last vertex times the short constant law, specialized to the label in the case with Z_v. That law has zero value. Reading each column gives the required old comparison, exactly as in the [outside argument](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#reading-the-normalized-values). No other comparison with an incoming common column at an entire line relation is required.

The word lengths in these arguments have a bound independent of D and m. For (3) and the short expansion only 4s positions are used. For intertwinings, products and interval decompositions one checks an individual law or a split into at most three pieces, using the previously normalized values. In particular there is no need to expand an N or a product over all inactive slots. Take D greater than these fixed costs and the earlier [padding costs](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#normalization-at-the-inverted-maps), increasing it before choosing m. The [simple-pair argument](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#simple-endpoints) is unchanged since the new laws are on the line, of lengths at least two, and the outside equations have not changed. In particular the only linear terms affecting that argument are still the outside ones.

The degree −1 lifts of (2) use the same columns of old symbols and those of Q_I G_I use the added auxiliary projector. All other new equations are literal equalities on the substituted matrices before quotienting the old free path algebra. The two [assignment hypotheses](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md#a-hypothesis-on-assignments) therefore hold. The path definitions and the rest of the construction apply without change.
