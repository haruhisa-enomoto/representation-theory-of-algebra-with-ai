# General tilting exchange and the obstruction to a projective restriction

Date: 2026-10-24T09:49:08+09:00
Agent: /root/geometric_orientation (construction); /root (integration)
Constructing agent: /root/geometric_orientation
Status: proved/agent for the explicit arguments below; not independently
audited or owner-checked. The mutation construction is classical, with
source attribution in Section 6. No general positive-word invariance or
counterexample to it is established here.

We work over an arbitrary field k with finite-dimensional right modules.
No algebraic-closure or characteristic hypothesis is imposed. A classical
tilting module has finite projective dimension, no positive self-Ext, and
a finite coresolution of the regular module by its additive closure.

Let A be a finite-dimensional algebra, let

    T=M direct_sum X,       M=direct_sum_(i=1)^n M_i,

be a basic classical tilting module, and suppose X is indecomposable and
not a summand of M. Consider an exact sequence

    0 -> X --f--> E --p--> Y -> 0,                          (1)
    E=direct_sum_i M_i^(u_i),

where f is a left add(M)-approximation. Thus every map X->N with
N in add(M) factors through f. When basicness of the exchanged module
is asserted below, f is also assumed left minimal: every endomorphism
v of E satisfying vf=f is invertible.

## 1. The exact sequence gives a classical tilting module

Theorem. Under these hypotheses T'=M direct_sum Y is a classical
tilting module, with

    pd_A T'<=pd_A T+1.                                    (2)

