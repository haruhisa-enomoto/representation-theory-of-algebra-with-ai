# The enlarged Z evaluation realizes a negative unit with four incoming operators

Date: 2026-10-24T21:11:37+09:00
Agent: /root/geometric_orientation

The bimodule enlargement, pushout and terminal-augmentation correction were proposed by /root. The modified host is the construction of /root/field_reductions.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or parameter search is used in this proof.

The new host and its exact cofactor are constructing inputs from
`/root/field_reductions` in `2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md`,
The original supplied scratch version had SHA256
`d6519537eba99cc5004775484f3758d6a763a46f520f10f01606a80d466970d4`.
The parent separately constructs the outgoing border and endomorphism
count in `2026-10-24-211137-the-enlarged-evaluation-algebra-has-dimension-10234-and-cartan-determinant-minus-one.md`. This note owns the
actual W action, annihilator, complete incoming operators and basicness.
In particular it proves that the first coefficient object has no lift,
including arbitrary correction maps, rather than testing one chosen map.

## 1. The enlarged host and actual extension

All modules are right modules over Q. Keep the fixed exterior R,
T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T, z=xy, and old balanced
B=R semidirect M. Write Q for the identity chain Q_a and Z for its
radical a' chain. Let

    J_y=(T/xT,T/xT,T/xT),
    D=P1/(Irow+kc+kd),
    L2=P0/(J0+kac+kad).

The coefficient row Q in D has basis y_j. Its other two vectors are
g at vertex 1 and g'=ga' at vertex 2, with

    g z_1j(t)=epsilon(t)y_j,   gc=gd=0.

The row J_y has basis u_j,y_j, with u_1 d=y_2, u_1 c=0 and both
arrow transports preserving the rows. Identify its y row with the Q
submodule in D and form the actual amalgam

    H_y=(J_y plus D)/(Q_y identified with Q in D).

It has dimension vector (2,3,3). The two indicated module inclusions
are monic. The module L2 has basis h; h_a,h_b; h_a',h_b', with a and b
sending h to the two independent chains and c,d,Jc acting zero.

Use the usual R0=rad P0 presentation with kernel J1 plus S2_c plus S2_d.
Push it out to H_y plus L2 by the coefficient quotient J1->J_y,
c->h_a', d->0. The resulting module W has exact sequences

    0 -> H_y plus L2 -> W -> R0 -> 0,
    0 -> N=D plus Z_b -> W --eta--> E -> 0.       (1)

The latter quotient kills D inside H_y and the b chain inside L2,
leaving the original two Q chains of E. Its defining relations are

    q z_1j(t)=p z_1j(xt)+u_j(t mod xT),
    qc=p z_12(1)+h_a',
    qd=p z_12(y).                                (2)

A basis is

    vertex0: p_0(T),u_0,y_0,h;
    vertex1: p_1(T),u_1,y_1,g,h_a,h_b,p,q;
    vertex2: p_2(T),u_2,y_2,g',h_a',h_b',pa',pc,pd,qa'.

Thus dimvec W=(7,11,13), dim W=31.

Set L=Hom_k(Z,N)=dual_k(Z) tensor N and

    B_new=R semidirect (M plus L).

The host construction replaces F_i by F_i^{++}=F_i plus N_first.
Its new action is evaluation through the actual map
O_i->X_i->Z on the second source component, into the appended N.
The old M action is unchanged. The source list G_new consists of
these five objects and all the old inflated G16 summands. The cited
host theorem proves basicness, its exact Hom matrix of dimension9497,
and the unchanged primitive nullvectors and cofactor. No old cofactor
is transferred without that theorem.

## 2. The specified two-ideal action on W

Use the exact old tensor presentation

    E tensor_R M=A_p plus C,
    A/IA=J1 plus Z_x plus Z_y plus S2_C plus S2_D plus X.

Define nu_M:A_p plus C->Q_y<=D<=N to be zero on C. On A_p take the
coefficient augmentation J1->Q_y and additionally send the terminal
class S2_C to the terminal y_2 of Q_y. Kill all other displayed
summands. In the old-kernel coordinates this says

    old free coefficient z_1j(t) |-> epsilon(t)y_j,
    C(r) |-> epsilon(r)y_2,
    all other old coordinates and all buffers |-> 0.           (3)

These are actual R-maps from the proved quotient A/IA, so nu_M is
well-defined. It kills IA. The C summand is killed in its entirety;
there is no unspecified h2 tensor action.

