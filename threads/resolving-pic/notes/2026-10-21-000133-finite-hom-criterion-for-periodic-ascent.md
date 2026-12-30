# A finite Hom criterion for periodic goodness ascent

Date: 2026-10-21T00:01:33+09:00
Agent: /root/tensor_goodness; integrated by /root
Status: proved/agent conditional construction. Not independently audited
or owner-checked. The Hom hypothesis is additional; no full ascent theorem
is asserted.

The strongest version below permits a partition of the simples between
finite proper C-resolutions and two-term envelope approximations. It requires
only finitely many Hom and Ext vanishings. The elementary Hom criterion is
proved first; the section on finite proper resolutions gives the stronger
statement and its proof.

## Statement and finite input

Let A be an Artin algebra and let (C,V) be a complete hereditary cotorsion
pair in finite left A-modules. Put C intersect V = add T. Let Z_2(A) be the
abelian category of finite two-periodic A-complexes, with differentials
d_i:X_i -> X_{i+1}, indices modulo two. It is the finite module category
of A tensor Lambda, for the rank-four radical-square-zero oriented
two-cycle algebra Lambda.

Let S_1,...,S_n represent the simple A-modules. Partition the indices as

    U = {i : S_i belongs to C},       J = {1,...,n} minus U.

For each j in J choose a special right C-approximation and a relative
injective inflation:

    0 -> V_j -> C_j -> S_j -> 0,
    0 -> C_j --a_j--> T_j -> Q_j -> 0,

where V_j belongs to V, C_j,Q_j belong to C, and T_j belongs to add T.
Regard V_j as a submodule of T_j, and put M_j=T_j/V_j. There is an exact
sequence

    0 -> S_j -> M_j -> Q_j -> 0.

Since V is coresolving, M_j belongs to V. In fact this sequence is a
special left V-approximation of S_j.

Assume the following finite collection of Hom groups vanishes:

    Hom_A(Q_l,M_j)=0       for all l,j in J,
    Hom_A(S_u,M_j)=0       for all u in U and j in J.                 (H)

Then there is a contravariantly finite resolving subcategory L of
Z_2(A), with relative injective objects precisely the contractible
complexes whose components belong to add T. Consequently T tensor
Lambda is good. By the [fixed-extension counting reduction](2026-10-20-232729-fixed-frobenius-extension-counting.md), this implies
|T|=s(A) for this particular pair.

More precisely, L lies between the acyclic complexes with cycles in C
and the complexes with components in C.

No minimality is required of the chosen approximations or inflations.
The hypothesis depends on those choices; existence of choices satisfying
(H) suffices.

## Homotopy and extension calculation

Write K_2(A) for the two-periodic homotopy category. If X has components
in C and Y has components in V, then

    Ext^r_{Z_2(A)}(X,Y) = Hom_{K_2(A)}(X,Y[r])       for every r>0.   (1)

For r=1, an extension splits in each degree because the corresponding
component Ext groups vanish. The usual off-diagonal differential in a
degreewise split extension identifies its class with a homotopy class
of maps X -> Y[1]. For higher r, use the degreewise split exact sequence

    0 -> X[-1] -> D(X) -> X -> 0,

where D(X) is a sum of the two disks on X_0 and X_1. Disk adjunction
identifies Ext^r(D(X),Y) with a sum of component Ext groups, all zero
for r>0. Dimension shifting gives (1). Signs in the shift do not affect
any vanishing statement below.

For j in J define complexes, concentrated on the indicated arrow,

    E_j = (C_j --a_j--> T_j),       K_j = (V_j --> T_j),

with reverse differential zero. The quotient map gives an exact sequence

    0 -> K_j -> E_j -> S_0(S_j) -> 0,                              (2)

where S_0(M) is the stalk complex with M in degree zero.
Use its shift for the other parity. For u in U use the identity
approximation S_0(S_u) -> S_0(S_u), with zero kernel, and its shift.

The relevant homotopy groups are

    Hom_K(E_l,K_j)       = Hom_A(Q_l,M_j),
    Hom_K(E_l,K_j[1])    = 0,                                      (3)
    Hom_K(S_0(S_u),K_j)  = 0,
    Hom_K(S_0(S_u),K_j[1]) = Hom_A(S_u,M_j).                        (4)

For the first identity, a chain map induces a map on cokernels
Q_l -> M_j. Conversely, the composite T_l -> Q_l -> M_j lifts to T_j
because Ext^1_A(T_l,V_j)=0; its restriction to C_l factors through
V_j, giving a chain map. A chain map inducing zero on cokernels has
its T_l -> T_j component factoring through V_j and is null-homotopic.

