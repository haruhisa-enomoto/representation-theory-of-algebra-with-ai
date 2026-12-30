# All right actions on preprojective left columns

Correction (2026-10-15T08:18:11+09:00): [DB handedness and replacement arguments](2026-10-15-081811-correct-dual-dimension-vectors-and-retain-column-exclusions.md) correct the dual dimension vectors used below. The ell=1, N=e_1B case retains symmetry but no longer carries a both-infinite conclusion. The historical argument is retained here.

Date: 2026-10-15T07:23:55+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: arbitrary right coefficients and primitive lifts in the two-forward-arrow
preprojective-left construction. No GSC counterexample is obtained.

## 1. Statement

Over any field k, use traversal-order paths and put

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1), B=S/(a_1b).

For ell>=1 let L have left dimension vector (ell+1,ell), with

    U=e_0L=span(w_0,...,w_ell), V=e_1L=span(v_0,...,v_(ell-1)),
    A_0v_i=a_0v_i=w_i, A_1v_i=a_1v_i=w_(i+1), bU=0.

Let N be ANY finite right B-module. For every crossed h:M->S with
image k a_1b and actual kernel K=L tensor_k N, the ordinary context
A=[[S,S],[M,S]] satisfies GSC. If Ne_1 is nonzero, both regular
injective dimensions are infinite. All compatible primitive lifts,
including nonzero bx and right reverse-arrow actions, are included.

The ordinary dimension remains 22+(2ell+1)dim N. This strengthens the
[zero-reverse-action theorem](2026-10-15-071511-preprojective-left-columns-and-zero-reverse-actions.md).
The all-forward-arrow-count theorem in claim125 remains independently
useful: the present result fixes two forward arrows and varies L.

Set E=(M->S), r=dim Ne_0, s=dim Ne_1, n=r+s, u=ell+1 and v=ell.
Claim88 transfers both perfection tests exactly, since gl.dim S=2.
If s=0, e_1Ee_1=k and claim93 gives symmetric dual perfection.
Assume henceforth s>0.

## 2. A perfect right dual would have only three cell degrees

Suppose DE is right-perfect and choose a finite minimal dg projective
model. Its highest cell degree is one, with cells e_0E only: the top
of DK is dual to the left socle of K, which is supported only at 0.
As in the preceding note, the cell filtration has B and K rows,
radical first differentials, and only a possible second differential
from B to K two cell degrees later.

Let g<0 be the lowest cell degree. Its cells must all be e_1E,
say p copies. A lowest e_0E cell would have a surviving negative
left-socle cycle. Let q count the e_0E cells in degree g+1.

The K-map out of the lowest cells is a scalar map

    F=A_0 tensor X + A_1 tensor Y: V tensor k^p -> U tensor k^q,

tensored with 1_N. It must be injective to remove total degree g-1.
The U tensor N components in degree g+1 are left socle and killed
by every outgoing differential. There is no second differential
entering them from degree g-1. Vanishing of total degree g therefore
also makes F surjective. Thus

    vp=uq,       kappa:=p-q>0,
    p=(ell+1)kappa, q=ell kappa.                        (1)

Surjectivity of F on its w_0 component makes X:k^p->k^q surjective.
Injectivity of F makes the common kernel of X,Y zero.

On the B-row, the lowest map (e_1B)^p->(e_0B)^q consequently has
rank q at vertex 0 and rank p at vertex 1. Indeed its vertex-0
matrix is X on the b-paths, since a_1b=0, and its vertex-1 matrix
is the stacked pair X,Y. Its kernel is exactly the right simple
L_0^kappa.

If g<=-2, the second differential would have to kill this whole kernel
and exhaust its target, which is a sum N^d in K-row cell degree g+2.
The target has total degree g+1<0. Its vertex-1 space has dimension sd.
An image supported only at vertex 0 cannot exhaust it unless d=0;
then the bottom kernel survives. This contradiction proves g>=-1.

It follows that every hypothetical right model has the form

    degree -1: (e_1E)^p;
    degree  0: (e_0E)^q direct_sum (e_1E)^h;
    degree  1: (e_0E)^z,                               (2)

with (1), allowing kappa=0 and then p=q=0. In the latter case, a
degree-zero e_0E cell would otherwise give H^(-1), so there are no
additional such cells. The top of DK fixes

    z=un.                                               (3)

All actual primitive lifts remain in the possible second differential.
No formality or vanishing assumption on bx is used.

## 3. The right-model dimension and socle contradiction

The lowest K-map in (2) is an isomorphism onto its (e_0K)^q target.
The remaining K-map, from V^h tensor N to U^z tensor N, is injective
by H^(-1)=0. Its cokernel is N^d, with

    d=uz-vh>=0.                                         (4)

The bottom B-row kernel L_0^kappa must inject into N^d under the second
differential. Its cokernel embeds in H^0(DE)=DB:

    N^d / L_0^kappa -> DB.                              (5)

Write c=dim ker(b:Ne_1->Ne_0). This is the multiplicity of L_1 in
soc(N). Quotienting by L_0^kappa preserves those L_1-socle vectors.
The L_1 multiplicity in soc(DB) is one, so

    cd<=1,       c>=s-r.                                (6)

We now retain the ordinary B-row dimensions, not just the Euler class.
The final B-row cokernel is DK of dimension vector (un,vn). Because
e_0B has vector (2,2), the final B-map has ranks z and (ell+2)n at
vertices 0 and 1. The middle B-row cohomology therefore has vector

    (q+h-z, 2q-p+h-(ell+2)n).

Here the image from the lowest B-row has ranks q,p as proved above.
Since DB has vector (3,3), (5) and the cell filtration give

    3=rd-kappa+q+h-z,
    3=sd+2q-p+h-(ell+2)n.

