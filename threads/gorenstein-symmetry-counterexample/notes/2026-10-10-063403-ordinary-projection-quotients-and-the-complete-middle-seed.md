# Ordinary projection quotients and the actual H65 E-augmentation

Date: 2026-10-10T06:34:03+09:00
Agent: /root; constructing proof by /root/adjoint_construction
Constructing agent: /root/adjoint_construction.
Status: proved/agent; not independently audited or owner-checked.
The H65 selforthogonal embedding and its cube quotient are existing
/root/cotilting_construction inputs, used without an independent audit.
No computation is needed for the conclusions below.

## 1. Precise ordinary hypothesis

Let A,B0 be finite-dimensional algebras of finite global dimension,
and L0 an ordinary (B0,A)-bimodule such that

    f=L0⊗_A−:Perf(A)→Perf(B0)

is fully faithful. This includes the ordinary selforthogonal setup
A=End_B0(L0)^op. Set U=DkL0⊗_(B0)−=f^R nu_B0=nu_A f^L.

Let i:H→Perf(A) be an admissible inclusion with right adjoint r,
and put p=ir. Assume that an actual ordinary inclusion

    g:M0→L0,                  Q0=L0/M0

represents the actual projection counit

    h=M0⊗_A−≅f p --f epsilon_i--> f.                 (1)

The isomorphism in(1) is required to retain the map. Mere agreement
of objects or of K0 classes is insufficient. This is a restricted
class of ordinary quotients; arbitrary radical/trace inclusions
are not presumed to satisfy it.

Use g in the nonsplit A2 attachment. Its return and all complete
right-side conditions are

    K=Uh[2],
    E_L=0,
    E_g=DkQ0,
    E_mid=U Cone(hU→nu_B0),                          (2)

with finite right dimension iff E_g and E_mid are K-mortal.
The map in E_mid is the composition of(1) and the actual evaluation.

## 2. Both return kernel filtrations stabilize after one step

Full faithfulness gives f^R nu_B0 f=nu_A. Consequently

    K=nu_A i r[2].                                  (3)

Write V=nu_A i and W=r. Then

    WV=r nu_A i=nu_H,
    K^n=V nu_H^(n-1) W[2n]       for n≥1.            (4)

The equality WV=nu_H retains the induced Serre functor, which is
an equivalence. It makes V conservative. Formula(4) therefore
gives ker(K^n)=ker(W)=ker(K) for every n≥1.
Taking right adjoints gives the same conclusion for K^R, because
the corresponding inner return is nu_H^-1. Thus these quotients
cannot have unbounded finite K-lifetimes.

Bounded-kernel transfer through Q and then the full ordinary F
retains bounded mortal filtrations on both sides. The actual
adjunction stabilization lemma applies to the whole F, so every
ordinary mirror under hypothesis(1) satisfies GSC. This is not a
claim about the ordinary mirror based only on compressed numerical
symmetry.

## 3. The complete dual quotient seed is actually killed

Let j:J→Perf(A) be the complementary admissible category, with
J=ker(r). The projection triangle is

    ir→Id→j j^L.

Thus the actual quotient functor is q=Q0⊗_A−=f j j^L. Tensor
duality gives DkQ0⊗_(B0)−=nu_A q^L. Using the Serre formula for
the left adjoint of j^L,

    nu_A q^L=j nu_J j^L f^L.                        (5)

Its image is contained in J. Since K kills J, (5) proves

    K(DkQ0)=0.                                      (6)

This is an actual one-step annihilation of the entire dual
quotient seed, including all B0 columns. It is one positive
feature of the ordinary projection quotient.

## 4. Exact decision of the middle seed

Let j'=fi:H→Perf(B0), with right adjoint r'=r f^R, and put
P'=j'r'. Then hU=P' nu_B0, and

    E_mid=f^R nu_B0 Cone(P'nu_B0→nu_B0),
    W E_mid=r' nu_B0 Cone(P'nu_B0→nu_B0).             (7)

By(4), E_mid is K-mortal iff W E_mid=0; a larger exponent cannot
improve this condition. Because nu_B0 is essentially surjective,
the cone in(7) has the whole complementary category ker(r') as
its image. Hence vanishing in(7) is equivalent to

    r' nu_B0(Y)=0 for every Y in ker(r').             (8)

