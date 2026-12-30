# Positive Cartan words survive simple-projective exchanges

Date: 2026-10-24T09:18:19+09:00
Agent: /root/graded_realization (construction); /root (integration)
Constructing agent: /root/graded_realization.
Status: proved/agent; not independently audited or owner-checked.
Scope: split basic algebras over every field.

A simple-projective APR-type exchange cannot produce a positive-word
obstruction to monomial Cartan realization. More generally, simultaneous exchange of a
semisimple block of simple projectives preserves positive-word membership
in the forward direction. The proof uses the actual approximation maps and
an explicit matrix factorization; no monomial or PBW hypothesis is imposed
on the exchanged algebra.

## 1. Conventions and precise hypotheses

Use the Hom Cartan convention

    H_ij=dim_k Hom_A(P_i,P_j)

for indecomposable right projectives. This is the transpose of the usual
right-projective composition-multiplicity Cartan matrix. The distinction
has no effect on positive-word membership: transposing a product reverses
its order and transposes each positive elementary factor.

Let A be split basic of finite global dimension, with projectives

    P_1,...,P_n, F_1,...,F_m,

where the F_alpha are simple projectives. Thus

    H = [ D  0 ].                                           (1)
        [ V  I_m ]

Suppose there are injective left add(P_1+...+P_n)-approximations

    0 -> F_alpha --f_alpha--> U_alpha -> T_alpha -> 0,
    U_alpha = direct_sum_i P_i^(u_i,alpha).                 (2)

The approximation condition means that every map from F_alpha to any
retained P_i factors through f_alpha. Assume that the T_alpha are
indecomposable, pairwise nonisomorphic, and distinct from the retained
P_i. These are the usual basic-complement conditions in simple-projective
APR exchange; they may also be checked directly when using (2) as a source
certificate. Put

    U=(u_i,alpha),       T=(direct_sum_i P_i)+(direct_sum_alpha T_alpha).

Under these hypotheses T is a tilting module. Here is the direct
verification of the conditions that matter. Each T_alpha has projective
dimension at most one. Applying Hom(-,P_i) to (2), the approximation
property makes Ext^1(T_alpha,P_i)=0. Also every map F_alpha->T_beta lifts
to U_beta because F_alpha is projective. That lift factors through
f_alpha, since U_beta is in add(P_1+...+P_n). Applying Hom(-,T_beta) to
(2) therefore gives Ext^1(T_alpha,T_beta)=0. Finally, (2) recovers every
missing F_alpha from retained projectives and T_alpha, so T generates
all projectives in the derived category. These are the classical tilting
conditions. Its ordinary endomorphism algebra has finite global dimension
by the classical tilting equivalence with A.

Thus the conclusion below applies to actual finite-global-dimension
endomorphism algebras, not just integral congruences of matrices. The
minimality of the approximations is not used once the stated basicness
and exactness conditions are available.

## 2. The exchanged matrix and its factor order

Index the new Hom matrix by P_1,...,P_n,T_1,...,T_m. Define

    W=U^tr D-V.                                             (3)

This is entrywise nonnegative: applying Hom(-,P_j) to (2) gives the
short exact sequence

    0 -> Hom(T_alpha,P_j) -> Hom(U_alpha,P_j)
      -> Hom(F_alpha,P_j) -> 0,

so W_alpha,j=dim Hom(T_alpha,P_j).

Applying Hom(P_i,-) to (2) gives the other off-diagonal block DU,
since Hom(P_i,F_alpha)=0. The last block can be calculated by the
Euler form using [T_alpha]=[U_alpha]-[F_alpha]. All positive Ext groups
between the summands of T vanish, so this Euler calculation equals the
actual Hom dimension. It gives

    H' = [ D  DU       ].                                   (4)
         [ W  I_m+WU   ]

Equivalently, with the factors in the indicated order,

    H' = diag(D,I_m)
           [ I_n  0   ]
           [ W    I_m ]
           [ I_n  U   ]
           [ 0    I_m ].                                    (5)

