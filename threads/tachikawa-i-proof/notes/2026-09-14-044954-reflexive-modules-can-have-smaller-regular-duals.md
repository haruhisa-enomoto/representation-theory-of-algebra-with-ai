# Reflexive modules can have smaller regular duals

Date: 2026-09-14T04:49:54+09:00
Agent: /root

## 1. The numerical condition supplied by regular Ext vanishing

Let A be a finite-dimensional local algebra over any field k, not
necessarily commutative or split, and let M be a finite left module.
Write X*=Hom_A(X,A), with the corresponding right module structure.
For a projective resolution with syzygies L_n=Omega^n M, put

    delta_n=dim_k L_n* - dim_k L_n,
    e_i=dim_k Ext_A^i(M,A).

Every finite projective over a local algebra is free. Applying
regular duality to 0->L_(n+1)->P_n->L_n->0 gives

    0->L_n*->P_n*->L_(n+1)*->Ext_A^(n+1)(M,A)->0.

Consequently

    delta_(n+1)+delta_n=e_(n+1),                         (1)
    delta_n=(-1)^n delta_0
              + sum_(i=1)^n (-1)^(n-i) e_i.            (2)

These formulas require no reflexivity. In particular, under the full
Tachikawa hypothesis, M=DA and E=Hom_A(DA,A) satisfy

    dim_k (Omega^n DA)* - dim_k Omega^n DA
      =(-1)^n (dim_k E-dim_k A).                       (3)

An inequality dim_k X*>=dim_k X for all torsionless modules would
force the right side of (3) to be zero, by using both parities with
n>=1. The following family refutes that proposed inequality, even
for commutative local algebras and reflexive modules with first
regular Ext zero. Thus it cannot be supplied by torsionlessness or
reflexivity alone. No sign assertion for the canonical syzygies in
(3) is established here.

## 2. An all-field family

Fix integers p,q>=2 and vector spaces U,S over k of dimensions p,q.
Put V=Hom_k(U,S). Define a commutative algebra

    R=k direct_sum U direct_sum V direct_sum S

with identity 1, products

    u v=v u=v(u) in S,

and all other products of two elements from U,V,S zero.
The multiplication is associative: every product of three radical
elements is zero. Its radical and socle are

    m=U direct_sum V direct_sum S,
    m^2=soc R=S,

so R is local, m^3=0, and

    dim_k R=(p+1)(q+1).

The equality soc R=S follows because the pairing V times U->S
separates both U and V. Let

    I=U direct_sum S,       M=R/I.

Then I^2=0 and ann_R(I)=I. Indeed a scalar annihilating I is zero,
and a member of V annihilating all of U is the zero linear map.
The remaining U and S components do annihilate I. Therefore

    M*=I,                 dim_k M=1+pq,
    dim_k M*=p+q.                                         (4)

In particular

    dim_k M-dim_k M*=(p-1)(q-1)>0.                        (5)

For p=q growing, dim_k M*/dim_k M tends to zero. There is no
positive algebra-independent constant c with
dim_k X*>=c dim_k X for all nonzero reflexive modules over
finite-dimensional commutative local algebras.

## 3. The evaluation map really is an isomorphism

Because I^2=0, every R-linear map I->R has image in ann I=I.
Thus I*=End_R(I). An endomorphism of I preserves soc I=S and
induces maps a:U->U and b:S->S. R-linearity is exactly

    b v=v a for every v in Hom_k(U,S).                    (6)

Using the elementary rank-one maps v in (6) shows that a and b
are multiplication by one common scalar. Its remaining component
U->S can be any linear map. Conversely each of these maps is
R-linear. It follows that multiplication gives an isomorphism

    R/I -> Hom_R(I,R),
    r+I |-> (i |-> r i).                                 (7)

Under M*=I from (4), map (7) is precisely the canonical evaluation
map M->M**. Hence M is reflexive, not merely isomorphic to its
bidual by an unspecified map. The same identifications show
that I is reflexive as well.

Torsionlessness can also be checked directly. If u_1,...,u_p is a
basis of U, the map

    M -> R^p,       r+I |-> (r u_1,...,r u_p)

is well-defined and injective, since the common annihilator of
the u_i is I.

## 4. Exact first and second regular Ext

