# Odd-syzygy middles: a full exclusion and a colourwise multiplicity bound

Date: 2026-09-09T14:37:42+09:00
Agent: /root/gsc_n2, with /root; finalized by /root
Status: proved/agent; the local parity and map-orientation statements were
independently checked by /root/gsc_n2/tau_orbit_transport_audit and
/root/boundedness_construction.
Provenance: /root proposed the odd-simple-syzygy action lemma; /root/gsc_n2
identified the additional Omega Y->k vanishing. Both independently derived
the sharper odd-input rank and final colourwise bound.
Scope: finite right modules over every field, m>=5, arbitrary maps and finite sums of positive odd
syzygies of the radical-square quotient kernels, including arbitrary extra
positive odd syzygies of the U_h and projective stabilization. No common-arrow realization
or Boundedness resolution is claimed.

Retain B=k[x,y]/(xy,x^p-y^q), p=m-2, q=p+1, D=2m-3,
A=B^(tensor m), Y=B/(x-y), R=Y^(tensor m), Qnew=R/rad^2 R,
U_i=B_i tensor Y_else and E'_i=ker(U_i->Qnew). The exact quotient
and tensor-probe calculations are in the [common-quotient note](2026-09-09-143742-exact-ext-images-for-the-radical-square-common-quotient.md).
For these new kernels, every middle built from positive odd syzygies
needs at least eight summands of each colour when m=5. For the original
E_i=rad U_i, all finite odd-syzygy middles are excluded. Both statements
allow arbitrary maps, projectives and finite positive odd U_h additions.

## 1. Four local facts with the required Yoneda order

Use N=B/(x-y^2)=k[y]/y^3. Write j:k->Y and epsilon:Y->k for socle
and top. All statements concern positive Ext action, so maps factoring
through projectives do not contribute.

First, Ext_B^n(k,N) and Ext_B^n(Y,N) are one-dimensional in every
degree. On Ext_B^*(k,N), the simple x-class xi_x is an isomorphism
in even input degree and zero in odd input degree; xi_y acts zero
in every degree. This follows from the source sequences for the
self-dual length-two x- and y-modules. Apply the rank-one N resolution
with maps x-y^2 and x^(p-1)+y^(q-2): on the x-module these are x,0,
with one-dimensional cohomology in every degree; on the y-module
both are zero, with two-dimensional cohomology in every degree.
The connecting-rank recurrence gives the asserted patterns.

Second, every map Omega^d k->Y has class j theta for a simple class
theta in Ext_B^d(k,k). Indeed the target map

    Ext_B^d(k,Y)->Ext_B^d(k,k)

is zero, and the long exact sequence makes j_* onto. This all-degree
zero map is proved by exact ranks in canonical note
[the all-degree augmentation theorem](2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md),
Section 1. On the other Yoneda side,

    j^*:Ext_B^n(Y,N)->Ext_B^n(k,N)

is zero in even degree and an isomorphism in odd degree: its image
is the kernel of xi_x+xi_y in the source sequence of Y. Consequently
every even-degree map Omega^(2t)k->Y acts zero in even input degrees.

For odd degree, Ext_B^(2t+1)(k,Y) is one-dimensional and is generated
by the degree-two period of Y, iterated t times, composed with
j xi_x. The class j xi_x is nonzero: the degree-one kernel of j_*
is exactly the line k(xi_x+xi_y). The period of Y is a stable
isomorphism, since Omega^2 Y=Y, so its iterations remain nonzero.
On Ext^n(Y,N), precomposition first applies this even period, then
j^*, then xi_x. The period preserves parity. In even input degree
j^* is zero; in odd input degree xi_x is zero. Thus every map
Omega^(2t+1)k->Y acts zero in ALL input degrees.

Third, every odd-degree simple Ext class theta kills odd inputs of
Ext_B^*(k,N). The class j theta is an odd class from k to Y, so its
action is zero by the preceding paragraph. But its action factors as
j^* followed by theta, and j^* is ONTO in odd input degrees. Hence
theta itself acts zero there. This argument uses no presentation or
graded-commutativity assertion for the whole simple Ext algebra.

