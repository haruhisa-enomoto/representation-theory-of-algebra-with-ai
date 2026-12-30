# The second bimodule syzygy is separated from both exceptional hearts

Date: 2026-10-10T07:48:07+09:00
Agent: /root/adjoint_construction; recorded by /root.
Status: `proved/agent`; not independently audited or owner-checked.
No new module computation, bimodule matrix allocation or linearity assumption.

Continue with the rational A25 and its actual bimodule cover

    P0=(Ae1⊗e3A)^13 → DA,
    N1=ker(P0→DA),
    Q→N1 the minimal bimodule projective cover,
    N2=ker(Q→N1)=Omega²_(A^e)(DA).                        (1)

Then U2=l(N2⊗_A^L−)j and its actual right adjoint
U2^R=r RHom_A(N2,−)j are both conservative. Their ordinary shortcut
therefore has two infinite regular injective dimensions. The proof keeps
every unknown summand of Q and uses only two compulsory top components.

## 1. Ordinary hearts and conventions

The source, conventions and inherited rational evidence are those in the
companion note [first-dual-syzygy-has-two-conservative-phantom-returns](2026-10-10-074807-first-dual-syzygy-has-two-conservative-phantom-returns.md).
In particular B=thick(E,F,G), P=B^perp, and l⊣j⊣r. Their projection
kernels are ker l=B and ker r=S B. The ordinary cohomology descriptions are

    B: add(E,F,G),             S B: add(M_E,M_F,M_G),
    dim E=(3,2,1), F=(1,1,1), G=(1,2,4),
    dim M_E=(119,50,12), M_F=(28,12,3), M_G=(6,3,1).        (2)

These are canonical claim69 and the existing certificate
`results/gorenstein-symmetry-counterexample/liu-shen-higher-serre.md`.
No numerical condition is substituted for these actual cohomology statements.

The projective and injective dimension columns are

    P1=(1,4,13), P2=(0,1,5), P3=(0,0,1),
    I1=(1,0,0), I2=(4,1,0), I3=(13,5,1).

Write C for the Cartan matrix with columns P1,P2,P3. On ordinary dimension
vectors the Serre and inverse-Serre actions are

             [ 76 -61 13 ]                  [ 1  -4  7 ]
    S_*    = [ 31 -24  5 ],     S_*^-1    = [ 4 -15 23 ]. (3)
             [  7  -5  1 ]                  [13 -47 67 ]

Indeed S_*=C^t C^-1 and S_*^-1=C(C^t)^-1, since S sends Pi to Ii.

## 2. Two compulsory first-cover summands

Apply the exact component functors e_i(−)e_j to the fixed short exact
sequence 0→N1→P0→DA→0. The (1,3) component of its last map is the
isomorphism taking the thirteen free generators to the dual maximal-path
basis. Hence

    e1 N1 e3=0.

At the two adjacent components, exactness gives

    dim e2 N1 e3=13·dim(e2Ae1)−dim(e2DAe3)=52−5=47,
    dim e1 N1 e2=13·dim(e3Ae2)−dim(e1DAe2)=65−4=61.       (4)

Their entire spaces survive in the bimodule top. At (2,3), a contribution
to rad(A)N1+N1 rad(A) could only come from the zero component (1,3);
there is no higher right vertex. At (1,2), it could likewise only come
from (1,3), and there is no lower left vertex. This uses the directed
quiver1→2→3 and its paper-left multiplication. Thus Q actually contains

    Q0=(Ae2⊗e3A)^47 ⊕ (Ae1⊗e2A)^61.                    (5)

We do NOT assert that Q0 generates N1 or that its presentation is linear.
Write the unknown remaining projective bimodule summand as

    Q=Q0⊕Qextra,
    Qextra=direct sum of Ae_i⊗e_jA with nonnegative multiplicities. (6)

Possible degree2 generators and all other top components are retained in(6).

## 3. Exact tensor and a positive dimension functional

