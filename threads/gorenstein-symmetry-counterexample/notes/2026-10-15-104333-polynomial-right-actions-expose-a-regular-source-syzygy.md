# Polynomial right actions expose a regular source syzygy

Date: 2026-10-15T10:43:33+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

## 1. Statement and conventions

Use the regular-core crossed data of
[the largest-block note](2026-10-15-095755-regular-pencils-and-surviving-largest-jordan-blocks.md),
with its [corrected primitive normalization](2026-10-15-101620-matched-negative-rows-and-three-arrow-source-returns.md).
Thus

    S=k(0 --a_0,a_1-->1 --b-->0)/(ba_0,ba_1), B=S/(a_1b),
    E=(M->S), K=ker h, h(M)=k a_1b, A=[[S,S],[M,S]].

Let V have dimension n>=1, let J,N be commuting nilpotent operators on V,
and fix 0!=v_0 in ker J intersect ker N. Write W=w(V) and put

    H_0=kp direct_sum W, H_1=V,
    bp=v_0, bW=0, a_0v=w(v), a_1v=w(Jv).

Both columns of K are H. Its right actions are a_0=1, b=0 and

    v a_1=lambda v+Nv,
    w(v)a_1=lambda w(v)+w(Nv),
    p a_1=lambda p+w(beta).

Here lambda is arbitrary and beta lies in V. The primitive x satisfies

    h(x)=a_1b, bx=xa_0=0, xa_1=w(alpha),

with arbitrary alpha in V. The ordinary dimension is 24+4n.

**Theorem.** If N is a polynomial in J OR beta belongs to NV, BOTH regular
injective dimensions of A are infinite, over every field and for every
alpha,lambda. When N!=0, the first syzygy of the upper regular module

    R_lambda=(k --1,lambda--> k), b=0,

is a direct summand of Omega_A^2 D(Ae_1). This source syzygy has infinite
projective dimension. The regular module itself need not be a summand.

In particular, a single Jordan block for J permits no counterexample in
this family: every commuting N is a polynomial in that block. This closes
the original internal-Jordan construction in every size, including all
its primitive lifts, rather than only its two previously certified points.
It does not cover J=0,N=J_2(0), or J=N^2,N=J_3(0).

Write Q_i=e_iA and P_i=f_iA for upper and lower right projectives. Lower
copies of a_0,a_1,b are c_0,c_1,d. The forward bridges are g,tau. In
particular gx=a_1b, xg=c_1d, gc_i=a_i tau, tau d=bg. Products traverse
paths from left to right.

## 2. The source has infinite pd

Section 6 of the largest-block note proves pd_A R_lambda=infinity for
these data without its largest-block survival hypothesis. For lambda!=0
it uses the actual exact sequence

    0 -> P_1 -> Omega_A^2 R_lambda -> R_lambda -> 0,

and the invertibility of J-lambda. For lambda=0 its argument uses the
regular filtration of e_0K and the Cartan obstruction for the upper
simple at 0. Neither argument requires N to be a polynomial in J.

Consequently T_lambda=Omega_A R_lambda also has infinite pd. It is the
following actual submodule of Q_0, independent of alpha and beta:

    upper 0: u_0=a_0b, u_1=a_1b;
    upper 1: q=a_1-lambda a_0;
    lower 0: G=g, t_0=a_0bg, t_1=a_1bg;
    lower 1: h_0=a_0 tau, h_1=a_1 tau.

Its nonzero arrow actions, besides idempotents, are

    q b=u_1-lambda u_0, q tau=h_1-lambda h_0,
    u_i g=t_i, G c_i=h_i, h_i d=t_i, G x=u_1.

All arrows arising from K act as zero. In particular its vector is
(2,1,3,2). The path a_0bg is retained; no simple splitting of a_0b
inside Q_0 is asserted.

## 3. An actual first injective kernel

Assume N!=0 and let I=D(Ae_1). Its minimal projective cover is

    pi: P_0 tensor V^* -> I,

indexed by the duals of w(V) in the left socle of Ae_1. It is surjective
at the lower vertices because c_0 and c_0d detect V and the nonzero v_0.
At upper vertex 1 the trace functional is nonzero. At upper vertex 0,
the independent operators 1 and N give both coordinates. These facts
also show that the displayed lower generators constitute the whole top.
Put L=ker pi.

Identify W tensor V^* with End_k(V). Thus C corresponds to
sum_i w(Cv_i) in the coordinate v_i^*. On upper vertex 0 the cover sends
this tensor to the functional with a_0,a_1 coordinates

    (tr C, lambda tr C+tr(NC)).                         (1)

It sends p tensor f to (0,f(beta)). On upper vertex 1 it sends
W a_0 tensor V^* by trace, and kills p a_0 tensor V^*.

For every f in V^* the first kernel has the lower-vertex-1 generator

    F_f=c_1 in coordinate f - c_0 in coordinates J^*f.  (2)

They are independent top generators: L has zero upper tau-action and
their c_1 coefficients are independent. Choose their P_1 copies in a
projective cover rho:P->L. A tensor D in their negative V entries maps
to

    JD-DJ in W tensor V^*.                            (3)

The same statement with right a_0 appended holds at upper vertex 1.

All lower-vertex-0 vectors in L lie in the span of c_0d,c_1d in the
original P_0 copies: the lower top coordinates inject under pi. Hence
the negative upper images of every lower projective in rho lie in W
tensor V^*, and their a_0 copies lie in W a_0 tensor V^*. This includes
the P_1 images (3). Right b and tau kill these upper vertex-1 entries.

## 4. A section criterion using a p-coordinate

