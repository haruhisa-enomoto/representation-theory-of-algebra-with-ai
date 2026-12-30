# An arbitrary common domain retains the Cartan factor 444

Date: 2026-10-25T05:33:00+09:00
Agent: /root/field_reductions
Coauthor provenance: `/root` assigned the arbitrary common-domain
variation after the shared source had been split into its actual
indecomposable summands. Status: `proved/agent`; not independently
audited or owner-checked. This note develops the new domain dependence
from that constructed source, without repeating its eligibility proof.

The source input is
`2026-10-25-051328-the-shared-action-has-an-actual-eight-object-basic-cartan-obstruction.md`,
SHA256 `6ef656c6d3faa5b41559d5fac5706d0ad606254688d4a4b5c374a37828fc1df5`.
Its Sections 2--4 prove the literal ordinary splitting, categorical
radicality of the residual first quotient, and the actual right-y
kernel dimensions used here. No coefficient-module census or software
algebra calculation is needed.

## 1. The same basic source for every nonzero common D

Keep R, the ordinary modules B_b,V,A, and their maps. In particular

    B_b --q1--> R0,       ker q1=S2_s0,
    V=A+V',       T_c=A+T',       q2=id_A+q',
    V' --q'--> T',        ker q'=S2_s0.

Both q1 and q' are categorically radical. The source parameters are

    d=dim T=318351,       s=dim fT=297,
    c=dim ker R_y=446,
    c_f=dim(fT intersect ker R_y)=1.                    (1)

Let D be any nonzero finite-dimensional ordinary right R-module.
Define

    M_D=Hom_k(D,S2),       B_D=R semidirect M_D,
    E1=B_b+D,             E2'=V'+D,

with the common evaluation channel acting into the displayed s0 in
each first source. Put

    G_D=P0+P1+P2+Z+S2+A+E1+E2',
    Gamma_D=End_(B_D)(G_D).                             (2)

Full evaluation and categorical radicality give split localness of
E1 and E2' for every such D. Their ordinary dimensions differ by
3s+2, so they remain distinct. Their nonzero ideal action separates
them from the inflated summands. Thus (2) is the actual split-basic
eight-object generator for every D, with no restriction on the
decomposition or ordinary projective dimension of D.

The shared cross compatibility remains

    F=[A0,b0;0,lambda id_D],       A0(s0)=lambda s0.

There is an active monomorphism E2'->E1 and no reverse active
operator. Consequently all D dependence comes from the arbitrary
maps D into first sources or inflated targets. There is no term
involving End_R(D): full linear evaluation forces the second block
to be a single scalar.

## 2. The full arbitrary-domain border

For concise notation set

    p_D=(h(D,P0),h(D,P1),h(D,P2)),
    z_D=h(D,Z),       t_D=h(D,S2),
    u_D=h(D,B_b),     v_D=h(D,V),       a_D=h(D,A).

The old five-object block P0,P1,P2,Z,S2 and all of its outgoing
columns toward E1,E2',A are unchanged from the source note. The
reverse border is now

    E1:
      (d+2,d+1,d+1,2,0)+(p_D,z_D,t_D),

    E2':
      (d+c+1,d+c,d+c,2,1)+(p_D,z_D,t_D),

    A:
      (2d+1,2d+1,2d,2,2).

The final block in the order E1,E2',A is

    [ d+2+u_D,       d-s+1+v_D-a_D,           s+a_D       ;
      d+c+2+u_D,     d-s+c-c_f+3+v_D-a_D,     s+c_f+a_D   ;
      2d+3,          2(d-s)+4,                2s+1        ]. (3)

