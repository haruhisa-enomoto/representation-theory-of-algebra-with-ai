# Endomorphism-algebra obstructions to higher Gorenstein seeds

Date: 2026-10-13T08:37:49+09:00
Agent: OpenAI coding agent; proofs by constructing subagent `/root/new_seed`
Status: proved/agent; not independently audited or owner-checked

Two endomorphism-algebra routes cannot supply the requested smaller seed.
The first allows an arbitrary selfinjective algebra but only one
nonprojective generator summand, under the field hypotheses below. The
second allows any finite number of summands in one explicit quantum
exterior syzygy orbit. Neither statement is an ARC dimension lower bound.

## 1. The degree-two test for a single added summand

Let R be finite-dimensional selfinjective, L indecomposable nonprojective,
G=R direct-sum L and E=End_R(G). Choose composition so
P_U=Hom_R(U,G) is a left projective E-module, and let S=top P_L.
For a radical left add(G)-approximation f:L -> G_1, set C_1=coker f.
The approximation argument identifies

```text
Ext_E^2(S,P_L)
  = ker[Ext_R^1(L,L) -> Ext_R^1(L,G_1)]
  = soc_(End_R(L)) Ext_R^1(L,L).
```

Here the endomorphism ring acts in the second variable. Components of f
into projective-injectives kill Ext^1. Its remaining components generate
rad End_R(L) modulo maps factoring through projectives, which also kill
Ext^1. Thus the kernel is exactly the stated socle. A nonzero finite
module over a finite-dimensional local algebra has nonzero socle, so

```text
Ext_E^2(S,P_L)=0  if and only if  Ext_R^1(L,L)=0.
```

For a full approximation chain C_0=L, C_j -> G_(j+1),
C_(j+1)=coker(C_j -> G_(j+1)), the same Yoneda calculation gives

```text
Ext_E^(j+1)(S,P_U)
  = ker[Ext_R^1(U,C_(j-1)) -> Ext_R^1(U,G_j)],     j>=1.
```

If S has no positive self-Ext, no positive term of its minimal projective
resolution contains P_L. Hence all the G_j are R-projective and the minimal
approximations are injective envelopes. Consequently C_j=Omega_R^(-j)L,
and

```text
Ext_E^(j+1)(S,P_L)=Ext_R^j(L,L),                  j>=1.
```

The same exceptionalness requires
stableHom_R(Omega_R^(-j)L,L)=0 for j>=1. In particular merely choosing
tau L not isomorphic to L does not suffice to produce a higher seed.

## 2. No Gorenstein exceptional higher seed with one added summand

Assume the ground field is algebraically closed. There is no
Iwanaga–Gorenstein E=End_R(R direct-sum L), with R and L as above, whose
marked simple S satisfies, for some n>=3,

```text
Ext_E^i(S,S)=0                    for every i>0,
Ext_E^i(S,E)=0                    for i>=0 other than n,
Ext_E^n(S,E)!=0.
```

The result also applies to rational data that remain split with L
indecomposable after extension to the algebraic closure.

First, E has exactly one indecomposable nonprojective injective, the
injective with socle S. All injectives corresponding to the R-summands
are projective-injective. The given regular-Ext support therefore implies
domdim E=n. Since E is Gorenstein, its minimal injective resolution is
finite. Its final nonzero term cannot be projective: the final surjection
would split and shorten the resolution. That term contains the unique
nonprojective injective, and so occurs in degree n. Hence idim E=n.

Apply the Iyama–Solberg minimal Auslander–Gorenstein correspondence, with
their parameter n-1. The Morita–Tachikawa generator R direct-sum L is
(n-1)-precluster tilting. In particular

```text
Ext_R^i(L,L)=0                       for 1<=i<=n-2,
tau_(n-1)L = tau Omega^(n-2)L = L.
```

The translate is nonprojective indecomposable and L is the only such
summand available. Since tau=Omega^2 nu over a selfinjective algebra,
Omega^n nu L=L.

Now L is rigid because n>=3. Over an algebraically closed field, only
finitely many rigid isomorphism classes have any fixed dimension:
Ext^1=0 makes the change-of-basis orbit open by Voigt's lemma, and distinct
open orbits are dense in distinct irreducible components of the module
variety. There are finitely many such components. After replacing R by
its basic Frobenius representative, Nakayama preserves ordinary dimension
and rigidity. Therefore nu^m L=L for some m>0. Commuting syzygy and
Nakayama gives Omega^(nm)L=L.

This contradicts exceptionalness of S. Section 1 identifies the successive
minimal approximation cokernels as Omega^(-j)L. At a period p the cokernel
is L, whose minimal left add(R direct-sum L)-approximation contains its
identity. The positive projective term P_(G_(p+1)) then contains P_L,
forcing Ext_E^(p+1)(S,S) nonzero.

