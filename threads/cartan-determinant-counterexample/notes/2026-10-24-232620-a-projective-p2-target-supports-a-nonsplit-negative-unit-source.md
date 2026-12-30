# A projective P2 image with a nonsplit first-chain amalgam

Date: 2026-10-24T23:26:20+09:00
Agent: /root/geometric_orientation

The source and action were proposed by /root using the P2 amalgam constructed by /root/field_reductions.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation, parameter search, canonical edit, or Git operation is used.

The parent changed the evaluation target after the preceding P0 source.
The actual extension and retained-projective host theorem are constructing
inputs of `/root/field_reductions` in
`2026-10-24-232620-retained-projective-targets-and-the-exact-first-chain-extension-boundary.md`. This note proves the new action,
complete incoming operators, annihilator, basicness and sign. No kernel
or finite-global-dimension statement is imported from the P0 source.

## 1. The actual amalgam and ordinary source

Use right modules over the exterior source R, with
T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T, z=xy. The coefficient row
Irow=(I,I,I) embeds both in P2 and in J1. Form

    Hhat=(P2 plus J1)/identified Irow.

The field agent constructs the exact nonsplit sequence

    0 -> P2 -> Hhat -> Q_a -> 0.                 (1)

Here is its actual basis and action, retained as that constructing input.
At vertex0 use h0(T); at vertex1 use h1(T),u1; at vertex2 use
h2(T),u2,e2. The h row is an ordinary J1. The P2 coefficient t
at vertices1,2 is epsilon(t)u_j+h_j(t-epsilon(t)); its vertex0 I
row is h0(I). One has

    u1 a'=u2, u1 c=h2(x), u1 d=h2(y),
    e2 z20(i)=h0(i),
    e2 z21(t)=epsilon(t)u1+h1(t-epsilon(t)),

and the analogous vertex2 coefficient formula. Thus

    ann_(Jc) Hhat=J1_h direct_sum Z_w,
    w1=u1-h1(1), w2=u2-h2(1).                    (2)

The map to Q in (1) takes h_j(t) to epsilon(t) and kills P2.
There is no Q section: a vertex0 lift needs a coefficient of
augmentation one, while the c,d equations require both its x and
y products to be zero. This nonsplitting is the field agent's exact
P2 extension boundary, not an inference from projectivity alone.

Let L2=P0/(J0,kac,kad). Push out the usual L0=J1 plus S2_c plus
S2_d presentation of R0=rad P0 by

    j(t)->h_j(t) in Hhat, c->haa' in L2, d->0.

The resulting W has

    0 -> Hhat plus L2 -> W -> R0 -> 0,
    0 -> N=P2 plus Z_b -> W --eta--> E -> 0,       (3)
    dimvec W=(9,13,16), dim W=38.

Its projective-source relations are

    q z_1j(t)=p z_1j(xt)+h_j(t),
    qc=p z_12(1)+haa', qd=p z_12(y).              (4)

The quotient in (3) is the original inflated E. Neither its first
chain nor the whole underlying extension is presumed split.

## 2. The actual two-ideal action

Keep A=K_old plus X^3 and the established tensor presentation

    E tensor_R M=A_p direct_sum C,
    A/IA=J1 plus Z^2 plus S2_C plus S2_D plus X.

Define nu_M to be zero on C and, on the p channel, to factor through
this quotient by

    S2_C ->h2(x), S2_D ->h2(y),
    every other summand, including J1, ->0.       (5)

These are R-linear maps to the two terminal simple vectors in P2.
In particular nu_M kills IA. Let L=Hom_k(Z,N) and
B_N=R semidirect(M plus L). Give W the action (5) through eta and
the new evaluation action through the p-chain map E->Z.

Both actions have values in N and kill N, so they satisfy every
mixed square-zero relation. The new evaluation is onto N. Hence

    W(M plus L)=N, W/N=E.                         (6)

Only p and pa' act nontrivially. The old pc,pd actions use xA,yA,
which (5) kills; q and h2 use the zero C channel. All Hhat and L2
vectors are annihilated by the two evaluation ideals.

