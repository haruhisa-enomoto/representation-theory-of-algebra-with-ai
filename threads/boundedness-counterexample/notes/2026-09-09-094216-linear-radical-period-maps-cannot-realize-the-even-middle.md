# Linear radical coefficients times period operators cannot realize the even middle

Date: 2026-09-09T09:42:16+09:00
Agent: /root/boundedness_construction and /root; independently audited by /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit where stated
Status: proved/agent, using the checked cohomology-operator construction below
Scope: every field. The uncorrected family is excluded for m>=5; the
family with the additional scalar quadratic operators is excluded for
m>=6. Arbitrary maps from the even-syzygy middle remain unresolved.

## 1. Why the odd-syzygy obstruction does not automatically extend

Use B=k[x,y]/(xy,x^p-y^q), p=m-2, q=p+1, D=p+q, A=B^(tensor m),
Y=B/(x-y), U_i=B_i tensor Y_else and E_i=rad U_i. Put

    M=P direct-sum direct-sum_i Omega_A^2 E_i,
    P projective.

Let C_i=(B/xB)_i tensor (B/yB)_else. The assertion below is that no
common-arrow diagram

    B_i:M->L, B_-i:M^(m-1)->L,
    ker B_-i=C_i, coker B_-i=E_i, pi_i B_i=f_i

can have the stated f_i. No epimorphism assumption on f_i, prescribed
frame, or condition on the total-B cokernel is imposed. The necessary
identity from the canonical notes
[proof note](2026-09-09-063852-ext-growth-excludes-projective-and-radical-middles.md)
and [proof note](2026-09-09-084921-a-three-dimensional-probe-bounds-all-odd-syzygy-middles.md)
is as follows. If Ext_A^n(C_i,T)=0 for all i and n>0, write

    e_i(n)=dim Ext_A^n(E_i,T), h_i(n)=rank Ext_A^n(f_i,T).

Then h_i(n-1)+h_i(n)-e_i(n) is independent of i for every n>=3.
Every T=U_l has the required perpendicularity.

At the j-th tensor factor, the stable restriction of M has m
exceptional syzygies of k and copies of Y. The previous odd middle
instead had copies of Omega Y. On the probe N=B/(x-y^2), every
Omega Y->Y induced zero positive Ext, but a map Y->Y acts through
its scalar residue on the one-dimensional Ext_B^n(Y,N).

For arbitrary maps from the new middle, the large regular block
therefore has a possibly nonzero scalar matrix S_ij, of degree-
independent rank s_ij. The former argument yields only

    s_ij <= rank Ext_A^n(f_i,T_j) <= s_ij+m+1,
    T_j=N_j tensor B_else,

when i!=j. This does not exclude ranks near half the regular
dimension. The explicit degree-two maps below demonstrate the
resulting escape from that particular probe.

## 2. Checked source for the natural operators

David Eisenbud, "Homological algebra on a complete intersection,
with an application to group representations," Transactions of the
American Mathematical Society 260 (1980), 35-64,
doi:10.1090/S0002-9947-1980-0570778-7.

The source is the owner's Benson PDF at
`[local literature archive: e/eisenbud/homological-algebra-on-a-complete-intersection-with-an-application-to-group-representations.pdf]`.
The construction is Section1, printed pp39-40; Proposition1.3 and
Corollaries1.4-1.5 on printed pp40-41 prove homotopy naturality,
well-defined cohomology actions, and commutation. These statements
were visually checked against PDF pages6-7, not inferred from OCR.
The reusable extraction is
`references/derived/text/eisenbud-1980-cohomology-operators-section-one.ocr.txt`.

Specifically, lift a free resolution over a quotient by a regular
sequence to the ambient ring, express the square of its lifted
differential in the regular-sequence generators, and reduce the
coefficient maps. They are natural degree-minus-two chain maps,
unique up to homotopy. We use their degree-two Ext classes and
naturality, not any finite-generation or eventual-periodicity theorem.

In the complete-intersection presentation of A, let chi_s denote
the operator associated with x_s^p-y_s^q and psi_s the operator
associated with x_s y_s. The ambient ring can be localized at its
variable maximal ideal; the quotient A and its finite modules are
unchanged. This is a regular-sequence presentation over every field.
Evaluation gives chi_s(X),psi_s(X) in Ext_A^2(X,X). These classes
have actual representatives Omega_A^2 X->X.

## 3. The full linear-radical-period family