For the second identity in (3), a chain map E_l -> K_j[1] has only a
possibly nonzero component C_l -> T_j: its other component is zero
because V_j -> T_j is monic. Every C_l -> T_j extends to T_l -> T_j
since Ext^1_A(Q_l,T_j)=0, and hence is null-homotopic.

The first identity in (4) follows from monicity of V_j -> T_j. The
second is the cokernel of
Hom_A(S_u,V_j) -> Hom_A(S_u,T_j), which is Hom_A(S_u,M_j)
because Ext^1_A(S_u,V_j)=0.

## Definition and closure of L

Define

    L = {X : X_0,X_1 belong to C, and
             Hom_K(X,K_j)=Hom_K(X,K_j[1])=0 for every j in J}.

Equivalently, among complexes with components in C, it is the common
positive Ext-left-orthogonal to the finitely many K_j, by (1) and
two-periodicity.

This is a full additive summand-closed resolving subcategory. It contains
the projective complexes, which are disks on projective A-modules.
To prove extension and kernel closure, apply the two-periodic Hom
complex into each K_j to a short exact sequence whose components all
belong to C. This gives a short exact sequence of Hom complexes:
surjectivity follows from Ext^1_A(C,V)=0. Acyclicity of two of these
Hom complexes implies acyclicity of the third. Combine this with the
resolving closure properties of C.

Every acyclic complex X whose cycles belong to C lies in L. Indeed,
Hom_A(X,V_j) and Hom_A(X,T_j), regarded as two-periodic Hom complexes
into stalk modules, are acyclic because the cycles of X belong to C
and V_j,T_j belong to V. The Hom complex from X to the two-term
complex K_j is, up to shift and signs, the cone of the induced map
between these two acyclic Hom complexes. It is therefore acyclic.
Thus

    acyclic complexes with cycles in C  subset L subset dw C.

## Relative injectives

