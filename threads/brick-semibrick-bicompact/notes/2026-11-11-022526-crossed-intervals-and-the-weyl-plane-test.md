# Crossed intervals: a counterexample test, applied to the Weyl controllers

Date: 2026-11-11T02:25:26+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

Resolution (2026-11-11): the [Weyl interval exclusion](2026-11-11-041000-the-weyl-crossed-interval-has-no-bicompact-member.md)
proves that this interval has no bicompact member over an algebraically
closed field of characteristic zero. The open test in Section 4 is closed
in that scope. The general interval criterion and the earlier conditional
constraints below are retained with their original provenance.

Modules are right modules, paths are composed in traversal order, as in
the [Weyl controller note](2026-11-11-011231-weyl-witness-growth-and-the-orthogonality-hypothesis.md).
A is a finite-dimensional algebra over a field k. For finite-dimensional
M, N put

    D(M,N) = { Q in Mod A : Hom(M,Q) = 0 = Hom(Q,N) }.

This note does not settle Asai's conjecture. It turns the Weyl controller
example into one concrete question, gives one compact class inside the
relevant interval, and lists what a bicompact class there must satisfy.

## 1. The interval test

**Proposition 1.** Let M, N be finite-dimensional with D(M,N) != 0, with no
assumption on Hom(M,N). Let T' = T(M') = ^perp N' be a bicompact torsion
class with

    ^perp N  ⊆  T'  ⊆  T(M).

Then T' is not functorially finite. So such a T' refutes Asai's
conjecture. Conversely every counterexample T has this form with
(M,N) = (M',N').

Proof. Take Q != 0 in D(M,N). M' lies in T(M) = Filt Fac M, and
Hom(Fac M, Q) = 0, so Hom(M',Q) = 0. The torsion-free class of ^perp N is
F(N), so N' lies in Filt Sub N, and Hom(Q, Sub N) = 0 gives Hom(Q,N') = 0.
So Q lies in D(M',N').

