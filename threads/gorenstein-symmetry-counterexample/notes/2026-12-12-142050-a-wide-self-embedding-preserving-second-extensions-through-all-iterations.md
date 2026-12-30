# A wide self-embedding preserving second extensions of simples through all iterations

Date: 2026-12-12T14:20:50+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Fix any field k. There is a split finite-dimensional directed algebra A with a fully faithful exact endofunctor F of its finite module category such that the following hold.

* The image is proper and closed under extensions. It is specified by invertibility of a finite list of maps between vertex sums.
* The matrix of simple multiplicities has rank one and is strictly positive, with spectral radius greater than one.
* For all simples S,T and **all** n≥1 the maps

      Ext²_A(S,T) → Ext²_A(FⁿS,FⁿT)

  are isomorphisms.

For arbitrary fixed finite X,Y the dimensions of Ext²_A(FⁿX,FⁿY) are bounded. In fact we will define a finite-dimensional space of assignments containing Ext² whose dimension cannot increase upon applying F.

This removes the dependence of A on the number of iterations in the [finite-length construction](2026-12-12-114347-preserving-second-extensions-of-simples-through-arbitrarily-many-iterations.md). The price is a large line with one additional source. The invertible map out of that source forces prescribed matrices after localization. Their entries need not be hard-coded into the relations internal to the line. This lets us compute matrices of dependencies on the entire line after fixing its equations. The result gives no comparison in degrees above two. F does not extend to a fully faithful functor on Dᵇ(mod A), by the unitriangular Euler form. Even in a different triangulated category with this heart, the [reciprocal eigenvalue test](2026-12-12-140700-a-reciprocal-eigenvalue-for-a-fully-faithful-action-in-three-extension-degrees.md) would require maps between simples above degree three.

## The source and the line

Use representations in vector spaces with products written in composition order. The parameters are an absolute integer D, sufficiently large, and an integer m, taken sufficiently large *after* D. We explain below how the two choices are separated. Fix s=8 and L=16. Use

    W=(kᵐ)^{⊗s},           H=W^{⊗D},                r=dim H.

Use the standard tensor bases. The positions of H are numbered by a slot i between 1 and D, then a place in that slot between 1 and s. A tag is an s-tuple of indices between 1 and m, that is, a basis label in W. Call the first tag 0 (all indices equal to 1). Write P_i for the projector onto tag 0 on slot i, and P_* for the first basis projector on the whole of H.

Use a line with vertices 0,…,D. On step i from i−1 to i take all tags as arrow labels. One label u is the homogenizing arrow. The other labels are letters. A subset of the letters, called constants, will have prescribed matrices ρ(C) on H. The word constant refers to a prescription after localization. The arrows labelled by constants are genuine variables on the line.

Take a new source ∗ with r arrows a_h to vertex 0, indexed on a basis of H and extended linearly in h. Impose for every constant C the source equations

    C₁ a_h = u₁ a_{ρ(C)h}.                                          (1)

Here a numeric subscript on an arrow label denotes its step. In the line itself impose the following lists on every possible interval of the specified length.

* At length two, impose u x=x u for all letters, and a list of equations on the constants. The latter have degree at most two, with u used for the unit.
* At length L, impose a further list of equations of degree at most L on the letters, padded to length L with u.

Homogeneous expressions throughout have consecutive steps as subscripts, often implicit. Pad on the right, for definiteness. Write `line relations` for the two entire lists, including the slides u x=x u. An equation on constants must be true on the prescribed matrices. No independence of line relations is required.

Inverting the u's and the map with columns a_h identifies the representations in question with a single space X at ∗, H⊗X on the line, and common matrices of letters with the constants acting as prescribed. In fact the column map identifies H⊗X with the first line space, and each u identifies the next space. A morphism is given on the line by 1⊗g for its map g at ∗. We give the lists so that this category reproduces the entire original module category on the nose up to these identifications. Write `old` for the representation being encoded.

## Matrices for the equations of the line