For each i choose arbitrary scalar linear forms L_(i,s) in the chi_t
with t!=i, and put

    delta_i=sum_(s!=i) y_s L_(i,s).                    (G)

The theorem excludes every such family over every field. For an
illustrative special member, choose distinct a_i,b_i different from i:

    delta_i = y_(a_i) sum_(s!=i,a_i) chi_s
                 + y_(b_i) chi_(a_i).                  (1)

Take f_i:Omega_A^2 E_i->E_i representing (G) on E_i, extended by
zero on the other summands of M. No epimorphism or kernel-frame
claim is made for these representatives. Their Ext-image ranks
are independent of the chosen representative.

We also consider, for m>=6, the corrected family

    f_i represented by delta_i(E_i)+sum_s d_(i,s)psi_s(E_i),
       d_(i,s) arbitrary scalars.                       (2)

## 4. The three-dimensional probes all pass

For N=B/(x-y^2), lift its periodic pair u=x-y^2 and
v=x^(p-1)+y^(q-2) to the polynomial ring. Their product is

    uv=(x^p-y^q)+xy*(y^(q-3)-x^(p-2)y).

Thus on T_j=N_j tensor B_else, chi_j is the period-two isomorphism
and all other chi_s act as zero. Naturality allows the action on
Ext_A^*(E_i,T_j) to be computed from this target resolution.

If i=j, (1) consequently acts as zero. If i!=j, it acts as a
period-two isomorphism followed by multiplication by y_t for one
index t different from both i and j: t=a_i unless j=a_i, in which
case t=b_i.

Put c=D*2^(m-2). The stable restriction at j gives

    Res_j E_i=k direct-sum Y tensor rad W, i!=j,
    W=Y_t tensor V, dim W=c, dim V=c/2.

Here the k summand is the socle of Y_j with coefficient1 in W.
Multiplication by y_t on the regular coefficient rad W has image
y_t rad W=y_t tensor rad V, of dimension c/2-1. On the exceptional
k summand, it maps into the socle of the regular Y copy with
coefficient y_t. The induced map Ext_B^n(Y,N)->Ext_B^n(k,N) is
zero in even degrees and an isomorphism in odd degrees, by the
source sequence 0->k->Y->k->0 and the previously checked N action.
Its additional row is independent: y_t is not in y_t rad W.

Therefore the exact ranks for (1) are

    h_i,j(n)=c/2-1 if n is even,
    h_i,j(n)=c/2   if n is odd, i!=j,
    h_j,j(n)=0,

for every n>=1. The source Ext dimensions are c across colours
and1 for colour j. Every adjacent-rank defect is therefore -1,
and all common omitted-map identities against T_j hold.

This compatibility does not imply a common-arrow realization.

## 5. Exact self-rank calculation against U_i

Put

    c_0=D*2^(m-1), q_0=c_0/4,
    b_n=binom(n+m-2,m-2),
    a_n=binom(n+m-3,m-3),
    d_n=binom(n+m-4,m-4),

with negative-index terms interpreted as zero. The exact source-
augmentation result identifies

    Ext_A^n(E_i,U_i)=(U_i/soc U_i) tensor F^n,
    dim F^n=b_n.

This is the exact natural identification of the canonical note
[proof note](2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md).
As a graded vector space, F is free over the polynomial variables
t_s of degree2, s!=i, with the usual parity basis. The operator
chi_s acts by t_s. First consider a row with two nonzero coefficient
forms, delta=epsilon_a L+epsilon_b t, where L,t are linearly independent.
They become independent polynomial variables after a linear change of
coordinates. This includes (1), with t=t_(a_i) and
L=sum_(s!=i,a_i)t_s.

The coefficient algebra U_i is free of rank q_0 over
k[epsilon_a,epsilon_b]/(epsilon_a^2,epsilon_b^2), where the two
epsilon variables are y_(a_i),y_(b_i). On one four-dimensional
coefficient block, multiplication by epsilon_a L+epsilon_b t has
an injective column (L,t), contributing b_n, and a bottom-row
ideal (L,t), contributing 2b_n-b_(n-2). Hence its rank before
the socle quotient is 3b_n-b_(n-2).

The intersection with the socle coefficient is exactly the same
ideal-image contribution 2b_n-b_(n-2). Quotienting by the single
socle of U_i gives

    h_self(n)=(3q_0-2)b_n+(1-q_0)b_(n-2).               (3)

This is an exact graded-vector-space calculation over every field;
no generic-rank or characteristic-zero assertion is involved.

