# Cyclic Liu–Schulz eigenline quotients retain first or second self-Ext

Date: 2026-09-09T03:32:39+09:00
Agent: /root/gsc_n2; the initial first-Ext correction, nontrivial-eigenline variant, and Jordan-family count were proposed by /root; independently audited by /root/gsc_n2/tau_orbit_transport_audit and /root/boundedness_construction; finalized by /root and /root/boundedness_construction at their specified scopes
Status: proved/agent, exact symbolic calculation. No all-degree extrapolation.

Work over C, with q of infinite multiplicative order, for example q=2.
Let

```text
A=C<x,y,z>/(x^2,y^2,z^2,xy+qyx,yz+qzy,zx+qxz).
```

Let g of order three cycle x->y->z->x, and put B=A skew <g>.
For chi^3=1 set

```text
u_chi=x+chi^2 y+chi z,       g(u_chi)=chi u_chi,
N_chi=A/u_chi A.
```

Give N_chi its natural equivariant structure inherited from the action
on A; its top generator has character 1. Then

| chi | dim Ext_B^1(N_chi,N_chi) | dim Ext_B^2(N_chi,N_chi) |
| --- | ---: | ---: |
| 1 | 1 | 2 |
| Either nontrivial cube root | 0 | 1 |

Thus the two nontrivial eigenlines give rigid nonprojective modules
over a symmetric algebra, but neither is self-orthogonal. The fixed
line x+y+z already has an invariant first extension. No computation
in higher degrees is needed to exclude these modules as Tachikawa II
or ARC counterexamples.

The invariant Ext comparison used below is proved in the
[general equivariant-lift note](2026-09-09-032402-single-equivariant-lifts-and-the-nakayama-orbit-obstruction.md).

## 1. The algebra and the first two syzygies

The algebra has homogeneous basis

```text
1;  x,y,z;  a=xy,b=yz,c=zx;  s=xyz,
```

and Hilbert series 1+3t+3t^2+t^3. Ordered squarefree monomials give
the same basis by the scalar commutation relations; triple
reorderings are consistent. The elements a,b,c cycle under g, and
g(s)=s. The functional taking s to 1 and the other basis elements
to zero is symmetric Frobenius: each complementary degree-one and
degree-two pair multiplies to s in both orders, and all other
pairings are zero. In particular A is symmetric. The functional is
g-invariant, so its coefficient-of-identity extension makes B symmetric
as well. B has dimension 24 and three simple types, since
B/rad B=C[C3].

The presentation agrees with the Liu–Schulz presentation in the checked
local source arXiv:1608.04212v2, source
`references/items/arxiv/1608.04212v2/source/arxiv-source.tex`,
lines 971–981, after replacing its parameter r by q^-1. The algebra's
basis and symmetry are also checked directly above. The quotient
and Ext calculations below are supplied here, not attributed to that
source's distinct two-letter module family.

Write J=rad A. In the cyclic degree-two basis a,b,c, multiplication
on the left by u=p x+r y+t z has matrix

```text
          x          y          z
a       -q^-1 r      p          0
b        0         -q^-1 t      r
c        t           0        -q^-1 p.
```

Its determinant is p r t (1-q^-3). For u_chi the coefficient product
is 1, so this map from A_1 to A_2 is invertible. Also

```text
u_chi a=chi s,       u_chi b=s,       u_chi c=chi^2 s.      (1)
```

Consequently

```text
u_chi A=C u_chi direct-sum A_2 direct-sum A_3,
dim(u_chi A)=5,
N_chi=C direct-sum (A_1/C u_chi),       dim N_chi=3,
N_chi J^2=0,                         N_chi u_chi=0.       (2)
```

The ordinary projective cover A->N_chi has first kernel u_chi A.
The next cover is A->u_chi A, a'|->u_chi a'. Its kernel is

```text
K0=ann_right(u_chi)
  ={alpha a+beta b+gamma c: chi alpha+beta+chi^2 gamma=0}
     direct-sum C s.                                    (3)
```

It has dimension three, two-dimensional top in degree two, and
one-dimensional socle in degree three. The right actions on degree
two are particularly simple:

```text
(alpha a+beta b+gamma c)x=beta s,
(alpha a+beta b+gamma c)y=gamma s,
(alpha a+beta b+gamma c)z=alpha s.                         (4)
```