For an interval I of steps of length h=2 or L, take one matrix Q_I on its h slots, acting as identity elsewhere. Its rows at distinct output tags (tuples of h tags) are the coefficients of all length-h line relations on I in the path basis of that interval. Other rows are zero. A path is indexed from earliest to latest arrow, so slots are in chronological order even with the composition convention on words. Write R_I for the diagonal projector on the chosen output rows, including any zero relation rows that were assigned a place. The matrices may have dependent rows.

For each nonempty interval J of steps, consider all I⊆J of the two lengths. Take matrices N_{t,J,I} on H so the rows of the block matrices

    ( N_{t,J,I} )_{I⊆J}

together span all tuples of rows (v_I) satisfying ∑ v_I Q_I=0. At most one value of t per such I is needed, since the total space of rows has dimension at most r times the number of I. Use that many t, with zero padding. This choice is just finite linear algebra on the final line lists. Use constants for Q, R and N and include the equations on constants

    ∑_{I⊆J} N_{t,J,I} Q_I = 0.                                     (2)

The N letters have no defining polynomials in matrix units. Only (1) assigns their values. In particular the coefficients of (2) are already known before any line matrices are calculated.

Use matrix units E_{p,ab} on each single position p of H. These are constants with matrix unit equations within each position, sum of diagonal units 1 and commutations across positions. Include constants for P_i defined by products of the s appropriate units. Use P_* as a constant and include P_*²=P_* and E_{p,11} P_* = P_* = P_* E_{p,11} at every position. Only the latter short equations are needed for P_*. We give below a construction of the remaining constant equations with the following features.

1. The prescribed values of Q_I,R_I really are the indicated matrices of the final line lists.
2. Using just equations on constants, each Q_I and R_I can be replaced by its matrix unit expression on the h slots of I at bounded cost independent of m,D. Here a matrix unit expression is a linear combination of products of one unit per position in those slots. Cost is the largest word length of a defining relation with its contexts, allowing linear combinations of arbitrary size. All quadratic equations cost two before contexts. In checking this feature use u=1.
3. These replacements use only the equations on constants, even for Q_I determined by relations involving the other letters.

## The remaining letters and the length-L list

Use the following nonconstant letters.

* Z_v for each vertex v, including ∗.
* G_i for each step i, and G_J for each interval of at least two steps. A single-step interval uses G_i.
* B.

All other tags except u are constants. Unused tags are assigned the zero matrix by (1), with no other individual prescription on the line.

Here is the length-L list, with u=1 before padding.

1. The Z_v commute with the single-position units and with P_*. They are orthogonal idempotents of sum 1.
2. Each G_i satisfies

       G_i = Z_i G_i Z_{i−1} P_i.

   It commutes with all single-position units outside slot i.
3. For every division of J into two nonempty consecutive intervals J₁ then J₂ impose G_J=G_{J₂} G_{J₁}. Also impose commutation of G_J with single-position units outside J.
4. Impose

       B = Z_0 P_* B Z_∗.
5. Impose the tests

       Q_I G_I=0                                                      (3)

   at every I of length 2 or L. The symbols G_I, Q_I are single letters, even for a long interval. The test is repeated at each possible placement of the padded equation, as with the entire length-L list.
6. For a tag c let T_{ic} on slot i be the product of the s matrix units taking its individual indices to 1. Write T_c=T_{1c}. For every constant tag c, with corresponding letter C, impose

       T_c G₁ B = T_u G₁ B C.                                         (4)

   The products have lengths s+2 and s+3. Here G₁ is one particular letter (the input for the old first step), regardless of where the equation is placed on the new line.

These equations fit at length L.

To read a representation with the indicated maps invertible, the Z_v give the vertex decomposition X=⊕ X_v, since the position units generate End(H). Intertwining with the units on inactive slots makes G_i the identity there, with matrix on the active slot

    ∑_c |c⟩⟨0| ⊗ x_{i,c}