Because gl.dim A=2, N2 is projective as a right A-module and as a left
A-module: restriction of(1) to either side is a projective resolution
through the second syzygy. Consequently N2⊗_A− and Hom_A(N2,−) are exact
on ordinary modules. Their derived functors act on ordinary cohomology
term by term. Separate projectivity does not assert projective-valuedness.

The tensor class relation is

    [N2⊗^L−]=[Q⊗−]−[P0⊗−]+S_*.

Retaining just Q0 gives the following three columns on the ordinary simples:

    T0 = [ 76   0   0 ]
         [ 31 220   0 ].                                 (7)
         [  7 788  67 ]

For example its second column is 61P1+(-61,-24,-5), and its third is
47P2−13P1+(13,5,1). Every extra summand Ae_i⊗e_jA contributes the
nonnegative projective column Pi at input j.

Use the integer functional

    lambda(x)=3x1−7x2+2x3.

Its values are

    lambda(P1,P2,P3)=(1,3,2),
    lambda(T0 columns)=(25,36,134),
    lambda(E,F,G)=(-3,-2,-3).                             (8)

Therefore for every nonzero ordinary module M, exactness and(6)–(8) give

    lambda(dim(N2⊗_A M))
       ≥25 dim M1+36 dim M2+134 dim M3 >0.                (9)

In particular N2⊗M is nonzero and cannot belong to add(E,F,G).

If U2 X=0, then N2⊗^L jX lies in B. For every h its cohomology is
N2⊗H^h(jX), by exactness. Any nonzero H^h(jX) contradicts(2),(9).
Hence X=0 and U2 is conservative. This uses the actual ordinary heart;
zero total K0 classes of phantom objects pose no problem.

## 4. Exact Hom and the second separating functional

The actual right-adjoint class relation is

    [Hom_A(N2,−)]=[Hom_A(Q,−)]−[Hom_A(P0,−)]+S_*^-1.

For Ae_i⊗e_jA, the right adjoint is Ij⊗e_i(−), so each extra summand
contributes a nonnegative injective column Ij at input i. The mandatory
part from Q0 gives

    R0 = [ 76 607  7 ]
         [  0 220 23 ].                                 (10)
         [  0   0 67 ]

Its first column is 61I2−13I3+(1,4,13), and its second is
47I3+(-4,-15,-47). Define

    mu(x)=3x1−8x2+3x3.

Then

    mu(I1,I2,I3)=(3,4,2),
    mu(R0 columns)=(228,61,38),
    mu(M_E,M_F,M_G)=(-7,-3,-3).                           (11)

Thus for every nonzero ordinary M,

    mu(dim Hom_A(N2,M))
       ≥228 dim M1+61 dim M2+38 dim M3 >0.                (12)

If U2^R X=0, RHom_A(N2,jX) belongs to S B. Its cohomology is exactly
Hom_A(N2,H^h(jX)), since N2 is left-projective. Equations(2),(12) force
all H^h(jX) to be zero. This proves the actual right adjoint conservative.

## 5. Complete seed consequence and the useful construction boundary

For the shortcut set F=D N2. Both complete ordered evaluation cones and
the whole forward seed remain those of canonical claim67. The fixed
nonzero reverse category r S^-1 B survives every power of U2^R, so the
left regular dimension is infinite. Both mortal kernel filtrations are
already zero, and the established whole-mirror bounded transfer forces
the right regular dimension infinite too. No forward seed is silently
discarded and no opposite-family identification is assumed.

The dimension of N2 and its complete bimodule cover were not computed.
The argument deliberately avoids that allocation: unknown projective
generators can only strengthen the two strict inequalities. The useful
boundary is that even an ordinary exact tensor with nontrivial diagonal
coupling can remain conservative after phantom projection, because its
positive ordinary image cone is separated from the exceptional heart.

## Canonical implications

Claim68 also excludes the second dual bimodule syzygy. Its full cover and dimension remain uncomputed; neither is needed for the two positive-heart inequalities. General ordinary coefficients with nonzero diagonal coupling remain open.
