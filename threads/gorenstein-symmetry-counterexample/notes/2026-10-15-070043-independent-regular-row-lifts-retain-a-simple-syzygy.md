# Independent regular-row lifts retain a simple syzygy

Correction (2026-10-15T08:18:11+09:00): [DB handedness and replacement arguments](2026-10-15-081811-correct-dual-dimension-vectors-and-retain-column-exclusions.md) correct the dual dimension vectors used below. The historical argument is retained here.

Date: 2026-10-15T07:00:43+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: the regular-row construction of claim123 with one regular
Kronecker parameter and reverse-only extra coefficients. No GSC
counterexample or qualifying finite regular side is obtained.

The [previous kernel-quotient theorem](2026-10-15-062537-regular-row-kernel-quotients-and-the-singular-lift-obstruction.md)
closed the regular-plus-simple coefficient. Allowing n and Φn to be
independent is a genuine change: the annihilated lower-cycle line used
there disappears. Nevertheless an actual quotient by a perfect source
and a subsequent projective-cover projection exclude the class below.
Removing the regular summand from the coefficient does not rescue it.

All inherited results retain their constructing-agent provenance. This
is a continuation of their constructions, not an independent audit.

## 1. Statement and actual data

Use right modules and traversal-order path products over any field k.
Let

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    B=S/(a_1b).

As in claim123, take a finite right B-module N, Φ∈End_B(N), and
K=w(N)⊕v(N), with left actions

    a_0v(z)=w(z),       a_1v(z)=w(Φz),       bw(z)=0.

For u_i∈Ne_1 and n∈(soc N)e_0 with Φn=u_1b, adjoin x in corner
(0,0), with

    h(x)=a_1b,       h(K)=0,       xa_i=w(u_i),       bx=v(n).

Let E=(M→S), M=K⊕kx, and A=[[S,S],[M,S]] with the actual pairings.
Write Q_i=e_iA and P_i=f_iA for upper and lower right projectives;
c_0,c_1,d copy the lower S-arrows and g,τ are the forward bridges.
A bar denotes upper inflation through A→B.

Assume that for some μ∈k and integer t≥0,

    N=R_μ^t⊕N_0,       N_0a_0=N_0a_1=0,
    μ≠0,               μ-Φ is invertible,
    Φ(Ne_1)=0,         Φn=u_1b≠0.                         (1)

Here R_μ has dimension (1,1), a_0=1,a_1=μ,b=0. The decomposition
in (1) is only a decomposition as RIGHT B-modules: Φ may couple its
summands. It need not preserve them. When t=0 the perfect R_μ is an
auxiliary module, not a summand of the coefficient.

Then

    id(_A A)=id(A_A)=∞.                                   (2)

Every compatible primitive lift u_i,n satisfying (1) is included. The
ordinary dimension is 22+2 dim N. These are finite crossed data, not
cohomology profiles or independently prescribed source matrices.

## 2. Perfect regular sources and two infinite upper simples

The [actual source resolution](2026-10-15-055124-single-path-regular-rows-and-recurring-source-summands.md)
gives pd_A bar R_μ=2 under (1):

    0→P_1 --(τ,μc_0-c_1)--> Q_1⊕P_0
          --(a_1-μa_0,g)--> Q_0→bar R_μ→0.                (3)

The preceding kernel-quotient theorem proves pd S_0=pd F_0=∞ for all
regular-row data, where S_0,F_0 are the two vertex-0 simples. The actual
upper sequence

    0→S_1→bar R_μ→S_0→0

and (3) also give

    pd S_1=pd(rad Q_1)=∞.                                 (4)

No assertion that infinite simple pd alone decides regular finiteness
is being made. The next two sections place this obstruction in an
actual right injective resolution.

## 3. The quotient of an injective by its perfect regular submodule

Put I_1=D(Ae_1). Its upper spaces are D(Se_1), with bases a_0^*,a_1^*
at 0 and e_1^* at 1. It contains the actual upper submodule bar R_μ
spanned by

    a_0^*+μa_1^*,       e_1^*.

Its forward bridges are zero since h(K)=0. Every K-action from the
lower part of I_1 lands in this submodule: on R_μ^t, the two right
arrow matrices have ratio μ, and on N_0 both arrows are zero. Negative
vectors in right corner 1 have image proportional to e_1^*.

Let s=dim Ne_1. In the quotient I_1/bar R_μ the upper part is S_0.
Its two lower spaces are D(Ne_1), with c_0 the identity and c_1=d=0;
the c_1 statement uses Φ(Ne_1)=0. All K-actions vanish. The only
possibly nonzero remaining reverse action is x, given by evaluation on

    u_1-μu_0∈Ne_1.                                       (5)