Equivariantly, the second projective has generator of character chi,
because that generator maps to u_chi. Therefore the actual second
syzygy K=Omega^2 N_chi is K0 with its g-action multiplied by chi.
This twist is required in the degree-two Ext calculation.

## 2. The complete first-Ext representation

Since K0 is contained in J^2 and N_chi J^2=0, every m in N_chi gives
an A-linear map u_chi A->N_chi by u_chi|->m. Thus evaluation at the
generator identifies Hom_A(u_chi A,N_chi) with N_chi as vector spaces.
The restriction map from Hom_A(A,N_chi) is zero, since N_chi u_chi=0.
The cover sequence therefore gives

```text
Ext_A^1(N_chi,N_chi)=N_chi tensor chi^-1                 (5)
```

as representations of C3. Indeed conjugating a map and evaluating
at u_chi introduces the scalar chi^-1 from g^-1(u_chi).

If chi=1, then N_1 has characters 1,omega,omega^2, each once, where
omega is primitive. Equation (5) has exactly one invariant, represented
by the map u_1|->1 modulo u_1 A. This is a nonsplit extension because
all the restriction boundaries above vanish. The two moving relation-line
directions map u_1 into rad N_1 and have the nontrivial characters;
they omit this additional top-valued first extension. No assertion
that this first-order class integrates to a reduced family is needed.

If chi is nontrivial, then N_chi has top character 1 and radical
characters 1 and chi^2. Multiplying by chi^-1 in (5) gives characters

```text
chi^2, chi^2, chi.
```

There is no invariant. Since the characteristic is zero, exact
invariants identify Ext_B^1 with the invariant part of Ext_A^1.
This proves the first column of the table.

## 3. The complete second-Ext representation

All maps A->N_chi kill K0, since K0 is contained in J^2. The second
cover sequence therefore gives, equivariantly,

```text
Ext_A^2(N_chi,N_chi)=Hom_A(K,N_chi).                      (6)
```

Every such homomorphism kills soc K and maps top K into rad N_chi.
Here is a direct proof excluding additional ungraded maps. Write
ell for its possible scalar top component on top K, and v for
the image of s, which lies in rad N_chi. With xbar,ybar the independent
classes in rad N_chi, A-linearity requires

```text
ell(k) xbar=beta(k) v,       ell(k) ybar=gamma(k) v.
```

The plane in (3) contains k with beta=0 and gamma=1, because all
its defining coefficients are nonzero. The first equality then
forces ell(k)=0, and the second gives v=0. The first equality for
all k now forces ell=0. Conversely every vector-space map from
top K to rad N_chi, extended by zero on soc K, is A-linear. Hence

```text
Ext_A^2(N_chi,N_chi)=Hom_C(top K,rad N_chi).              (7)
```

Its dimension is four.

For chi=1, the top plane in (3) is the augmentation representation
omega direct-sum omega^2, as is rad N_1. There is no character twist
on K in this case. Thus (7) has two invariant dimensions.

For chi nontrivial, the map A_2->A_3 in (1) is nonzero precisely on
the character chi^2: multiplication by the chi-eigenvector u_chi
must land in the trivial socle character. Its kernel plane has
characters 1 and chi. Including the projective-generator twist,

```text
top K=chi direct-sum chi^2,
rad N_chi=1 direct-sum chi^2.
```

The common character chi^2 occurs once, so (7) has exactly one
invariant. Exactness of invariants gives Ext_B^2=C, proving the
second column of the table.

An explicit representative is available. In (3) choose

```text
f1=a+b+c,              g(f1)=f1,
fchi=a+chi^2 b+chi c,  g(fchi)=chi fchi.
```

Both belong to the kernel plane when chi is nontrivial. Denote the
chi-weight generator of the second cover by e_chi. The map

```text
e_chi fchi |-> u_(chi^2) modulo u_chi A,
e_chi f1 |-> 0,       e_chi s |-> 0                      (8)
```

is A-linear, C3-equivariant, and nonzero. The source of the first map
has actual character chi^2, as does its target. Its target lies in
the radical, so (4) and its zero value on s prove A-linearity.
Equation (6) shows it cannot be a boundary. This explicitly certifies
the surviving second extension of the rigid lift.

## 4. Nearby extension constructions

The two natural rigid lifts cannot produce a new module by extending
one another. If chi and psi are the distinct nontrivial cube roots,
the same first-cover computation gives

