# Recording row dependencies by the inverse of one minor

Date: 2026-12-12T18:02:56+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

The [two lengths of equations](2026-12-12-174028-two-lengths-of-equations-store-the-coefficient-matrices-directly.md) work **over every field** with two small changes. This removes the encoding of digits, the weights and the size estimates on minors in the [earlier all-field proof](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md#encoding-the-dependency-matrices). The long equations still need no matrix-unit expansion. Use the same H with one auxiliary copy. All word lengths and numbers of operator names can be chosen independently of the field.

## Coefficients of the equations

Supply each Q_I as the sum of two zero-one matrices minus two more, using the diagonal masks of the two-length construction separately. For short I use (3) of that construction separately on their four masks. Use the original signs in all identities. The four masks cover integer coefficients of absolute value at most two, even when their images in the field coincide.

Here are explicit conventions guaranteeing this bound on *line* coefficients. Use separate fresh names for intermediate binary products and sums apart from the following sums, in which the words in the summation are distinct.

* The diagonal sums of units, the sum of the vertex projectors, the single-position sums of units with zero-one coefficients, exchanges, and partial transposes ∑ E_{ij} X E_{ij}.
* The literal diagonal sums for the four short masks. The summand for each selected diagonal coordinate is the ordered product of its individual diagonal units.
* The sums in an entry of a matrix product over an interval index, as used below. Use separate names for the blocks at different indices. Use separate names for the summands if necessary.

All of these sums occur opposite a single named letter, 1 or 0. A binary sum or difference has a fresh left-hand name. The other laws compare a single word to another word or zero, or are tests of the outside laws, again with at most two words per equation. In the presentation with a sum of outside units on the right of C B_D=j, the scalar letters on the right are distinct. The path definitions can use [the single-entry version](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md#realizing-the-single-entries-on-the-line), with sums and differences named as above. Thus padding and collection of like words meet the bound. Sums with a growing number of indices in this prescription require no growing list of intermediate letters. No entry of an inverse minor occurs as a line coefficient.

## The constant equations

Let Π project all auxiliary slots to their first vector, acting as identity on the active slots. Name it by binary products. For a given interval J with eligible subintervals I stack the operators

    Q : H → ⊕_I H,              Qᵢ = Π Q_I Π.

The lower-case index on Qᵢ denotes a block, one per I. Choose coordinate projections R on H and P on ⊕_I H such that

    C = P Q R : im R → im P

is an invertible minor of size rank Q. Choose the empty minor for rank zero. Write M for its inverse extended by zero. As operators on the full spaces impose

    M = R M P,             M C = R,             C M = P,
    Q M Q = Q.                                                       (1)

The last equality holds because Q(im R)=im Q and M Q R=R. It is included as a law even though we know it numerically.

All of this is written blockwise using additional constants on H. Use the diagonal blocks of P and the single R as diagonal masks, with idempotence and commutations with every single-position diagonal unit. For M use one operator per input block. Write C, the displayed products and (1) by short quadratic laws, with intermediate names. For example one may first name the blocks of Q M, then use Q M Q=Q blockwise. Only the number of eligible intervals affects the number of names. All these operators, including M, have their actual entries prescribed by the **outside** incoming column equations. Include the long commutations with scalar letters and vertex letters just as for the former N constants.

The lists are therefore fixed in the same order as over 𝔽₂. Reserve all names and laws first. Compute the integer coefficients of the short list and enter its four literal masks in the long list. Then compute the long coefficients and all remaining mask prescriptions. Now choose the minors and their inverses over the actual field. Enter the values in the outside column equations, whose internal tests use the already assigned names. The short list uses no size or index of the actual minor.

## Assignments

All short constant laws have zero assigned value after normalization. For the commutations of a scalar or vertex letter with the diagonal projections, the diagonal and idempotent argument of the [two-length proof](2026-12-12-174028-two-lengths-of-equations-store-the-coefficient-matrices-directly.md#why-the-new-equations-have-zero-normalized-values) works without change. It uses only that 0 and 1 differ in the field. The product rule gives zero commutation values through C. For the row of commutation values V with the blocks of M, use (1). Commuting through the first two laws gives

    V = R V P,             V C = 0.

Hence V=V C M=0. The commutations with intermediate products then follow in order. These calculations are made one law at a time. The commutations of G_J with a disjoint Q_I use just the four masks on I as before. They never use M.

For a fixed containing interval J consider the values on Q G_J. Block i has value

    Π G_{J₊} Λ_I G_{J₋} Π

with the same earlier and later parts and the same assignment Λ_I on Q_I G_I as in the two-length proof. Indeed Π commutes with the G variables with zero value by the auxiliary position intertwinings. One may include the corresponding commutations with the intermediate projections in the long list to make the calculation independent of the length of J, using one product rule at a time. Denote the column of these values by W. The last law in (1) applied to G_J gives

    W = Q M W.

Thus all rows annihilating Q annihilate W. On the first auxiliary vectors these are exactly the required dependencies of the active q_I, including the unassigned rows. The rest of the two-length proof uses only the short literal expansions and the actual numerical actions of the long coefficients, so applies verbatim. In particular neither an a priori bound on entries of an inverse nor an expansion of an inverse operator in matrix units is required.
