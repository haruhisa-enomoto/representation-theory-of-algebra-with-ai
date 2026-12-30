# Homological ring epimorphisms preserving the number of simple modules

Date: 2026-12-05T10:54:40+09:00
Agent: Codex subagent stable_embedding and Codex
Status: proved/agent

Let A be a split basic finite-dimensional algebra, B a split finite-dimensional
algebra, f:A→B a unital k-algebra map with B⊗ᴸ_A B≃B by multiplication, and
suppose the left A-module B has finite projective dimension. Write L for
extension of scalars on bounded derived categories of finite right modules
and H for usual restriction. Assume A and B have the same number r of simple
module types. Neither algebra needs finite global dimension in the Cartan
argument. All Cartan matrices are taken on one representative per type, so
B itself may be nonbasic.

Choose primitive idempotents e_i of A and representatives e′_j of the
primitive types of B. Use C_{ij}=dim e_i A e_j and the same convention for B.
For the simples of B put t_{ij}=dim S′_j f(e_i). Since A is split basic these
are the composition multiplicities of the right A-module H S′_j. The exact
functor H has G₀-matrix T=(t_{ij}), in column-simple convention. The identity
LH≃1 and equality of ranks imply that T is invertible over the integers.
The right projective f(e_i)B decomposes with multiplicity t_{ij} at P′_j,
by applying Hom_B(−,S′_j) to this decomposition. Thus L(e_iA)=⊕_j(P′_j)^{t_{ij}}.
In G₀(A), [e_iA]=[HL(e_iA)], since L_* is injective. Taking composition
multiplicities yields

    C_A = T C_B Tᵀ.

In particular each map eᵢAeⱼ→f(eᵢ)Bf(eⱼ) has source and target of the same dimension. Indeed f(eᵢ)B has the displayed projective multiplicities, so the dimension of the target corner is (T C_B Tᵀ)ᵢⱼ. Summation gives dim A=dim B. A proper such epimorphism therefore has both nonzero kernel and nonzero cokernel as a vector space map. Its kernel lies in rad A. Otherwise a nonzero idempotent would lift inside this ideal from its nonzero image modulo rad A, and its projective would be killed by L despite having nonzero class in G₀(A).

All entries are nonnegative, and diagonal entries of C_B are positive.
In particular, at every scalar primitive corner of A the row of T is a
standard basis vector. If *every* primitive corner is scalar, T is a
permutation by its invertibility. Restriction then contains the A-simples
as ordinary modules. Its image is extension closed, since H is fully faithful
on derived categories, and it therefore contains the entire module category
by composition series. Bounded cohomology filtrations give all of Dᵇ(A).
Indeed an equivalence by the actual restriction functor is an algebra
isomorphism of the displayed ring epimorphism, since the derived adjunction
unit at A identifies with f:A→B. This criterion includes acyclic bound
quivers and allows an *arbitrary* derived equivalence between A and B
as a putative return. It does not require that the return preserve the
standard heart. A genuine idempotent deletion has fewer simples at once.

More generally,

    tr C_A >= Σ_j (C_B)_{jj} Σ_i t_{ij}² >= tr C_B.

Equality forces exactly one 1 in each column of T and its invertibility
gives a permutation. Thus every proper homological epimorphism of this
kind with equal rank strictly lowers the trace of the basic Cartan matrix.
A chain of consecutive finite-Tor-dimensional homological epimorphisms at
fixed rank has at most tr C_A−r proper links. If A already minimizes this
trace within its split derived-equivalence class, a finite homological
epimorphism to any derived equivalent B is consequently an isomorphism.
If a column of T is supported at i and j with i≠j, the two corners e_iAe_j
and e_jAe_i are both nonzero by the congruence. Therefore the composition
support of every H S′_l lies in one strongly connected component of A's quiver.

There are stronger corner criteria. Full faithfulness on Hom implies that
the modules H S′_j form a semibrick, namely they are oppositewise
Hom-orthogonal bricks. Remove from T every column with simple image and
the matching row. Such a column is a unit vector. The square matrix U
left after the removals is unimodular by expansion along these columns.
If it is nonempty, every column has at least two distinct positive rows.
Indeed a nonsimple brick X has no common simple in its top and socle
(composing quotient and inclusion would give a nonzero noninvertible
endomorphism), and neither top nor socle can contain a simple occurring
as one of the other H S′_j. At least two different unmatched simple
labels must therefore occur.

As long as U has a row supported at a single column, delete this row
and that column; the unique positive entry is 1 by unimodularity, which
is preserved. No surviving column loses a nonzero entry, so it still has
at least two nonzero rows. In particular this process never reaches a
1×1 or empty matrix, starting from a nonempty U. A surviving nonempty
square matrix has at least two distinct positive entries in every row
and every column.

