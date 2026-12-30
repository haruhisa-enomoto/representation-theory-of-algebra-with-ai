# Two-indecomposable realizations

Date: 2026-09-15T21:18:58+09:00
Agent: Codex

## Results and scope

Throughout, C is a Hom-finite, idempotent-complete k-linear extriangulated
category with precisely two nonzero indecomposable isomorphism classes.

The following are `proved/agent`, with no claim of novelty:

1. If its E-projectives are add P and its E-injectives are add I, where
   P and I are the two distinct indecomposables, C has an explicit full
   extension-closed realization in the perfect derived category of a
   two-term dg algebra. No splitness assumption on the endomorphism
   division rings is needed.
2. If the two indecomposable endomorphism division rings are k and the
   radical ideal of C has square zero, C has a full extension-closed
   triangulated realization, for every extriangulated structure on C.

In particular, any two-indecomposable counterexample under the standing
Hom-finiteness and idempotent-completeness hypotheses must be Frobenius,
with one projective-injective indecomposable and one other indecomposable.
If it is split over k, some composite of two radical morphisms must be
nonzero. Neither this remaining case nor the unrestricted embedding
question is resolved here.

## 1. Inputs and elementary tools

The preceding [finite-type reduction](2026-09-15-210730-finite-type-defect-reduction.md)
supplies enough E-projectives and E-injectives and Ext-finiteness. If
either projectives or injectives consist only of zero, C is already
triangulated. If all objects are projective or all are injective, E=0
and the split structure embeds in K^b(C). Thus the unhandled cases have
exactly one indecomposable projective and one indecomposable injective.

