# Colour-map Ext images and obstructions to unshifted radical middles

Date: 2026-09-09T07:37:14+09:00
Agent: /root/boundedness_construction and /root
Status: proved/agent
Provenance: /root/boundedness_construction proved the split-map and stable
residue statements; /root and /root/gsc_n2 independently audited them.
The lead derived the universal Ext-image obstruction below and both
agents checked it. /root/gsc_n2 supplied the sharper rank estimate.
/root/gsc_n2/tau_orbit_transport_audit checked the stable-thick closure.
Scope: the fixed polarized Q=k quotient configuration, every field,
m>=5, arbitrary total cokernel F. No general realization is asserted.

## 1. Setup

As in BC claims 96–97, put

    p=m-2, q=m-1, D=p+q,
    B=k[x,y]/(xy,x^p-y^q), A=B^(tensor m), J=rad A,
    Y=B/(x-y)B.

The module C_j has B/xB in factor j and B/yB elsewhere; U_l has B
in factor l and Y elsewhere. Put E_l=J U_l=rad U_l.
Suppose maps B_1,...,B_m:M->L satisfy

    ker B_-j=C_j,    coker B_-j=E_j,

and write pi_j:L->E_j for the quotient maps. Thus pi_j B_k=0 for
k!=j. Define

    f_j=pi_j B_j:M->E_j.

No surjectivity of f_j or of total B is assumed. The Q=k fibre product
identifies E_j with the indicated submodule of U_j. The actual
transgression basis condition requires, for every j,l, that the maps

    C_j --pr_k--> M --f_l--> E_l -> U_l,

with the prescribed allowed k, span Hom_A(C_j,U_l). The coordinate
k=l is zero when j!=l. In particular their span must remain nonzero
in every nonzero quotient of Hom_A(C_j,U_l).

The algebra A is split local symmetric. The polarized modules satisfy

    Ext_A^n(C_j,U_l)=Ext_A^n(U_l,C_j)=0      for n>0.     (1)

## 2. Two split colour maps are already impossible

This assertion concerns only the omitted kernels/cokernels, before
imposing the transgression. Suppose f_i and f_j are split epimorphisms,
i!=j, and choose sections s_i:E_i->M and s_j:E_j->M. Then

    sigma_i=B_i s_i:E_i->L,    sigma_j=B_j s_j:E_j->L

satisfy pi_h sigma_k=delta_hk for h,k in {i,j}. Therefore

    L=E_i direct-sum E_j direct-sum L_0,
    L_0=ker(pi_i,pi_j).

Set H_i=ker f_i and H_j=ker f_j, so

    M=E_i direct-sum H_i=E_j direct-sum H_j.

Every B_k with k outside {i,j} takes its values in L_0. The jth
column has coordinates (0,f_j,g_j) in the displayed decomposition of
L. Consequently the omitted-i map onto ker pi_i reduces to an
epimorphism H_j direct-sum M^(m-2)->L_0 with kernel C_i. More explicitly,
an element of ker B_-i must have its jth source coordinate in H_j;
surjectivity follows by lifting each vector (0,0,z), z in L_0, through
B_-i. Similarly one obtains

    0 -> C_i -> H_j direct-sum M^(m-2) -> L_0 -> 0,
    0 -> C_j -> H_i direct-sum M^(m-2) -> L_0 -> 0.       (2)

Applying Hom_A(-,U_i) and using (1) gives, for every n>=2,

    dim Ext_A^n(H_i,U_i)=dim Ext_A^n(H_j,U_i).

Since M splits as above, this forces

    dim Ext_A^n(E_i,U_i)=dim Ext_A^n(E_j,U_i)   (n>=2). (3)

But the previously proved exact Kunneth dimensions give, writing

    b_n=binom(n+m-2,m-2), a_n=binom(n+m-3,m-3),
    c_0=D*2^(m-1),

    dim Ext_A^n(E_i,U_i) >= (c_0-1)b_n,
    dim Ext_A^n(E_j,U_i) <= 2^m*a_n+b_(n+1)       (j!=i).

Their difference is at least

    [c_0-2^m-m]b_n
       =[(2m-5)2^(m-1)-m]b_n >0,

using a_n<=b_n and b_(n+1)<=(m-1)b_n. This contradicts (3).
Thus in any omitted-map realization at most one f_i is split epic.
The argument permits arbitrary F=coker(total B).

## 3. A one-dimensional transgression residue

