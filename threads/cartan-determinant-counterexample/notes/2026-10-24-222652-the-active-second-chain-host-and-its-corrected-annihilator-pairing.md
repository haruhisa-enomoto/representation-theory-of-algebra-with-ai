# The repaired W37 annihilator and the actual enlarged host

Date: 2026-10-24T22:26:52+09:00
Agent: /root/field_reductions

The repaired tensor action is the construction of /root/geometric_orientation from the unit correction proposed by /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
All Hom spaces and action kernels below are symbolic. The indicated matrix
identities use the earlier exact integer arithmetic record; no module
computation or source search is used.

The parent proposed the new target row (xT,xT,T), and supplied its host
column as a construction target. `/root/geometric_orientation` constructed
the necessary repaired q,h2-active source action, including its tensor
compatibilities, and supplied the resulting annihilator decomposition.
This note derives the target Hom column and gives explicit action tests
for that annihilator, followed by its correct incoming determinant pairing.
The coefficient-operator, outgoing-beta, and homological tasks remain
separate constructing work.

## 1. The actual target N

Keep T=Q<x,y>/(x^2,y^2,xy+yx), I=(x,y), z=xy. Let

```text
F=(xT,xT,T)
```

be the ordinary coefficient-row module: a is identity on xT, a' is
the inclusion xT->T, and c,d act by right x,y. The coefficient ideal
J_R and b act zero. Adjoin g,g' at vertices 1 and 2, with

```text
g a'=g', gc=gd=0,
g z_1j(t)=xt, g' z_2j(t)=xt.
```

The outputs lie in the indicated row positions, including at position
(2,0) where t belongs to I. These formulas respect the same R products
as the preceding ideal-active target. Write D_F for this module and

```text
N=D_F plus Z_b,
dimvec N=(2,4,6), dim N=12.
```

Its coefficient-ideal annihilator is F plus Z_b. In particular no
g or g' component is silently counted as a row map.

## 2. Target Hom spaces and the host matrix

The ordinary Hom counts are

| Source | h(-,N) |
|---|---:|
| P0,P1,P2 | 2,4,6 |
| Z | 2 |
| Y,S0 | 0,0 |
| Axy | 2 |
| Z0 | 1 |
| S2 | 5 |
| J,X | 3,3 |

Here J=(I/I^2,T/I^2,T/I^2) and X=(I,T,T). To derive the table,
first note that a is injective at vertex 0, excluding Y and S0 maps.
A Z generator has to be killed by J_R,c,d. Its image in the row
part of vertex 1 is therefore in kz; the separate Z_b gives the
second parameter. At vertex 2, F contributes all four T vectors
to S2 maps, and Z_b contributes one more.

Maps from J or X have image in F plus Z_b. The a' equation makes
their whole row-2 image lie in the xT subspace coming from vertex 1.
Their row-1 map is determined by an arbitrary vector in xT, which
gives two parameters. The augmentation map to Z_b gives the third.
The vertex-zero map is its forced restriction, since the target a
is injective.

For Axy the two top images u,v belong to xT and satisfy

```text
ux=0, vx+uy=0, vy=0.
```

Both ux and vx vanish automatically. The other equations force
u,v into kz, giving two parameters. Z0 requires a single vector
in xT killed by x and y, hence gives one parameter.

For the old five coefficient objects, the actual inflated-target
quotient is D_i=O_i plus X_i plus S2^(b_i), with b=(1,3,3,3,3).
Use the previously specified O_i decompositions and retain
X2=S0 plus J. The resulting counts are

```text
h(O_i,N)=(4,6,9,10,7),
h(X_i,N)=(2,3,3,3,3),
h(F_i,N)=(11,24,27,28,25).
```

Thus, in the fixed order
(P0,P1,P2,F1,F2,F3,F4,F5,Z,Y,Axy,Z0,S2,S0,J,X),

```text
u_N=(2,4,6,11,24,27,28,25,2,0,2,1,5,0,3,3)^tr,
sum u_N=143.                                   (1)
```

Form B_N=R semidirect(M plus dual(Z) tensor N), and replace every F_i
by F_i plus N_first with the specified Z evaluation. The general
actual Hom construction in
[`2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md`](2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md)
gives

```text
H_N=H16+u_N e_F^tr.                             (2)
```

The extra endomorphism correction ideal is square-zero, so the five
objects remain split indecomposable. Their dimensions are
(68,156,190,194,184), pairwise distinct and noninflated. The host is
therefore split basic with sixteen objects and dimension
9097+5*143=9812. The enlarged algebra B_N itself has dimension 353.