for arbitrary maps x_{i,c}: X_{i−1}→X_i. Here |c⟩⟨0| is the matrix taking the first tag to c and zero on other tags. These are the old step-i arrows including the old u. Every G_J is now the ordered product. On input first tags on J, its entries give every old path on J, with its tag tuple as output. The letter B is a row of the r old arrows a_h:X_∗→X_0, with output in the first basis vector of H. Thus (3) says exactly that the old line relations hold. Equation (4) on column h says exactly (1) in the old representation. Intertwining these letters is equivalent to intertwining the old representation. This proves the claimed equivalence.

It is exact in both directions and preserves finiteness. Composing with inclusion gives F, with extension-closed image because invertibility is preserved under extensions. Hence F is fully faithful and gives isomorphisms on first extensions. The matrix of multiplicities has each column equal to (1,r,…,r)ᵗ in source-first order. The ring is directed since before inversion every arrow increases the vertex order, and all defining relations have path length at least two. The image omits the simples.

## Closing the matrix definitions

We justify the finite self-reference in the lists. The idea of encoding a list of equations by coefficient matrices is from the [three-vertex construction](2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md). Here we need matrices of coefficients as actual operators, with expressions bounded independently of the line length. The following details also separate the constants pinned only at the source from those needed as polynomials on short intervals.

Choose u at tag 0. Use one set of tags for scalar names and a distinct type for each family E_{p,ab}. For example take the first tag index as type, the next one or two for the scalar number or a,b, and all others 1. Use type 1 for scalar names, starting with u. The types and scalar names required will be bounded independently of m for fixed D. All remaining tags are available for zeros. No loop through a list of m names will be used to construct new scalar names.

Use two kinds of terms in the relations of each length.

* Some terms occur in indexed lists. The slide list is indexed by an arbitrary tag other than u. The matrix unit equations, including commutations and sums, have at most four free single-position indices. The intertwinings in the length-L list likewise use positions and two indices. For (4) the index is an entire tag excluding u and the nonconstant tags. In that formula the matrix units occurring as letters are tagged by their position, 1 and the relevant tag index. Further indexed lists below define a fixed number, for given D, of m by m control matrices. For each such control letter U assigned matrix M at one position p, the equation is

      U = ∑_{a,b} M(a,b) E_{p,ab}.                                  (5)

  The right side uses two summed indices. In particular arbitrary numerical entries occur here but need not be stored again in another matrix.
* The remaining terms form scalar lists of bounded cardinality for given D, independent of m. They can refer to any fixed tag, including a unit with fixed indices, and their coefficients are independent of the values of the controls. These lists include (2) and the expressions implementing Q and R, apart from (5).

Choose row tags by family and free indices for the indexed equations (a single row for each (5)), and by family and row number for the scalar lists. For instance, use the first position for type and consecutive positions for the indices. There are at most s free indices for any indexed list, leaving room already at length two. The exclusion of nonconstant tags and u uses a fixed list for given D. The choice gives distinct rows for the equations, with no requirement to fill a whole slot. All designated numbers fit when m is sufficiently large.

Here is a precise way to realize the matrices of these two kinds of terms. Use q=hs positions for length h, so q is one of two absolute constants. We are describing actual matrices before introducing their named expressions.

### The scalar lists

A sum of at most m scalar terms in a q-position matrix can be realized with 2q controls, each prescribed at just one position. A term indexed by t is a multiple of a matrix unit with specified output and input q-tuples. Use

    (⊗_{j=1}^q M_j) Δ (⊗_{j=1}^q M′_j),

where Δ projects onto tuples (t,…,t). Give M_j column t the indicated output vector at j, and M′_j row t the input covector at j. Place the coefficient in the first column prescription at that t. Leave unused indices zero. The projector Δ is a product of q−1 pair equality projectors ∑_a E_{p,aa} E_{p′,aa}. These projectors can be named with quadratic equations. The same method gives the row projector for the scalar rows. This formula has fixed size whatever the scalar lists, subject only to the later choice of m.

### Indexed terms

