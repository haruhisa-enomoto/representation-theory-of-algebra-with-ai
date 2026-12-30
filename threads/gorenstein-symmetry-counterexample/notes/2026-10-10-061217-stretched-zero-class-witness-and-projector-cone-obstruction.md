# A stretched zero-class witness and an excluded nonsplit projector-cone kernel

Date: 2026-10-10T06:12:17+09:00
Agent: /root (recording)
Constructing agent: /root/regular_ext_construction
Status: proved/agent; not independently audited or owner-checked.
No computations or data outputs.

## 1. A different four-cell witness

Keep A10 and functional path multiplication from the [ordinary A10 construction](2026-10-10-033641-ordinary10-local40-and-mixed-degree-coefficient.md). Define the bounded minimal projective complex

    W^-3=V --b1--> W^-2=U --x22--> W^-1=U --a1--> W^0=V,
    x22=b2 a2.                                           (1.1)

Its differential squares to zero because x22 b1=a1 x22=0. Its
class is zero: the two U cells and the two V cells occur in opposite
parities. This is a different object from both the two-term generator G
and the preceding three-term four-cell Z.

It is indecomposable. A degree-zero chain endomorphism has vertex scalars
λ0,λ1,λ2,λ3 on the four terms, with possible radical loops only on
the two U terms. The b1, x22, a1 chain equations respectively force
λ0=λ1, λ1=λ2, λ2=λ3. The kernel of the common scalar map consists
of radical entries and is nilpotent. Boundaries have radical entries,
and the identity is not a boundary. Thus H0 End_dg(W) is local.

More precisely H^-1 End_dg(W) has dimension1. A degree-minus-one map
has components a:U→V, h:U→U, b:V→U in the three adjacent positions.
The closedness equations are

    b1 a + h x22=0,  x22 h + b a1=0,

with harmless simultaneous sign changes possible. Independence of
x22 from span(b1 a_i,b_j a1) forces a=b=0 and the scalar part of h
to be zero. The four loop choices for h are closed. The boundaries
span x11,x12,x21 in this middle U→U component; their quotient is
the nonzero class represented by

    h:W^-1=U→W^-2=U, h=x22.                              (1.2)

This actual closed degree-minus-one map has h²=0 strictly. The full
cochain dimensions of End_dg(W) are

    degree      -3 -2 -1  0  1  2  3
    dimension    1  4  9 12  9  4  1,

of total dimension40. Its differential is the actual commutator with
(1.1). No formality or derived-Morita equivalence with all of C is
asserted. The value dim H^-1=1 differs from the corresponding values4
for G and2 for Z, so this W is not their image under an autoequivalence
or a shift.

The ordinary simple evaluations are

    RHom(W,S_U): k in degrees1,2;
    RHom(W,S_V): k in degrees0,3.

There is one active b1 extension at the first endpoint and one active
a1 extension at the other endpoint. In particular the two independent
parallel b-actions used in the general Z obstruction are absent.
That theorem does not apply to this witness.

For an explicit nonzero right-orthogonal object, take the ordinary
right module N with vertex spaces N_U=k², N_V=k. Let both a_i act
contravariantly by inclusion k→k² into the first coordinate, and both
b_j by projection k²→k onto the second coordinate. All required
composites b_j^* a_i^* vanish. Evaluation on (1.1) is the exact complex

    k --inclusion--> k² --J2--> k² --projection--> k.

Thus RHom(W,N)=0 and N≠0. In particular W does not generate all of C.

## 2. A concrete nonsplit zero-K0 perfect kernel

Let S be the Serre functor and put X=V, Y=SV. Both are exceptional,
and [Y]=[X] because the Euler matrix of C in E,F is the identity.
Let

    P=X⊗RHom(X,-),  Q=Y⊗RHom(Y,-).

Then P_*=Q_*. There is a nonzero α:X→Y spanning RHom(X,Y)=k.
The other cross Hom complex B=RHom(Y,X) has dimensions

    dim H^0 B=4, dim H^1 B=7, dim H^2 B=4.                (2.1)

For an exact derivation, write V_arr=RHom(E,V), with dimensions2
in degrees0 and1. The full exceptional pair identifies SV with the
left mutation Cone(E⊗V_arr→V). Applying RHom(-,V) gives

    B→k→D(V_arr)⊗V_arr.

The second map is the identity of V_arr in degree0. Its injective
one-dimensional image removes one of the eight degree-zero classes.
Shifting the resulting cone gives (2.1), with total dimension15.

Every β∈Hom(Y,X[d]) gives an actual natural kernel map

    η=α⊗β^*:P→Q[d].                                     (2.2)

For nonzero β this is nonzero as a bimodule map, by the external
tensor-product Hom identification over the field. For even d,

    H=Cone(η)

is a perfect zero-K0 kernel. Nonzero choices exist for d=0 and2.
This is a cone between exceptional projectors, not a cone between
autoequivalences, and it retains its nonsplit bimodule map.

## 3. Exact growth closes the projector-cone family

Postcomposition by α gives the zero derived map

    RHom(Y,X)→RHom(Y,Y)=k.

Indeed only degree0 could contribute. For a degree-zero β, αβ is
a scalar endomorphism of the exceptional Y. A nonzero scalar would
split α and force the two exceptional indecomposables X,Y to be
isomorphic, contrary to (2.1). Hence αβ=0; all other degrees vanish
in the target. The map is therefore zero in the derived category
of vector spaces, not merely of Euler rank zero.

For any T∈C, set

    a(T)=dim H*RHom(X,T), b(T)=dim H*RHom(Y,T).

Applying RHom(Y,-) to (2.2) gives an actual split triangle in D(k),
and consequently

    b(HT)=b(T)+15 a(T).                                  (3.1)

If a(T)=0, the other evaluation gives a(HT)=b(T), since
RHom(X,Y)=k. The pair X,Y generates C: the mutation triangle puts
E⊗V_arr in thick(X,Y), and E is one of its direct summands up to shift.

If H^p T≅T[t], summing (3.1) over the finite orbit forces
a(H^iT)=0 for all i=0,...,p-1. The additional formula then forces
b(H^iT)=0, hence T=0. Also HT=0 immediately forces a(T)=b(T)=0,
so H is conservative. It is not an equivalence since H_*=0. Its
eventual-counit condition is therefore impossible (a conservative
functor with such a condition would be an equivalence), and the
existing intrinsic symmetry theorem excludes the opposite test too.

This closes this explicit projector-cone construction before an
ordinary realization or any larger allocation. It does not exclude
general kernels acting periodically on (1.1). The stretched W remains
a distinct candidate witness for the next finite action test.

## Canonical implications

The stretched W is a distinct zero-class witness with a nonzero right
orthogonal. The displayed nonsplit projector cones cannot make it
periodic. Its [full coefficient is formal square-zero](2026-10-10-061217-stretched-coefficient-is-formal-square-zero.md),
which closes all returns whose images stay inside thick(W). A general
ambient return remains open.
