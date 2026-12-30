# Three tests of smaller seeds for an ARC algebra below 10,000

Date: 2026-10-09T14:12:51+09:00
Agent: /root
Status: verified-computationally in the stated finite scopes; the two-term-complex interpretation is proved/agent

## Result and scope

The owner set the target dim A<10000 for an ordinary ARC counterexample.
The current construction still has dimension 28476. This checkpoint does
not improve it. It identifies exact obstructions to three smaller-seed
proposals, without claiming that the tested algebras satisfy ARC for all
modules.

All rational calculations use q=2 and Python QPA. The characteristic-two
calculation uses GF(64) and a parameter of order 63; its conclusion is only
about that specialization. No GAP computation is used. The
[rational certificate](../../../results/auslander-reiten-counterexample/small-arc-seed-candidates.md)
and [characteristic-two certificate](../../../results/auslander-reiten-counterexample/symmetric-square-char2-obstruction.md)
record the programs, fields and finite checks.

## 1. A Cartan-form saving does not give a tilting complex

Let C be the ten-dimensional rational seed and B=C⊗C. Use right projectives
P_ee,P_ef,P_fe,P_ff and the tensor-product arrow names from the existing
200-dimensional-core presentation. Consider the complex

    T=[P_ee --d→ P_ef⊕P_fe],
    d=(t_(2,e),t_(1,e)),

in cohomological degrees −1,0. Adjoin the other three projectives as stalk
complexes in degree zero. Replacing the ee basis vector by ef+fe−ee in
the Cartan form gives a matrix whose entries sum to 76. This is an Euler
calculation, not the dimension of a demonstrated derived-equivalent algebra.

QPA computes

    dimvec ker d=(4,2,2,1),
    dimvec coker d=(4,6,6,5),
    dim Hom_B(P_ff,ker d)=1.

There are no chain homotopies in this degree, so

    Hom_(K^b(proj B))(P_ff,T[−1])=Hom_B(P_ff,ker d)≠0.

The proposed direct sum therefore is not tilting. In particular the
76-dimensional Euler prediction cannot be used to transfer the seed
construction. This rejects this complex, not all derived equivalences of B.

## 2. Sharing one quantum variable produces a 50-dimensional algebra with a degree-two defect

For nonzero rational r,s define the eight-dimensional algebra

    Q_(r,s)=Q<x,y,z>/(x²,y²,z²,xy+2yx,xz+r zx,yz+s zy).

Use finite right modules

    N_1=Q_(r,s)/(x+y)Q_(r,s),
    N_2=Q_(r,s)/(x+z)Q_(r,s),
    N_12=Q_(r,s)/((x+y)Q_(r,s)+(x+z)Q_(r,s)).

Their dimensions are 4,4,2. Let B_(r,s) be the endomorphism algebra of
Q_(r,s)⊕N_1⊕N_2⊕N_12, with endomorphisms multiplied in QPA's row order:
fg applies f first and then g. The computed bound-quiver vertices retain
this order. Let S_4 be its fourth right simple.

At r=s=1/2, B_(r,s) has dimension 50, four vertices and nine arrows. Its
Cartan matrix is

    [[8,4,4,2],
     [4,4,2,2],
     [4,2,4,2],
     [2,2,2,2]].

Thus it has half the corner dimensions of C⊗C. Its minimal resolution of
S_4 starts with the projective multiplicities

    P_4,  P_2⊕P_3,  P_1⊕P_4.

Consequently Ext²(S_4,S_4)=Q. This prevents using this pair as the
selforthogonal seed in the existing construction. A dimension estimate
obtained by substituting its Cartan matrix alone would be invalid.

The finite search also covers exactly these parameter pairs:

    (r,r), r∈{1,2,3,−1,−2,−1/2,1/2};
    (r,1/2), r∈{1,2,3,−1,−2,−1/2};
    (2,3), (3,2).

Every displayed S_4 fails an ARC condition within degree four. The outcomes
are grouped here only when the computed obstruction agrees:

| Parameters | dim B | Obstruction for S_4 |
|---|---:|---|
| (1,1) | 48 | dim Ext¹(S_4,S_4)=1 |
| (−1,−1) | 48 | dim Ext²(S_4,S_4)=1 |
| (1/2,1/2) | 50 | dim Ext²(S_4,S_4)=1 |
| (r,r), r=2,3,−2,−1/2 | 48 | Ext²(S_4,P_3) and Ext²(S_4,P_4) each have dimension 1 |
| (r,1/2), r=1,2,3,−1,−2,−1/2 | 48 | Ext²(S_4,P_2) and Ext²(S_4,P_4) each have dimension 1 |
| (2,3), (3,2) | 46 | dim Ext¹(S_4,S_4)=1 |

For the rows using regular Ext, self-Ext vanishes only in the checked
degrees 1 through 4; no unrestricted selforthogonality is asserted.
The two-dimensional regular-Ext defect also fails the specific
one-dimensional, higher-degree regular-duality input of the existing seed.
These tests do not classify all parameters or all modules over B_(r,s).

## 3. A characteristic-two symmetric-square specialization still has self-Ext

Over GF(64), let q be the Conway primitive element, of multiplicative order
63. Construct the ten-dimensional seed using

    x²=0,  utu=(1+q)xu,  tut=q(1+q)tx,

and take the subalgebra of C⊗C fixed by factor interchange. Its dimension
is 55. In characteristic two the old seven generators do not generate all
diagonal tensors: add x⊗x, u⊗u and t⊗t. The program verifies that these
ten specified radical generators and the three vertex idempotents generate
the whole invariant algebra, then checks the quotient dimension.

For its ff-simple the minimal projectives through degree three are

    P_ff,
    P_ee⊕P_m,
    P_ee³⊕P_m²,
    P_ee⁶⊕P_m⁴⊕P_ff²,

where m denotes the orbit {ef,fe}. Thus dim Ext³(S_ff,S_ff)=2 in this
specialization. The ten supplied generators are a presentation, not a
claim of a minimal arrow count. No assertion over F_2(t) follows from
this finite-field calculation alone.

## Canonical implications

The quantitative target is recorded in
[CAMPAIGN-SMALL-ARC.md](../CAMPAIGN-SMALL-ARC.md) and remains unresolved.
The established 28476-dimensional ARC construction and its evidence status
are unchanged. These closed finite tests belong in the route evidence,
not as new strongest-current-claim entries. In particular neither 76, 50,
48 nor 55 is a new ARC algebra dimension.
