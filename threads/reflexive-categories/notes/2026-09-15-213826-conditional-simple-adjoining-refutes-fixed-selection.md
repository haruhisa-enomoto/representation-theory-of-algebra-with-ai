# Conditional adjoining has canonical minima without a fixed selection

Date: 2026-09-15T21:38:26+09:00
Agent: /root
Status: proved/agent

## Question and result

This answers Question 1 of the
[15 September research questions](2026-09-15-213625-uniform-completion-research-questions.md)
negatively. Finite additive output, Yoneda idempotence, preservation by
selected enlargement, and canonical least representatives do not force the
fixed adjoining form add(M⊕Σ_D) with Σ_D depending only on the reflexive
minimum D. The counterexample is one module-theoretic rule on every
finite-dimensional k-algebra, over any field k.

Its minimum theorem holds for unpointed k-linear equivalence. It is not
merely a calculation with marked subcategories of one example. The proof
uses the earlier reflexive-minimum and intermediate-equivalence extension
theorems, at their recorded proved/agent status. No computation or literature
priority assertion is used.

## Construction from the input algebra

All modules are finite-dimensional right modules. Work up to Morita
equivalence with basic algebras. Let D be the canonical basic minimum of
the reflexive class of A, and write

    A ≅ End_D(M),       D ∈ add M,       M ∈ ref D,

with M basic. This uses no extra input: for the mandatory idempotent e
obtained by the original degree-0,1 simple-Ext criterion, take
D=eAe and M=Ae. Let B(M) be the set of isomorphism classes of
indecomposable summands X of M that are neither projective nor simple.
Define the finite set

    Q(M) = {S : S is a nonprojective reflexive simple D-module,
                Hom_D(X,S) ≠ 0 for some X ∈ B(M)}.

Equivalently Q(M) consists of the nonprojective reflexive simple summands
of the tops X/X rad D of the indicated X. Only the selected simple modules
must be reflexive; the entire top need not be reflexive. Let Σ(M) be their
basic direct sum, and put

    T_top(A) = add_A(A ⊕ Hom_D(M,Σ(M))).                 (1)

Under Hom_D(M,−):ref D ≃ ref A, its image reads

    E(M) = add_D(M⊕Σ(M)).                              (2)

The symbol T_top is local notation for this construction, not a claimed
literature name. Projective and simple summands are excluded from B(M)
deliberately: the rule never adds a module that could itself produce further
additions.

## Invariance under unpointed equivalence

Two earlier results are load-bearing:

1. Every equivalence between full additive categories intermediate between
   proj and ref extends to an equivalence of the full reflexive categories.
2. Every equivalence between reflexive categories preserves the canonical
   minimum projective subcategory. On basic minimum algebras D,D', it takes
   the regular object D to D'.

For completeness, (2) follows from the fact that every realizing regular
object contains the minimum object: apply this to an equivalence ref D ≃
ref D'. The basic minima are isomorphic and have the same number of
indecomposable projectives, so the containment must be equality.

Restriction to proj D therefore induces a Morita equivalence of the entire
module categories of D and D'. This agrees with the original equivalence
on reflexives, because Hom from the projectives recovers their underlying
modules. It consequently preserves projectivity, simplicity, reflexivity,
and Hom_D(X,S)≠0. Thus B(M) and Q(M) transport under every such equivalence.
This proves that (1) is independent of the choices in the normalization and
is a single Morita-invariant operation on all finite-dimensional algebras.

The same observation will identify the minimum under an equivalence of
completed categories, even when that equivalence does not preserve the
starting projective image add M.

## Idempotence and selected enlargement

Write N=(M⊕Σ(M))_basic. The only new summands of N are nonprojective
simples. Hence

    B(N)=B(M),       Q(N)=Q(M).                         (3)

The algebra End_D(N) remains in the same reflexive class, with minimum D.
Equation (3) says that applying (1) to it adds nothing. This proves
idempotence through Yoneda: an additive generator N identifies E(M) with
proj End_D(N), and that projective category is fixed by T_top.

More generally, if M ∈ add V ⊆ E(M), the new indecomposables of V are
among Q(M), so B(V)=B(M), Q(V)=Q(M), and E(V)=E(M). For arbitrary
X∈T_top(A), transport X to E(M); the algebra End_A(A⊕X) identifies
with End_D(M⊕X_D). The preceding equality proves preservation by the
natural selected enlargement functor, including nonsquarefree generators
after removing repetitions.

The output always has finite additive type, since M is finite and Q(M)
is a subset of the finite set of simple D-modules. Thus T_top stays in the
finite additive Hom-finite idempotent-complete domain. Also
proj A ⊆ T_top(A) ⊆ ref A. No finite-type assumption on ref A is used.

The rule is additionally monotone in reflexive generators: add M ⊆ add V
implies B(M)⊆B(V), Q(M)⊆Q(V), and E(M)⊆E(V). Thus failure of fixed
adjoining is not caused by a failure of this natural monotonicity property.

## Canonical least and greatest representatives

Let M_- be the basic sum of the summands of M whose classes do not belong
to Q(M). Since every class in Q(M) is simple and nonprojective, M_- still
contains D and every member of B(M). Therefore

    B(M_-)=B(M),       Q(M_-)=Q(M),
    E(M_-)=E(M).                                      (4)

Consequently End_D(M_-) is a representative of the same T_top-class.