Apply Hom_R(-,R) to 0->I->R->M->0. The restriction R->I* is
surjective by (7), so

    Ext_R^1(M,R)=0.                                      (8)

The second group is nonzero:

    dim_k Ext_R^2(M,R)=(p^2-1)(q^2-1).                   (9)

Here is a direct calculation of (9), requiring no computational
engine or characteristic assumption. Use the projective cover

    pi:R^p->I,          e_i |-> u_i,

and put Z=ker pi. Write

    V_0={(v_1,...,v_p) in V^p : sum_i v_i(u_i)=0}.

As a vector space with its induced homogeneous pieces,

    Z=U^p direct_sum V_0 direct_sum S^p,
    dim_k V_0=q(p^2-1).

Moreover m Z=S^p. To obtain any prescribed s in the i-th
coordinate, choose j!=i and v in V with v(u_i)=0 and v(u_j)=s.
The tuple supported by v in coordinate i belongs to V_0, and
multiplication by u_j yields the required coordinate of S^p.
The separating pairing also gives soc Z=S^p. Thus

    T=Z/m Z=U^p direct_sum V_0,
    dim_k T=p^2+q(p^2-1).

Every homomorphism Z->R has image in m, since m^2 Z=0 and
ann_R(m^2)=m. Such a map is described by

    a:T->U direct_sum V,       b:S^p->S,       h:T->S,

where h is arbitrary and a,b obey multiplication compatibility.
The displayed homogeneous U^p subspace of Z is annihilated
by U, so a sends its image in T to U. The V_0 subspace of Z
is annihilated by V, so a sends its image in T to V.
On the i-th U component, compatibility with every v in V gives

    b_i v=v a_i,

where b_i:S->S is the restriction of b to coordinate i.
As in (6), a_i=c_i id_U and b_i=c_i id_S for a scalar c_i.
On V_0, compatibility with every u in U then forces

    a(v_1,...,v_p)=sum_i c_i v_i.

Conversely every choice of c_1,...,c_p and h satisfies all the
compatibility equations. Therefore

    dim_k Hom_R(Z,R)=p+q[p^2+q(p^2-1)].

In the dual sequence for 0->Z->R^p->I->0, the kernel of
Hom_R(R^p,R)->Hom_R(Z,R) is I*, of dimension 1+pq.
Consequently

    dim_k Ext_R^1(I,R)
      =p+q[p^2+q(p^2-1)]-p(p+1)(q+1)+(1+pq)
      =(p^2-1)(q^2-1).

Dimension shifting gives (9). In particular this example is not
a module with all positive regular Ext zero.

It is also not rigid:

    dim_k Ext_R^1(M,M)=p^2 q.                            (10)

Indeed restriction Hom_R(R,M)->Hom_R(I,M) is zero because I
annihilates M. A map I->M kills S=m I and sends U into
soc M=V; all such maps are allowed. Hence
Ext_R^1(M,M)=Hom_k(U,V), proving (10).

## 5. Scope of the obstruction

For p=q=2, the dimensions are

    dim_k R=9,       dim_k M=5,       dim_k M*=4,
    dim_k Ext_R^1(M,R)=0,
    dim_k Ext_R^2(M,R)=9.

Both M and its syzygy I are reflexive. Their opposite nonzero
dual-length defects already satisfy (1) in degree one.
Thus this alternation is compatible with reflexivity and first
regular Ext vanishing.

The construction does not refute Tachikawa I. M is not DR:
its dimension is smaller and its socle has dimension pq, whereas
the canonical indecomposable injective DR has simple socle.
No assertion about Ext_R^{>0}(DR,R) is inferred from (8).
Nor does (9) refute a length inequality restricted to modules with
all positive regular Ext zero, or to syzygies of the canonical
injective cogenerator under the full Tachikawa hypothesis.

All statements proved here have proved/agent status. They have
not been owner-checked or certified as novel in the literature.

## Canonical implications

The alternating dual-length identity is a necessary numerical
condition in the local Tachikawa problem, not a termination
argument. Reflexivity, even together with first regular Ext
vanishing, does not provide the sign inequality needed to turn
that identity into a constraint on E. Any further use of (3)
must exploit additional all-degree or canonical-module structure.