Let L_low have dimension (0,0,1,1), with c_0=1 and all other radical
actions zero. Let T have dimension (1,0,1,1), with c_0=x=1 and all
other radical actions zero. These are actual right A-modules. Constant
changes of basis in the two identified lower spaces give

    I_1/bar R_μ ≅ S_0⊕L_low^s       if (5) is zero,
    I_1/bar R_μ ≅ T⊕L_low^(s-1)    otherwise.             (6)

Here s≥1 because u_1b≠0. Thus finite pd of I_1 would imply finite pd
of S_0 in the first case, or of T in the second, since its submodule
bar R_μ is perfect.

## 4. The actual syzygy of T detects rad Q_1

The cover P_0→T kills the entire negative row w(N), the lower arrow
c_1, and the two lower cycles c_0d,c_1d. These are all of its kernel.
Write C_i=c_id and y=c_1. Its relevant actions are

    y d=C_1,       C_0x=w(n),       C_1x=w(Φn),
    y v(z)=w(Φz).                                        (7)

The upper w(N) retains the actual right B-action. All other actions
are those inherited from the displayed projective cover.

B-linearity and Φ(Ne_1)=0 show that Φ(Ne_0) lies in the common kernel
of a_0,a_1, hence in N_0e_0. Also n,Φn belong to N_0e_0. Therefore
none of the incoming actions (7) hits the R_μ^t part, and

    ΩT≅bar R_μ^t⊕J,                                     (8)

where J has upper part N_0 and lower generators C_0,C_1,y, with (7).
This is an actual splitting, not merely equality modulo perfect objects.

Project u_1 to q∈N_0e_1. Then

    qb=Φn≠0.

Every vector of N_0e_1 is an upper-vertex-1 top vector of J: the upper
a_i-actions are zero and yv(Ne_1)=0. Choose q as a basis vector there.
A minimal projective cover of J consequently contains a Q_1 summand
whose generator maps to q, and a P_1 summand whose generator maps to y.
It may contain additional projectives; their presence does not change
the following projection.

In its kernel there is a section of rad Q_1 given on generators by

    b   ↦ (b,-v(n)),
    τ   ↦ (τ,0),
    bg  ↦ (bg,0),                                        (9)

in those Q_1,P_1 coordinates, with every other coordinate zero. The
first vector is in the kernel because qb=Φn=yv(n). The other two are
in the kernel because qτ=0. The section is A-linear: na_i=0,
v(n)g=0, and the relation bg=τd is preserved. Products of τ with K
vanish on both sides, and bgx=ba_1b=0.

Projection of the WHOLE cover kernel onto its selected Q_1 coordinate
lands in rad Q_1, since that generator maps to an independent top vector
q. It is an A-linear retraction of (9). Thus

    rad Q_1 is a direct summand of ΩJ.                    (10)

Equations (4), (8) and (10) prove pd T=∞. Now (6) proves pd I_1=∞
in either case, hence

    id(_A A)=∞.                                          (11)

The point of (9) is that the active reverse lift is retained: the
correction is precisely v(n), and its image is Φn rather than zero.

## 5. Opposite infinity, including the reverse-only coefficient

If N has socle at vertex 1, its right socle is sincere because n is a
nonzero socle vector at 0. Claim89 would identify a hypothetical perfect
left dual of E with E[-1]. But their degree-zero left dimension vectors
are (4,2) for DB and (dim N,dim N) for K, which cannot agree. Claim88
therefore gives id(A_A)=∞.

This covers t>0. In the remaining case t=0 and the right socle of N
is only at 0, the map b:Ne_1→Ne_0 is injective. Put r=dim Ne_0 and
s=dim Ne_1. Here s>0. Since Φ kills Ne_1, it also kills Ne_1b;
Φn≠0 therefore implies n∉Ne_1b. Hence

    r>s≥1.                                               (12)

We retain the following one-arrow cell-window argument for the OPPOSITE
dg algebra, rather than using the sincere-socle criterion outside its scope.

### The one-arrow window in the opposite base

In S^op let c=b^op:0→1 and d_i=a_i^op:1→0. Its relations are d_ic=0,
and the pairing image is k·cd_1. Put P_i=e_i E^op. For its negative
kernel write U=e_0K^op and V=e_1K^op. The left c-map V→U is the
original right b-map, hence injective. All d_i and radical diagonal
coefficients kill the negative kernel. Moreover U/V≠0 by (12).