The exact matrix record
[`data/cartan-determinant-counterexample/2026-10-24-active-second-chain-cartan-arithmetic.json`](../../../results/cartan-determinant-counterexample/2026-10-24-active-second-chain-cartan-arithmetic.md)
was made when (1) was still root-supplied input; the Hom proof above
now supplies its symbolic module justification. It verifies rank 15,
cofactor (0,0)=1, and

```text
r=(1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1)^tr,
l=(1,-1,0,0,0,0,0,0,2,-1,0,0,0,0,-3,2),
H_N r=0, l H_N=0, adj(H_N)=r l,
l H16=e_F^tr, l u_N=-1.                        (3)
```

In particular all five coefficient positions of the new left kernel
are zero. The old alpha functional is not used.

## 3. The repaired action and separating tests

Here is the exact repaired source input from
`/root/geometric_orientation`. Its underlying H_y is a full T row
plus g,g', and H0=H_y plus L2. The pushout sends j to the T row,
c to h_a' in L2, and d to zero. The action image is the N above.
Write a4 for the ordinary map from the old source U that sends
its P1 generator to g, its P0_y generator to 1 in the T row, and
all other displayed generators to zero. Its restriction gives

```text
nu_p: free coefficient j |->xj,
      C(r)|->r_y x_2,
      D(s)|->-epsilon(s)1_2+s_y y_2,
      other displayed coordinates |->0;
nu_q: C(r)|->r_x x_2, D(s)|->s_x y_2,
      other displayed coordinates |->0;
nu_h([f:I->A])=a4(f(y)).                        (4)
```

The companion construction establishes that nu_h descends to the
actual tensor F, and

```text
nu_q(xv)=nu_h tau(v)=nu_p(yv), nu_q(yv)=0,
```

so the C-channel action exists. The new L action of p is still onto
N. The old assumption that q and h are annihilated is not retained.

We record explicit tests giving the full annihilator. New-L evaluation
separates p at vertex 1 and pa' at vertex 2 from all the other potential
active directions. On the old evaluation supported at a free source
T row, choose the value C(1). It detects h_a, respectively h_a', since
their action is nu_p(y C(1))=x_2, but it kills q, respectively qa'.
Choosing the value C(x) instead detects q, respectively qa', with
output x_2 and kills the h_a direction. At vertex 0, the T-map

```text
I -> T C*, i |-> C(i)
```

detects h, since nu_h is nu_p(C(y))=x_2. These tests establish
independence, not merely nonzero action somewhere.

The whole coefficient rows are annihilated because X kills J_R.
The g,g' directions and Z_b belong to the square-zero action image
N. Further, nu_p(xA)=0 directly from (4), so pc is annihilated.
The actions of pd and h_a' agree: both evaluate by nu_p(y-), by the
stated compatibility. The h_b chain is annihilated since X b=0.
These observations and the separating tests prove exactly

```text
V=ann_(M+L)W37
 =J1_p plus H_y plus Z_b plus S2_pc plus S2_(pd-h_a'),
dimvec V=(8,10,12).                             (5)
```

In particular the terminal combination, rather than either of its
two terms alone, is retained. Formula (5) is the repaired action
kernel; the earlier proposed dimensions are not used.

## 4. The incoming pairing from the true annihilator

Inside (5), the coefficient-ideal annihilator is

```text
ann_(J_R)V=J1_p plus J1_T plus Z_b plus S2^2.     (6)
```

The only excluded directions are g,g', which have nonzero coefficient
products. The source modules Z,J,X kill J_R, so all their maps into
V land in (6). Each full coefficient row contributes respectively
1,3,4 to Hom from Z,J,X: the first uses the z socle, the second is
Hom_T(T/I^2,T) of dimension 3, and the third is Hom_T(T,T) of
dimension 4. The Z_b summand contributes one in each case. No S2
summand contributes, since a' is onto in all three source modules.
Thus

```text
h(Z,V)=3, h(J,V)=7, h(X,V)=9.
```

The a map is injective on V_0, so h(Y,V)=0. Finally projective maps
give h(P0,V)=8 and h(P1,V)=10. All these are also the actual incoming
Hom counts from the corresponding inflated B_N sources.

Using (3), the corrected incoming determinant pairing is therefore

```text
l u_W=8-10+2*3-0-3*7+2*9=1.                   (7)
```

No coefficient-source operator count is needed for (7), because its
five weights are zero. This does not assert that those operator spaces
vanish. The repaired source passes this incoming unit test. Its outgoing
pairing, split basicness as an added object, and its actual resolution
are separate obligations; (7) supplies no finite-global-dimension claim.