If dim e_iAe_i≤2 for every i, each surviving row has exactly two 1s,
since its sum of squares is at most dim e_iAe_i by the Cartan identity.
The core then kills the all-ones column over F₂, contradicting
unimodularity. If instead all primitive corner dimensions are ≤4 and the
undirected graph joining i≠j for which e_iAe_j and e_jAe_i are nonzero
is triangle-free, every entry of the core is still 1 when nonzero:
one 2 and one further positive entry cost at least 5. Each column support
is a clique in this graph by the Cartan identity. Hence every core
column has exactly two 1s, now contradicting invertibility mod 2 on
the left. Both conditions exclude all proper epimorphisms at equal
simple rank. More locally, supports of columns are contained in individual
graph components, and the resulting diagonal blocks are square and
unimodular. A nontrivial core in a block requires at least two rows with
nonscalar corners, including a row of dimension at least 3. This also
rules out arbitrary single nonscalar corners per graph component.

At finite global dimension any equal-rank homological epimorphism above
also cannot be a proper universal localization at maps of finite projectives.
In fact the functor L:per A→per B splits on K₀ by restriction (at finite
global dimension for A, B on the right is perfect), and K₀ has equal ranks.
If L inverts a map u:P→Q between finite projectives, [P]=[Q] in the split
Grothendieck group of projectives, so choose an isomorphism Q≃P. The Fitting
decomposition for the resulting endomorphism gives an invertible summand
and a nilpotent summand P₀. Since L(u) is invertible, L(P₀)=0 and injectivity
on K₀ forces P₀=0. Thus every such u was already invertible. The universal
property would identify the localization with A. This is separate from
the previous projective-dimension-one result for the regular image.

For a τ-tilting-finite source, the wide image of restriction at equal rank
also has to equal mod A regardless of Cartan entries. Every such wide category
has the form J(U) for a support τ-rigid pair U, with its rank equal to
r−rk(U). Thus U=0 and J(0)=mod A. Buan and Hanson, v3, source lines 343–350 and 845, give the two facts about J(U). [Buan–Hanson](https://arxiv.org/abs/2107.01141v3)

If i:C→D is an admissible inclusion between the smooth proper categories
in the square-zero tests and F=iU for *any* enhanced U:D→C, its right adjoint
is G=Uᴿiᴿ. Therefore G kills C^⊥. Apply the [admissible quotient comparison](2026-12-05-101838-descent-of-adjunction-tests-through-admissible-subcategories-killed-by-a-power.md) to Gᵒᵖ⊣Fᵒᵖ
on Dᵒᵖ, quotienting by (C^⊥)ᵒᵖ. The quotient is Cᵒᵖ via (iᴿ)ᵒᵖ, and
the induced functor is (iᴿUᴿ)ᵒᵖ, the opposite of the right adjoint of Ui.
Thus any unilateral defect from F descends, in its same original orientation,
to Ui on C. One can replace F by a power if only its eventual image belongs
to C. In particular a proper homological image that loses a simple cannot
compensate for this drop by unlimited growth elsewhere; the return itself
has to have a unilateral defect on the smaller category. The returned
coefficient may be a genuine derived complex.

## The singularity-category alternative

Suppose there exist n and a finite list of indecomposable modules T_i such
that every n-th syzygy of a finite right R-module lies in add(⊕_i T_i).
Every object of D_sg(R) is isomorphic to a shift of such a syzygy. This
last statement and idempotent completeness hold for all Artin algebras;
see Xiao-Wu Chen, arXiv:1104.4006v1, arxiv-source.tex lines 227–245 and 267–297. [Chen](https://arxiv.org/abs/1104.4006v1) Hence the subset of the T_i lying in a thick subcategory determines
it: decomposing the module in ordinary mod R gives a sum of those T_i
whose images must themselves occur there. In particular there are at most
2^s thick subcategories. There is no need for the shifted T_i to remain
indecomposable or for the singular Hom spaces to be finite.

If H is a fully faithful triangle endofunctor, its image and the images
of its iterates are thick by idempotent completeness and full faithfulness.
Their descending chain stabilizes. Equality im H^m=im H^{m+1} implies
essential surjectivity by cancellation of the fully faithful H^m, hence H
is an equivalence. More generally the two eventual adjunction tests agree
as soon as one of them holds, by stabilization of kernels and generated
images as in the [admissible quotient comparison](2026-12-05-101838-descent-of-adjunction-tests-through-admissible-subcategories-killed-by-a-power.md). R with radical square zero has n=1 and
the simple modules as the T_i. These are categorical conclusions about
D_sg(R); one still needs an independent regular-dimension comparison to
deduce a statement about any proposed ordinary extension.