For example, Hom(E1,E2') is the zero-operator space
Hom_R(R0+D,V'), while Hom(E2',E1) also has the single active
operator. The equality h(D,V')=v_D-a_D follows from the literal
splitting V=A+V', not from a virtual-module convention.

These formulas give every entry of the basic matrix for arbitrary
D. In particular, varying D adds the same Hom row to both evaluator
rows before subtracting the common inflated A summand from E2.

## 3. Two residual Hom functionals

Use the source-Hom matrix

    C_R=[d+1,d,d-1; d+2,d+1,d; d+4,d+3,d+1],
    det C_R=-1.

For ordinary modules Y,U put

    q_R(Y,U)=h(Y,U)-Hom(Y,R) C_R^(-1) dimvec U,
    beta(Y)=h(Y,Z)-Hom(Y,R) C_R^(-1)(0,1,1)^tr,
    gamma(Y)=h(Y,S2)-Hom(Y,R) C_R^(-1)(0,0,1)^tr,
    F(Y)=beta(Y)+(d-1)gamma(Y).

All these quantities are integers. Define the two domain functionals

    L(D)=q_R(D,V)-2 gamma(D),
    B(D)=q_R(D,A)-s gamma(D).                           (4)

The notation B(D) in (4) denotes a scalar functional; the algebra is
always written B_D.

For the determinant calculation, retain A but replace E2' by the
aggregate E2=A+E2'. This is an integral unimodular row-and-column
change, hence does not change the determinant of the basic matrix.
Eliminate C_R and then the retained S2 entry. Since the Z row has
entry -1 at E1 and zero at E2,A, the result is the negative of the
determinant of

    [ d-2+F(D),   1+L(D),   2-s+B(D)       ;
      d-c+F(D),   1+L(D),   c_f+1-s+B(D)   ;
      2-d,       -1,        s-1            ].           (5)

Every new term in (5) is supplied by the same common domain D.
In particular, both evaluator rows have the same F(D), L(D), and
B(D) increments. The first-source Hom term h(D,B_b) does not enter
this minor because its column was removed by the Z pivot.

## 4. The fixed divisor

Subtract the first row of (5) from the second. By (1) the new row is

    (2-c,0,c_f-1)=(-444,0,0).

Expanding along that row gives the exact basic determinant

    det C(Gamma_D)
      =(2-c)[1+(s-1)L(D)+B(D)]
      =-444[1+296 L(D)+B(D)].                           (6)

Thus the dependence on the common domain does not disappear, but
it cannot remove the nonunit factor 444. In particular the unit
condition would require

    1+296 L(D)+B(D)=1/444 or -1/444,

which is impossible because the left side is an integer. Every
nonzero finite common D therefore gives a singular Cartan matrix
or a nonunimodular one. Since a finite-dimensional algebra of finite
global dimension has unimodular Cartan matrix, Gamma_D has infinite
global dimension for every D in (2).

This is an actual basic-matrix obstruction. It does not infer
singularity of an algebra from a singular idempotent quotient and
does not transfer the former independent-channel resolution.

## 5. A direct ordinary-Hom expression, and nonconstant dependence

The functional in (6) can be written without C_R^(-1). Indeed

    C_R^(-1) dimvec V=(-3,7,-3)^tr,
    C_R^(-1) dimvec A=(s-2,4-s,-2)^tr,
    C_R^(-1)(0,0,1)^tr=(-1,2,-1)^tr.

Consequently, with Phi(D)=(s-1)L(D)+B(D),

    Phi(D)
      =(s-1)h(D,V)+h(D,A)
       -(s-1)h(D,P0)-h(D,P1)+h(D,P2)
       -(3s-2)h(D,S2).                                 (7)

For the actual value s=297 this is

    Phi(D)=296 h(D,V)+h(D,A)-296 h(D,P0)-h(D,P1)
           +h(D,P2)-889 h(D,S2).

The functional is not identically zero. This can be seen using the
already constructed module V itself, rather than selecting a new
family. Its actual generator equations give

    h(V,V)=4d+8,       h(V,A)=4s+1,
    Hom(V,R)=(4d+2,4d+1,4d),       h(V,S2)=3.            (8)

Here is the parameter proof for (8). A V-endomorphism has row
parameter alpha*1+lambda*f, sends b to alpha*b+J(v) with arbitrary
v in T, and sends its three terminal heads U,C,H to the prescribed
directed parts plus independent vectors in the (d+2)-dimensional
terminal socle. The t0 and s0 images are forced to be

    alpha*t0+J_2(vx-lambda*f),
    alpha*s0+J_2(vy-lambda*fy).

This gives 2+d+3(d+2)=4d+8 parameters. For V->A, the scalar row
parameter is lambda*f, the b coefficient ranges over fT, and the
three terminal heads have arbitrary fT corrections, giving 4s+1.
For V->P0 there are two scalar maps and d+3d coefficient parameters;
for P1 only the scalar map through A remains; for P2 neither scalar
remains. Finally only the three terminal heads survive in a map
V->S2. These are all the parameters in (8).

Substituting (8) into (7) yields Phi(V)=s=297. By contrast,
Phi(J_g^n)=0 from the previously constructed row maps. Thus (6)
contains genuine domain dependence, while its divisibility conclusion
is uniform. No further choice of a common identity domain can give a
negative-unit algebra for this fixed pair of first sources.
