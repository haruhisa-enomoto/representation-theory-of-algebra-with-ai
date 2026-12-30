# Adding the second terminal augmentation preserves the full negative Cartan matrix

Date: 2026-10-24T21:38:41+09:00
Agent: /root/geometric_orientation

The second terminal augmentation and its source maps were proposed by /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or parameter search is used.

Use the actual enlarged host B_new, G_new, ordinary module W31 and
extension 0->N->W->E->0 from
`2026-10-24-211137-a-terminal-augmentation-correction-restores-the-negative-unit-after-enlarging-the-bimodule.md`.
Here N=D plus Z_b and B_new=R semidirect(M plus Hom_k(Z,N)). The
exact host/cofactor and the ordinary border counts retain the provenance
of `2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md` and
`2026-10-24-211137-the-enlarged-evaluation-algebra-has-dimension-10234-and-cartan-determinant-minus-one.md`, respectively. The operation
below changes only one old-M action map, not those ordinary R-modules.

## 1. The specified action

The exact old tensor presentation is E tensor M=A_p plus C, and

    A/IA=J1 plus Z_x plus Z_y plus S2_C plus S2_D plus X.

Replace the p map by the actual R-map

    nu_p(old free coefficient z_1j(t))=epsilon(t)y_j,
    nu_p(C(r))=epsilon(r)y_2,
    nu_p(D(s))=epsilon(s)y_2,
    nu_p=0 on all other old coordinates and buffers.            (1)

It is the coefficient augmentation together with the two actual terminal
simple maps S2_C,S2_D->Q_y. In particular it factors A/IA. Keep the C
channel zero and keep the new Hom_k(Z,N) action unchanged, namely p
evaluation onto N. All actions factor the fixed quotient W->E and take
values in its kernel N. They therefore define an actual B_new-module,
denoted W_cd, with

    W_cd(M plus L)=N,   W_cd/N=E.

Only p and pa' act. The additional terminal augmentation still kills
IA, so pc,pd remain annihilated. Thus the exact annihilator V is the
same ordinary module as before: omit p,pa' from the fixed W31 basis.
It has dimension vector (7,10,12), and W_cd/V=Z_p.

## 2. Complete incoming operator calculation

As before every incoming F_i^{++}->W_cd has at most one scalar operator
mu:X_i->Z, and its appended N block is forced to be mu times inclusion.
Old free-coefficient evaluation at parameter t=1 forces its first old
P1 image to have q coefficient zero and g coefficient mu. Its remaining
part lies in J1_p plus J_y plus L2. All corrections of that form have
c image in the p coefficient row, because u c=0.

For i=1, C(1)=c-x tensor aa' becomes c in U1. Compatibility still
requires mu y_2, whereas the preceding complete description of the
first P1 image has c value with zero y_2 component. Thus mu=0 for
every possible lift. The extra d augmentation does not change this
c obstruction.

For i=2,3,4,5 there is the explicit lift

    first old P1 generator |-> g+u_1,
    first P0_x generator   |-> -y_0,
    other first P0 coordinates and buffers |-> 0,
    second old P1 generator |-> p,
    other second coordinates |-> 0,
    appended N |-> N by inclusion.                              (2)

It descends through all four quotient sources: it kills I^2U and the
terminal leaf relations. On old evaluation values it sends free
coefficients to their augmentation y row, C(1) to y_2 as before, and
now D(1) to y_2 because (g+u_1)d=y_2. All radical-parameter C,D values
and the other K coordinates are killed. Evaluations on an I source
have radical image in every free-T target orbit, so both terminal
augmentations vanish on them. This proves the old-M compatibility.
The appended identity proves the new-L compatibility.

Consequently

    Hom(F_i^{++},W_cd)=Hom_R(D_i,V) plus k f_i for i>=2,
    Hom(F_1^{++},W_cd)=Hom_R(D_1,V),               (3)