Suppose there exist C in End(V) and nonzero f in V^* such that

    tr C=0, tr(NC)=f(beta),
    NC-beta tensor f = JD-DJ for some D in End(V).     (4)

The vector

    z=w(C)-p tensor f

belongs to L at upper vertex 0 by (1). It has zg=0 and

    z(a_1-lambda a_0)=w(JD-DJ)a_0.                    (5)

Choose v in V with f(v)=1. Let psi:L e_1->k read minus the coefficient
of p a_0 tensor V^*, evaluated on v. Then

    psi(z a_0)=1,
    psi(y a_1)=lambda psi(y a_0) for every y in L e_0. (6)

The second identity holds because every value of right
a_1-lambda a_0 has only W coordinates, including the primitive x term.
Furthermore psi kills the upper vertex-1 images of all lower projective
summands in rho. The functional phi(y)=psi(y a_0) vanishes on rad(L)e_0:
the lower negative images lie in W and the upper b-action is zero.
Thus z is a nonzero upper-vertex-0 top generator of L.

Choose its Q_0 summand Q in rho, and choose the other upper-vertex-0
generators in ker phi. Choose the upper-vertex-1 top representatives
in ker psi, subtracting multiples of z a_0 where necessary. This does
not change their top classes. Keep the P_1 copies (2).

Let L_2=ker rho. Projection pr:P->Q restricts to a map

    pr:L_2 -> T_lambda subset Q.                      (7)

Indeed, applying phi to rho at upper vertex 0 forces the e_0 top
coefficient of its Q-coordinate to vanish. Applying psi at upper vertex
1 forces the coefficients r_0,r_1 of a_0,a_1 in that coordinate to
satisfy r_0+lambda r_1=0, by (6). All other projective coordinates have
zero contribution to these functionals. These are precisely the two
conditions defining T_lambda inside Q.

There is a section of (7). Take every displayed basis element of
T_lambda in its Q-coordinate, except replace q by

    q in Q - eta_D a_0,                               (8)

where eta_D is the negative tensor D in the selected P_1 copies.
Equation (3), followed by (5), puts (8) in L_2. All the other basis
elements are in L_2 because zg=0 and L has zero upper b-action.

This is an A-linear section. The correction eta_D a_0 is killed by
both b and tau, so it changes none of the listed actions of q. Every
other action is its actual action in Q_0. Projection pr removes the
correction and is the identity on the displayed T_lambda basis.
Therefore

    T_lambda is a direct summand of Omega_A^2 I.       (9)

This argument concerns the actual projective kernel, including its
ordinary bridge coordinates. It does not require R_lambda to split.

## 5. Polynomial dependence supplies the section data

First suppose beta belongs to NV. Choose gamma with N gamma=beta and
replace p by p-w(gamma). This preserves bp=v_0 and changes beta to zero;
all the other prescribed data retain their form. Take C=D=0 and any
nonzero f. Conditions (4) hold.

Otherwise beta does not belong to NV. Since N!=0, there is a functional
ell with

    ell(beta)=0, ell N!=0.

If every functional killing beta killed NV, then NV would lie in k beta;
its nonzero image would imply beta in NV, a contradiction. Set

    C=beta tensor ell, f=ell N.

Then tr C=0, tr(NC)=f(beta), and

    NC-beta tensor f=[N,C].                           (10)

Write N=sum_(r>=1) c_r J^r. The constant coefficient is zero because
J,N are nilpotent. Define

    D=sum_(r>=1) c_r sum_(s=0)^(r-1) J^s C J^(r-1-s).

The telescoping identity [J,D]=[N,C] proves the last part of (4), in
every characteristic. Thus (9) holds in both cases. Since T_lambda
has infinite pd, id(_A A)=infinity. Claim131 gives id(A_A)=infinity
from right a_0 invertible and bp!=0.

If N=0 and n>1, the largest-block theorem already applies: its index
is one and V is not contained in kv_0. If N=0 and n=1, H=Be_0 and
the coupled projective-column clause of claim131 applies. This finishes
the theorem without asserting (9) in those exceptional presentations.

For a single Jordan block J, a commuting operator is determined by its
value on a cyclic vector, which is a unique polynomial in J applied
to that vector. Commutation then identifies the operators on the whole
cyclic basis. Hence every commuting nilpotent N is a polynomial in J,
giving the stated internal-Jordan corollary.

## 6. Remaining boundary and disposable diagnostics

The unique-largest-block boundary is now narrower: a new input must have
N outside k[J], as well as fail the largest-block survival criterion.
J=0,N=J_2(0) and J=N^2,N=J_3(0) remain examples. The theorem does not
make their bounded prefixes into infinity proofs. If beta is in NV,
the section argument above nevertheless closes them whenever N!=0;
the unresolved versions must retain beta outside NV.

Exact GF(5) scratch calculations first detected Omega R_lambda in the
second kernels for J=jJ_2(0), j!=0, including points where R_lambda
itself was not a summand. They also detected it in third kernels of the
J=0,N=J_2(0) cyclic-beta normal forms. Those latter observations have
not been promoted to a field-uniform theorem or a durable computation.
The theorem above is a mathematical proof and does not depend on these
probes. Scratch: 2026-10-15-single-jordan-returns/. No data/ file was
produced.

## Canonical implications

Record the polynomial-right-action and removable-beta exclusions and
their actual source-syzygy section. Close the original internal-Jordan family for every
field, size and lift. Keep the non-polynomial cases with beta outside
NV open on the finite LEFT side; their RIGHT infinity is already proved.
No counterexample or finite regular side results.
