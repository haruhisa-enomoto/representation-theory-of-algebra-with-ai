# Extending both chain fibers preserves the negative Cartan unit

Date: 2026-10-24T21:11:37+09:00
Agent: /root/geometric_orientation

The extension operation was proposed by /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or parameter search is used.

The parent proposed replacing the unchanged second Q_a chain of W_y by
its two-arrow extension L2. This note constructs the specified pushout,
a surjective one-channel evaluation action, and all incoming operator
maps. Both restricted chain extensions are nonsplit, the b-arrow lift
is retained, and the resulting basic adjunction has determinant -1.
Its actual kernel continuation is the separate task of
`/root/graded_realization`; no finite-global-dimension inference is made.

## 1. Actual module and its two nonsplit restrictions

Use the fixed exterior R over Q, balanced B=R semidirect M, and G16.
All modules are right modules. Put

    T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T, z=xy,
    Q=Q_a, H=T/xT, J_y=(H,H,H), R0=rad P0.

Use the actual J_y row and its nonsplit sequence
0->Q_y->J_y->Q->0 from `2026-10-24-202453-partial-deaugmentation-gives-a-one-channel-negative-unit-source.md`.
Define the actual quotient

    L2=P0/(J0+kac+kad).

It has basis h at vertex 0, ha,hb at vertex 1, and haa',hba' at
vertex 2. The a,b arrows send h to their named independent vectors;
a' preserves both chains; c,d and the coefficient ideal act as zero.
Thus dimvec L2=(1,2,2), and its quotient by the b chain is Q. The exact
sequence

    0 -> Z_b -> L2 -> Q -> 0                     (1)

is nonsplit: every lift of the Q generator has a nonzero b image.

Take the fixed kernel presentation

    J1 plus S2_c plus S2_d --kappa--> P1_p plus P1_q -> R0 -> 0,
    kappa(j)=(-xj,j),
    kappa(c)=(-z_12(1),c),
    kappa(d)=(-z_12(y),d).

Push out along the actual R-map to J_y plus L2 which is the coefficient
quotient on J1, sends c to haa', and sends d to zero. Denote the middle
module by W_L. It has exact sequences

    0 -> J_y plus L2 -> W_L -> R0 -> 0,
    0 -> Q_y plus Z_b -> W_L --eta--> E -> 0.      (2)

Here E is the fixed inflated extension from the canonical 194142 source;
the second map augments J_y and takes L2 to Q, fixing p,q. Explicitly

    q z_1j(t)=p z_1j(xt)+h1_j(t mod xT),
    qc=p z_12(1)+haa',
    qd=p z_12(y).                                (3)

The h1 row has its J_y action; the h row has its L2 action. A basis is

    vertex0: p_0(T), h1_0(H), h;
    vertex1: p_1(T), h1_1(H), ha,hb,p,q;
    vertex2: p_2(T), h1_2(H), haa',hba',pa',pc,pd,qa'.

Hence dimvec W_L=(7,10,12), dim W_L=29.

The pullback of the second sequence in (2) over Q_h1 is J_y plus Z_b,
and over Q_h2 it is Q_y plus L2. Projecting any hypothetical section to
J_y or L2 would split the respective displayed chain extension. Both
restrictions are therefore genuinely nonsplit as right-R extensions.
This does not follow merely from the total sequence being nonsplit.

## 2. The surjective evaluation map

Use the exact tensor presentation already constructed in
`2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md`:

    E tensor_R M=A_p plus C,
    C=(A_q plus F)/((xv,-tau(v)),(yv,0)),
    A/IA=J1 plus Z_x plus Z_y plus S2_C plus S2_D plus X.

The Z_x class is represented by x tensor b and x tensor ba' in the
old strict kernel. Define the actual R-epimorphism

    nu:A_p plus C -> Q_y plus Z_b

by taking on A_p the coefficient augmentation J1->Q_y and the identity
Z_x->Z_b, and killing all other summands of A/IA. Make it zero on C.
This is a map of ordinary R-modules because it is a composition of the
proved quotient A->A/IA and its actual direct-summand maps. It is onto,
with independent preimages from the old free coefficient vector of
parameter 1 and from x tensor b.

In source coordinates the second component is simply

    B(v)=v tensor b |-> v_x hb,
    B'(v)=v tensor ba' |-> v_x hba',

and it is zero on every other old-kernel coordinate and every buffer.
The first component is augmentation of the quotient psi:A->J1.
Both maps kill IA. Thus no unspecified F action or unverified relation
in C is being used.

Using the kernel inclusion in (2), define

    w theta = inclusion(nu(eta(w) tensor theta)).                (4)

