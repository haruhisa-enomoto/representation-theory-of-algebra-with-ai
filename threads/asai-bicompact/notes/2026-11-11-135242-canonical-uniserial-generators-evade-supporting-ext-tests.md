# A canonical uniserial generator evades the supporting-stable Ext test

Date: 2026-11-11T13:52:42+09:00
Agent: OpenAI Codex
Status: proved/agent over every field; not independently audited or owner-checked

There is a 37-dimensional algebra A and a faithful, ordinarily rigid,
uniserial brick M such that T=T(M) is functorially finite, its canonical
lower semibrick is {M}, and

    Ext^1_A(M,B)=0 for every B in S(T),
    g_M(M)=-1.                                         (1)

Here S(T) is the finite supporting-stable set of
[Claim 10](../CLAIMS.md#10-weak-separators-give-finite-stable-walls-and-rank-reductions),
and g_M is the class of the minimal projective presentation. In fact
S(T) has three members, and one extension by a quotient outside S(T)
produces an Ext-projective generator of T.

This refutes the proposed implication from ordinary Ext vanishing on S(T)
to nonnegativity of g_M, even for a canonical singleton generator of an
actual bicompact class. It removes the redundant-summand limitation of the
[earlier example](2026-11-11-124234-supporting-stable-ext-tests-miss-redundant-generators.md).
It does not refute Asai, or the weaker assertion that the Ext-vanishing
hypothesis alone forces functorial finiteness: T here is functorially finite.

## Algebra and the uniserial module

Use right modules, with paths composed in traversal order. The arrows are

    a:0->1,   b:1->0,   c:0->2,   d:2->0,

and

    A=kQ/(ba, dcd, dabcda).

Every nonzero path is a contiguous subword of

    w=abcdabcdc.                                        (2)

Indeed a must be followed by b, b by c, and c by d. At d one may take
c, after which the path must stop, or take a; the relation dabcda forbids
a second such d-to-a turn. This also enumerates the path basis. The right
projectives P_0,P_1,P_2 have dimensions 19,10,8, respectively.

Let M have basis u_0,...,u_9 at the successive vertices

    0,1,0,2,0,1,0,2,0,2.

Each arrow carries u_i to u_(i+1) when it is the corresponding letter of
(2), and kills u_i otherwise. Thus dimvec M=(5,2,3). Distinct nonzero
paths have disjoint supports in their action matrices, and every path
occurs in (2); the primitive idempotents have disjoint diagonal supports.
Consequently M is faithful.

Every nonzero submodule is a tail of this basis. To see this, choose a
vertex-homogeneous vector with least nonzero position i. Applying the
successive letters of the word produces vectors with leading positions
i,i+1,...,9. They span the whole tail by triangular elimination. Hence the
quotients of M are exactly Q_l, 1<=l<=10, obtained by retaining its first
l basis vectors. In particular M is uniserial.

A homomorphism from M to itself is determined by the image of u_0. The
relation u_0 c=0 eliminates its coefficients at positions 2,6,8. The
relation u_0 abcdc=0 eliminates the coefficient at position 4. Only a
scalar multiple of u_0 remains, so End_A(M)=k.

## The presentation weight and ordinary rigidity

The cover P_0->M has kernel

    cA direct-sum abcdcA = P_2 direct-sum S_2.           (3)

Prefixing by c identifies P_2 with cA: it introduces no new zero path.
The path abcdc is annihilated by d, so its right ideal is S_2. The two
ideals have disjoint path bases, and the remaining ten paths give M.
Therefore

    g_M=[P_0]-2[P_2],       g_M(M)=5-2*3=-1.             (4)

The module M has simple socle S_2. Thus Hom(P_2+S_2,M) has dimension
3+1=4. Restriction from Hom(P_0,M), of dimension 5, has kernel End(M),
of dimension 1. It is surjective, proving Ext^1(M,M)=0. Also
Ext^1(M,Q_1)=Ext^1(M,Q_2)=0, since both targets vanish at vertex 2.

## The complete supporting-stable set

Every member of S(T) is a quotient of M by the
[finite supporting-stable theorem](2026-11-11-130210-supporting-stable-quotients-generate-the-dimension-cone.md).
Write q_l=[Q_l] and use composition vectors. They satisfy

    q_3=q_2+q_1,          3q_4=q_10+q_2,
    q_5=q_4+q_1,          q_6=q_4+q_2,
    q_7=q_6+q_1,          q_8=2q_4,          q_9=q_8+q_1. (5)

If a supporting weight vanishes on any Q_l with 3<=l<=9, these
identities force it to vanish on a proper nonzero quotient of Q_l.
For l=4 use Q_2; for l=8 use Q_4. Thus none is stable at a supporting
weight. Conversely Q_1, Q_2 and M are stable for

    (0,0,0),          (1,-1,0),          (3,0,-5),

respectively. The last weight is positive on all proper nonzero Q_l;
the middle weight is nonnegative on every Q_l and positive on Q_1.
All three weights are therefore nonnegative on T, since objects of T
are filtered by quotients of copies of M. We have proved

    S(T)={Q_1,Q_2,M}.                                   (6)

Equations (3)--(6) prove the Ext vanishing and negative weight in (1).
It remains to establish functorial finiteness and the canonical label.

## One extension gives an Ext-projective generator

Let E have the ten u-vectors of M and four additional vectors v_0,...,v_3
following the prefix abc. Keep the word actions on both groups, and add

    u_4 c=v_3.

All unmentioned arrow actions are zero. This is an A-module: the three
relations vanish, including dcd since the added c-image has zero d-action.
The v-vectors give a nonsplit sequence

    0 -> Q_4 -> E -> M -> 0,        dimvec E=(7,3,4).    (7)

A section would send u_0 to u_0+lambda v_0, but abcdc kills the latter
summand and sends the former to v_3. This contradicts the relation in M.

There is a minimal projective resolution

    0 -> P_2^3 -> P_0^2 -> E -> 0,                     (8)

whose three columns, with respect to the two generators u_0,v_0, are

    (c,0),       (0,c),       (abcdc,-abc).

The first two columns embed copies of P_2. The third does too because
prefixing by abc embeds P_2. Their images are independent: the second
coordinate of the third uses paths starting with a, disjoint from cA;
the first two coordinates are in separate copies. The quotient has
dimension 38-24=14 and has the displayed action of E. This proves (8).

For every l, restriction in (8) is the map

    (Q_l)_0^2 -> (Q_l)_2^3,
    (x,y) |-> (xc, yc, xabcdc-yabc).                    (9)

It is surjective. For l<4 the target is zero. For 4<=l<=7, the third
coordinate can be chosen using the coefficient of y at position 0,
independently of yc. For 8<=l<=9, use the coefficients of y at positions
0 and 4. For l=10 these provide positions 3 and 7 of the third coordinate,
and the coefficient of x at position 4 provides position 9. In each
case xc and yc can be chosen independently using positions 2,6,8 as
available; none of the coefficients just used interferes with them.
Therefore

    Ext^1(E,Q_l)=0 for 1<=l<=10.                        (10)

Every object of T is filtered by these Q_l: first filter a quotient of
M^r by the images of its summands, and then use T=Filt(Fac M). Thus
Ext^1(E,T)=0. Sequence (7) also gives T(E)=T(M). The vanishing makes
Fac E extension-closed: lift an epimorphism from a sum of E onto the
quotient of an extension, and combine it with a generating epimorphism
onto the submodule. It follows that

    T(M)=Fac E.

This torsion class is functorially finite, hence bicompact.

Finally End(Q_4)=k, Hom(M,Q_4)=k and Hom(Q_4,M)=0. Formula (3) gives
Ext^1(M,Q_4)=k, so (7) is its universal extension. The elementary
[universal-extension endomorphism calculation](../../brick-semibrick-bicompact/notes/2026-09-09-135351-minimal-witness-monobricks-and-universal-extensions.md#a-universal-extension-of-a-brick-by-quotient-witnesses)
gives End(E)=k[epsilon]/(epsilon^2), with radical image Q_4. By (10),
E is tau-rigid; its radical-image quotient is M. The tau-rigid/left-finite
semibrick correspondence therefore identifies {M} as the canonical lower
semibrick of T. See Asai, *Semibricks*, arXiv:1610.05860v5, source
`arxiv-source.tex`, lines 801--817, Theorem `sttilt_fsbrick`.

## Verification and canonical implications

The proof is symbolic over every field. A separate
[fixed-input verifier](../../../experiments/asai-bicompact/verify_uniserial_supporting_ext_counterexample.py)
checks the algebra, faithfulness, presentations, exact sequence and Ext groups
over Q, F_2 and F_3 using QPA. Its local certificate and regeneration command
are specified in the [computation record](../../../results/asai-bicompact/uniserial-supporting-ext-counterexample.md).
The finite checks do not supply the all-field scope or the classification of S(T).

Replace the open canonical-generator Ext-to-weight question in ACTIVE.md by
this refutation. Claim 10's dimension-cone and projective-presentation results
remain valid; append only the limitation and evidence link. No catalog entry
is added. The pd<=1 consequence remains valid, and Asai remains open.