We use almost-split conflations and the fact that their first and second
maps are respectively minimal left and minimal right almost split.
The needed source is Osamu Iyama, Hiroyuki Nakaoka, and Yann Palu,
*Auslander–Reiten theory in extriangulated categories*,
[arXiv:1805.03776v3](https://arxiv.org/abs/1805.03776v3).
The local file is
`references/items/arxiv/1805.03776v3/source/arxiv-source.tex`:

- lines 790–823: definitions and `PropASEquiv`;
- lines 1050–1088: indecomposable endpoints and existence from sink/source
  morphisms, especially `sink imply right ASE`.

The arXiv page was checked on 2026-09-15 and identifies v3 as the latest
version. The hypotheses hold here: if G is an additive generator, mod C
is the category of finite-dimensional modules over End(G). The functor
rad_C(-,X) has a minimal projective cover, giving a sink morphism to X;
dually source morphisms exist. The cited existence result therefore
applies. This does not presuppose a triangulated embedding.

We also use the algebraic quotient criterion already recorded as Claim 2:
for an exact category B and a class P₀ of projective-injective objects,
B/[P₀] embeds with its specified structure into
D^b(B)/thick(P₀). The source is Xiaofa Chen,
[arXiv:2406.11226v1](https://arxiv.org/abs/2406.11226v1), local
`Exact_dg_categories_II_Embedding_Theorem.tex`, lines 1974–2040,
Proposition-definition `algebraic` and its proof.

### A strict dimension inequality

For any nonzero extension δ realized by A→B→C and any additive generator
G of a Hom-finite category,

    dim_k C(G,B) < dim_k C(G,A) + dim_k C(G,C).                       (1)

Indeed, Hom exactness identifies the kernel at C(G,B) with the image of
C(G,A). Its next cokernel is the defect of δ evaluated at G. This
cokernel is nonzero: if it vanished, C(G,B)→C(G,C) would be surjective,
and since C is a summand of a finite sum of copies of G, 1_C would lift,
splitting δ. Taking dimensions gives (1).

## 2. Distinct projective and injective indecomposables

Suppose the projectives are add P and the injectives are add I, with
P not isomorphic to I. The only potentially nonzero indecomposable
extension group is E(I,P). An almost-split conflation ending at I has
the form

    P --f--> B --g--> I --δ⇢,       B=P^a⊕I^b.                     (2)

Its first endpoint must be P because it is indecomposable and noninjective.

We show B=0. If a,b≥1, B contains P⊕I as a summand, contradicting (1).
Suppose instead B=P^a with a>0. Every component f_j lies in rad End(P),
since an invertible component would make f a section. Every map P→I
factors through f by left almost-splitness. With V=C(P,I), this implies

    V = V rad End(P).

The radical of End(P) is nilpotent, so V=0. Then g=0. A zero map from
a nonzero object cannot be right minimal, contradicting the sink property
of g. If B=I^b with b>0, right almost-splitness similarly gives
V=rad End(I) V=0; then f=0 contradicts its left minimality. This exhausts
the possibilities and proves

    P → 0 → I --δ⇢.                                                (3)

Since P→0 is left almost split, every noninvertible endomorphism of P
is zero, and every map P→I is zero. Dually End(I) is a division ring.
Hom–E exactness in (3) gives bijections

    End(P) → E(I,P),    d ↦ d_*δ,
    End(I) → E(I,P),    e ↦ e^*δ.                                  (4)

There is a unique k-algebra isomorphism θ:End(I)→D=End(P) satisfying
e^*δ=θ(e)_*δ. Multiplicativity follows from the commuting bifunctor
actions; thus this is a ring isomorphism, not just a vector-space match.

The only unrestricted off-diagonal Hom space is W=C(I,P). Regard it as
a D–D-bimodule by its usual left End(P)-action and the right action

    w·d = w θ^{-1}(d).

We have consequently determined the entire additive category and
extension bifunctor: both endomorphism rings are D, C(P,I)=0,
C(I,P)=W, and only E(I,P)=D is nonzero on indecomposables.

### An explicit dg realization

Define a dg k-algebra A by

    A^0=D,       A^(-1)=W,       A^j=0 otherwise,
    differential=0,             W·W=0,

with multiplication involving D given by the bimodule actions above.
In per A, the perfect derived category of right dg A-modules, take

    F(P)=A,       F(I)=A[1].

Since Hom_per A(A,A[j])=H^j(A), the degree-zero Hom spaces and their
compositions are exactly those of C. On End(I) use θ; on W use the
displayed bimodule identification. The degree-one spaces on the two
generators are

    Hom(FI,FP[1])=D,
    Hom(FP,FP[1])=Hom(FI,FI[1])=Hom(FP,FI[1])=0.

Send δ to 1_A, regarded as FI→FP[1]. This respects both extension
actions by (4).

To check the whole specified realization, not just its indecomposable
values, write objects as sums of P and I. Every extension is a matrix
over D from the I-summands of its first argument to the P-summands of
its second argument. Changes of bases put this matrix in rank normal
form over the division ring D. Biadditivity of E and additivity of s
then express every conflation as a sum of (3) and split conflations.
The same is true of all degree-one morphisms between image objects in
per A. Their triangles have middle terms in add(A⊕A[1]), and agree with
s under F. Thus F is fully faithful, identifies E naturally with Hom[1],
and has extension-closed image.

This proves an algebraic realization for the entire distinct-projective/
injective branch, allowing arbitrary finite-dimensional division rings
and arbitrary finite-dimensional W with its prescribed bimodule actions.

## 3. Shared projective-injective object and square-zero radical

Now suppose the projective and injective subcategories are both add Q,
and write X for the other indecomposable. Thus C is Frobenius and only
E(X,X) can be nonzero on indecomposable pairs. In this section assume

    End(Q)/rad End(Q)=End(X)/rad End(X)=k,
    (rad C)^2=0.                                                   (5)

An almost-split conflation has the form

    X --f--> Q^a⊕X^b --g--> X --δ⇢.                               (6)

Its maps have radical components. Put
m=dim_k C(Q,X) and n=dim_k C(X,Q).

Suppose first that the two indecomposables are connected, meaning at
least one of m,n is nonzero. Applying C(Q,-) to (6), the first map is
zero because it composes two radical morphisms. The last extension term
is zero because Q is E-projective. Hence

    C(Q,Q^a⊕X^b) --g∘--> C(Q,X)

is an isomorphism. It kills the radical of End(Q) in each Q-summand and
all C(Q,X) in the X-summands. Consequently

    a dim_k rad End(Q)=0,       bm=0,       m=a.

For the last equality, once those killed summands are zero, each remaining
Q-summand contributes its single scalar endomorphism. The dual argument
uses Q's injectivity and gives n=a and bn=0. Connectedness therefore
forces a>0, b=0, and End(Q)=k.

Apply C(X,-) to the middle of (6). The map induced by g is zero by
(rad C)^2=0, while the map induced by f has image of dimension one: it
kills rad End(X), and f is nonzero. Exactness yields

    a n = 1.

Since n=a, we have a=n=m=1. Finally, every radical endomorphism of X
factors through the left almost-split map f:X→Q. Such a factorization
is a product of radical maps, hence zero. Thus End(X)=k as well.

We have proved that the connected category necessarily has the following
form, up to k-linear equivalence:

    End(X)=End(Q)=k,
    C(X,Q)=k a,      C(Q,X)=k b,
    ba=ab=0,
    E(X,X)=k δ,      s(δ)=[X --a--> Q --b--> X].                    (7)

Indeed, Hom–E exactness identifies End(X)=k with E(X,X), because
C(X,g)=0 and E(X,Q)=0. Every extension between sums is again a matrix
over k, so rank normal form determines all its realizations from (7)
and the split ones. There is no further realization parameter to match.

## 4. An exact-category quotient realizing the connected case

Let R=k[t]/(t^3), S=R/(t), and U=R/(t^2). Every finite-dimensional
R-module is a sum of S,U,R, by the decomposition of a nilpotent operator
with cube zero. Equip the additive category mod R with the following
relative exact structure F: retain precisely the usual short exact
sequences which remain exact under both Hom_R(U,-) and Hom_R(-,U).

This is a Quillen exact structure. For completeness, the lifting and
extension conditions defining it are preserved under pullbacks of
epimorphisms and pushouts of monomorphisms. For composites, successive
lifts show closure of the Hom(U,-) condition under composing deflations;
for composing inflations, lift first modulo the intermediate object and
then lift the remaining map into the intermediate quotient. The dual
argument proves the Hom(-,U) conditions. These checks take place among
ordinary short exact sequences, so their kernels and cokernels are
unchanged. Split sequences satisfy both conditions.

Write B=(mod R,F). Both U and R are projective-injective in B: this is
the defining condition for U, and R is projective-injective in the usual
module category. The ordinary nonsplit sequence

    0 → S --i--> U --p--> S → 0,       i(1)=t, p(1)=1,              (8)

belongs to F. Indeed, Hom(U,p) and Hom(i,U) are surjective, as witnessed
by 1_U; their target spaces are one-dimensional. Thus B has enough
projectives and injectives, with precisely add(U⊕R) as each class.

Its only nonzero extension group on indecomposable pairs is F(S,S)=k,
generated by (8). This follows from projective-injectivity of U,R and
Ext^1_R(S,S)=k; the latter also follows directly by writing the nilpotent
operator of a two-dimensional extension of S by S. Hence all F-conflations
are sums of (8) and split sequences after changes of bases on the endpoints.

Take the ideal quotient B/[R]. The image of R is zero. Between S and U,
the maps factoring through R are as follows:

- None in End(S), Hom(S,U), or Hom(U,S) except zero.
- In End(U), exactly k t, where t denotes multiplication by t.

For example, U→R, 1↦t, followed by R→U, 1↦1, gives multiplication by
t. All maps U→R have image in tR, so a composite through R cannot have
a nonzero scalar part on U. A map S→R has image in k t^2, which every
map R→U kills; every map R→S kills tR. These also verify the other
three assertions.

Consequently B/[R] has exactly the Hom spaces and compositions in (7),
with X represented by S and Q by U. Its induced extension is still
k in the (S,S) position, and (8) supplies the specified realization.
Thus C is equivalent as an extriangulated category to B/[R]. Chen's
criterion gives the required full extension-closed embedding into

    D^b(B)/thick(R).

Here D^b(B) uses the relative exact structure F, not the usual abelian
exact structure on mod R. Replacing it by the latter would not establish
the required identification of degree-one extensions.

Notice that C itself is not exact: a b=0 with b≠0 makes the inflation
a:X→Q nonmonic, and the same equality with a≠0 makes b:Q→X nonepic.
It is not triangulated either, since Q is a nonzero E-projective object.
This supplies a concrete genuinely intermediate test case, not a
counterexample to embedding.

## 5. Disconnected cases and the resulting boundary

Still in the shared-projective-injective branch, if C(Q,X)=C(X,Q)=0,
the underlying category is the product add Q × add X. Every conflation
with endpoints in add X also has middle in add X, by applying C(Q,-)
and using End(Q)≠0. E vanishes whenever an argument is in add Q, so the
specified extriangulated category is the product of the split category
add Q and the restricted extriangulated category add X. The latter has
one indecomposable and is triangulated by the preceding finite-type
result, since E(X,X)≠0. The product embeds in

    K^b(add Q) × (add X with its triangulation).

No algebraicity claim is made for this disconnected realization.

Together with Sections 1–4 this proves result 2 for every two-object
split radical-square-zero underlying category. In the general
two-indecomposable problem, Section 2 already eliminates the
non-Frobenius branch. Disconnected shared-projective-injective examples
also embed without assumption (5). The remaining two-object problem is
therefore connected and Frobenius, with one projective-injective Q and
one nonprojective X. Under the split endomorphism-division-ring
assumption, its radical has nonzero square.

The proof does not classify the possible nonzero radical composites in
that remaining case. Without (rad C)^2=0, the maps C(Q,f) and C(X,g)
used in Section 3 need not vanish, and neither the multiplicity argument
nor the quotient model above follows. Nor may one replace C by its
triangulated stable category: doing so kills Q and the morphisms through
Q which a fully faithful realization must retain.

All arguments here are symbolic proofs; no finite computational census,
QPA calculation, or data output was produced.

## Canonical implications

Record the two-indecomposable realization boundary at `proved/agent`.
In the two-object class, focus moves to the connected Frobenius case;
over split endomorphism division rings, nonzero radical compositions
are necessary. Keep the unrestricted question open. The quotient in
Section 4 should prevent repeating the false shortcut that a connected
Frobenius extriangulated category with two indecomposables must be exact.