The constructing agent checked the source ingredient in
[Iyama–Solberg, *Auslander–Gorenstein algebras and precluster tilting*,
arXiv:1608.04179v2](https://arxiv.org/abs/1608.04179v2),
published in *Advances in Mathematics* 326 (2018), 200–240. The local
versioned TeX is
`references/items/arxiv/1608.04179v2/source/arxiv-source.tex):
lines 911–929 define precluster tilting, 1372–1399 give the minimal
Auslander–Gorenstein definition and final-injective argument, 1423–1430
give the dominant-dimension/self-Ext relation, and 1482–1538 give the
reverse correspondence and translate closure. The single-summand
consequence above is the constructing agent's deduction, not a theorem
attributed verbatim to the source. No lead-agent re-audit is claimed.

## 3. An arbitrary finite quantum exterior syzygy orbit

Work over Q and put

```text
B = Q<x,y,z>/(x^2,y^2,z^2,yx+2xy,zx+4xz,zy+2yz),
w_j = x + 2^j y + 4^j z,
M_j = B/w_j B                         (right B-modules).
```

For every finite nonempty I subset Z, let
G_I=B direct-sum (direct sum of M_i for i in I), and E_I=End_B(G_I).
If E_I is Iwanaga–Gorenstein, no simple S_j at one of the M_j vertices
satisfies RHom_(E_I)(S_j,E_I)=D S_j concentrated in a single degree n.
This holds on either module side and requires no self-Ext hypothesis.

Write a=2^j. A basis of M_j is 1,y,z,t, where t=yz, with actions

```text
1*x = -a y-a^2 z,    1*y = y,     1*z = z,
y*x = -4a^2 t,       y*y = 0,     y*z = t,
z*x = 4a t,          z*y = -2t,   z*z = 0,
t*x = t*y = t*z = 0.
```

The quotient relations eliminate x and then give xy=2a^2 yz,
xz=-a yz and xyz=0, proving the basis and actions. Direct multiplication
gives w_j w_(j+1)=0, and both w_j B and M_(j+1) have dimension four.
Thus the cyclic map gives M_(j+1)=w_j B=Omega M_j.
The coefficient of xyz is a Frobenius functional on B, since
complementary ordered monomials pair nondegenerately. All integer indices
therefore give actual syzygies or cosyzygies.

For a map M_a -> M_b, put A=2^a and T=2^b. The image
c_0+c_1 y+c_2 z+c_3 t of the cyclic generator must satisfy

```text
c_0(A-T)=c_0(A^2-T^2)=0,
c_1(A^2-4T^2)+c_2(4T-2A)=0.
```

It follows that dim Hom_B(M_a,M_b) is three if a=b or a=b+1, and two
otherwise. The M_j are pairwise nonisomorphic and absolutely
indecomposable; their endomorphism rings have residue field Q.
The Frobenius property gives dim Hom(B,M_j)=dim Hom(M_j,B)=4.
Apply Hom(-,M_b) to the projective-cover sequence to obtain

```text
dim Ext_B^1(M_a,M_b) = 2       if b=a,
                       1       if b=a-1 or a+1,
                       0       otherwise.
```

Every radical endomorphism of M_j factors through B. Indeed apply
Hom(-,M_j) to 0 -> M_j -> B -> M_(j-1) -> 0. The image in End(M_j)
has dimension 4-2=2; its maps factor through a projective and are
noninvertible, so it is the entire two-dimensional radical. Such maps
act trivially on Ext^1 in both variables.

### The Cartan obstruction at nonisolated indices

List I increasingly, put r=|I| and let J be the r-by-r all-ones matrix.
Let N_ab=1 precisely when the integer indexing row a is one more than
the integer indexing column b. It is strictly lower bidiagonal, with
blocks corresponding to consecutive runs in I. The Cartan matrix, or
its transpose according to convention, is

```text
C = [ 8       4*1^transpose ]
    [ 4*1     2J + Id + N   ].
```

The Schur complement of 8 is Id+N. Thus det C=8 and every principal
minor deleting a nonprojective vertex is also 8. In particular
(C^(-1))_jj=1 at those vertices.

The rational K_0 matrix of derived Nakayama is C^transpose C^(-1).
The assumed own-dual pure regular-Ext identity would imply

```text
C^transpose C^(-1)e_j = (-1)^n e_j.
```

Odd n is impossible by the Cartan parity argument:
it would force (C^(-1))_jj=0.

For even n, the bottom coordinates of v=C^(-1)e_j are
u=(Id+N)^(-1)e_j. They alternate 1,-1,1,... from j to the upper endpoint
of its consecutive block. The condition becomes
(N^transpose-N)u=0. If j has a predecessor in its block, coordinate
j-1 of this vector equals one. If j starts a block of length at least
two, coordinate j equals minus one. Thus the condition fails at every
nonisolated index. Transposing C reverses the blocks and gives the same
conclusion on the other module side.

### The degree-two obstruction at isolated indices

If neither j-1 nor j+1 belongs to I, apply the radical approximation
formula with U=M_j:

```text
Ext_(E_I)^2(S_j,P_(M_j))
  = ker[Ext_B^1(M_j,M_j) -> Ext_B^1(M_j,G_1)].
```

Components into B vanish by injectivity. Components into other chosen
M_i vanish by the displayed Ext^1 calculation, since |i-j|>=2.
Components into M_j are radical endomorphisms and therefore also act
trivially. Hence this kernel has dimension two, incompatible with an
own-dual simple in any single degree, including degree two.

The dual right-approximation argument works on the opposite side:
the Hom Cartan matrix is transposed, the Ext^1 dimensions are unchanged,
and the radical endomorphisms act trivially in either variable because
they factor through a projective-injective. This finishes the assertion
for every finite I, without extrapolating from a finite orbit census.

## Canonical implications

A higher exceptional Gorenstein seed cannot come from a selfinjective
generator with just one added nonprojective summand under Section 2's
field assumptions. Adding any finite selection from the explicit
three-variable orbit in Section 3 does not evade the obstruction to a
pure own-dual seed. Other multi-summand generators and other seed
constructions remain outside these results. No smaller ARC algebra is
produced.