If T' were functorially finite, F' = Sub N_0 for some N_0 in F(N'), so
every Y in F' has a filtration of length at most m (the length for N_0)
with factors in Sub N'. Write r(Y) for the intersection of the kernels of
all maps Y -> N'; then r^m(Y) = 0 for Y in F'. Q is the union of its
finite-dimensional submodules Q_i, all in F' because Hom(M',Q) = 0.
Hom(Q,N') is the inverse limit of the finite-dimensional spaces
Hom(Q_i,N'). It is zero, so for each i some j >= i has zero restriction
map, that is Q_i ⊆ r(Q_j). Since r is monotone, iterating m times gives
Q_i ⊆ r^m(Q_j') = 0. So Q = 0, a contradiction.

For the converse, a bicompact T that is not functorially finite has
D(M,N) != 0 (Claim 86 and its evidence; a direct proof: modules X_m in T
of unbounded trace length exist, and the quotient of the product of the
X_m by the union of the products of their trace-filtration steps is a
nonzero member of D(M,N), because Hom(M,-) commutes with direct limits and
products, and ^perp N is closed under products as Hom(X,N) is dual to
X tensor DN). ∎

When D(M,N) contains no finite-dimensional module, ^perp N ⊆ T(M) holds
automatically: X/tX lies in ^perp N ∩ M^perp for X in ^perp N.

## 2. The Weyl controllers

Let char k = 0 and let A be the 15-dimensional algebra of the Weyl
controller note: vertices 0,1,2, arrows t_i,x_i,y_i from i-1 to i, relations
t_1x_2=x_1t_2, t_1y_2=y_1t_2, x_1y_2-y_1x_2=t_1t_2. It is the Beilinson
algebra of the homogenized Weyl algebra H=k<x,y,t>/(xy-yx-t^2, t central).
Write H_d for its degree d part, so e_0Ae_1=H_1, e_0Ae_2=H_2. Let M, N be
the controllers. Then

    T_1 := T(M),   M^perp = { t injective on X_0 and on X_1 },
    T_2 := ^perp N = { X_1 = X_0 t, X_2 = X_1 t }   ("t-divisible"),

D(M,N) is the class of modules with both t-maps bijective, which is
nonzero and has no finite-dimensional member. So T_2 ⊆ T_1, and by
Proposition 1:

**Asai's conjecture fails if some bicompact torsion class lies between
T_2 and T_1.** Both ends fail: T_2 is not compact and T_1 is not
cocompact (shown below).

**Proposition 2.** Let Θ = P_0/(t_1t_2)A, of dimension vector (1,3,5).
Then T_2 ⊆ T(Θ) ⊆ T_1, T(Θ)^perp = { Y : t_1t_2 injective on Y_0 }, and
T(Θ) is not cocompact.

Proof. Hom(Θ,Y) is the set of u in Y_0 with u t_1t_2 = 0; this gives
Θ^perp, and Θ in T_1 because no nonzero u in a module of M^perp is killed
by t_1t_2.

Let X != 0 be t-divisible and K the kernel of t_1t_2 on X_0. If K = 0, then
t_1t_2: X_0 -> X_2 is injective and, by divisibility, surjective, so both
t-maps are bijective and X is a finite-dimensional Weyl module, which is
zero in characteristic zero. So K != 0. The submodule KA is a nonzero
quotient of a sum of copies of Θ, and X/KA is again t-divisible. Induction
on dimension gives X in T(Θ).

Let I_2 = D(Ae_2). For a linear form u on H_2 with u(t_1t_2) != 0 let
Y_u = uA ⊆ I_2. It has simple socle (Y_u)_2 and u t_1t_2 != 0, so Y_u lies
in Θ^perp, and every proper nonzero quotient of Y_u kills the socle and
leaves Θ^perp. Suppose Θ^perp = F(N'). The top factor of a Sub N'
filtration of Y_u is a nonzero quotient in Θ^perp, so Y_u embeds in a sum
of copies of N', and by simplicity of the socle in N'. Its generator
u' in N'_0 satisfies u'h = u(h)u(t_1t_2)^(-1) u' t_1t_2 for h in H_2.
Because t_1t_2 is injective on N'_0, generators belonging to
non-proportional forms u are linearly independent (eigenvector argument).
There are infinitely many such forms, and N'_0 is finite-dimensional. ∎

The same eigenvector argument shows the two ends are not bicompact:
the modules (1,1,0) with t_1=1, x_1=a, y_1=b are relative simple in T_2, and
a module with t_1 surjective has finitely many of them as quotients; the
modules (0,1,1) with t_2=1, x_2=a, y_2=b are relative simple in M^perp.

## 3. What a bicompact class in the interval must satisfy

Let T' = T(M') = ^perp N' be bicompact with T_2 ⊆ T' ⊆ T_1, F' = T'^perp.
For q=(c:a:b) in P^2 write E_q for the module (1,1,0) with (t_1,x_1,y_1)
acting by (c,a,b), and E'_q for (0,1,1) with (t_2,x_2,y_2)=(c,a,b).

(a) S_0 lies in T', S_2 lies in F'. The swap of x and y gives an
anti-automorphism of A reversing the vertices, and duality maps the
interval to itself. So one may assume S_1 in F'. Then T' ⊆ Fac P_0.

(b) Assume S_1 in F'. Every E_q, q in P^2, lies in T', and one lower label
S maps onto all of them. Proof: for c != 0, E_q is t-divisible, and its
only proper nonzero submodule S_1 is in F', so it is relative simple, a
quotient of a lower label. For a label S, generated at vertex 0, the set
of q with E_q a quotient of S is closed in P^2. Finitely many closed sets
cover the affine plane, so one of them is P^2.

(c) Assume S_1 in F'. Some upper label U is generated at vertex 0, and
every nonzero l in H_1 has a nonzero kernel on U_0; in particular some
nonzero cyclic quotient of P_0/t_1A lies in F'. Proof: for a linear form
l not proportional to t, P_0/lA is t-torsion-free (H/tH is a domain), so
it lies in M^perp ⊆ F'. A nonzero quotient of it in F' of least dimension
is relative simple and cyclic with generator killed by l; it embeds in an
upper label. The set of l singular on U_0 is closed, so one label works
for all l. A non-simple upper label has all proper quotients in
T' ⊆ Fac P_0.

(d) N(T') = 0 in the notation of Claim 171. Proof: T' contains
t-divisible modules of dimension vector (m,m,m-1) (take matrices X,Y with
[X,Y] = diag(1,...,1,1-m)), and F' contains t-torsion-free modules
(m,m+1,m+1) (truncated line modules modulo a socle line). With S_0 in T'
and S_2 in F' this forces θ=(a,b,-a-b), a >= 0, a+b >= 0. If a>0 and
a+b>0, the point modules (1,1,1) with t=0, one for each point of P^1, are
θ-stable. If a=0<b all E'_q are θ-stable; if a>0=a+b all E_q are. Claim
171 allows only finitely many stable modules. So θ=0.

(e) Under the equivalence with the noncommutative plane qgr H, the
functor - tensor^L_A A_Σ (Σ the two t-maps) sends T' to objects with
vanishing H^0 and F' to objects with vanishing Tor_1, so the HRS heart of
T' maps to (mod A_1)[1], A_1 the Weyl algebra. All simple objects of the
heart are supported on the line t=0. This is a heuristic guide and is not
used above.

(f) Irreducible families. For any bicompact pair (T(M'),F(N')) over an
algebraically closed field, membership in T' is the open condition
Hom(X,N')=0 and membership in F' is the open condition Hom(M',X)=0. So if
every member of a flat family over an irreducible variety lies in T' or
in F', then all members lie in T' or all lie in F'.

(g) Assume S_1 in F'. A quotient C of P_0 has torsion part generated at
vertex 0, so it is 0 or C: every cyclic module lies in T' or in F'. Write
(1,a,c) for the cyclic modules of that dimension vector. For a=3 they
are parametrized by a Grassmannian of H_2, for a=2 by a Grassmannian
bundle over the plane of linear forms; both are irreducible. The modules
(1,3,6)=P_0, (1,3,5) with an irreducible relation, (1,2,3)=P_0/lA and
(1,2,2) contain t-torsion-free members. By (f):

- all (1,3,5), (1,3,6), (1,2,3), (1,2,2) lie in F'; in particular
  Θ=P_0/(t_1t_2)A and the controller summand M_1=P_0/t_1A lie in F',
  and M_2 lies in F' because it is supported on vertices 1,2;
- the modules (1,3,3) and (1,3,4) also have t-torsion-free members (take
  the relation space complementary to, or meeting trivially, t H_1), so
  they lie in F'; for each c <= 2 the modules (1,3,c) lie all in T' or
  all in F', with a threshold c_0 <= 2: in T' exactly for c <= c_0;
  likewise for (1,2,1) and (1,2,0);
- the point modules (1,1,1) with t=0, a family over P^1, lie all in T'
  or all in F';
- the controller summand N_1=(2,1,0) is a sum of modules E_q and lies in
  T'.

So under S_1 in F' the class T' lies inside T(M) while both summands of M
lie in F'. In particular T(Θ) is not contained in any bicompact class of
the interval with S_1 in F'.

(h) The dual of Proposition 2. Let N^♮ be the submodule of I_2=D(Ae_2)
generated by the linear forms on H_2 vanishing at t_1t_2; it has dimension
vector (5,3,1) and Hom(X,N^♮) is dual to X_2/X_0 t_1t_2. The class
^perp(N^♮ ⊕ S_1) = { X generated at vertex 0 with X_2 = X_0 t_1t_2 } is
cocompact, has S_1 torsion-free, and lies between T_2 and T_1 (a
t-torsion-free quotient of such X would have both t-maps bijective). It
is not compact: its cyclic members (1,3,1) are relative simple with
pairwise distinct characters relative to the surjection t_1t_2, and the
eigenvector argument applies. So the interval has a compact member and a
cocompact member on the side S_1 in F'; neither is bicompact.

(i) Restriction to quotient algebras. For a two-sided ideal I, mod A/I is
closed under submodules and quotients, so (T' ∩ mod A/I, F' ∩ mod A/I) is
a torsion pair of mod A/I. It is bicompact: a relative simple factor S/K
of a module killed by I is a quotient of S/SI, and dually for N'. Take
I=Ae_2A, so A/I is the three-arrow Kronecker algebra K_3 on vertices 0,1.
Asai's conjecture holds for hereditary algebras, so T' ∩ mod K_3 is
functorially finite. Assume S_1 in F'. Then T' ∩ mod K_3 contains all
modules E_q, which are regular, and not the simple projective S_1, so

    T' ∩ mod K_3 = { X in mod K_3 : Hom(X,P_j)=0 for all j<i }

for some i >= 1, P_0=S_1, P_1=(1,3), P_2=(3,8),... the preprojective
K_3-modules. Every module supported on vertices 1,2 lies in F'. The same
restriction to A/(l), l a linear form other than t, lands in a tame
algebra (the window of k[y,t]/(t^2)), where Asai holds by Claim 123.

## 4. Open test

Decide whether a bicompact torsion class lies between T_2 and T_1. A
"yes" refutes Asai over every field of characteristic zero. A "no", by a
method that covers every pair (M,N) with D(M,N) != 0, proves it. The class
must satisfy (a)–(d); T(Θ) satisfies all but cocompactness.

By the
[window reduction](2026-11-11-021925-positive-gradings-reduce-asai-to-acyclic-windows.md)
of the parallel agent, algebras of this Beilinson type are the general
positively graded case.

## Canonical implications

- New Claim 174. Asai's conjecture stays open.