A perfect right E^op-module F with cohomology in degrees 0,1 and
H^1-top only at 0 has a minimal cell model lying in

    add(P_0[-1] ⊕ Cone(c:P_1→P_0)[-1]).                  (13)

Here [-1] moves a degree-zero generator to degree one. The proof is the
[proper-inclusion window](2026-10-15-032049-one-arrow-crossed-corrections-have-symmetric-dual-perfection.md)
with the two reverse arrows retained. Its required checks are as follows.
A least-degree type-0 cell gives a surviving negative socle cycle. If a
negative least generator degree has only p type-1 cells, their negative
cycles map to q type-0 cells in the next degree through C⊗c, since

    e_0 S^op e_1=k·c.

Injectivity requires rank C=p, hence q≥p. The quotient U^q/c(V^p)
is nonzero in a right column where U is larger than V, giving forbidden
negative cohomology. Boundaries of those U-cycles can only come from
the negative parts of the least-degree type-1 cells. There is no primitive
lift there: h has image at corner 0. A primitive lift in a next-degree
type-0 cell has the wrong total degree to bound those cycles. Thus all
generators have nonnegative degree. The highest-cell top argument bounds them by one. Type 0 in
degree zero would leave negative socle cohomology, and type 1 in degree
one would give the wrong H^1-top. The only external differential is
therefore one scalar matrix times c, from degree-zero P_1 cells to
degree-one P_0 cells. Diagonalizing that scalar matrix proves (13),
without removing the internal h-differential. The extra d_i create no
additional differential between these cell types and annihilate the
negative kernel, so no new term enters this argument.

Apply (13) to D(E^op e_1). Its degree-one top is the simple at 0 with
multiplicity r: the left socle of K^op e_1 is Ue_1, of dimension r.
The object is indecomposable, since

    End_(D(E^op))(D(E^op e_1))=e_1 B^op e_1=k.

Each displayed elementary summand in (13) has exactly one copy of that
simple in its degree-one top, and has nonzero degree-one cohomology.
Indecomposability would force r=1, contradicting (12). Thus D(E^op)
is not right-perfect. Claim88 gives id(A_A)=∞, completing (2).

## 6. The changed ordinary inputs and diagnostic scope

The first input took, over GF(5), μ=2 and

    N=R_2⊕L_0⊕e_1B,
    r,n,s at 0; z,q at 1;
    ra_0=z, ra_1=2z, qb=s;
    Φr=n, Φn=s, Φs=Φz=Φq=0,
    u_0=αz+βq, u_1=γz+q.

It has dimension32, Cartan determinant one, and an actual perfect R_2.
The theorem covers ALL α,β,γ, not just the tested values. At α=1,
β=γ=0, right injectives returned [None,None,1,2] and opposite injectives
[2,2,None,None] through four. The first right I_1 syzygy decomposed into
profiles (2,1,2,1), (1,1,0,0), (3,1,2,1); only the middle summand was
certified finite-pd. At α=β=γ=0 the right list was unchanged through six.
No infinity claim is inferred from these outputs or profile matches.

Removing R_2 from N gives the different dimension28 coefficient
N=L_0⊕e_1B, with Φn=s and Φq=Φs=0, u_0=βq,u_1=q. Its right socle
is only at 0, so the earlier sincere-socle opposite argument does not
apply. Section 5 supplies the missing opposite obstruction. Over GF(5),
β=0, the complete lists through six were again [None,None,1,2] and
[2,2,None,None]. The auxiliary R_2 is still perfect, although absent
from N. Both inputs are now closed by written arguments.

These exploratory QPA runs used engine0.2.1 after a passing preflight.
Their presentations, exact actions, logs and scratch reasoning are under

    .research-scratch/gorenstein-symmetry-counterexample/
      2026-10-15-independent-regular-lifts/

The scripts are nilpotent_chain.py and right_reverse_only.py. They
eliminate v(n)=dx while retaining it in all relations. No data/ files
were produced, and no bounded computation is load-bearing in the theorem.

## Canonical implications

Strengthen claim123 by the exclusion (1)–(2), including t=0. The uniform
simple obstruction and actual perfect regular source remain separate facts;
regular infinitude here is supplied by the explicit injective quotient,
projective-cover retraction and opposite cell window.

A new attempt must leave at least one hypothesis in (1). In particular,
two different right regular parameters prevent all negative evaluations
from landing in one perfect regular submodule of I_1. A nonzero Φ-action
on Ne_1 also changes the lower quotient in (6). These are construction
changes, not evidence that a finite regular side exists. The objective
remains unresolved and no goal task is completed.