For the indexed terms reserve, from the outset, constants for the following elementary operations at every applicable position or pair of positions. Use one copy of each operation per location, shared by all formulas.

    ∑_a E_{p,a1},     ∑_a E_{p,1a},
    ∑_a E_{p,aa} E_{p′,aa},       ∑_{a,b} E_{p,ab} E_{p′,ba}.

Their quadratic definitions, with padding, are additional indexed terms of exactly the same kind as the unit sums above. There is no need for a fresh operation of this kind when encoding one of their definitions.

Apart from the weights in (5), each family of indexed terms gives a sum of matrix units with coefficients 1 or −1 and positions prescribed by fixed indices, free or summed indices, and repetitions. For example the two sides of unit multiplication have letter tags indexed by (a,b),(c,d) and by (a,d) with b=c, respectively, and row tagged by all four indices. A summed index in a diagonal sum is repeated within the input tag. In (4) a single index of the row tag is repeated in the input letter for its position unit. For slides, the entire tag is repeated in one input slot. Exclusions of finitely many tags are implemented by subtracting those cases. In these formulas every summed index actually occurs in the prescribed input or output; free indices occur on the output. The diagonal row projectors have the same descriptions, with rows counted once per equation.

For clarity, such a matrix is a sum of bounded products of the reserved operations and single-position units. Impose equalities and fixed coordinates separately on the input and the output by diagonal projectors. Carry one representative of each variable shared between input and output by a permutation of positions. Sum away unused input positions by the second operation, putting them in state 1 before permutation, and fill uncarried outputs by the first operation after permutation. The output projectors then enforce precisely the intended repetitions and fixed values. This gives coefficient one on each allowed pair, by inspection on a basis vector. In (5) the weight M(a,b) on two summed indices occurs on the input only. Take the two corresponding input positions to the covector ∑_{a,b} M(a,b)⟨a,b| by acting with U on the second and summing the equal-index pairs. Move U to this position by a swap and back if needed. This works even if its given position is outside the q positions. The unused position then acts by the identity. The other term of (5) just specifies the fixed input tag for U. Thus (5) for the operators encoding the scalar lists is itself handled by these indexed formulas.

In the one use of exclusions of many fixed tags, namely (4), the excluded tags can be subtracted individually. Only named nonconstant letters and u are excluded, so the number of these subtractions is fixed *before* introducing any scalar names for matrix expressions.

### Order of the choices and cost

Fix the locations of the line, the named constants Q,R,N,P, the unit families, the elementary operations and the 2q controls per scalar matrix prescription. Fix the tags of all those named letters and the nonconstant letters. This fixes the indexed patterns. The numbers used in their tags may depend on D but specifying an index by a unit is one operation. Form the expressions for each Q and R by the preceding formulas, including a single scalar-list prescription for each. Name any intermediate products by constants, defining them with quadratic equations. Take arbitrary sums in a single equation. All these definitions except the reserved indexed ones and (5) are scalar terms. Their tags and row numbers need only be assigned after the expressions are formed. In particular a scalar-list formula never enumerates those terms in its expression.

Now the scalar lists are fixed, including the equations defining the formulas themselves. Choose m fitting all types, tags, row numbers and scalar term counts, and fill the control matrices from the scalar lists as above. This fixes (5) and all line coefficients. Evaluate the expressions for Q and R. They give exactly the required matrices. Last choose the N values by the dependence spaces. Only now is it necessary to fill in the coefficients of (1). No choice of N entries or other prescribed matrices changes any tag or requires any additional equation.

For the uniform cost assertion, the number of factors per product and the depth of the named definitions needed to expand each such product are bounded in terms of s,L alone. Indeed the indexed formulas above use permutations on at most q positions, projections and single-position operations there, with at most one extra swap pair for a control. The number of families and summands can grow arbitrarily. The final sums do not increase the depth by more than one. Expand the named products to position units, using (5) for each control. A product of bounded length on individual positions reduces by commutations and unit multiplication, with diagonal sums used to insert identities on missing positions. Extra swaps taking a control to a named location reduce by the same computation, giving the unit expression on the required positions alone. These are derivations in the free algebra using equations on constants at bounded cost. This proves all three features.