If f is left minimal, Y is indecomposable and has no summand in add(M).
The residue division algebras of End_A(X) and End_A(Y) are isomorphic.
In particular basicness and splitting of the endomorphism algebra are
preserved. If A has finite global dimension, so does End_A(T').

First prove the tilting assertions, without minimality. Finite projective
dimension and (2) follow from (1). Applying Hom_A(M,-) and Hom_A(X,-)
to (1), and using positive self-Ext vanishing for T, gives

    Ext_A^j(M,Y)=Ext_A^j(X,Y)=0       for j>0.               (3)

Applying Hom_A(-,M) gives Ext_A^j(Y,M)=0 for j>=2. For j=1, the
surjectivity of Hom_A(E,M)->Hom_A(X,M) is the approximation property,
so Ext_A^1(Y,M)=0 as well.

For Ext_A^1(Y,Y), every map a:X->Y lifts to b:X->E because
Ext_A^1(X,X)=0. Since E belongs to add(M), write b=c f for some
c:E->E. Then a=p c f, showing that Hom_A(E,Y)->Hom_A(X,Y) is
surjective. This gives Ext_A^1(Y,Y)=0. For j>=2, the long exact
sequence from Hom_A(-,Y), together with (3), gives the remaining
vanishing. Therefore

    Ext_A^j(T',T')=0 for all j>0.                          (4)

Here is a direct finite-coresolution argument. It avoids replacing the
classical tilting condition by an unstated generation criterion. For any
selforthogonal module W, let C_W be the modules admitting finite
coresolutions by add(W). Then:

- Ext_A^j(C,W)=0 for every C in C_W and j>0, by repeated dimension
  shifting along such a coresolution;
- C_W is closed under extensions, by the dual horseshoe construction.
  At its first step, extend C_1->W_1 along an extension
  0->C_1->V->C_2->0 using Ext_A^1(C_2,W_1)=0, then combine with
  C_2->W_2 to obtain an embedding V->W_1 direct_sum W_2. Its cokernel
  is an extension of the next two coresolution kernels, and iteration
  terminates;
- C_W is closed under kernels of epimorphisms between its objects.
  If 0->K->C_1->C_2->0 and C_1->W_0 begins a coresolution with
  cokernel C_1', then W_0/K is an extension of C_1' by C_2. It lies
  in C_W by the preceding point, and 0->K->W_0->W_0/K->0 gives
  the required coresolution of K.

Apply this with W=T'. Every summand of T has a finite W-coresolution:
use the identity on the retained summands and (1) on X. The original
finite add(T)-coresolution of A, read successively as kernels of
epimorphisms, now puts A in C_W. Thus T' satisfies the classical
coresolution condition.

When gldim A is finite, all-field finiteness of End_A(T') follows from
the field-free derived-adjunction argument in the canonical note
[2026-10-24-091819-projective-exchanges-preserve-positive-cartan-words.md](2026-10-24-091819-projective-exchanges-preserve-positive-cartan-words.md),
Section 4, under “Classical tilting input and its exact local source.”
Here is its precise application to a coresolution of arbitrary finite
length l. Set B=End_A(T'). Applying Hom_A(-,T') to the finite
add(T')-coresolution of A gives a projective resolution of the left
B-module T' of length at most l. Exactness follows from the
Ext-vanishing for its successive coresolution kernels established above.
Thus pd_(B-left) T'<=l.

The cited field-free argument uses the derived adjunction
(- tensor_B^L T', RHom_A(T',-)). The unit is an isomorphism on B by
(4), and the counit is an isomorphism on T'; preservation of coproducts
and A in thick(T') extend these to an equivalence of unbounded derived
module categories. For each finite right B-module N, the finite left
B-projective dimension of T' makes N tensor_B^L T' bounded with
finite-dimensional homology. Since gldim A is finite, that object lies
in thick(A). Applying the inverse functor puts N in thick(B), proving
finite projective dimension of every simple B-module and hence finite
global dimension of B. This uses no algebraic-closure or splitting
hypothesis. No per-step global-dimension computation is needed once
the maps in (1) and the initial tilting certificate are available.

## 2. Minimality, indecomposability, and residue fields

Write [M](U,V) for the maps U->V that factor through an object in add(M).
There is an isomorphism of rings

    End_A(Y)/[M](Y,Y) ~= End_A(X)/[M](X,X).                 (5)

We give the maps explicitly. Given u:Y->Y, lift up:E->Y to v:E->E
using Ext_A^1(E,X)=0. Since p v f=0, there is a unique w:X->X such
that v f=f w. Send u to the class of w modulo [M](X,X). A different
lift changes v by f a with a:E->X, and therefore changes w by a f,
which factors through E. Composition of lifts shows that this assignment
is a unital ring homomorphism.

It is onto: for w:X->X, the map f w:X->E factors through f, giving a
v:E->E with v f=f w and thus an induced u on the cokernel.

Its kernel is exactly [M](Y,Y). If w factors through add(M), the
approximation property writes w=r f with r:E->X. Replace v by v-f r;
this kills f and hence factors as z p with z:Y->E. The resulting u
is p z, so it factors through E. Conversely, if u factors as Y->N->Y
with N in add(M), the second map lifts to E because Ext_A^1(N,X)=0.
The induced lift v then has v f=0, so w=0. This proves (5).

Minimality ensures that Y has no summand in add(M). If a nonzero such
summand N existed, the inclusion N->Y would lift to E because
Ext_A^1(N,X)=0. It gives a decomposition E=E_0 direct_sum N in
which f has zero N-component. Projection onto E_0 is a noninvertible
endomorphism fixing f, contrary to left minimality.

The ideal [M](X,X) lies in rad End_A(X), since X has no summand in M.
Similarly [M](Y,Y) lies in rad End_A(Y): every indecomposable summand
of Y is absent from M, so any factorization through M is a radical
endomorphism. The right-hand side of (5) is a nonzero local ring because
X is indecomposable. Hence End_A(Y) is local as well, proving that Y
is indecomposable. It is nonzero because f could otherwise be an
isomorphism X~=E with E in add(M). Passing in (5) to the semisimple
quotients gives

    End_A(Y)/rad ~= End_A(X)/rad.                          (6)

All retained residue division algebras are unchanged. Thus this proof
preserves splitting over the ground field itself, without a determinant
argument or extension of scalars.

## 3. Both off-diagonal blocks and the exact Hom-Cartan formula

Use the Hom matrix convention

    H_ij=dim_k Hom_A(T_i,T_j),

with T indexed as M_1,...,M_n,X. If End_A(T) is split basic, this is
the transpose of its right-projective-row Cartan matrix. Positive
elementary word membership is invariant under transposition, by reversing
and transposing the factor list.

Write

    H = [[D,b],[c,h]],
    D_ij=dim Hom(M_i,M_j),
    b_i=dim Hom(M_i,X),
    c_j=dim Hom(X,M_j),
    h=dim End(X),

and regard u=(u_i) as a column. For the new matrix H', indexed by
M_1,...,M_n,Y, the two off-diagonal blocks are exactly

    b'=D u-b,
    c'=u^T D-c.                                           (7)

Indeed applying Hom(M_i,-) to (1) gives

    0 -> Hom(M_i,X) -> Hom(M_i,E) -> Hom(M_i,Y) -> 0,

using Ext^1(M_i,X)=0. Applying Hom(-,M_j) gives

    0 -> Hom(Y,M_j) -> Hom(E,M_j) -> Hom(X,M_j) -> 0,

using the approximation property. Thus both differences in (7) are
entrywise nonnegative because they are actual Hom dimensions.

For the last entry, applying Hom(X,-) gives

    dim Hom(X,Y)=c u-h.

Applying Hom(-,Y), with the surjectivity established in Section 1, gives

    dim End(Y)=u^T b'-(c u-h)
              =h+u^T D u-u^T b-c u.                       (8)

Consequently the full formula is

    H' = [[D,           D u-b],
          [u^T D-c,     h+u^T D u-u^T b-c u]].            (9)

No Euler cancellation has been substituted for a missing exactness
assertion: (7)--(8) compute actual vector spaces. In particular every
entry of (9) is nonnegative, and its last diagonal entry is positive.

Equivalently, with the old summands giving the coordinate basis,

    F=[[I_n,u],[0,-1]],
    H'=F^T H F,       F^2=I,       det F=-1.                (10)

This is the Euler congruence associated with [Y]=sum_i u_i[M_i]-[X].
Since both collections are selforthogonal, their Euler entries are their
Hom entries. Formula (10) gives det H'=det H, but does not itself give
positive elementary word membership.

For completeness, the same calculation works for a simultaneous exact
left-approximation exchange of a direct sum of omitted summands. If its
multiplicity matrix is U and the old Hom matrix is [[D,B],[C,E]], the
new matrix is

    [[D,           D U-B],
     [U^T D-C,     E+U^T D U-U^T B-C U]].                 (11)

Here one must actually have all the stated exact approximation sequences;
positive Ext vanishing follows by the same lifting argument for every
pair of omitted summands. Formula (11) is not a claim that an arbitrary
integral matrix U can be realized by such sequences.

## 4. Projectivity after restriction forces the old zero block

Put Gamma=End_A(M), with multiplication by composition, and let

    R_M(Z)=Hom_A(M,Z)

be a right Gamma-module by precomposition. The retained modules give
the projective Gamma-modules R_M(M_i). Applying this functor to (1)
produces an exact sequence

    0 -> R_M(X) -> R_M(E) -> R_M(Y) -> 0.                  (12)

Proposition. In the situation above,

    R_M(Y) is Gamma-projective  iff  Hom_A(M,X)=0.          (13)

This conclusion does not need minimality of f; it uses that f is monic,
Ext_A^1(M,X)=0, and X has no nonzero summand in add(M).

Proof. The reverse direction follows immediately from (12), since
R_M(E) is projective. For the forward direction, projectivity of R_M(Y)
splits (12), so R_M(X) is projective as well. Choose N in add(M) and
an isomorphism

    R_M(N) -> R_M(X).

Because N lies in add(M), this is induced by an actual map a:N->X:
the functor R_M is fully faithful on add(M), and the same Yoneda
description of maps out of R_M(N) holds with arbitrary target X.
The map R_M(fa):R_M(N)->R_M(E) is a split monomorphism. Both N and E
are in add(M), so full faithfulness lifts its left inverse to a map
r:E->N with r f a=1_N. Thus a:N->X is itself a split monomorphism.
As X has no summand in add(M), N must be zero. Hence R_M(X)=0. QED.

In matrix terms (13) says that requiring the new restricted module to
be projective forces b=0. Thus projectivity of this restriction cannot
provide a genuinely two-sided extension of the positive-word proof:
it removes exactly the old block whose nonzero entries create the extra
subtractions in (9).

This is an actual module obstruction. A formal equality b'=D w with
w nonnegative does not establish projectivity of R_M(Y), and no such
numerical equality is substituted for the module condition in (13).

## 5. The remaining positive-word question

A positive elementary word is a finite product of matrices I+m E_ij,
with i!=j and m a nonnegative integer; zero factors may be omitted.

For b=0 and h=1, (9) becomes

    H'=[[D,D u],[c',1+c'u]],        c'=u^T D-c>=0,

and the factorization from the existing simple-projective exchange note is

    H'=diag(D,1) L(c') U(u),
    L(c')=[[I,0],[c',1]],     U(u)=[[I,u],[0,1]].            (14)