For the new ideal let phi_p:E->Z send p to the Z generator and kill
q and both h chains. The explicit E relations prove this is an R-map.
Define the L action by ordinary evaluation at phi_p eta. Together the
actions are

    w m = inclusion_N(nu_M(eta(w) tensor m)),
    w ell = inclusion_N(ell(phi_p eta(w))).       (4)

Both are R-bilinear and have image in ker eta. Both kill that kernel,
so their mixed products and squares vanish. Thus (4) is an actual
ordinary B_new-module action. Its total image is N, since phi_p is
onto and the new evaluations span every vector of N. Consequently

    W(M plus L)=N,     W/N=E.                     (5)

Only p and pa' act nontrivially. For the old ideal, pc and pd act
through xA and yA, which (3) kills. For the new ideal they are killed
by phi_p. All other displayed generators are killed by both ideals.

## 3. Exact annihilator

Let V=ann_(M+L) W. It is the span of every displayed basis vector
except p and pa', so

    dimvec V=(7,10,12),      W/V=Z_p.             (6)

The excluded vectors are detected by the surjective new evaluation,
so this is exact. The directed vector q lies in V, giving an actual
inflated map P1->V whose composite to R0 is b.

The coefficient-ideal annihilator inside V is exactly

    ann_(Jc) V=J1_p plus J_y plus L2 plus S2_pc plus S2_pd.       (7)

At vertex 1 the q and g products by a coefficient vector of parameter
1 are respectively p_j(x)+u_j and y_j. These are independent, so no
nonzero combination of q,g can be coefficient-annihilated. The same
argument applies to qa',g' at vertex 2. All summands in (7) are plainly
killed by Jc. Notice that V itself is not coefficient-annihilated;
its g action is the newly available correction.

## 4. The only possible operator and the forced added block

An incoming B_new-map F_i^{++}->W induces an R-map

    X_i=F_i^{++}/ann_(M+L)F_i^{++} -> W/V=Z.

This is a single augmentation scalar mu for every i. Compatibility
with all maps ell:Z->N forces the appended N_first block to be exactly
mu times its fixed inclusion into N<=W. It admits no independent
correction: those evaluations span the entire source N.

If mu=0, the appended block is zero, the old source map lands in V,
and it kills the old evaluation image A_i. Conversely every R-map

    D_i=O_i plus X_i plus S2^(b_i) -> V

defines such a zero-operator map. Thus the only unresolved question is
which of the five scalar operators lift.

## 5. The first coefficient has no lift, even with corrections

Suppose a lift exists with scalar mu. Its first U_i maps into V.
Precompose it with old U->U_i and let w be the image of the old P1
generator. Evaluate at the old free coefficient value z_1j(t). Equation
(3) requires

    w z_1j(t)=mu epsilon(t)y_j.                   (8)

Write lambda and gamma for the q and g coefficients of w. All other
components of w lie in (7) and kill Jc. At t=1, (8) reads

    lambda(p_j(x)+u_j)+gamma y_j=mu y_j.

Independence gives lambda=0 and gamma=mu. Therefore

    w=mu g+w0,      w0 in J1_p plus J_y plus L2 at vertex1.     (9)

Every possible correction has been retained in w0. Its c image lies
entirely in the p coefficient row: g c=0, u_1 c=y_1 c=0 and the L2
chains kill c. In particular w c has zero y_2 component in H_y.

For i=1, the x-coordinate P0 quotient in U1 is Y=P0/aP1. Hence the
old evaluation vector

    C(1)=c-x tensor aa'

becomes just the old P1 vector c in U1. Evaluation compatibility with
(3) requires its image to be mu y_2. But (9) shows its image w c has
no such component. Thus mu=0. This proves nonexistence of every
first-coefficient operator lift, not only failure of the map below.

## 6. Actual lifts for all four remaining coefficients

For i=2,3,4,5 define a map f_i by

    first old P1 generator |-> g,
    first P0_x generator   |-> -y_0,
    all other first P0 coordinates and buffers |-> 0,
    second old P1 generator |-> p,
    all second P0 coordinates |-> 0,
    appended N_first |-> N by its fixed inclusion.              (10)

These R-maps descend through every indicated quotient. The first map
kills I^2 U and all directed leaf relations because y ac=y ad=0.
It therefore descends through U2, whose old relations are I^2U plus
L. It also descends through the weaker old relations for i=3,4,5.
The second map kills all old P0 coordinates, so the same assertion is
immediate. The removed first buffers are killed explicitly.