```text
Ext_A^1(N_chi,N_psi)
  =[N_psi/C·(u_chi modulo u_psi A)] tensor chi^-1.
```

Here N_psi has characters 1,1,chi and the removed line has
character chi. The resulting Ext representation is two copies of
chi^-1, so

```text
Ext_B^1(N_chi,N_psi)=0.
```

Together with the diagonal vanishing already proved, this shows that
every finite iterated extension of the two natural rigid lifts splits
as a direct sum of them. Repetitions therefore retain their nonzero
second self-Ext. Syzygy shifts also retain it, because B is
self-injective and syzygy is an autoequivalence of its stable category.

Another nearby construction is the C3-orbit sum of a known two-letter
Liu–Schulz module. When its three twists are pairwise nonisomorphic,
the corresponding equivariant induction has

```text
Ext_B^1(Ind M,Ind M)=direct-sum_g Ext_A^1(M,M_g).
```

The identity summand contains the original nonzero diagonal first
extension, so this construction cannot give a rigid lift either.

Character twists of the two rigid eigenline lifts can have nonzero
cross-Ext. The specific extension and Jordan family tested next are
analyzed in Sections 5–6; arbitrary cross-extensions remain outside
the statement. No Ext-finiteness claim is known here for the
three-dimensional eigenline modules or these extensions; the familiar
Ext-finite two-letter modules have a different Loewy profile.

## 5. The selected unique cross-extension is indecomposable but not rigid

Fix a primitive chi and abbreviate

```text
u=u_chi,       v=u_(chi^2),       w=u_1.
```

Let X=N_chi with its natural lift and let Y be the same underlying
module with its linearization multiplied by chi^2. Formula (5)
gives Ext_B^1(X,Y)=C: multiplying the representation
2chi^2 direct-sum chi by chi^2 leaves exactly one trivial character.
Its representative sends u to v modulo uA. The nonsplit middle
module E has generators p of character 1 and t of character chi^2,
with relations

```text
p u=t v,       t u=0,       E J^2=0.                    (9)
```

The last assertion follows already from the first two relations over
A, so is not an additional unverified quotient condition. The relation
map A^2->A^2 has columns

```text
r1=(u,-v),       r2=(0,u),
```

with generator characters chi and 1. On degree-one inputs its
degree-two output map is block triangular with invertible diagonal
blocks L_u:A_1->A_2. Hence its image contains all degree-two vectors,
and therefore all degree-three vectors. Its two independent linear
relations give E dimension six, top dimension two, and radical
dimension four. The submodule generated by t is Y, and the quotient
is X, proving that this is the stated extension.

A radical basis, with characters, is

```text
A0=pv (chi^2),   B0=pw (1),   C0=tv (chi),   D0=tw (chi^2).
```

The relation module Omega E is generated minimally by r1,r2 and the
kernel of its cover is contained in J^2 A^2. Since E J^2=0, arbitrary
images of r1,r2 in E define A-linear maps from Omega E. Equivariantly
this gives

```text
dim Hom_B(Omega E,E)=dim E_chi+dim E_1=1+2=3,
dim Hom_B(P0,E)=dim E_1+dim E_(chi^2)=2+3=5.
```

Only the two top scalar components of a map P0->E contribute to
restriction on the relations. If they are alpha,delta, the boundary is

```text
r1 |-> (alpha-delta) C0,       r2 |-> 0.
```

Its rank is one. Thus

```text
dim Ext_B^1(E,E)=2,                                      (10)
```

with representatives r2|->p and r2|->B0, zero on r1. This already
excludes the selected middle module as a self-orthogonal witness.

It is indecomposable. An equivariant endomorphism induces the two
top scalars alpha,delta, and respecting r1 requires alpha=delta.
Its three-dimensional kernel on the top consists of maps from the
top into the radical; these maps kill the radical and their products
are zero. Hence End_B(E) is local of dimension four, with scalar
quotient and square-zero radical of dimension three.

There is also a direct lower bound in degree two. The degree-two part
of K=Omega^2 E is the kernel of a surjection from the two regular
character representations in P1 A_2 onto P0 A_3, whose characters are
1 and chi^2. Thus K_2 has characters

```text
1 direct-sum chi direct-sum chi direct-sum chi^2.
```

Every map from K_2 into rad E, extended by zero on K_3, is A-linear.
The equivariant space of such maps has dimension
1*1+2*1+1*2=5. All restrictions from Hom(P1,E) vanish on K,
since K is contained in J^2 P1. Therefore