We now check leastness for arbitrary equivalent representatives. Suppose
T_top(A') ≃ T_top(A). Extend this equivalence to the reflexive categories
and identify their minimum algebras using the preceding Morita equivalence.
The projective image of A' is add V for a basic reflexive generator V over
D. Transport of the rule gives

    E(V)=E(M).                                        (5)

Every nonsimple nonprojective indecomposable of E(M) must already belong
to V: the operation only adds simples. Thus B(V)=B(M) and Q(V)=Q(M).
Every indecomposable of E(M) outside Q(M) must likewise already occur in
V. These are exactly the summands of M_-. The remaining summands of V
can only be members of Q(M). Conversely (4) shows that every such choice
works. All basic representatives are therefore

    End_D(M_- ⊕ Σ_U),        U ⊆ Q(M),                 (6)

where Σ_U is the basic sum of U. Distinct U may give isomorphic algebras.
The empty choice gives the canonical least representative and the full
choice gives the canonical greatest representative. The marked projective
images form the entire Boolean interval

    [add M_-, E(M)].                                  (7)

Leastness is compatible with every equivalence, not just one chosen
identification: the compulsory subcategory is recovered from E(M) by
deleting the simple classes selected by its nonsimple nonprojective
indecomposables, all relative to the intrinsic D. Every equivalence preserves
this recipe. Equivalence of T_top-values is consequently characterized by
isomorphism of their basic least algebras. For the converse, apply the
well-defined operation to isomorphic least algebras.

There is also an explicit corner formula after the original normalization.
Write X_i=e_iAe for the indecomposable summands of M=Ae, and let K(A)
be the mandatory support defining e. Set

    H={j not in K(A) : X_j rad D ≠ 0}.

The removable labels are precisely those i satisfying

    i not in K(A),       X_i rad D=0,
    e_i A e_j ≠ 0 for at least one j∈H.               (8)

Indeed X_i is nonprojective exactly off K(A), and an indecomposable X_i
is simple exactly when X_i rad D=0. The double-centralizer identification
gives e_iAe_j≅Hom_D(X_j,X_i), so (8) is exactly membership in Q(M).
If f is the sum of the primitive idempotents not removed, the minimum is
fAf. This criterion still uses D=eAe; it does not resolve Question 3's
request for an independent homological reconstruction mechanism.

## The fixed-adjoining conclusion fails

For every basic reflexive-minimal D, B(D) is empty, so

    T_top(D)=proj D.                                  (9)

If the fixed form of Question 1 held, applying it at M=D would force
Σ_D to have no nonprojective summands. The form would then force
T_top(End_D(M))=proj End_D(M) for every M in that reflexive class.

This contradicts the following example over any field. Put

    D=k[t]/(t³),       S=D/(t),       L=D/(t²).

The indecomposable finite modules are D,L,S, by the Jordan decomposition
for a nilpotent operator with cube zero. Each is reflexive: for 1≤a≤3,
Hom_D(D/(t^a),D)=t^(3−a)D has dimension a, and the map sending 1 to
t^(3−a) separates every nonzero element of D/(t^a). Evaluation is injective
and has equal-dimensional source and target, hence is an isomorphism.
The unique simple embeds in D, so its Hom into D is nonzero; the mandatory
support is the sole vertex and D is already the reflexive minimum.

For M=D⊕L, B(M)={L} and Hom_D(L,S)≠0, so Q(M)={S}. Therefore

    E(D)=add D,
    E(D⊕S)=add(D⊕S),
    E(D⊕L)=E(D⊕L⊕S)=add(D⊕L⊕S).                      (10)

In particular A=End_D(D⊕L) has a strictly larger T_top-category than
its projectives. This refutes the fixed form using both (9) and (10).

The four basic representatives of this reflexive class split as follows:

| Least representative | Greatest representative |
|---|---|
| D | D |
| End_D(D⊕S) | End_D(D⊕S) |
| End_D(D⊕L) | End_D(D⊕L⊕S) |

The dimensions in the last row are 9 and 14, respectively, using
dim Hom_D(D/(t^a),D/(t^b))=min(a,b); they have two and three simples.
Thus the rule identifies non-Morita-equivalent algebras. The first two rows
have different numbers of indecomposables in their completed categories,
so reflexive equivalence is strictly coarser. The resulting equivalence is
strictly intermediate between Morita and reflexive equivalence.

## What the counterexample explains

The previous fixed-adjoining family allows a single optional set over D.
Here the optional set is determined by the nonsimple nonprojective objects
in the particular completed category. Those objects cannot themselves be
added, so their presence and the selected simple quotients do not change
as one moves among its representatives. This gives the same simultaneous
removal and extremal theory, while the optional set varies between completed
categories with the same reflexive minimum.

The example does not show that classifying uniform operations is hopeless.
It isolates a missing distinction: fixed selection over a reflexive class
versus selection determined by compulsory objects in a smaller completed
category. Nor does it assert a classification by this enlarged mechanism.
Both constructions still depend on the original reflexive minimum theorem.

## Canonical implications

Question 1 of the 15 September list has a negative answer, proved/agent.
The universal necessity of fixed adjoining is refuted even by a monotone
rule with finite outputs and Boolean intervals of representatives. Claim 78
records the construction, its extrema, and the refutation. Questions 2 and
3 remain recorded and unresolved; neither is automatically activated.

Proof dependencies:

- [Canonical minimum and every realization contains it](2026-09-13-174422-minimal-reflexive-representative.md).
- [Extension of intermediate equivalences](2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#equivalences-inside-ref-extend-to-ref).
- [Fixed adjoining and invariance of module theory over the minimum](2026-09-14-185115-uniform-adjoining-completions-with-minima.md).