Old M compatibility can be checked on the exact old-kernel coordinate
list. The first map sends old free coefficient z_1j(t) to epsilon(t)y_j,
sends C(1) to y_2 because gc=0 and x tensor aa' maps to -y_2, and sends
D(1) to zero. For C(r),D(s) with radical parameters, every aa' correction
has I^2 coefficient and is killed; the ac,ad terms are also killed.
The B(v),B'(v), coefficient I tensor J0 and buffer coordinates all map
zero. Thus the first map agrees with nu_M on the entire A image.

For a source input from I, every T-map into an old free T orbit has
radical image. Since nu_M uses only the augmentations of those free
orbits, its value is zero. It is also zero on the nonfree source
coordinates. This matches the zero second P0 map in (10). The second
P1 generator matches (3) by the preceding coordinate calculation.
These facts prove old M compatibility on all generators. New L
compatibility is exactly the identity on the appended N, since the
second old P1 generator maps to p. Hence (10) is B_new-linear.

The source maps for i=3,4,5 are the composites of f_2 with the actual
quotients F_i^{++}->F_2^{++}. They are induced by U_i->U2 and O_i->O2,
and are the identity on appended N. These quotient maps are available
because the respective relation spaces are contained in I^2U plus L.
Thus the four operators are generated by the i=2 lift for approximation
purposes as well as existing individually.

Combining Sections 4--6 gives the complete vector-space statement

    Hom_(B_new)(F_i^{++},W)
       = Hom_R(D_i,V) plus k f_i   for i=2,3,4,5,
    Hom_(B_new)(F_1^{++},W)=Hom_R(D_1,V).          (11)

The incoming operator vector is exactly (0,1,1,1,1).

## 7. Exact sign and basicness

The a map on V at vertex 0 is injective, so h(Y,V)=0. For Z,J,X,
all maps land in (7), and their surjective a' maps exclude the two
terminal simple summands. Their counts are

                 J1_p    J_y    L2     total
    h(Z,-)         1       1      2        4
    h(J,-)         3       2      2        7
    h(X,-)         4       2      2        8.

Consequently the ordinary annihilator contribution is

    alpha(V)=7-10+2*4-3*7+2*8=0.

The enlarged host theorem preserves the exact left nullvector, whose
five coefficient entries are (-2,3,-6,4,0). The actual four operators
in (11) contribute 3-6+4+0=1. Thus alpha(W)=1.

By (5), every map to an inflated target factors through E. The outgoing
pairing uses only inflated targets, so beta(W)=beta(E)=1. The enlarged
host's cofactor is exactly one by its constructing theorem. Therefore

    det Cartan End_(B_new)(G_new plus W)=-1.

The module is split indecomposable. Its total action image is N and its
quotient is the split indecomposable E. The endomorphism map to End_R(E)
has square-zero kernel and unital image in a split local algebra. Hence
End_(B_new)(W) is local with residue Q. W is distinct from all inflated
sources by its nonzero action and from the five modified coefficient
objects by its dimension31. The actual endomorphism source is therefore
split basic with seventeen objects.

For the full matrix, the parent's companion note constructs the ordinary
counts h(D_i,V)=(24,54,65,69,58), and all remaining inflated-source counts.
Together with (11) they give

    u_W=(7,10,12,24,55,66,70,59,4,0,7,3,10,0,7,8)^tr.

Those ordinary Hom counts, the outgoing row and End dimension16 retain
the parent's constructing provenance in
`2026-10-24-211137-the-enlarged-evaluation-algebra-has-dimension-10234-and-cartan-determinant-minus-one.md`; they are not independently
audited here. The companion exact arithmetic gives total algebra
dimension10234. The present proof supplies the source eligibility and
the sign-critical full operator calculation needed by that border.

## 8. Scope of the kernel handoff

The new source has noncoefficient incoming composites into R0, and both
underlying restricted chain extensions have changed. Its actual operators
are supplied by (10); the first coefficient really cannot contribute.
For the corrected radical kernel, the i>=2 operators are generated through
F_2^{++}. Zero-operator maps still require the complete ordinary source
approximation; they are not automatically generated by those lifts.

The separate continuation of `/root/graded_realization` is
`2026-10-24-211137-the-enlarged-evaluation-has-an-exact-137-dimensional-relative-kernel.md`, including its explicit terminal
S2 corrections. This note makes no finite-global-dimension or periodicity
claim. A negative unit and failure of earlier return hypotheses do not
by themselves establish a counterexample.