Write

    I_j=(x_j,y_h : h!=j),       C_j=A/I_j,
    z_j=y_j product_(h!=j) x_h.

The annihilator calculation in each tensor factor gives

    Hom_A(C_j,A)=ann_A I_j=z_j A,
    Hom_A(C_j,U_l)=ann_(U_l) I_j=z_j U_l.                (4)

For j=l the latter ideal is y_l B_l times the socles of the other
Y factors and has dimension q. For j!=l it is x_l B_l times those
socles and has dimension p. All these maps take values in E_l, so
Hom(C_j,E_l)->Hom(C_j,U_l) is an isomorphism.

Since A is local, every projective is a sum of copies of A. The maps
C_j->E_l that factor through projectives have images, under (4),
precisely z_j E_l=J(z_j U_l). Thus

    underline Hom_A(C_j,E_l)
       =z_j U_l / J(z_j U_l) ~= k.                     (5)

Here the underline quotients maps through projectives. A generator is
the map theta_jl sending 1 in C_j to the class of z_j in E_l. The
one-dimensional quotient follows because z_j U_l is a nonzero cyclic
module over the split local algebra A.

The relevant action of maps between E modules is diagonal. Precisely,
for any g:E_h->E_l, the induced map

    underline Hom(C_j,E_h) -> underline Hom(C_j,E_l)

is zero if h!=l. For h=l it is multiplication by a scalar a_0, and
if a_0 is nonzero, g is an automorphism of E_l. This holds for every j.

For the proof, put K_h=ann_A U_h=(x_t-y_t : t!=h), so
E_h=J/K_h. Pull g back along the natural quotient J->E_h and
regard its target as U_l. The established description of Hom(J,U_l)
says that the resulting map is

    v |-> a*bar(v)+eta(v),

where a lies in U_l and eta kills J² and takes values in soc U_l.
This description is proved, over every field, in Section 3 of
2026-09-09-055019-polarized-quotients-and-the-common-middle-obstruction.md.
Since z_j belongs to J², the composite with theta_jh sends 1 to
a*z_j. Its image in (5) is therefore the constant coefficient a_0.

If h!=l, x_l-y_l belongs to K_h and must be killed by the pullback.
In U_l its class in J U_l/J² U_l is nonzero. Since eta takes values
in soc U_l, which is contained in J² U_l, this forces a_0=0.
If h=l, the endomorphism g induces a_0 times the identity on
E_l/J E_l. Thus a_0!=0 makes g surjective, hence invertible, by
Nakayama's lemma. This proves the assertions about the action.

## 4. The visible-E ansatz forces forbidden split maps

Suppose

    M=N direct-sum (direct-sum_h E_h^(r_h)),

and suppose underline Hom_A(C_j,N)=0 for at least one j. Then the
actual transgression cannot be onto for every pair.

Indeed, fix that j. Every composite through N takes values in the
projective-factoring subspace of Hom(C_j,E_l), hence vanishes in (5).
By Section 3, the components of f_l through E_h, h!=l, likewise
contribute zero, as do all components E_l->E_l with scalar a_0=0.
Surjectivity of the transgression to Hom(C_j,U_l), whose quotient
(5) is nonzero, therefore requires some E_l copy in M on which f_l
restricts to an automorphism. Consequently f_l is split epic for
every l. Section 2 excludes even two of them.

In particular, after removing all unshifted E_h direct summands from
a candidate middle, its remaining part N must satisfy

    underline Hom_A(C_j,N)!=0           for every j.     (6)

Merely putting a visible E_l summand in the middle for each colour
cannot meet the actual transgression condition. The obstruction is
stronger than a numerical failure of the common-middle Ext bound.

## 5. All shifts of U and their stable thick closure are covered

Every map C_j->U_l factors through A: (4) says explicitly that it is
the composite C_j->A, 1|->z_j, with A->U_l, 1|->u for a suitable u.
The reverse stable Hom group is zero too, either by the dual
calculation or because C_j,U_l are vector-space self-dual and A is
symmetric. Combined with (1), this proves

    underline Hom_A(C_j,Omega^t U_l)=0
                                  for every integer t. (7)

For completeness, t<0 follows from positive Ext and t=0 from (4).
For t>=1 use symmetric stable duality

    D underline Hom(X,Y) ~= underline Hom(Y,Omega X).

