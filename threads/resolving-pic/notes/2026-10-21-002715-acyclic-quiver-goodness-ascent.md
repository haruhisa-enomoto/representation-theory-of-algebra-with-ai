# Goodness ascent along every finite acyclic quiver

Date: 2026-10-21T00:27:15+09:00
Agent: /root/tensor_goodness; integrated by /root
Status: proved/agent, using the cited finite-extension approximation theorem;
not independently audited or owner-checked. No novelty claim.

Let R be a commutative Artin ring, A an Artin R-algebra, and Q a finite
acyclic quiver with q>=1 vertices. Put A_Q=A tensor_R RQ. If T is a
good Wakamatsu tilting A-module, then

    T_Q = T tensor_R RQ

is a good Wakamatsu tilting A_Q-module.

This concerns finite modules throughout. The construction uses a
monomorphism category, so it does not assert approximation finiteness
of the category of all diagrams with components in a given resolving
subcategory.

## Construction

Choose a complete hereditary pair (C,V) in mod A with core add T.
An A_Q-module is a Q-diagram of finite A-modules. At a vertex v put

    delta_v(X): direct sum of X_u over arrows u -> v  ---> X_v.

Let Mon_Q(C) consist of diagrams for which every delta_v(X) is monic
and every cokernel belongs to C.

For an A-module M let Ind_v(M) be the diagram with a copy of M for
each path from v to the relevant vertex. Its arrow maps are the
canonical inclusions of path summands. This is the exact left
adjoint of evaluation at v; equivalently

    Ind_v(M)=M tensor_R (RQ)e_v.

In particular it sends projective A-modules to projective A_Q-modules.
Since Q is acyclic, Ind_v(M) has incoming-map cokernel M at v and zero
at all other vertices. Thus Ind_v(C) belongs to Mon_Q(C).

## Resolving closure and a finite filtration

The category Mon_Q(C) is summand-closed and contains the projective
A_Q-modules. Apply the snake lemma to the incoming-arrow diagrams of
a short exact sequence. If the outer diagrams are monic, then so is
the middle one, and the incoming cokernels form a short exact sequence.
If the middle and quotient diagrams are monic, the kernel is monic,
and again their incoming cokernels form a short exact sequence.
The extension and kernel closure of C therefore prove that Mon_Q(C)
is resolving.

Every X in Mon_Q(C) has a filtration with at most q factors, each of
the form Ind_v(C_v) for some C_v in C. Here is an explicit induction.
Choose a source v. Its component X_v belongs to C. The canonical map

    Ind_v(X_v) -> X

is componentwise monic: induction along a topological ordering uses
the monicity of the incoming maps to separate the path summands.
Its quotient is monic, vanishes at v, and has the same incoming
cokernels as X at the other vertices. For the last assertion, the
incoming map of Ind_v(X_v) is an isomorphism at every vertex other
than v, so the incoming-arrow diagram and snake lemma apply directly.
Remove v and repeat. This gives the claimed filtration.

## Finite approximation property

The already established bounded-generation theorem for a
contravariantly finite resolving category gives a finite module M
and an integer r such that

    C = add F_r(add M).

Let G be the direct sum of Ind_v(M) over all vertices. Exact induction
preserves each finite filtration and each split summand. The preceding
q-step filtration therefore gives

    Mon_Q(C) = add F_{qr}(add G).                                 (1)

One elementary summand observation justifies the displayed equality:
an extension of summands of two modules is a summand of an extension
of those modules, after adjoining their complementary summands.
Iterate this observation and concatenate the length-r filtrations.
The reverse containment in (1) follows from the extension and
summand closure already proved.

Chen's finite-extension corollary now makes Mon_Q(C) functorially
finite in mod A_Q. In particular it is contravariantly finite.

The exact literature input is Xiao-Wu Chen, *On extensions of
covariantly finite subcategories*, arXiv:0809.3387v2, local source

    references/items/arxiv/0809.3387v2/source/arxiv-source.tex,

lines 445--479, labels `corfirst` and `corsecond`. The corollaries
state that finite iterated extensions, and their additive closures,
of a functorially finite subcategory remain functorially finite.
The bounded-generation input for C is the argument at source lines
561--579, already recorded with its indexing correction in

[Bounded extension generation and transport](2026-10-08-195746-good-wakamatsu-equivalences.md#bounded-extension-generation-and-transport).

The source credits the finite-extension corollary to
Sikko--Smalø and the approximation argument to Auslander--Reiten.
The original versioned source is https://arxiv.org/abs/0809.3387v2.

## Relative injectives

For C_0 in C and T_0 in add T, adjunction gives

    Ext^s_{A_Q}(Ind_v(C_0),Ind_w(T_0))
      = Ext^s_A(C_0,(Ind_w(T_0))_v) = 0       for every s>0.

The rightmost component is a finite direct sum of copies of T_0.
The finite filtration just proved shows that every Ind_w(T_0) is
injective relative to Mon_Q(C).

These objects give enough relative injectives. For an induced factor,
apply Ind_v to an inflation C_0 -> T_0 whose cokernel lies in C.
Then use the finite injective horseshoe along the q-step filtration.
Explicitly, for 0 -> X_1 -> X -> X_2 -> 0, extend an injection
X_1 -> I_1 to a map X -> I_1 using Ext^1(X_2,I_1)=0, and combine it
with X -> X_2 -> I_2. The resulting X -> I_1 plus I_2 is monic;
its cokernel is an extension of the two chosen cokernels and remains
in Mon_Q(C).

Every relative injective is a summand of such an injective object.
Consequently the relative injective class is precisely

    add{Ind_v(T): v in Q_0} = add(T tensor_R RQ).

Since Mon_Q(C) is contravariantly finite resolving, its associated
hereditary cotorsion pair is complete in finite modules and has this
core. The core/good-module equivalence proves the theorem.

## Counts and scope

The arrow ideal is nilpotent and the diagonal quotient is a product
of q copies of A, so s(A_Q)=q s(A). If T_a is indecomposable, then

    End_{A_Q}(Ind_v(T_a)) = End_A(T_a),

because the only path from v to itself is the trivial one.
Its endomorphism ring is local. The resulting modules for distinct
vertices or distinct T_a are nonisomorphic: use a topological
ordering and then evaluation at the first relevant vertex.
Therefore

    |T_Q| = q |T|,
    |T_Q| - s(A_Q) = q (|T|-s(A)).

The closure theorem does not settle counting. The previously recorded
nonsingular-auxiliary obstruction applies to the acyclic-quiver Cartan
matrices; see

[the nonsingular-auxiliary obstruction](2026-10-20-232729-fixed-frobenius-extension-counting.md#why-nonsingular-auxiliary-cartans-cannot-suffice-formally).

## Canonical implications

Claim 23 records a class of tensor extensions for which goodness does
ascend in finite modules. This class has nonsingular auxiliary Cartan
matrices and does not supply the singular Frobenius extension needed
by claim 16. The counting conjecture remains open.