## 3. The complete incoming operators

The exact annihilator V therefore removes just p and pa', and

    dimvec V=(9,12,15), W/V=Z_p.                 (7)

Every F_i^N->W has a single possible quotient scalar X_i->Z_p.
The full new evaluation forces its appended N map to be that scalar
times inclusion. For scalar one, the actual map is

    first old P1 generator ->u1 in P2<=Hhat,
    second old P1 generator ->p,
    appended N ->N, all other coordinates ->0.   (8)

The first restriction sends the old free coefficient row to zero,
C(1) to u1c=h2(x), and D(1) to u1d=h2(y). Every radical terminal
parameter is in a first P0 coordinate and maps zero, as do the
coefficient, B/B' and buffer coordinates. Thus it is exactly (5).
For evaluation from I, free-orbit values are radical and (5) kills
them; the two nonfree I tensor Z directions and all buffers are
killed as well. This matches the zero second-P0 map. New evaluation
is the identity on N. The only first-source component is its P1,
so (8) descends through all five coefficient quotients.

Consequently the complete incoming spaces are

    Hom_B(F_i^N,W)=Hom_R(D_i,V) plus k f_i

for every i, with D_i=O_i plus X_i plus S2^(b_i). A zero operator
kills the appended N and the old evaluation image, which gives exactly
the first summand. Thus every coefficient object contributes one
operator, and no further quotient classes are omitted.

## 4. The ordinary annihilator contribution

The coefficient-annihilated part of V is exactly

    J1_p plus J1_h plus Z_w plus L2 plus S2_pc,pd.               (9)

At vertex1 the external q has coefficient product p_j(xt)+h_j(t),
so it cannot occur in a coefficient-annihilated vector. At vertex2,
a combination of external qa' and the Hhat generator e2 is excluded
by their different products: the former has an independent p_j(xt)
term, while the latter has the u_j component described in Section1.
Thus neither vector survives. The remaining Hhat part is exactly (2),
and all other displayed summands in (9) kill Jc.

The a map of V0 is injective. Maps from Z,J,X land in (9); their
surjective a' maps exclude the two terminal simple summands. Therefore

    h(Y,V)=0,
    h(Z,V)=1+1+1+2=5,
    h(J,V)=3+3+1+2=9,
    h(X,V)=4+4+1+2=11.

The exact old incoming pairing on this ordinary annihilator is

    alpha_old(V)=9-12+2*5-3*9+2*11=2.            (10)

## 5. The correct host, sign and basicness

The N=P2 plus Z_b target belongs to the retained inflated generator.
The field agent's actual host comparison gives

    H_N=H(I+v e_F^tr), v=e_P2+e_Z,
    e_F^tr v=0, e_F^tr r=0,
    adj(H_N)=r l.

Thus the primitive left kernel and cofactor one are unchanged by a
proved column shear; this is not assumed from the old construction.
The five genuine operators in (8) contribute the known coefficient
weight -2+3-6+4+0=-1. From (10), alpha(W)=1.

Every outgoing map to an inflated target factors (6). The established
original E pairing is beta(E)=1, so beta(W)=1. The exact bordered
Cartan determinant is consequently -1.

The endomorphism map End_B(W)->End_R(E) has square-zero kernel:
a kernel map has image in N and kills N, since N is the full ideal
image. Its image is a unital subalgebra of the split local End_R(E).
Thus End_B(W) is split local, proving W indecomposable. Its nonzero
action separates it from the inflated objects, and dimension38
separates it from all five enlarged coefficient objects. The host
basicness theorem therefore gives an actual basic seventeen-object
source with Cartan determinant -1.

The nonsplit sequence (1) changes the first-chain extension premise
while keeping a projective evaluation image. This is an eligibility
statement only. No finite global dimension or old return theorem is
asserted for the new source; its full kernel construction is a separate
task.

Homological continuation at this checkpoint: [the projective-target return theorem](2026-10-24-232620-projective-evaluation-targets-with-f1-generated-operators-always-return.md) proves infinite global dimension for this source. Its module and Cartan constructions are unchanged.