Both block-unipotent factors are positive elementary products. In that
zero-block situation the old positive word supplies a word for D, as
proved in the existing note. The projection condition in Section 4
returns to this situation under the old positive-word hypothesis: with
b=0, det H=1 and positive integer det(D),h force h=1 and det D=1,
and the zero-block word argument gives the retained word. No extension
beyond the earlier case has been produced by imposing projectivity.

For a genuinely two-sided exchange, b!=0 and R_M(Y) is necessarily
nonprojective. The subtractions b and u^T b in (9) remain. Their
nonnegativity consequences are exact Hom facts, but they do not yield
a positive elementary factorization. This note neither proves that
every actual exchange preserves positive words nor supplies an actual
exchange that destroys them. Arbitrary numerical congruences are not
source examples.

No bounded mutation probe is used as evidence for a theorem in this note.

## 6. Classical sources and exact scope

The exchange construction is not asserted as a new tilting theorem.
The local catalog was checked before reading these primary sources.

- Aihara--Iyama, *Silting mutation in triangulated categories*,
  arXiv:1009.3370v3, local source
  `references/items/arxiv/1009.3370v3/source/arxiv-source.tex`,
  lines 929--946 defines the approximation triangle and states mutation
  preserves silting. Lines 981--999 gives the precise additional tilting
  criterion: injectivity of Hom from the retained subcategory into the
  approximation map. A monomorphism of modules satisfies that condition.
  The source credits the classical module mutation development to
  Riedtmann--Schofield and Happel--Unger at lines 163--167. Sections 1--2
  above give the module-level maps needed for this task rather than
  importing unexplained hypotheses from an abstract mutation statement.