Subtracting, using kappa=p-q and z=(ell+1)n, yields the necessary identity

    (s-r)d=n.                                           (7)

Since n>0, this forces s>r and d>0. Equations (6)--(7) then give

    n=(s-r)d <= cd <= 1.

Thus r=0, s=1 and d=1: N is the simple L_1. In this exceptional
dimension the injection L_0^kappa->N^d forces kappa=0, hence p=q=0.
Now z=ell+1 and (4) gives h=ell+2. The first dimension equation
becomes 3=h-z=1, a contradiction.

Therefore DE is right-nonperfect for EVERY right N with Ne_1 nonzero.
This argument also applies at ell=1; in particular the residual
two-forward-arrow coefficient N=e_1B from claim125 is not finite.

## 4. The opposite dual

For ell=1, claim125 already gives symmetric dual perfection, so the
right nonperfection just proved gives left nonperfection as well.
Assume ell>=2.

If soc(N) meets both vertices, the opposite version of claim89 would
make a perfect left DE isomorphic to E[-1]. This would force DB
isomorphic to K as left B-modules. Their socles have different supports:
soc(K) is supported only at 0, while soc(DB) contains L_1.

If soc(N) is supported only at 1, then Nb=0: every element in Nb
is a right-socle vector at 0. Section 3 of the preceding note already
excludes left perfection for every such N.

It remains that soc(N) is supported only at 0. Then b:Ne_1->Ne_0
is injective and a_1 acts by zero. Put

    W=Ne_1, V_0=Nb isomorphic to W, T=Ne_0/V_0,
    t=dim T=r-s>=0.

If t=0, b is an isomorphism and all a_i act by zero on N.
Right multiplication by b gives an isomorphism of LEFT dg modules

    e_1Ee_1 -> e_1Ee_0.

It is bijective on degree zero and on negative degrees, where it is
1_V tensor b. The cross-module is free over its local corner, so
claim93 gives symmetric dual perfection. Section 3 excludes both.

Suppose t>0 and that DE were left-perfect. The three-degree argument
in Sections 3--4 of the
[projective-left-column note](2026-10-15-065029-all-right-actions-on-projective-left-columns.md)
uses only that K=L tensor N, soc(L)=L_0^u, and L has nonzero vertex-1
space. It applies here as follows.

A lowest negative cell must be Ee_1. Its K-map is a scalar matrix
tensored with the injection b. Absence of the two lowest cohomology
degrees makes that scalar matrix invertible onto all Ee_0 cells in the
next degree and, if these cells occur, forces soc(N)=V_0. The B-row
kernel is then a sum of L_0. It cannot exhaust a nonzero sum of L
under a second differential, because L has a nonzero vertex-1 part.
Thus the lowest cell degree is at least -1, and the model is

    degree -1: (Ee_1)^a;
    degree  0: (Ee_0)^a direct_sum (Ee_1)^h;
    degree  1: (Ee_0)^z,       z>0.                     (8)

If a>0, soc(N)=V_0 says that a_0:T->W is injective, so t<=s.
Factoring out L in the K-row, vanishing of the middle cohomology
requires an injection

    T^a direct_sum W^h -> V_0^z.                        (9)

Its W^h part is a scalar matrix tensored with 1_W. After quotienting
that image, the T^a part lies in a_0(T) tensor a space of dimension
z-h. Since t>0, (9) implies a<=z-h.

The terminal K-row cohomology is L^d, where

    d=rz-ta-sh.

The second differential can remove at most a dimensions from its
L_0-socle, and the result embeds in the left DB. Therefore

    ud-a<=1.                                            (10)

If a=0, (9) gives h<=z and hence d>=tz>0. This contradicts (10).
If a>0, using t<=s and z-h>=a gives

    d=tz+s(z-h)-ta >= tz+(s-t)a >= tz,
    ud-a >= (ut-1)z >= 2.

The last inequality uses u=ell+1>=3, t>=1 and z>0. Again (10)
fails. This proves left nonperfection and completes the theorem.

## 5. Construction consequences and probe scope

Changing the right reverse action cannot rescue any single left
Kronecker preprojective factor. This includes the changed 47-dimensional
coefficient N=U_3 direct_sum e_1B and every compatible pair of primitive
lifts. A new construction must change the left factor, its factorization,
the pairing image, the base, or the dg amplitude.

Disposable GF(5) probes used qpa-rust 0.2.1 after a passed preflight.
The script long_left_reverse.py and its streamed output are under

    .research-scratch/gorenstein-symmetry-counterexample/
    2026-10-15-projective-preinjective/

The first four 47-dimensional inputs were checked in both orientations
through degree six without a complete finite regular side. The fifth
input was stopped during its last opposite injective calculation once the
uniform proof made further prefixes unnecessary; the sixth was not started.
These are exploratory prefixes, not evidence for the infinite conclusions.
The process was explicitly terminated and its tool handle returned exit 143.
No data/ files were produced.

A distinct next left coefficient is a higher Kronecker preinjective,
with dimension (ell,ell+1), ell>=2. Its individual arrow maps are
surjective rather than injective. The bottom-cell argument in Section 2
then changes: the corresponding B-row map can be injective, so the
persistent L_0 kernel used here is absent. Claim122 covers the first
preinjective (1,2), not these higher coefficients. This identifies a
different finite-model possibility rather than a right-action variation
inside the closed theorem.

## Canonical implications

Strengthen claim126 to every finite right B-module and every compatible
primitive lift. Preserve its first note as the constructing zero-action
argument. Replace the open nonzero-b qualification in LEDGER.md and
ACTIVE.md. Keep claim125, which permits more than two forward arrows.
The counterexample goal remains active and unresolved.