```text
dim Ext_B^2(E,E)>=5.                                     (11)
```

No assertion that this lower bound is the full second-Ext dimension
is required.

## 6. Every longer nilpotent Jordan-block version is nonrigid

The preceding selected extension belongs to an exact all-length family.
For m>=1 let E_m have top generators p_i, 0<=i<m, of characters
chi^(2i), and relations

```text
p_i u=p_(i+1) v          (0<=i<m-1),
p_(m-1) u=0.                                             (12)
```

This is the relation matrix uI-vT, where T is one nilpotent Jordan
block; its grading has degree chi^2. As before, the degree-one
relation map is triangular with invertible L_u blocks. It follows
that E_m J^2=0 and dim E_m=3m. Its top character representation is

```text
V=direct-sum_(i=0)^(m-1) chi^(2i),
```

the relation generators have representation chi V, and

```text
rad E_m=V direct-sum chi^2 V,
E_m=2V direct-sum chi^2 V
```

as character representations. The radical is the entire socle: right
multiplication by v maps the top injectively into its v-copy, so
no nonzero top vector is killed by every radical element.

Let v_0,v_1,v_2 be the multiplicities of the three characters in V,
and put

```text
s=v_0^2+v_1^2+v_2^2,
c=v_0 v_1+v_1 v_2+v_2 v_0,
t=ceil(m/3).
```

The second-syzygy kernel is contained in J^2 P1, so again arbitrary
images of the relation generators define homomorphisms into E_m.
Character inner products give

```text
dim Hom_B(Omega E_m,E_m)=3c,
dim Hom_B(P0,E_m)=2s+c.                                  (13)
```

An endomorphism sending the top into the radical is arbitrary in
the corresponding character-preserving Hom space, of dimension s+c;
these endomorphisms form a square-zero ideal. The induced map F on
the top must commute with T, because it must preserve the relation
u=vT. Conversely any character-preserving F commuting with T lifts
to an endomorphism. The centralizer of a single Jordan block is
C[T]; its degree-zero part is exactly C[T^3], of dimension t.
Consequently

```text
dim End_B(E_m)=s+c+t.                                    (14)
```

This algebra is local: its quotient by the square-zero top-to-radical
ideal is the local truncated polynomial algebra C[T^3]. Thus every
E_m is indecomposable.

Subtracting the boundary rank in the Hom exact sequence yields

```text
dim Ext_B^1(E_m,E_m)=3c-s+t.                             (15)
```

For the balanced multiplicities of the consecutive character sequence
in V, this becomes

```text
m=3r:     6r^2+r,
m=3r+1:   6r^2+5r,
m=3r+2:   6r^2+9r+2.
```

It is positive for every m>=2. For m=1 it is zero, recovering the
rigid original eigenline module, whose second self-Ext was already
shown nonzero. Thus no member of this entire Jordan-block family is
self-orthogonal. This is a statement about the specified matrices
(12), not a classification of all iterated extensions among character
twists of N_chi.

## 7. Scope

All three modules are nonprojective even before equivariantization:
over the local algebra A a projective has dimension divisible by eight,
whereas dim N_chi=3. Restriction preserves projectivity, so they stay
nonprojective over B. Their nonzero first or second extensions exclude
self-orthogonality directly.

The fixed eigenline is not rigid. Each nontrivial eigenline is an
actual rigid pilot, but (8) prevents it from being a Tachikawa II
witness. Changing a lift by a scalar character does not change
self-Ext invariants. No statement about arbitrary other linearizations
or about all higher Ext degrees is needed or made.

The proof works equally over a field containing a primitive cube root,
with characteristic different from three, whenever q is nonzero and
q^3!=1. The stated C/infinite-order scope suffices for the candidate
and avoids introducing a separate root-of-unity family.


## Canonical implications

The three natural cyclic eigenline lifts are excluded as self-orthogonal
nonprojectives. Two are rigid, but their second self-Ext is k. The
selected cross-extension is indecomposable with first self-Ext dimension
two. Every module in the specified Jordan-block family is indecomposable,
and all lengths m≥2 retain first self-Ext by the exact formula above.
These obstructions do not resolve Tachikawa II, Auslander–Reiten or
Boundedness and do not classify arbitrary equivariant modules.