## Extension assignments

Fix two old representations X,Y. On the homogeneous presentation of A, assign to each defining equation from v to w a linear map X_v→Y_w. Extend an assignment λ to expressions a f b using Y(a) λ(f) X(b) for a defining equation f. Require consistency with all linear dependencies among such expressions **within the line**. Also require the following specific identities involving ∗.

Write an equation on constants as f=∑_{c,d} t_{cd} c d with c,d constant tags or u, using ρ(u)=1. The identity at (1) starts with f a_h. In each term first replace d₁ a_h by u₁ a_{ρ(d)h}, then slide c₂ past u₁, then use (1) on c₁. The resulting sum is zero since f(ρ)=0. Thus writing b_c(h) for the equation C₁ a_h−u₁ a_{ρ(c)h} and s_c for c₂ u₁−u₂ c₁, with b_u=s_u=0, impose consistency with

    f a_h = ∑ t_{cd} (c₂ b_d(h) + s_c a_{ρ(d)h} + u₂ b_c(ρ(d)h)).   (6)

Use all f on constants, not the slide list. In formulas we take the sign for a slide to be c u−u c, changing both the equation and its assigned value together if necessary.

Divide by variations of the arrows, i.e. by differentiating words with a variation on one letter, evaluating earlier arrows on X and later ones on Y. Denote this space by D₂(X,Y). Differentiation respects all indicated dependencies.