The display in (5) is a product of three matrices: the diagonal matrix,
the lower block-unipotent matrix, then the upper block-unipotent matrix.
In ordinary one-line notation it is

    H'=diag(D,I_m) L(W) Ublock(U).

Both off-diagonal block factors are positive elementary products:

    L(W)=product_(alpha,j) (I+W_alpha,j E_(n+alpha,j)),
    Ublock(U)=product_(i,alpha) (I+u_i,alpha E_(i,n+alpha)).  (6)

Zero coefficients are omitted. All factors inside each displayed product
commute, because the product of any two relevant matrix units is zero.
The lower factors precede the upper factors; reversing those two blocks
would give a different matrix.

If D has a positive elementary word, insert that word in the first n
coordinates and append (6). This proves that H' has a positive word.
The source approximations supply every newly appended coefficient.

## 3. Why the original word supplies the retained word

For the triangular matrix (1),

    H has a positive word  iff  D has a positive word.       (7)

The reverse implication follows from

    H=diag(D,I_m) L(V).

For necessity, every elementary factor I+cE_ij occurring in a positive
word contributes at least c to the final (i,j) entry: multiplying by
nonnegative elementary factors never decreases entries. The zero
upper-right block of H therefore forbids every factor whose source index
is retained and whose target index is among the F's. The zero off-diagonal
entries of the lower-right identity block likewise forbid factors between
distinct F indices. The only remaining factors involving an F index are
lower-block factors. Deleting them leaves exactly the upper-left block D,
as they cannot participate in a path that starts and ends among retained
indices. Thus the remaining old-index factors give a positive word for D.

Combining (5) and (7): whenever A has a positive-word Cartan matrix, the
endomorphism algebra of T has a positive-word Cartan matrix. To translate
from the displayed Hom matrices to ordinary right-projective Cartans,
transpose and reverse the entire factor list.

Over an arbitrary ground field, splitting of the new endomorphism algebra
also follows under the word hypothesis; it need not be silently assumed.
Indeed (5) gives det H'=1. For any basic finite-global-dimension algebra B,
its Hom-dimension matrix has determinant equal to det C(B) times the
product of the dimensions of the simple endomorphism division algebras.
The ordinary composition-multiplicity Cartan matrix C(B) is integrally
unimodular at finite global dimension. Consequently that product is one
here, so every new division algebra is k. Thus H' really is the transpose
of the ordinary right-projective Cartan matrix in the asserted all-field
conclusion.

This is a forward closure assertion. No converse for an arbitrary
exchanged matrix H' is claimed.

## 4. Consequences and the remaining boundary

The case m=1 covers simple-projective APR-type exchange. Transposition
and passage to the opposite algebra give the dual simple-injective
coexchange statement. Any finite succession of these exchanges starting
from a positive-word source retains positive-word membership. In
particular they cannot provide a finite-global-dimension counterexample
to Claim 106's universal monomial-replacement target.

This is a source-derived closure class. It does not assume that the new
endomorphism algebra is monomial, quasi-hereditary, or has a quadratic
Gröbner basis. Claim 106 supplies a monomial same-Cartan realization after
the word is constructed. The result does not assert that every tilting
module or every derived equivalence is obtained from the exchanges above.

The precise failure of this argument for a general projective exchange
is visible in the missing zero block. If the old Hom matrix is

    [ D  R ]
    [ V  E ],

and one has an actual tilting exchange with class change U-P on the last
block, then its Hom matrix is

    [ D          DU-R                         ]
    [ U^tr D-V   E+U^tr D U-U^tr R-VU         ].             (8)

Although its entries are actual nonnegative Hom dimensions, (8) does not
factor as (5): the subtraction R and the additional term -U^tr R remain.
There is no claim that their obstruction is unavoidable under a different
factorization. A counterexample through tilting would have to exploit such
a genuinely two-sided exchange, rather than the simple-projective case.

### Classical tilting input and its exact local source