where D_i=O_i plus X_i plus S2^(b_i). The operator vector remains
exactly (0,1,1,1,1), and the four lifts factor through the i=2 one.
No extra correction dimension is presumed or omitted.

## 3. The outgoing border is unchanged by actual operator equations

For a map W_cd->F_i^{++}, the induced operator is an R-map Z->X_i.
For i>=2 it has zero coefficient augmentation. New-L compatibility
therefore forces the map on N to be zero. Old-M compatibility then
forces the putative coefficient image to be killed by every old
free-T evaluation. Those evaluations separate the relevant coefficient
spaces, so the operator is zero.

For i=1 the possible map is a scalar on Z. New-L compatibility gives
the same scalar identity N->N_first. Testing the old free coefficient
value j0 sends y in the W source to that appended N summand, whereas
the target evaluation lands in the independent old first U1 summand.
The two values cannot agree unless the scalar is zero. This argument
uses a free coefficient value, on which (1) has not changed.

Thus every outgoing coefficient-object map is an annihilator-valued
map factoring through E. Conversely every such ordinary map is
B_new-linear. Maps to all inflated targets likewise factor through E.
The full outgoing row is therefore exactly the old ordinary E border,
with the same appended-N correction, and is unchanged.

The endomorphism count is unchanged as well. Every endomorphism induces
a scalar on W_cd/V=Z; the identity realizes it. The kernel is precisely
Hom_R(E,V), because an annihilator-valued map kills the full action image
N. The parent's already constructed ordinary calculation gives
h(E,V)=15. Hence dim End(W_cd)=16. This uses the actual quotient and
operator equations, not the equality of two virtual classes.

## 4. Basicness and the complete matrix

The quotient E is split indecomposable. The map End(W_cd)->End_R(E)
has square-zero kernel and unital image in a split local algebra, so
W_cd is split indecomposable. Its action is nonzero and dimension31
separates it from the five coefficient objects. Thus the enlarged
seventeen-object source is split basic.

The ordinary annihilator contribution to alpha is zero. Equation (3)
adds 3-6+4+0=1 using the fixed coefficient entries of the primitive
left kernel. Therefore alpha(W_cd)=1. The action quotient is E,
so beta(W_cd)=1. The exact host cofactor is unchanged. Hence the
actual Cartan determinant is -1.

More precisely every matrix entry equals the corresponding entry for
the preceding W31 source. The incoming column, outgoing row and new
endomorphism entry are

    u=(7,10,12,24,55,66,70,59,4,0,7,3,10,0,7,8)^tr,
    v=(7,6,6,32,66,75,75,75,2,2,14,7,0,1,5,6),
    h(W_cd,W_cd)=16.

Thus with the same proved host H_new the matrix is [H_new,u;v,16],
and its total dimension is 10234. The numerical ordinary Hom counts
retain the parent's provenance in the companion border note; this
note proves that the new action leaves the required operator spaces
and their identifications unchanged.

## 5. The changed kernel attachment and its precise scope

The first-coordinate attachment in the relative i=2 kernel map now
sends the old P1 generator to g+u_1 rather than g. Its difference from
the former attachment sends that generator to u_1 and every other first
coordinate to zero. The first P0_x value is unchanged at -y_0.

Its image is not contained in N=D plus Z_b: modulo N the new attachment
has the nonzero a' chain generated by u_1 in Q_h1. Thus the earlier
literal N-valued shear does not apply in that form. This is an actual
map distinction, not a claim that every projective factorization has
been defeated. The parent and `/root/field_reductions` separately
investigate whether this difference factors through the already
adjoined J and can be removed by a projective shear. No independent
check or homological verdict is supplied here.

The preceding fixed-source B(v) obstruction is preserved separately in
`2026-10-24-213841-the-fixed-extension-cannot-supply-a-b-chain-action-with-a-nonzero-operator.md`. No further action variation or new
underlying module is constructed after the present specified map.
