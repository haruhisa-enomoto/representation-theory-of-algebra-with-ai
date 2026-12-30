# A noninflated negative-unit adjunction from the induced radical

Date: 2026-10-24T19:41:42+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used. The separate continuation
linked below proves infinite global dimension.

The parent proposed induction of rad P0 and quotienting its second action
channel by J1. This note constructs those maps, identifies a further actual
quotient of the first channel, and proves that the resulting module has
orientation pair (1,1). The induced tensor presentation and the initial
quotient proposal are attributed to `/root`; the operator obstruction and
simultaneous two-channel quotient below are the present agent's construction.

## 1. Constructing inputs and conventions

Use the actual exterior source R, balanced B=R semidirect M, and sixteen
summands G16 of the canonical 190733 balanced-completion notes. All modules
are right modules. Put T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T, z=xy.
Write Jc for the square-zero coefficient ideal of R, and J0=e0 Jc,
J1=e1 Jc. These two coefficient rows are isomorphic as right R-modules,
with representation (T,T,T). They are distinct from the eight-dimensional
module J=(I/I^2,T/I^2,T/I^2).

The source modules are

    X=rad P2=(I,T,T),
    U=(I tensor P0) direct_sum P1 --rho--> X,
    K=ker rho,
    A=K direct_sum X^3,
    M=Hom_T(X,A).

On the three X copies, the left T action is T/I^2 on their index:
x,y take the root copy to the two child copies and kill the children.
These are actual bimodule statements from
`2026-10-24-183327-balanced-extension-evaluation-has-a-proper-image-and-explicit-projective-summands.md`.
The five reduced balanced modules F_i and their exact image/annihilator
formulas are the constructing inputs from
`2026-10-24-190733-reduced-balanced-evaluation-the-actual-operator-category-and-basicness.md`:

    F_i=U_i(first) direct_sum O_i(second),
    F_i M=A_i,
    F_i/ann_M F_i=X_i.

Every U_i is a quotient of U plus its indicated projective buffers.
The X_i are X1, X2, X, X, X, where
X1=(I/I^2,k,k) and X2=(I,T/I^2,T/I^2). Their a' maps are identities.

Write R0=rad P0. The parent's actual source proof
`2026-10-24-194142-the-radical-pairing-and-the-two-lifting-defects.md` gives

    alpha(R0)=-1, beta(R0)=1,
    End_R(R0) local with residue Q.

The exact corank-one Cartan border formula is

    det End_B(G16 direct_sum W)=-alpha(W) beta(W)

for a new split indecomposable W. For inflated targets, alpha has the
formula in `2026-10-24-194142-the-radical-pairing-and-the-two-lifting-defects.md`. Its beta uses only the four inflated
modules P0,P1,S2,X. These facts are inputs, not independently audited here.

## 2. The actual induced tensor presentation

Let W_ind=R0 tensor_R B. As right R-modules it is

    W_ind=R0 direct_sum (R0 tensor_R M).

The cover (a,b):P1^2->R0 has coefficient-kernel vectors (-xj,j),
j in J1, and simple-kernel vectors

    (-z_12(1),c),       (-z_12(y),d).

Every coefficient-ideal element acts as zero on the left of M, because
X Jc=0. Also e1 M and e2 M identify with A by evaluation at 1 in the
corresponding free left-T summands of X. Left multiplication by c,d on M
then identifies with left multiplication by x,y on A. Tensoring the cover
therefore gives exactly

    R0 tensor_R M = A_a direct_sum (A/IA)_b.       (1)

The subscripts remember the a and b generators. This is a tensor cokernel,
not an exactness assertion about induction on other sequences.

In particular, with theta_j denoting the restriction of theta in M to
the vertex-j free T summand of X, the action is

    a theta = (theta_1(1),0),
    b theta = (0,[theta_1(1)]),
    aa' theta = (theta_2(1),0),
    ac theta = (x theta_2(1),0),
    ad theta = (y theta_2(1),0),
    ba' theta = (0,[theta_2(1)]).                 (2)

The coefficient row J0 acts trivially. Formula (2) also specifies the
appropriate Peirce components when theta has only one nonzero component.

## 3. The second channel and its actual summands

There is an actual right-R decomposition

    K/IK = J1 direct_sum Z^2 direct_sum S2^2.      (3)