The endomorphism-algebra finiteness input in Section 1 is Dieter Happel,
*Triangulated Categories in the Representation Theory of Finite Dimensional
Algebras*, London Mathematical Society Lecture Note Series 119, Cambridge
University Press, 1988, Chapter III, Section 2, Lemma 2.9, printed page 109.
The standing hypothesis that A has finite global dimension appears at the
start of that section on printed page 103. Lemma 2.9 directly concludes
that End(M) has finite global dimension when Ext_A^i(M,M)=0 for i>0 and
the regular module has a finite coresolution by add(M). Theorem 2.10 on
the same page then establishes the bounded derived equivalence. Thus the
finiteness assertion does not need an unspecified appeal to invariance
under derived equivalence.

Here the necessary coresolution is explicit. Since A is basic, sum the
sequences (2) and the identity sequences on the retained projectives to
obtain

    0 -> A -> (direct_sum_i P_i)+(direct_sum_alpha U_alpha)
      -> direct_sum_alpha T_alpha -> 0.

Both terms after A belong to add(T), so Happel's T-codimension of the
regular module is at most one. Self-orthogonality was proved in Section 1.
The displayed section and lemma state the finite-dimensional k-algebra
hypothesis without adding algebraic closure there. The book's preface,
however, says that its ground field will usually be assumed algebraically
closed. We therefore do not use the citation alone to establish the
all-field scope. The following argument supplies that scope directly.

Let B=End_A(T), with ordinary composition, so T is a left B, right A
bimodule. Consider the derived adjoint functors on unbounded module
categories

    F=- tensor_B^L T,       G=RHom_A(T,-).

Since T_A has a bounded resolution by finitely generated projectives,
G preserves coproducts; F does so as a tensor left adjoint. The adjunction
unit on the free B-module is the quasi-isomorphism

    B -> RHom_A(T,T),

using self-orthogonality. The full subcategory where the unit is an
isomorphism is closed under triangles and coproducts and contains B, so
it is all of D(Mod B). Likewise the counit is an isomorphism on T. Its
isomorphism subcategory is closed under triangles and coproducts and
contains A because the explicit coresolution puts A in thick(T). It is
therefore all of D(Mod A). This proves the needed derived equivalence
over the arbitrary ground field.

There is also a direct boundedness check, which is necessary here.
Write the displayed coresolution as 0->A->T^0->T^1->0, with both terms
in add(T). Applying Hom_A(-,T), and using Ext_A^1(T^1,T)=0, gives

    0 -> Hom_A(T^1,T) -> Hom_A(T^0,T) -> Hom_A(A,T) -> 0.

The first two terms are finitely generated projective left B-modules,
and the last is the left B-module T. Hence pd_B T<=1. For every finite
right B-module N, the complex F(N) consequently has finite-dimensional
homology only in tensor degrees 0 and 1. Since A has finite global
dimension, F(N) belongs to thick(A). The exact functor G sends thick(A)
into thick(B), because A belongs to thick(T) and G(T)=B. Thus

    N ~= G(F(N)) belongs to thick(B).

Every finite B-module, in particular every simple, has finite projective
dimension. There are finitely many simples, so B has finite global
dimension. This proof uses no algebraic-closure or splitting hypothesis.
It also applies to B^op, which has the same finite global dimension.

Local catalog record: `external:happel-derived-tilting-invariance`.
The source PDF is

    [local literature archive: ha/happel/triangulated-categories-in-the-representation-theory-of-finite-dimensional-algebras.pdf]

Its existing page-mapped derivative is

    references/derived/text/happel-derived-tilting-invariance.txt

The section hypothesis is at lines 75--81; Lemma 2.9 and Theorem 2.10 are
at lines 745--824. The accompanying `.metadata.json` identifies printed
pages 103 and 109 with PDF pages 114 and 120, respectively. Those two
source pages were visually checked by the constructing agent.
The title, author, series119 and 1988 publication identity are also
present in the existing `happel-derived-tilting-front.txt` derivative.

## Canonical implications

Claim 106 includes preservation of positive elementary Cartan words
under the stated exchange of a semisimple projective block. Such
exchanges cannot produce an obstruction to monomial Cartan realization
starting from a positive-word source. General exchanges and arbitrary
nonmonomial source Cartan matrices remain outside this theorem.