Since e_self(n)=(c_0-1)b_n, its adjacent-rank defect is exactly

    D_self(n)=-b_n+(2q_0-3)a_n
                 -(q_0-1)(3d_n+d_(n-1)).               (4)

## 6. The cross-colour bound contradicts (4)

Fix l!=i. The source-LES filtration of Ext_A^n(E_i,U_l) has quotient
K_(n+1) inside Ext_A^(n+1)(k,U_l), and image part of dimension

    dim A_n=(2^m-1)a_n.

Every coefficient in (G) is radical. Radical multiplication kills
Ext_A^*(k,U_l), by naturality from its action on the first argument k.
Thus (G) acts as zero on K, and its image lies in A_(n+2). Put
C=2^m-1. We obtain

    h_cross(n)<=C a_(n+2),
    D_cross(n)<=-b_n+C(a_(n+1)+a_(n+2)-a_n).             (5)

The exact cross Ext dimension is b_n+C a_n, so there is also the
universal lower bound D_cross(n)>=-b_n-C a_n. These bounds apply
to every other row, even when its coefficient forms have different rank.

The difference between (4) and the upper bound (5) is a polynomial
in n with leading a_n coefficient

    (2q_0-3)-C=(2m-7)*2^(m-2)-2 >0.

All remaining terms have lower degree, since d_n has degree m-4.
Therefore D_self(n)>D_cross(n) for all sufficiently large n. This
contradicts the exact omitted-map identity, which requires all
defects to agree for every n>=3. Thus any family (G) is
excluded for every m>=5 and every field whenever any row has exactly
two nonzero, linearly independent coefficient forms.

An explicit sufficient bound, if desired, is obtained by putting
r=m-3 and Delta=(2m-7)*2^(m-2)-2. It is enough that n>=r and
n+1>r*(4(q_0-1)+6C)/Delta. This uses
d_n/a_n<=r/(n+1) and d_(n+2)/a_n<=2r/(n+1).
No finite computation is needed for the polynomial contradiction.

### 6.1. Rank zero and rank one on at most two coefficient variables

Write delta=epsilon_a L+epsilon_b M, allowing zero forms. If rank(L,M)=0,
then h_self=0 and D_self=-(c_0-1)b_n<-b_n-C a_n. If rank(L,M)=1,
write delta=uL' with L' nonzero and u=lambda epsilon_a+mu epsilon_b
nonzero. Multiplication by u has rank2 on the four-dimensional square-zero
coefficient block over every field, including characteristic2. Its image
contains epsilon_a epsilon_b. The full U_i rank is c_0/2, and its image
contains the global socle. The quotient coefficient rank is c_0/2-1.
Since L' acts injectively on F,

    h_self(n)=(c_0/2-1)b_n,
    D_self(n)=-b_n-(c_0/2-1)a_n.

As c_0/2-1>C for m>=5, this is strictly below every cross lower bound.
Together with the rank-two calculation, this closes all rows with at
most two nonzero coefficient forms.

### 6.2. Arbitrarily many variables outside characteristic2

Suppose char k!=2 and a row has at least three nonzero coefficient forms.
Pass to the fraction field of the period-polynomial ring. After scaling
the first three variables, their coefficient multiplication is

    u_3=epsilon_1+epsilon_2+epsilon_3.

On their eight-dimensional square-zero commutative coefficient algebra,
u_3 has ranks1,3,1 between successive coefficient degrees. The middle
determinant is plus or minus2. Hence

    dim ker u_3=3, dim ker u_3^2=6,
    dim ker u_3^j<=8<=3j for j>=3.

For each Jordan block J_j of the nilpotent multiplication from the
remaining variables, successive block equations give

    dim ker(u_3 tensor1+1 tensor J_j)=dim ker u_3^j<=3j.

Thus the full generic multiplication rank on U_i is at least 5c_0/8.
Its quotient by the global socle loses at most one generic rank. Put
Q=m-1. Graded rank and Hilbert polynomials of the image give

    h_self(n)>=(5c_0/8-1)b_n+O(n^(Q-2)),
    D_self(n)>=(c_0/4-1)b_n+O(n^(Q-2)).                (6)

The error notation means a term bounded in absolute value by a constant
times n^(Q-2). F is the finite free parity sum over the Q degree-two
variables: its numerator (1+z)^Q cancels the possible alternating leading
term. Equivalently, apply graded rank to each parity summand separately;
torsion terms have strictly smaller degree. Since c_0/4-1>-1, (6)
eventually exceeds (5). No characteristic-zero assumption is used.