This is an actual B-module action: it is R-bilinear and its image is
annihilated because eta vanishes there. Its image and quotient are

    W_L M=Q_y plus Z_b,    W_L/W_L M=E.            (5)

Only p and pa' have nonzero action. The q channel is zero; pc and pd
are zero because nu kills IA; both h submodules are killed by M.
Thus the underlying second chain extension has changed, while its
nonzero b vector is now part of the action image.

## 3. Exact annihilator and the retained b map

The annihilator D=ann_M W_L is the span of every basis vector except
p and pa'. Its dimension vector is

    dimvec D=(7,9,11).

Surjectivity in Section 2 detects both omitted vectors, so this is an
exact annihilator description. In particular

    P1 -> D,    e1 |-> q

is an actual B-map. Its composite with W_L->R0 takes e1 to b. The
noncoefficient incoming map required by the current construction is
therefore retained, not inferred from a dimension count.

The coefficient-ideal annihilator inside D is exactly

    ann_(Jc) D=J1_p plus J_y plus L2 plus S2_pc plus S2_pd.       (6)

The q coefficient cannot occur in a coefficient-annihilated vector:
its product by a coefficient vector of parameter 1 has independent
p_j(x) and h1_j(1) components. The same argument excludes qa'. All
other displayed summands in (6) are killed by Jc.

## 4. Complete incoming operator calculation

An inflated source maps into D. For a balanced F_i, an incoming map
induces an R-map X_i->W_L/D=Z_p. This map is a single augmentation
scalar mu. Test the evaluation theta with old free coefficient value
j=z_1j(t). The first U_i maps into D. On precomposing with old U->U_i,
write lambda for the q coefficient of the image of the old P1 generator.
Only that coefficient can have nonzero Jc product, and its value is

    lambda(p_j(xt)+h1_j(t mod xT)).

Compatibility requires this to equal mu epsilon(t)y_h1,j. The new
Z_b action component is zero on these free coefficient values. At t=1,
the vectors p_j(x),h1_j(1),h1_j(y) are independent. Thus lambda=mu=0.
Every incoming map therefore has zero evaluation operator, and inclusion
induces an actual natural equality

    Hom_B(G16,D)=Hom_B(G16,W_L).                  (7)

This proof uses the actual coefficient action of q and the selected
p-channel. It does not assume that D itself is coefficient-annihilated.

## 5. Exact orientation and basicness

The a map of D at vertex 0 is injective, so h(Y,D)=0. The sources Z,J,X
are coefficient-annihilated and have surjective a' maps, so their maps
land in the first three summands of (6). The terminal simples contribute
zero. Their counts are

                 J1_p    J_y    L2     total
    h(Z,-)         1       1      2        4
    h(J,-)         3       2      2        7
    h(X,-)         4       2      2        8.

For L2, a map from J or X is determined by its two augmentation values
in the a and b chains at vertices 1,2. Its vertex-0 value is zero because
the source radical coefficients map to zero and a is injective in L2.
Every vertex-1 vector gives a Z map, proving all three L2 entries.
The other two columns are the actual regular-row and T/xT computations.

The fixed inflated alpha formula and (7) now give

    alpha(W_L)=alpha(D)=7-9+2*4-3*7+2*8=1.

By (5), every map to an inflated target factors through E. Hence
beta(W_L)=beta(E)=1.

The quotient E is split indecomposable, and W_L M is the exact kernel
of eta. The natural End_B(W_L)->End_R(E) has square-zero kernel and
unital image in the split local algebra End_R(E), so End_B(W_L) is
local with residue Q. Thus W_L is split indecomposable. Its nonzero
action distinguishes it from inflated summands; its dimension 29
distinguishes it from the five noninflated G16 objects. The actual
border identity proves

    End_B(G16 plus W_L) is split basic with seventeen simples,
    det Cartan End_B(G16 plus W_L)=-1.

No total endomorphism dimension or full outgoing Cartan row is claimed.
The actual source maps, basicness, and both pairings establish this
eligibility statement.

## 6. Handoff and scope

Both restricted chain extensions are nonsplit, and the directed b map
still factors through the annihilator. These jointly change the two
premises singled out by the previous checkpoint. They do not imply
termination of resolutions.

The new corrected radical kernel has an actual R-coordinate model
P1_external plus J_y plus L2, with evaluation from the external P1 into
Q_y plus Z_b. Its interaction with L2 must be retained; a literal
Q_h2 splitting is no longer available. The separate continuation of
`/root/graded_realization` is `2026-10-24-211137-the-double-chain-extension-still-returns-the-coefficient-row.md`. Its
approximations and recurrence are not independently proved or audited
here, and no finite-global-dimension conclusion is claimed in this note.