- Happel, *Triangulated Categories in the Representation Theory of Finite
  Dimensional Algebras*, Cambridge, 1988, Chapter III, Section 2,
  Lemma 2.9, printed page 109, proves finite global dimension of End(W)
  from positive self-Ext vanishing and a finite add(W)-coresolution of A.
  The standing finite-global-dimension assumption on A is on printed
  page 103. The reusable local derivative is
  `references/derived/text/happel-derived-tilting-invariance.txt`,
  lines 747--787 for the lemma and 78--89 for the standing hypothesis.
  Theorem 2.10 on the same printed page gives the bounded derived
  equivalence. These are the same classical inputs recorded in the
  earlier exchange note. The book has a global convention that the field
  is usually algebraically closed, so this citation alone is not used for
  the all-field conclusion. The field-free derived-adjunction argument
  in that canonical note, explicitly applied in Section 1 above, supplies
  the arbitrary-field finiteness assertion.

The full Hom formula and restriction obstruction are constructing-agent
arguments. The source citations establish the classical setting, with
the stated field caveat; the canonical derived-adjunction argument gives
endomorphism-algebra finiteness over arbitrary fields. None is a citation
for a general positive-word invariance theorem.

## Canonical implications

The exchange theorem supplies actual tilting replacements with the full
Hom-Cartan correction and field scope justified. The restriction-projectivity
criterion forces the old zero block, so it cannot broaden Claim 106's
positive-word closure to genuinely two-sided exchanges. General preservation
of positive words remains open; no arbitrary numerical congruence is promoted
to an actual source example.