At Y=Omega^t U_l the right side is underline Hom(U_l,C_j) if t=1,
and Ext_A^(t-1)(U_l,C_j) if t>=2. These vanish as above.

The modules satisfying (7) with U_l replaced by N form a thick
subcategory of the stable module category. Thus (7) holds for every
N in thick_stable(U_1,...,U_m), regardless of any added projective
summands. Section 4 excludes every middle

    M=N direct-sum (direct-sum_h E_h^(r_h)),
    N in thick_stable(U_1,...,U_m).

This includes arbitrary sums of syzygies and cosyzygies of the U_l,
all projectives, and arbitrary multiplicities of the unshifted E_h.
The proof uses the transgression, not an unsupported assertion that
all the corresponding omitted kernels/cokernels are impossible alone.

Nonzero shifts of E_h are not covered by this argument: their stable
maps to E_l need not act through the diagonal scalar action of
Section 3. General middles remain outside the theorem, and the full
Boundedness construction remains unresolved.

## 6. Every colour composite must induce large Ext images

Retain only the omitted kernels C_i and cokernels E_i from Section 1,
with arbitrary finite M,L and arbitrary total cokernel. Put

    u_l:E_l->U_l,    f_l=pi_l B_l,
    r_l,n=rank[Ext_A^n(u_l f_l,U_l)].

For every l and n>=3,

    r_l,n-1+r_l,n >= (c_0-2)b_n-2^m a_n-2b_(n+1)
                  >= [c_0-2^m-2m]b_n >0.             (8)

In particular every u_l f_l is nonzero modulo maps through projectives,
and its induced Ext images have an infinite tail of the indicated
growth. No surjectivity of f_l or total B, and no transgression condition,
is required for this conclusion.

To prove it, let D_n:Ext_A^n(L,U_l)->Ext_A^n(M,U_l)^m be induced by
the full list of columns, and let h_l,n be the dimension of its image
intersected with the lth coordinate. For n>=2,

    h_l,n=rank[Ext_A^n(f_l,U_l)].                     (9)

Indeed, put R_l=im B_-l. The sequence
0->C_l->M^(m-1)->R_l->0 and Ext_A^{>0}(C_l,U_l)=0 identify
Ext_A^n(R_l,U_l) with Ext_A^n(M^(m-1),U_l) for n>=2. The sequence
0->R_l->L->E_l->0 therefore identifies the kernel of the omitted
Ext map with im pi_l^*. Applying B_l^* gives exactly im f_l^*,
which proves (9).

The sequence 0->E_l->U_l->k->0 shows that the cokernel of
u_l^*:Ext_A^n(U_l,U_l)->Ext_A^n(E_l,U_l) embeds in
Ext_A^(n+1)(k,U_l), of dimension b_(n+1). Restricting f_l^* to
im u_l^* gives rank r_l,n. Consequently

    h_l,n <= r_l,n+b_(n+1)              for n>=2.      (10)

The [coordinate-intersection bound](2026-09-09-063852-ext-growth-excludes-projective-and-radical-middles.md)
for these same omitted maps gives

    h_l,n-1+h_l,n >= (c_0-1)b_n-2^m a_n-b_(n+1).

Combining it with (10) proves the first inequality in (8). The second
follows from a_n<=b_n and b_(n+1)<=(m-1)b_n. Its coefficient is

    c_0-2^m-2m=(2m-5)2^(m-1)-2m>0       for m>=5.

If u_l f_l factors through a projective for even one l, then r_l,n=0
for all positive n, contradicting (8). Equivalently (10) then gives
h_l,n<=b_(n+1). At m=5,n=3 the required adjacent h sum is at least
1865, while this upper bound allows only 20+35=55. These are direct
evaluations of the proven formulas, not a finite computational scope.

## Canonical implications

The unshifted-E and stable-thick-U middle class is excluded by Sections
2–5 when the full transgression basis is required. Section 6 gives a
universal necessary condition on each colour map even before that basis
is imposed. The middle alone does not determine this condition.

The [first shifted-E construction](2026-09-09-073714-shifted-radical-middles-and-the-unrepairable-frame.md) supplies
independent residues and an exact partial frame, but its coordinate maps
into U_l factor through projectives. Section 6 excludes every combination
of those coordinate maps for even one colour, independently of all
other arrows and total cokernels. Arbitrary shifted middles and maps
with nonzero stable composites remain outside that exclusion.
The full Boundedness conjecture remains unresolved. No algebra
computation or data output was used.
