# Repeated heights create negative Hochschild classes in every larger window

Date: 2026-10-24T12:05:59+09:00
Agent: /root/graded_realization; record prepared by /root
Status: proved/agent; not independently audited or owner-checked.
This is an exact limitation of the degree-window framing proposed in
2026-10-24-115821-exceptional-framing-before-ordinary-realization.md, not a counterexample to CDC or to every possible framing.

## 1. A smooth proper input with a two-step graded presentation

Over any field take

    G=k(0 --a--> 1 --b--> 0)/(ba),
    |a|=0, |b|=-2, d=0.

Its homogeneous basis is e_0,e_1,a,b,z=ab. It is the two-factor generalized
Green algebra whose allowed order is a before b. Thus it is smooth and
proper, by the Green construction already recorded in proof-thread Claim8
and its local Orlov source. Equivalently, the sole monomial relation ba has
no self-overlap, so the standard finite graded bimodule resolution of this
one-relation algebra totalizes to a perfect diagonal. Its degree-zero
algebra is the hereditary path algebra k(0->1).

The projective Euler matrix is

    [[2,1],[1,1]],  determinant1.

The even element z of degree-2 is graded central: it is diagonal, and
multiplication on either side by a or b gives zero. Use normalized
Hochschild cochains relative to E=ke_0+ke_1. Every input has degree<=0,
and every output has degree>=-2. Therefore a cochain in arity p and total
degree n has n>=p-2. In total degree-2 only arity0 is possible. Its
diagonal degree-2 space is precisely kz. The next lower cochain group is
zero, and z is central. Consequently

    HH^(-2)(G)=kz.                                        (1)

## 2. The window and its evaluation bimodule

For N>=0 put

    W_N=direct_sum_(r=0)^N (P_0[r] direct_sum P_1[r]),
    B_N=H^0 End_G(W_N).

Write the individual summand P_i[r] as the object(i,r). For all integers q,

    H^q RHom_G(P_i[r],P_j[s])=G_ij^(q+s-r).                (2)

Thus a B_N morphism can only decrease the height r. At each height the
diagonal algebra is G^0, which is hereditary. In particular B_N is an
ordinary finite-dimensional finite-global-dimension algebra. In this
example its Cartan determinant is1 for every N, without a parity choice.

Let M_N be the canonical evaluation bimodule, and let T_N be the
triangular dg gluing of G and B_N along M_N. Smoothness and properness
hold, and det chi_(T_N)=det chi_G=1. We investigate only whether this
construction removes negative Hochschild cohomology.

## 3. Exact computation of the critical evaluation group

The complex RHom_(G--B_N)(M_N,M_N) is computed by the bar resolution of
B_N, with coefficients

    (i,r),(j,s) |-> RHom_G(P_i[r],P_j[s]).

Indeed every evaluation component is a shifted representable G-module;
the bar resolution over the ordinary algebra B_N consequently computes
the derived natural transformations. This description retains the full
cochain arity, rather than taking only the ordinary endomorphism ring of
the evaluation diagram.

Consider a p-cochain of total degree n on a composable B_N string from
height r to height s. Formula(2) places its output in

    G^(n-p+s-r).

Since s<=r and G is supported in[-2,0], a nonzero such cochain satisfies

    p+(r-s)<=n+2.                                        (3)

For n=-2, (3) forces p=0 and r=s. Normalize relative to the semisimple
vertex algebra of B_N. The possible cochains are exactly

    z_r on the object(0,r),  0<=r<=N.

All are cocycles. For a height-preserving radical arrow a, both products
with z_r are zero. For a height-decreasing window arrow, the same products
have G-degree below-2 and hence are zero. There are no degree-3 cochains,
so there are no boundaries. Therefore the exact evaluation group is

    Ext^(-2)_(G--B_N)(M_N,M_N)=direct_sum_(r=0)^N k z_r.    (4)

The characteristic action of z is its action on every shifted projective.
Its degree is even, so no shift sign appears. Under(1) and(4), the
characteristic map is

    k -> k^(N+1),  t |-> (t,t,...,t).                     (5)

## 4. Every larger window introduces a negative class

The triangular Hochschild triangle from 2026-10-24-115821-exceptional-framing-before-ordinary-realization.md gives the exact segment

    HH^(-2)(G) direct_sum HH^(-2)(B_N)
      -> Ext^(-2)(M_N,M_N) -> HH^(-1)(T_N).

An ordinary algebra has zero negative Hochschild cohomology, so the second
summand in the first term vanishes. By(5), its cokernel has dimension N.
Exactness therefore embeds k^N into HH^(-1)(T_N). In particular,

    dim_k HH^(-1)(T_N)>=N for every N>=1.                  (6)

Thus no positive-size window in this family clears the negative
Hochschild obstruction. The input is already smooth, has a finite
diagonal resolution, and has hereditary degree-zero algebra. Neither
increasing N nor invoking finite smoothness makes the required lower-
degree characteristic map surjective.

The cause is explicit: one old central class acts diagonally on N+1
independent height copies. Their differences survive as new arity-one
classes of the enlarged category. This does not prove failure of N=0,
nor of a different finite diagram that identifies those height actions.
It specifically closes an eventual-stabilization claim for the repeated
shift window B_N.

## 5. Revised construction target

A useful next framing must control the cokernel of the characteristic
action, not just detect its kernel. For a candidate finite ordinary
diagram algebra B and evaluation bimodule M, the exact finite target
remains an isomorphism HH^n(G)->Ext^n(M,M) for n<=-2 and injectivity for
n=-1. A larger degree window alone is not such a construction.

One would need compatible additional relations or diagram morphisms
identifying the independent height actions without losing ordinary
finite global dimension of B. Formal shift identifications are not
automatically degree-zero maps of the represented objects. No such repair
is proved here. Even a repaired Hochschild framing would still leave the
ordinary tilting-generator hinge and, for quadratic descent, the separate
coherent involution input identified in 2026-10-24-115821-exceptional-framing-before-ordinary-realization.md.