Fourth, every Omega Y->Y map acts zero on Ext(-,N): the unit
self-extension of Y has comparison maps alternating 1 and
x^(p-2)-y^(q-2). The even socle representative maps to zero in the
odd top quotient; the odd comparison coefficient vanishes on N
(including p=3, when it is exactly x-y^2). Every Omega Y->k map
also acts zero. The target map

    Ext_B^1(Y,Y)->Ext_B^1(Y,k)

is onto by the rank-one resolution and coefficient quotient Y->k,
so every such class factors through an Omega Y->Y class. Its induced
Ext map is zero by the preceding calculation.

These facts describe actual stable maps; there is no assumption that
maps of the global E'_i lift through U_i or Qnew.

## 2. The resulting whole-matrix bounds

Let

    M=P direct-sum sum_(a=1)^r Omega_A^(2t_a+1)E'_(h_a),

with P projective and t_a>=0. One may additionally append arbitrary
finite positive odd syzygies of the U_h. Let r_j count only the
displayed E'_j summands. Set c=D*2^(m-2). Suppose maps B_i:M->L have
omitted kernels C_i and cokernels E'_i; write f_i=pi_i B_i, with
pi_i:L->E'_i the quotient by the other columns. No epimorphy of f_i,
total-cokernel or transgression-basis hypothesis is imposed.

Under restriction to B_j, the exact kernel decompositions are

    Res_j E'_j=Omega Y direct-sum (Omega k)^(m-1)
                         direct-sum projectives,
    Res_j E'_i=k^(m-1) direct-sum Y^(c-m), i!=j.

Indeed Res_j Qnew=Y direct-sum k^(m-1). For E'_j the source is
B^(2^(m-1)); a projective cover of this quotient uses m copies of B.
Its kernel is Omega Y plus (Omega k)^(m-1), and the surplus free
copies remain in the kernel. For i!=j the source is Y^c; taking a
projective cover over Y=k[epsilon]/epsilon^2 gives kernel k^(m-1),
plus Y^(c-m). These are actual module decompositions. Restriction
preserves projectives and commutes with syzygies up to projectives.

Therefore Res_j M is stably a sum of:

* r_j copies of Y and (m-1)r_j even positive syzygies of k;
* (m-1)(r-r_j) odd positive syzygies of k;
* copies of Omega Y.

The added odd U_h summands restrict to projectives when h=j, and
to copies of Omega Y when h!=j. Their outputs vanish on both k and
Y inputs by Section 1, so they do not alter any bound below.

Use the coinduced probe T_j=N_j tensor B_else. The complementary
tensor algebra is symmetric, so Ext_A^n(X,T_j)=Ext_B^n(Res_j X,N).
Moreover Ext_A^{>0}(C_i,T_j)=0 for every i,j: the x,y alternating
resolutions of B/xB and B/yB become exact on N, where x=y^2 and
the radical generator y have complementary kernels and images. For every map
f_i:M->E'_i, i!=j, the contravariant Ext input is the sum of m-1
one-dimensional k blocks and c-m one-dimensional Y blocks.

In even input degree, a Y input cannot reach ANY k-syzygy output:
odd k-syzygies kill all Y inputs, and even k-syzygies kill even Y
inputs. All Omega Y outputs vanish on both input types. The Y inputs
can therefore contribute only to the r_j favourable Y outputs.
The entire k-input space contributes at most m-1 further dimensions.
Thus

    h_i(n)<=m-1+r_j,  n even and positive.                   (1)

In odd input degree, odd k-syzygy outputs vanish on both input types:
on Y by the socle-factor argument, and on k by the odd simple-class
lemma. All Omega Y outputs again vanish. Only the r_j favourable Y
outputs and (m-1)r_j even k-syzygy outputs remain. Hence

    h_i(n)<=m r_j,  n odd and positive.                     (2)

These bounds do not grow with the numbers of other-colour copies.
No source/target quotient splitting is imposed on the actual maps.

The probe dimensions are e_j(n)=m and e_i(n)=c-1 for i!=j.
The [exact common-arrow identity](2026-09-09-063852-ext-growth-excludes-projective-and-radical-middles.md)
and nonnegativity of the j-th row
therefore require, in every adjacent pair n-1,n with n>=3,

    c-m-1<=h_i(n-1)+h_i(n)<=m-1+(m+1)r_j.