Here Z is the length-two a' module. For explicit representatives, the
J1 summand consists of the old P1 coefficient vectors j. The two Z
summands are represented by x tensor b and y tensor b and their a'
translates. The two S2 summands are represented by

    C* = (-x tensor aa', c),
    D* = (-y tensor aa', d)                       (4)

in U=(I tensor P0) direct_sum P1.

To verify that these are all the classes, use the actual strict left-T
kernel coordinates: the free T orbits

    theta_j(t)=( (t-epsilon(t)) tensor a j, epsilon(t)j )

for a basis j of J1, the two free T orbits of C*,D*, and I tensor b
are independent and span K. Their dimensions are 48,8,6, respectively,
so they span the known 62-dimensional kernel. Modulo IK their surviving
classes are precisely the twelve j's, the two b classes with a' translates,
and C*,D*. Right R multiplication preserves the J1 row. All other radical
products of the two b classes and of C*,D* lie in IK, except the displayed
a' translates. For example b c and b d become coefficient vectors with
an I tensor factor, and the aa' corrections in (4) have the same property.
This proves (3) with its actual inclusions and projections.

The buffer-index quotient supplies one further X. Consequently

    A/IA = J1 direct_sum Z^2 direct_sum S2^2 direct_sum X.       (5)

In particular this whole quotient is annihilated by Jc. The C* and D*
classes in (5) are nonzero and independent simple summands.

It is important that (3) is a quotient statement. The source K itself
is not P0^3 direct_sum S2^5: its dimension vector is (16,19,27), whereas
that proposed sum has dimension vector (15,18,29). No such decomposition
is used here. In fact the actual Hom values h(Y,K)=0, h(Z,K)=4,
h(J,K)=12, h(X,K)=16 give alpha(K)=1. They follow either by the source
kernel equation or by the coefficient-valued maps into U, whose rho
composites vanish. Thus alpha(A)=1; treating it as zero would give the
wrong orientation for the unmodified induced module.

## 4. The specified two-channel quotient

Define the actual B-module

    W* = W_ind / ( K_a direct_sum (J1)_b ).       (6)

Both subspaces are right-R submodules of the tensor image in (1), and
M annihilates that entire image. Thus their sum is an actual B-submodule,
so (6) is an ordinary finite-dimensional module.

Its underlying R-module and action image are

    W* = R0 direct_sum N*,
    N* = X^3_a direct_sum (Z^2 direct_sum S2^2 direct_sum X)_b,
    W* M=N*.

The last equality follows also from the definition of induction: the
image in (1) is all of R0 tensor M, and (6) takes its indicated quotient.
Hence dim N*=50 and dim W*=68. In (2), replace the first output by its
buffer projection A->X^3 and the second by the projection
A/IA->Z^2 direct_sum S2^2 direct_sum X. These are the complete action maps.

The exact annihilator is

    ann_M W* = J0 direct_sum N*.                  (7)

For the proof, the quotient R0/J0 has at vertex 1 the basis a,b and at
vertex 2 the basis aa',ac,ad,ba'; it has zero vertex-0 space. Evaluation
at C* detects the b and ba' coefficients through the retained S2 class.
Evaluation at an arbitrary vector in the root X buffer detects the
remaining coefficients: on X^3 the operators 1,x,y have independent
root, first-child, and second-child outputs. Thus no nonzero vector of
R0/J0 annihilates every theta. This proves (7).

## 5. Every incoming map has zero evaluation operator

Let f:F_i->W* be a B-map. It induces an R-map

    d:X_i=F_i/ann_M F_i -> W*/ann_M W*=R0/J0.

All such R-maps have image in the b,ba' chain. Indeed the vertex-0 target
is zero, so the vertex-1 map kills the image of a in X_i, hence kills
the radical of its T quotient. Write d_1(1)=lambda a+mu b. The a'
relation determines d_2(1). The c relation, together with the identity
a' in X_i, then forces lambda ac=0 in R0/J0. Thus lambda=0. Therefore

    d_1(1)=mu b,       d_2(1)=mu ba'.              (8)

The remaining scalar is also zero. Choose theta in M supported on the
vertex-1 free T summand of X and with theta_1(1)=C*. Evaluating the old
P1 generator of the second O_i produces the image C*_i in the first U_i.
Compatibility of f with theta and (8) requires that the projection of
f(C*_i) to the retained b-channel S2_C summand equal mu times its generator.
On the other hand, this projection, restricted to the first U_i, is an
R-map U_i->S2. Its composite with old U->U_i is zero: old U is a sum
of P0 and P1, and both have zero Hom to S2. Since C*_i comes from old U,
the required projection is zero. Hence mu=0.

It follows that every F_i->W* has image in (7). Every inflated G16
summand has the same property directly, since it is annihilated by M.
Consequently inclusion gives a natural isomorphism

    Hom_B(G16,J0 direct_sum N*) -> Hom_B(G16,W*).  (9)

This is a map-level identity of incoming functors. No right-exactness of
Hom, or inference from a dimension count, is involved.

## 6. Basicness and negative determinant one

All summands of N*=X^4 direct_sum Z^2 direct_sum S2^2 already belong to
add G16. Their incoming orientation is therefore zero. Since J0 is
isomorphic to J1, the actual inflated formula gives

    alpha(J0)=4-4-0+2*1-3*3+2*4=1.

Equation (9) proves alpha(W*)=1. Every map from W* to an inflated target
factors through W*/W*M=R0. Since beta uses only inflated targets, the
parent's actual radical calculation gives beta(W*)=beta(R0)=1.

The module W* is split indecomposable. A decomposition would decompose
its M-quotient R0, so one summand would have zero quotient and satisfy
L=LM. Since M^2=0, that summand is zero. More precisely, the map
End_B(W*)->End_R(R0) has square-zero kernel: a map in the kernel has
image in W*M and kills W*M. Its image is a unital subalgebra of the
split local algebra End_R(R0), and is again local with residue Q.
Thus End_B(W*) is local with residue Q.

The module is new: it has nonzero M action, while all inflated summands
have zero action; its dimension 68 differs from the five noninflated
summand dimensions 56,144,178,182,172. Therefore the actual algebra

    Gamma* = End_B(G16 direct_sum W*)

is split basic with seventeen simples, and its Cartan determinant is

    det Cartan(Gamma*) = -alpha(W*) beta(W*) = -1.

No finite-global-dimension conclusion is made. In particular the previous
G16 periodic tail is not automatically transported or killed by this
adjunction. The new Hom identity (9) and the displayed action maps are
inputs for that separate homological question.

## Homological continuation

The [detected-channel return](2026-10-24-194142-a-detected-first-action-channel-forces-a-coefficient-row-return.md)
proves infinite global dimension for this module and a larger family of
actual quotients. The negative-unit construction alone does not give that verdict.