### 6.3. Arbitrarily many variables in characteristic2

In characteristic2, any invertible linear change of the epsilon variables
preserves their commutative square-zero algebra and its socle. Together
with a linear change of the period variables, this reduces (G) to

    delta=sum_(s=1)^r epsilon_s t_s,

where r is the rank of the matrix of coefficient forms. The cases r=0,1
are already covered. For r>=2 this is the Koszul wedge differential;
the t variables have degree2 and the coefficient variables degree0.
Its homology has Hilbert series

    H(z)=(c_0/2^r)(1-z^2)^r F(z), F(z)=(1-z)^(-Q).

If R(z) is the image rank series indexed by source degree, delta^2=0
gives c_0 F(z)=(1+z^2)R(z)+H(z), and therefore

    R(z)=c_0[1-(1-z^2)^r/2^r]F(z)/(1+z^2).

Its intersection with the global socle is exactly the ideal
(t_1,...,t_r) in target degree n+2, with source-indexed series

    I(z)=z^(-2)[1-(1-z^2)^r]F(z).

There are no negative powers in I. The numerator of R is divisible by
1+z^2 as a rational dimension polynomial, so no extra periodic pole is
present. Division by 2^r is rational arithmetic on dimensions, not
division in the field k. Subtracting I and expanding at z=1 gives

    h_self(n)=(c_0/2-1)b_n+(c_0/2-2)a_n+O(n^(Q-3)),
    D_self(n)=-b_n+(c_0/2-3)a_n+O(n^(Q-3)).            (7)

The first two numerator coefficients, in powers of 1-z, are c_0/2-1
and c_0/2-2; the rank-r correction begins at order r>=2. As
c_0/2-3>C, (7) eventually exceeds (5). This completes the proof of
(G) in characteristic2 and hence over every field. Every comparison
is row-wise, so the other rows may have different ranks and supports.

## 7. Stable residues and the quadratic-operator correction

The uncorrected maps (G) have an independent obstruction: they
annihilate every stable C_j->E_i residue. The rank-one resolutions
of B/xB and B/yB alternate x,y, and their lifted squares involve
only xy. Thus every chi_s(C_j) is zero. By naturality, composing
any stable map C_j->Omega^2 E_i with (G) gives zero. In particular
the raw family cannot supply the required stable transgression
directions, despite Section4's numerical compatibility.

The operators psi_s can have nonzero action on C_j, so adding them
is a meaningful attempted repair. For m>=6 it does not change the
obstruction. The Y periodic pair has lifted product

    (x-y)(x^(p-1)+y^(q-1))
      =(x^p-y^q)+xy*(y^(q-2)-x^(p-2)).

For p>=4 the last coefficient vanishes in Y. Hence
psi_s(U_l)=0 in Ext_A^2(U_l,U_l) for every s,l; the free factor
also contributes zero. Naturality proves that every psi_s acts
as zero on ALL Ext_A^*(E_i,U_l). Therefore every self-rank formula and
cross bound above is unchanged by every correction (2), including the
general form (G), and the same contradictions exclude them.

On the N_j targets, psi_j is the period operator times
y^(q-3)-x^(p-2)y. This radical element kills the positive Ext of
the k, Omega k and Y pieces in the restriction of E_i. Other
factor operators vanish. Thus the corrected special member (1) still
passes the Section4 tests; this compatibility is not asserted for every
choice in the full class (G).
This makes the original U_l contradiction necessary even after
that residue-oriented correction is allowed.

No corresponding claim for arbitrary psi corrections at p=3 is
made here; its Y coefficient need not vanish.

## 8. Exact remaining problem and source artifacts

The theorem covers all scalar-linear combinations of high-relation period
operators with coefficients in the span of the other Y variables, together
with the specified scalar quadratic-operator corrections. Arbitrary module
coefficients, arbitrary degree-two self-extensions, cross-colour components
of the f_i, and general even-syzygy middles remain outside the proof.

The source preparation produced two OCR derivatives under
`references/derived/text/` with prefixes
`eisenbud-1980-homological-algebra-complete-intersection` and
`eisenbud-1980-cohomology-operators-section-one`, plus the corresponding
OCR PDFs and rendered original PDF pages6-7. The reference metadata
catalog was refreshed. Source originals were unchanged.

The all-field linear-coefficient proof was checked by /root. The stronger
characteristic-two theorem in the linked companion note subsumes this
part of the scope. No algebra computation or data output was used.