Ordinary Ext² injects into D. Indeed allowing *all* dependencies gives ordinary second extensions by the [conormal calculation](2026-12-12-114347-preserving-second-extensions-of-simples-through-arbitrarily-many-iterations.md#assignments-to-relations). For simples equality holds. Outside paths of positive length act by zero, and the only linear dependencies on the displayed relations themselves, even modulo products of shorter relations by nonempty paths, are accounted for on the line. At the source all relations have length two and are independent, by their distinct terms C₁ a_h. There is no arrow relation of shorter length anywhere.

We prove

    dim D₂(FX,FY) ≤ dim D₂(X,Y).                                      (7)

## Normalization at the inverted maps

Work at FX,FY. First make the assigned values on all slides zero by varying the copies of each letter successively along the line. Keep u and a fixed. Since u acts as identity, the variations on slides are successive differences. The value on any other line equation is now the same at all placements. Indeed multiplying two neighboring copies by u at opposite ends and sliding u through each word gives that equality. The longest such check uses L+1 steps.

Henceforth use the scalar equations with u=1, with variations common at all placements. For any proof of a polynomial identity from the scalar equations at cost ≤D, the assignment on the resulting expression is well-defined irrespective of the proof, including comparison to zero. To see this, pad each term a f b to the common length by u, charging f its original length 2 or L. Sliding u to one side leaves zero for any dependency by comparing the remaining words. The slides have value zero, and these are line dependencies. This is why a bound on the largest context length suffices.

By varying each C by the matrix of its assigned values on (1), with the appropriate sign, kill all source values. Equation (6) then forces every value on the quadratic constant equations to be zero. Indeed the columns a_h span the first line space of FX. In particular the constant calculations proved above can be made in bounded contexts with zero assigned values. If two words or sums differ by such a consequence, substituting one for the other in a context still within the length bound contributes zero to the assignment.

We record the other normalizations with some detail. All further variations are zero on constants.

* The assigned commutators of a Z with the position units may be killed by varying Z. The same is true for G_i on its inactive positions. In either case, on the indicated unit algebra the prescribed commutators, written with the unit on the left first, extend to a derivation δ with values in the rectangular matrix bimodule between the two representations. To see this, apply the commutator with the given letter to each unit multiplication, diagonal sum and commutation law. Expanding by the product rule gives the derivative of the law as zero since the unit laws themselves have zero assigned values. The cost uses at most two units and one letter, charging the commutator its padded length. These laws present the tensor product of the matrix algebras, by reordering units, hence the derivation descends. Every derivation of a full matrix algebra into a bimodule is inner. Indeed for matrix units e_{ij}, put M=∑_i e_{i1} δ(e_{1i}); then δ(a)=aM−Ma by the product rule. Vary the given letter to remove it. No expansion of a word of D slots is required for the commutator checks.
* The values left on the Z laws commute with all units by applying a commutator to each law. They can therefore be treated on the spaces X,Y alone. Varying Z in the commutant removes them. Here is an explicit verification. First arrange zero on the sum law by varying a single Z. Denote by λ_{ij} the values on Z_i Z_j−δ_{ij}Z_i. Multiplication by the sum gives ∑_i λ_{ij}=∑_j λ_{ij}=0. Expanding a triple product in the two orders gives

      Y(Z_i) λ_{jk} − δ_{ij} λ_{ik} + δ_{jk} λ_{ij} − λ_{ij} X(Z_k)=0.

  Set d_j=∑_i Y(Z_i) λ_{ij}. Then ∑ d_j=0 and Y(Z_j)d_k + d_j X(Z_k)−δ_{jk} d_j=λ_{jk}, by the displayed equality. Subtract this variation.
* For a support equation g−P g Q, with P,Q the indicated products of idempotents, the assigned value λ satisfies Y(P) λ X(Q)=0 by multiplying the equation by P,Q. All idempotent and commuting laws used here have zero values. For P_* use also P_*²=P_* and commutation with each Z_v, as detailed below. The variation λ on g, subtracted, therefore kills this value. For G_i the value commutes on inactive positions, by commuting the support equation with those units. Thus the variation preserves the intertwining already achieved. For B there is no intertwining requirement.
* Kill the values on the G_J definitions in order of increasing length. At each length the values at distinct splits agree once smaller definitions have zero values. For two splits compare the expansions into the three successive blocks, using the smaller definitions. Subtract the common value as a variation of G_J. Its commutators outside J then have value zero, by the product rule and induction on the split.

For the remaining commutator [Z_v,P_*], the equations E_{p,11} P_* = P_* = P_* E_{p,11} show that any assigned value on [Z_v,P_*] is supported in the first corner on both sides, by the unit commutators already killed. The commutator with P_*²=P_* then makes it zero. No long formula for P_* is used.

The only values still to consider are those of (3),(4). The equations imposing the normalized zeros are linear in the assignments. Every class has a representative satisfying them, so we can work on this linear subspace before quotienting by variations.

## The induced old assignment

Write Λ_I for the value on (3). It is supported at the old endpoints, with input at the first tags of I, output at the chosen relation rows, and identity on slots outside I. For the endpoints and input use the G definitions and support equations. Multiplying Q_I G_I on the left by R_I leaves it unchanged. Commuting it with a position unit outside I gives zero. Both computations use the bounded expressions for Q_I,R_I and the normalized equations, so the same assertions hold for Λ_I. Here the old endpoint projections are the Z_v, and commutation with an arbitrary such Z through a bounded matrix-unit expression follows from commutation with its separate position units. We have used no bound on the length of a product G_J expanded into individual G_i. For example, to test the support on an input slot i in a large J, split at the two ends of that slot and commute P_i through the disjoint blocks by their own intertwining equations.

Thus Λ_I is exactly a list of values on the old line relations at I. The assignment on (4) has the B shape with output at the old end of step 1 instead of step 0. For the output tag 0 in the first slot use the matrix-unit expression for T_c. For each other position move E_{p,11} through the first-slot operators to P_* and use E_{p,11}P_*=P_*. For the old endpoints use the supports and commutations with Z as above. Reading the columns gives precisely one value on each old (1).

We check consistency of the old line assignments. For J containing I, let J_+ and J_− be the later and earlier parts of J outside I, with empty products the identity. In bounded cost the polynomial Q_I G_J differs from

    G_{J_+} (Q_I G_I) G_{J_−}

by consequences with zero values. Use at most two splits and move Q_I past the later block by its bounded expression, since that block intertwines all units on I. Therefore the value on Q_I G_J is

    Y(G_{J_+}) Λ_I X(G_{J_−}),                                       (8)

where X and Y on letters mean their matrices in FX,FY. Equation (2) multiplied by G_J shows that the sum of (8) after left multiplication by the N_{t,J,I} is zero for each t. Thus any row dependency of the Q_I gives zero on the corresponding values (8).

Take first tags as inputs in all the slots of J. Each row of Q_I on J, with fixed tags before and after I and a chosen equation row on I, is the corresponding relation in that path context. Formula (8) gives exactly its assigned value with the earlier arrows evaluated on old X and the later ones on old Y. Any linear dependency in this path space is a row dependency, by fixing the same outside tags on H for all its terms. This proves all old line consistencies, including the longest intervals. The number of steps in J never enters the cost of the check.

For (6) put g_i(c)=T_{ic} G_i for the first two slots. Products g₂(c)g₁(d) are the rows of G_{[1,2]} projected to first tags on both slots. More precisely, for any length-two line relation f=∑ t_{cd} c d with row tag pair z, the expression

    ∑ t_{cd} g₂(c) g₁(d)

differs from T_{[1,2],z} Q_{[1,2]} G_{[1,2]} by consequences with zero values. Here T_{[1,2],z} is the two-slot extractor to first tags. Use the split, the inactive intertwining and the bounded replacement of Q by its genuine coefficient matrix. This applies also to the slides. The value on the displayed polynomial is exactly the old f value on the first corners, tensored with identity outside the first two slots.

Take f on constants, multiply this polynomial on the right by B, and telescope via the three replacements

    g₁(d)B → g₁(u)B d,
    g₂(c)g₁(u) → g₂(u)g₁(c),
    g₁(c)B → g₁(u)B c.

In the right multiplications by c,d use their constant letters and use 1 for u. The first and last replacements are (4), and the middle replacement was just checked. The final sum g₂(u)g₁(u)B ∑ t_{cd} c d has value zero by the normalized constant equation. Reading columns now gives exactly (6), including the actions by ρ(d),ρ(c) on the old source labels. Thus the assignment lies in D₂(X,Y).

If the old assignment comes from arrow variations, make those same variations in the entries of G_i and B, varying G_J by the product rule, leaving constants and Z fixed. These changes preserve all normalized zeros and give the prescribed changes of (3),(4) by direct differentiation. Subtracting them leaves a zero assignment on every defining equation. Consequently the kernel of the map from the space of normalized assignments to D₂(X,Y) consists of variations. This proves (7).

All line identities used in these checks have a common absolute cost bound. To make the order of quantifiers explicit, s,L were fixed first. Replacing a matrix Q or R, or a slot projector, requires a bounded word cost depending on s,L alone, by the matrix construction. A step of the remaining verifications uses only a bounded number of such replacements in a product, single letter aliases for subintervals, splits into at most three blocks, or words of bounded length in the position units, idempotents and source-test letters. Products of elementary matrices in these checks reduce by multiplying at the same position and commuting distinct positions. None needs the unit expression for a general matrix on H. The operators N only multiply on the left in (2). Induction on intervals in the normalization uses the actual equations with zero values from previous intervals, so no proof from a previous interval needs to be inserted. Taking D larger than all of these bounds and L+1, then choosing m as above, is therefore possible.

## Iteration

For any X,Y we have

    dim Ext²_A(FⁿX,FⁿY) ≤ dim D₂(FⁿX,FⁿY) ≤ dim D₂(X,Y).

F induces injections on ordinary second extensions. Indeed a splice of two first extensions at a module Z dies exactly if the extension by Z lifts through the other extension. A lift after F would give a lift before F, by the isomorphisms on first extensions and their naturality. Every two-extension has such a splice presentation. For simples the rightmost dimension already equals dim Ext²_A(X,Y), so the injections are isomorphisms through every iteration.

The proof deliberately uses only (6) among dependencies touching the source. It does not identify D₂(X,Y) with Ext² for arbitrary X,Y or compare higher extensions. The ordinary algebra constructed here is directed and has finite global dimension. Its role is the self-embedding of its module category.