Thus every colour separately must satisfy

    (m+1)r_j >= (2m-3)2^(m-2)-2m.                          (3)

At m=5 this gives r_j>=8 for EVERY j, hence r>=40. A single odd
syzygy of each colour is impossible, in particular the proposed first-
syzygy middle. This is an arbitrary-map obstruction, not a restriction
on chosen lifted, boundary or socle representatives. Larger odd
middles are subject to (3), not proved to exist or universally excluded.

## 3. The favourable Y block really can be nonzero

The proof must retain the r_j Y outputs. For i!=j put

    t_ij=soc(B_i) product_(s!=i,j)y_s in E'_i.

Every off-j radical kills t_ij, and y_j t_ij=soc U_i is nonzero.
Thus 1->t_ij embeds the inflated module Y_j tensor k_else into E'_i;
it is split monic after restriction to B_j.

Augmenting the off-j factors gives an epimorphism

    pi_j:E'_j->(Omega_B Y)_j tensor k_else.

After restriction to B_j this is a split projection onto the Omega Y
summand. Tensor the local period extension

    0->Y->B->Omega Y->0

with the trivial modules at all other factors, and pull it back by
pi_j and push it out by the embedding just described. The resulting
actual class belongs to Ext_A^1(E'_j,E'_i).

On the coinduced probe T_j it acts with exact rank one in every
positive degree, solely in the favourable Y block. On every T_k with
k!=j it acts zero: the middle local extension is a sequence of trivial
B_k-modules and splits after restriction. This supplies a genuine
probe-selective rank-one map, but it cannot overcome (1)--(3).
Equivalently its source obstruction is q_ij chi_j in
Ext_A^2(Qnew,E'_i), where q_ij(1)=t_ij. It cannot be discarded by
assuming that every cross-colour class lifts through U_j.

## 4. All odd-syzygy middles for the original simple quotient are excluded

For E_i=rad U_i, the [tensor-probe criterion](2026-09-09-135431-a-tensor-probe-forces-surviving-own-colour-actions.md)
excludes every finite positive odd-syzygy middle, with arbitrary maps
and copies. By the [own-colour lifting theorem](2026-09-09-113436-every-own-colour-extension-preserves-the-cross-ext-splitting.md),
every own map has a U_i-end since
Ext^d(U_i,U_i)->Ext^d(E_i,U_i) is onto, its next augmentation being
injective. Every odd U_i-end contains an odd local Y factor and hence
acts zero on Ext(U_i,B_i tensor N_else). The tensor criterion applies
without a liftability assumption. For E'_i that argument does not
apply; the surviving Qnew obstruction is exactly why (3) is new.

The old all-odd exclusion also permits arbitrary finite positive odd
syzygies of U_h with arbitrary maps. Fix T_i=B_i tensor N_else. For a
component from an odd syzygy of U_i to E_i, composing with u_i gives
an odd self-extension of U_i. It annihilates Ext(U_i,T_i), so this
component kills the same canonical input im[Ext(U_i,T_i)->Ext(E_i,T_i)]
as every old odd-E own component. A component from an odd syzygy of
U_h, h!=i, factors its entire Ext action through Ext^(n+d)(U_h,T_i),
of dimension 6a_(n+d), where a_n has one lower polynomial degree than
b_n. Arbitrarily many fixed finite such components only enlarge the
lower-degree error term in the tensor-probe inequality. Thus the
original all-odd-E exclusion is stable under all these odd-U additions.

## Canonical implications

Section 4 strengthens `boundedness-counterexample:100` to an exclusion
of every finite positive odd E-syzygy middle, including arbitrary
positive odd U-syzygy additions. Sections 1--3 establish the arbitrary-map
colourwise bound for the different kernels in claim 104. Neither result
settles Boundedness or constructs the required common-arrow diagram.
The original local parity and matrix proof were independently audited by
/root/gsc_n2/tau_orbit_transport_audit and /root/boundedness_construction;
the final old-middle extension and new-quotient scope were rechecked by
/root/parity_final_audit. Root checked the complete proof and its use of
the canonical tensor criterion. No algebra computation or data output
is used.