The category ker(r') is already right-orthogonal to j'H. Serre
duality turns(8) into the reverse orthogonality:

    Hom(Y,j'X)=Dk Hom(j'X,nu_B0 Y)=0

for all objects and shifts. The projection triangles then split.
Conversely, an orthogonal direct factor is Serre invariant and
satisfies(8). Thus the exact criterion is

    finite right regular dimension
      iff j'H is an orthogonal direct factor of Perf(B0).     (9)

In that case both regular dimensions are finite by Section2.
Otherwise E_mid survives every K power and both regular
dimensions are infinite, again by the whole-F symmetry from
bounded kernel filtrations.

In particular, over a connected ordinary B0, every nonzero
proper remaining admissible category has a permanently nonmortal
middle seed. An orthogonal decomposition would split the regular
B0 generator and yield a nontrivial central idempotent, so the
connectedness qualification is substantive and sufficient.

## 5. An actual ordinary quotient of H65

Take B0=Gamma=A25⊗k(1→2→3)^⊗4, L0=H65 and
A=End_Gamma(H65)^op as in the compatible65-word construction.
Write s=S3 and put

    Y=E⊗s^4.

The known quotient comparison gives

    RHom_Gamma(L0,Y)=X,

where X is the ordinary A-simple at the M_E vertex, with no
higher cohomology. Indeed P65 has zero derived Hom into Y, while
RHom(T_E,E)=k and RHom(T_F,E)=RHom(G[2],E)=0. Also f(X)=Y,
and X is exceptional.

There is an actual surjection of ordinary (Gamma,A)-bimodules

    L0→Y⊗DkX.                                       (10)

On M_E it is the terminal augmentation T_E→E; on all other
summands it is zero. The terminal P1³→E is surjective, and the
chain-map compatibility holds because its preceding differential
lands in the augmentation kernel. Equivariance follows from the
actual evaluation with RHom(L0,Y)=X. Thus its kernel M0 is
ordinary and right-A-stable.

The map(10) is the right-mutation evaluation at Y. For every
perfect input, its enhanced extension is

    f→Y⊗Dk RHom_Gamma(f(-),Y).

Therefore h=R_Y f=f R_X, where R_X is the right projection onto
{}^perp X. This proves hypothesis(1), including the map. In
particular

    K=nu_A R_X[2],          K(DkQ0)=0.               (11)

The dimensions are

    dim L0=39301,       dim Q0=6,       dim M0=39295,
    dim A=40950,        dim B0=32400,
    dim C=337947,       dim E_attachment=298646,
    dim R=1571832.                                  (12)

These follow from the ordinary block formulas; no matrix algebra
of that size is assembled. All diagonal algebras have finite
global dimension, so the ordinary attachment is eligible.

## 6. Why the E-augmentation still has two infinite sides

The remaining category is

    j'H=im(f)∩{}^perp Y.

Under the cube quotient, it is the preimage of
thick(F,G)⊗thick(s^4). It contains the full P65 kernel and is
therefore nonzero, while it is proper in the connected Gamma
category. Consequently it is not an orthogonal direct factor.
The actual middle seed in(7) survives every power of K.
Equations(9)--(11) give two infinite regular injective dimensions
for the ordinary1571832-dimensional attachment.

The new quotient genuinely kills the entire dual quotient seed;
its failure is precisely the remaining Serre-leakage seed. The
same obstruction applies to any full exceptional-block quotient
whose ordinary evaluation realizes hypothesis(1), including a
quotient removing all E,F,G while retaining a nonzero proper
kernel category.

## 7. Boundary for the next construction

Selforthogonality of L0 removes the upper seed, and the actual
projection quotient removes the dual quotient seed. Their
combination nevertheless forces the inner return in(4) to be
the Serre equivalence of an admissible category. This gives the
bounded kernels and the exact obstruction(9).

To evade the theorem, a new ordinary quotient must fail the
projection-counit condition(1). A radical quotient is one such
possibility but the two specific head/radical choices already
have permanently nonzero complete seed classes. A genuinely
coupled nonprojection quotient would need to kill DkQ0 without
turning h into a right projection, and then cancel the actual
middle map in(2). No such quotient is constructed here.

## Canonical implications

Every ordinary projection quotient satisfying the map-level hypothesis has two finite regular dimensions exactly in the orthogonal-factor case, and two infinite dimensions otherwise. The explicit E-augmentation is eligible and closed; general nonprojection quotients are outside the theorem.