The disks on add T are injective relative to L. Disk adjunction gives

    Ext^1_{Z_2(A)}(X,D_i(T')) = Ext^1_A(X_{i+1},T') = 0

for X in L and T' in add T. The precise adjacent component depends only
on the disk-index convention.

They also give enough relative injectives. For X in L choose component
inflations X_i -> T_i' with T_i' in add T and cokernels in C.
By the right disk adjunction these combine to a chain monomorphism

    X -> D_1(T_0') plus D_0(T_1').

Let X' be its cokernel. In each degree, the cokernel has a filtration
whose factors are the unused T-component and coker(X_i -> T_i').
Hence X' has components in C. Applying Hom complexes into K_j gives
a short exact sequence, since Ext^1_A(X_i', (K_j)_r)=0. The middle
Hom complex is contractible, so acyclicity for X implies acyclicity
for X'. This uses both parity-zero and parity-one Hom tests in the
definition of L. Thus X' belongs to L.

An arbitrary relative injective in L is a summand of such a disk sum.
Conversely all such summands are relative injective. An idempotent
summand of a contractible two-periodic complex is contractible; its
cycle modules are summands of the original T-components, so it is a
sum of disks on add T. Therefore the relative injective class is
exactly the desired one.

## Special approximations and finite completeness

By (3), (4), and (H), each E_j and both its shifts belong to L, as do
the stalk complexes on S_u for u in U. Definition (1) gives

    Ext^r_{Z_2(A)}(X,K_j)=0     for X in L and every r>0.

Thus (2) and its shifts are special right L-approximations of all the
simple modules belonging to indices in J; the other simples have the
identity special approximations just described. These are all the
simple objects of Z_2(A), since the arrow ideal of Lambda is nilpotent.

Here is the finite horseshoe argument, avoiding an appeal to an
all-modules completeness theorem. Write

    W = {Y : Ext^r(X,Y)=0 for X in L and all r>0}.

Suppose 0 -> M_1 -> M -> M_2 -> 0 and special approximations
0 -> W_i -> L_i -> M_i -> 0 have already been constructed, with
L_i in L and W_i in W. Pull back M along L_2 -> M_2 to obtain
0 -> M_1 -> N -> L_2 -> 0 and 0 -> W_2 -> N -> M -> 0.
Its extension class lifts along L_1 -> M_1 because
Ext^2(L_2,W_1)=0. The lifted extension has middle term L in L
and maps onto N with kernel W_1. The composite L -> M is
epic, and its kernel is an extension of W_2 by W_1, hence belongs
to W. This constructs a special right L-approximation of M.
Induction on composition length supplies one for every finite object.

For completeness on the other side, embed a finite M in a finite
injective I, let N=I/M, and take a special right approximation
0 -> W -> L -> N -> 0. Its pullback along I -> N gives

    0 -> M -> E -> L -> 0,       0 -> W -> E -> I -> 0.

Since W and I belong to W, so does E. Hence (L,W) is complete.
The special right approximations show L is the Ext-left-orthogonal
of W by splitting, and resolving closure shows heredity. In
particular L is contravariantly finite, all inside finite modules.

## Endpoint checks

If C=mod A, then U contains every index and J is empty. The construction
gives L=Z_2(A), with injective core the disks on the injectives of A.

If C=proj A, choose T_j=C_j and a_j=identity. Then Q_j=0 and M_j=S_j.
For u in U and j in J the distinct simple modules S_u,S_j have zero
Hom. Thus (H) holds. This covers the opposite endpoint without imposing
the false requirement that dw(proj A) be contravariantly finite.

The conditional theorem does not establish the full ascent claim:
no argument presently makes (H) automatic or replaces it by a
universally terminating correction procedure.

## Stronger criterion using finite proper C-resolutions

The preceding construction has the following more flexible version.
Its hypotheses are entirely finite data and finitely many Ext tests.

Partition the simple indices arbitrarily as W disjoint union J.
For each w in W choose a finite exact sequence

    0 -> T_{w,d_w} -> ... -> T_{w,1} -> C_{w,0} -> S_w -> 0,       (5)

where C_{w,0} belongs to C, the T_{w,r} belong to add T, and the
successive kernels of the maps to S_w and to previous kernels belong
to V. For d_w=0 this simply means C_{w,0}=S_w belongs to C.
For each j in J choose the same finite data

    0 -> V_j -> C_j -> S_j -> 0,
    0 -> C_j -> T_j -> Q_j -> 0,
    M_j=T_j/V_j,

as above. Require

    Hom_A(Q_l,M_j)=0                         for l,j in J,          (H1)
    Ext_A^r(S_w,M_j)=0                       for w in W, j in J,
                                                0 <= r <= d_w.   (H2)

Here Ext^0 means Hom. These conditions imply the same conclusion:
the category

    L = {X in dw C : Hom_K(X,K_j)=Hom_K(X,K_j[1])=0 for j in J}

is contravariantly finite resolving and has relative injective class
the disks on add T. Hence T tensor Lambda is good, and the fixed
extension theorem gives |T|=s(A).

The required finite proper resolutions (5) exist whenever S_w has
finite C-resolution dimension. Here is one direct justification.
Use special right C-approximations repeatedly. After the first step,
the approximated object and approximation kernel belong to V, so
the approximation middle term belongs to C intersect V = add T.
The usual resolving-dimension comparison shows that these special
approximation kernels reduce a finite C-resolution dimension by one:
if 0 -> K_0 -> C_0 -> M -> 0 begins a finite C-resolution and
0 -> V -> C -> M -> 0 is special, their pullback is V plus C_0
because Ext^1(C_0,V)=0, and it is an extension of C by K_0.
The closure under extensions and summands of modules of bounded
C-resolution dimension then gives the asserted reduction. That
closure follows from the finite horseshoe construction and the usual
split-summand resolution comparison for a resolving subcategory.
Thus iteration eventually reaches C intersect V. Alternatively,
one may use (5) itself as the hypothesis, without invoking any
dimension terminology.

### Folded kernels are right-orthogonal to all of dw C

Regard (5), omitting S_w, as a bounded cochain complex F_w in degrees
-d_w through zero. Let E_w be its two-periodic folding. The augmentation
gives an epimorphism E_w -> S_0(S_w).

Its kernel is the folding of the bounded exact complex obtained by
replacing C_{w,0} with ker(C_{w,0} -> S_w). Every cycle and component
of that exact complex belongs to V: this is part of (5), and all
other terms belong to add T. A bounded exact complex with cycles in V
has a finite filtration by disk complexes on modules in V. To see
this, its first nonzero differential is monic. The disk on its first
nonzero term embeds in the first two degrees; the quotient is a
shorter exact complex whose cycles still belong to V. Induct.

Folding is exact and sends an ordinary disk to a two-periodic disk.
Therefore the folded kernel K_w is a finite extension of disks on V.
For X in dw C and V' in V, disk adjunction gives

    Ext^r_{Z_2(A)}(X,D_i(V')) = Ext^r_A(X_{i+1},V') = 0   (r>0).

The long exact Ext sequence and the finite disk filtration yield

    Ext^r_{Z_2(A)}(X,K_w)=0
       for every X in dw C and r>0.                               (6)

This is a statement inside finite modules; no infinite totalization,
infinite resolution, coproduct, or all-modules cotorsion theorem is
being used.

### The finite Ext tests put the folded resolutions in L

For j in J let G_j be the bounded complex V_j -> T_j in degrees zero
and one, so that its folding is K_j and its only cohomology is M_j
in degree one.

Both F_w and G_j are bounded. Consequently the two-periodic Hom
complex from their foldings is the folding of the ordinary bounded
total Hom complex. Its two cohomology groups are the finite direct
sums, according to parity, of the cohomology groups of
Hom_A(F_w,G_j).

The natural map G_j -> M_j[-1] is a quasi-isomorphism. Applying
Hom_A(F_w,-) preserves this quasi-isomorphism: every term of F_w
belongs to C, and the exact sequence
0 -> V_j -> T_j -> M_j -> 0 stays exact under Hom from those terms
because Ext^1_A(C,V_j)=0. Further, the augmented complex F_w is a
finite resolution of S_w by modules Ext-orthogonal to M_j in every
positive degree. Elementary dimension shifting therefore identifies
the cohomology of Hom_A(F_w,M_j) with Ext_A^r(S_w,M_j).
These groups vanish for r>d_w automatically.

It follows that

    Hom_K(E_w,K_j)=Hom_K(E_w,K_j[1])=0

if and only if Ext_A^r(S_w,M_j)=0 for 0<=r<=d_w.
Thus (H2) puts each E_w and its shift in L. Condition (H1) puts
each E_j and its shift in L by the earlier calculation (3).

For w in W the augmentation kernel K_w belongs to L's right
perpendicular by (6). For j in J the augmentation kernel K_j belongs
to that perpendicular by definition of L and formula (1).
We therefore again have special right L-approximations of every
simple object of Z_2(A). The finite horseshoe and finite injective
pullback arguments already proved give completeness.
All closure, containment, and relative injective arguments for L
are unchanged.

### Special cases and a change of orientation

Taking W={w:S_w belongs to C} and d_w=0 recovers exactly the elementary
Hom criterion (H).

If every simple has a finite proper C-resolution, take W to be all
indices. Then J is empty, there are no Ext tests, and L=dw C is
contravariantly finite. This includes the case in which each outside
simple has a special right C-approximation with kernel in add T:
its sequence (5) has length one.

In that length-one situation, the folded approximant is particularly
transparent:

    E_w = (T_{w,1} -> C_{w,0}), with arrow degree one -> degree zero.

Its map to S_0(S_w) has the disk on T_{w,1} as kernel. This reverses
the direction used in the initial complexes E_j and avoids placing
their cokernel modules M_j among the homotopy tests.

The cyclic Nakayama example with Kupisch series (4,3), constructed by
`/root/ar_boundary`, illustrates the gain. Its complete constructing-agent
evidence is in
[the Nakayama witness](2026-10-21-000545-nakayama-envelope-hom-counterexample.md).
That agent's category is

    C = add{P_1,P_2,Q,S_2},       Q=[1,2],
    add T = add{P_1,S_2}.

The only outside simple S_1 has a special right approximation
0 -> S_2 -> Q -> S_1 -> 0. Hence it has a length-one resolution
of form (5); S_2 is already in C. Taking W={1,2} proves that dw C
has the required finite complete pair. This lifting observation is
by `/root/tensor_goodness`; the algebra, its pair, and the elementary
criterion's nonzero Hom obstruction are supplied by
`/root/ar_boundary`. No independent audit of that agent's example is
being claimed here.

## Remaining obstruction

The strengthened criterion still leaves finite Ext tests for simples
without chosen finite proper C-resolutions. Their vanishing has not
been established in general. Minimal V-envelopes may make the
resulting obstruction maps radical in a finite endomorphism ring,
but radical nilpotence concerns composition of maps. It does not by
itself force the tensor words used in a bar-type correction to
terminate: for the square-zero radical k epsilon in
k[epsilon]/(epsilon^2), every tensor power over k is nonzero even
though all products of two radical elements vanish. Thus such a
correction needs an additional argument specific to the envelope
sequences. This note neither supplies that argument nor refutes the
existence of another complete pair with the required core.


## Comparison with the periodic cotorsion literature

Holm–Jørgensen, *Model categories of quiver representations*,
[arXiv:1902.02387v2](https://arxiv.org/abs/1902.02387v2), gives
periodic cotorsion-pair constructions in categories of all modules.
Theorem B is at local source lines 991–1006; the completeness theorem
and its set-generation/pure-quotient hypotheses are at lines 1703–1718
of `references/items/arxiv/1902.02387v2/source/arxiv-source.tex`.
These assertions do not say that approximations of finite objects
remain finite. The finite horseshoe argument above establishes
that property under the explicit hypothesis (H).

## Canonical implications

This gives a finite sufficient criterion for the missing fixed-extension
ascent, and hence for the PIC count of the given complete pair. It
handles both the projective and injective endpoint pairs. Automatic
vanishing is not part of the result; the elementary criterion can fail even for a representation-finite algebra,
as documented in the [Nakayama example](2026-10-21-000545-nakayama-envelope-hom-counterexample.md).
The finite-resolution version handles that example by reversing the
two-term approximation. No universally terminating correction is established.
