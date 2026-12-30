# Moving cone kernels over the two-arrow Kronecker algebra

Date: 2026-10-10T02:39:38+09:00
Agent: /root/regular_ext_construction; assembled by /root
Status: `proved/agent`, not independently audited or owner-checked.
No QPA or endomorphism-algebra allocation.

Over Q there is an explicit family Q_N=U Cone(Id->F_N) of perfect
endofunctors of the ordinary four-dimensional Kronecker algebra, with

    Q_N^(N+1)=0,       Q_N^N!=0,

and strictly increasing mortality kernels through step N+1. Both
actual adjunction tests have minimal eventual exponent N+1. Thus
moving the killed category works and creates arbitrarily long finite
mortality, but this family has two finite sides.

The U used here comes from an actual arrow automorphism. A Serre
power cannot replace it to create moving kernels: section1 proves
that every cone kernel under consideration is Serre-invariant.

## 1. Serre powers preserve every autoequivalence-cone kernel

Let C=Cone(alpha:Id->F), where F is an enhanced autoequivalence, in a
category with Serre functor S and compact adjoints. Put K=ker C.
The [actual-mate calculation](2026-10-10-023119-autoequivalence-cones-have-symmetric-adjunction-tests.md) gives

    C^R=C F^(-1)[-1],
    C^L=F^(-1) C[-1].                                  (1)

For the second formula, the left mate is F^(-1)alpha:F^(-1)->Id;
for the first it is alpha F^(-1), followed by inverse-equivalence
counit. The alpha-invertible objects form an F-invariant category,
so both adjoints in (1) have kernel K.

Serre duality gives C^L=S^(-1) C^R S. Taking kernels now yields

    K=S^(-1)K,       S(K)=K.                            (2)

This uses no calculation of Serre conjugation on Hochschild classes
and no unresolved shift-sign shortcut. If U=S^m[t], then

    ker(U C)=K=U(K)=ker((U C)^R).

The equal-kernel theorem therefore makes its two intrinsic tests
symmetric. More generally the same conclusion holds for every U
which preserves K. To escape that theorem, U must actually move K.

## 2. Ordinary algebra, modules, and the actual maps

Let A=k(1 --x,y--> 2), k=Q, with right modules given by row actions.
Write P_1=(k,k^2) and P_2=(0,k). For p in Q let

    R_p=(k,k; x=1, y=p).

There is an actual projective resolution

    0 -> P_2 --(y-px)--> P_1 -> R_p -> 0.               (3)

Consequently

    RHom_A(R_p,R_q)=[k --(q-p)--> k]                    (4)

in degrees0,1. In particular it is zero for distinct p,q, and is
k direct_sum k[-1] for p=q.

The automorphism phi of A fixing the vertices and sending

    x->x,       y->y+x

defines the exact module-twist autoequivalence U, with U(R_p)=R_(p+1).
It is implemented by an ordinary invertible twisted-regular bimodule.

For a positive integer N, take the homogeneous polynomial

    s_N(x,y)=product_(p=0)^(N-1)(y-px).

The usual tilting equivalence between Perf(A) and Perf(P^1) uses
T=O direct_sum O(-1), with the vertex labels chosen so that
RHom(T,O_p)=R_p and p=y/x. Under it, let F_N be tensoring with O(N),
and let alpha_N:Id->F_N be multiplication by s_N.

These data have a direct ordinary bimodule presentation. Let Sym^d
mean degree-d homogeneous polynomials in x,y. The invertible derived
bimodule T_N implementing F_N is concentrated in degree zero, with
vertex components

             right vertex1       right vertex2
    left1       Sym^N              Sym^(N+1)
    left2       Sym^(N-1)           Sym^N.

Every left or right arrow action is multiplication by x or y in the
indicated direction. They commute. The map alpha_N:A->T_N sends
each diagonal identity to s_N and sends the two arrows to x s_N and
y s_N. It is an actual injective bimodule map. Thus

    C_N=Cone(alpha_N) is tensor by coker(alpha_N),
    dim T_N=4N+4,       dim coker(alpha_N)=4N.            (5)

The two right-module rows of T_N are the usual adjacent preprojective
tilting modules. Equivalently, their geometric counterparts are
O(N),O(N-1); their common tensor equivalence proves that T_N is a
derived invertible bimodule. For completeness, O plus O(-1) is tilting:
its higher self-Homs vanish, and the standard diagonal resolution on
P^1 by O(-1) external_tensor O(-1) and O external_tensor O shows it
generates. Its endomorphism algebra, with these labels, is A. This
also fixes the ordinary-algebra realization rather than treating P^1
as a new research target.

Define the moving return

    Q_N=U C_N.                                         (6)

Geometrically U is pushforward along p->p+1. The exact section sequence
0->O->O(N)->O_D(N)->0, D={0,...,N-1}, identifies C_N with tensor by
O_D(N). Trivialize the one-dimensional fibers at these distinct
rational points. Then the same actual functor is

    Q_N(X)=direct_sum_(p=0)^(N-1)
              R_(p+1) tensor_k RHom_A(R_p,X)[1].        (7)

The shift follows from the length-one regular-immersion resolution
(3), or from i_p^!X=i_p^*X[-1] on P^1. Trivializations only rescale
the displayed rank-one identifications; they do not replace the
section map or its actual adjunction maps.

## 3. Exact mortality and strictly growing kernels

Put V=k direct_sum k[1]. Equation(4) gives

    Q_N(R_j)=R_(j+1) tensor V    if 0<=j<=N-1,
    Q_N(R_j)=0                  otherwise.              (8)

For n>=1, expansion of (7) has nonzero factors only along the
successive point chain p,p+1,...,p+n. It gives

    Q_N^n(X)=direct_sum_(p=0)^(N-n)
        R_(p+n) tensor (k direct_sum k[-1])^(tensor(n-1))
        tensor RHom_A(R_p,X)[n]                         (9)

for 1<=n<=N, and zero for n=N+1. In particular

    Q_N^N(R_0)=R_N tensor V^(tensor N)!=0.

For every l=1,...,N+1, the object R_(N+1-l) has exact lifetime l:
its (l-1)-st image is nonzero and its l-th image is zero. Hence

    ker Q_N^0 < ker Q_N < ... < ker Q_N^(N+1)=Perf(A).

The underlying cone C_N kills R_N but does not kill R_0. Its kernel
is genuinely moved by U: R_N is in ker C_N, while R_0 is in U(ker C_N)
and not in ker C_N (use R_(-1) in ker C_N). Thus the equal-kernel
theorem for an unmultiplied cone does not apply to (6).

## 4. Actual adjoints and sharp eventual exponents

The Serre functor of Perf(A) sends R_p to R_p[1]. The right adjoint
of the summand in (7) is therefore

    R_p tensor RHom_A(R_(p+1),-).

Thus the actual right adjoint is

    Q_N^R(Y)=direct_sum_(p=0)^(N-1)
                  R_p tensor RHom_A(R_(p+1),Y).         (10)

It travels down the reverse chain and is also nilpotent of exact
index N+1. This can also be read off by right-adjointing Q_N^(N+1)=0.

Let epsilon:Q_N Q_N^R->Id and eta:Id->Q_N^R Q_N be the actual maps.
At R_0, equation(10) gives Q_N^R(R_0)=0, so epsilon_(R_0) is exactly
0->R_0. Applying Q_N^a makes it invertible precisely when
Q_N^a(R_0)=0, which first occurs at a=N+1. Global nilpotence gives
sufficiency at that exponent. Hence the minimal eventual-counit
exponent is N+1.

Likewise Q_N(R_N)=0, so eta_(R_N) is R_N->0. Its images under
(Q_N^R)^b become invertible first at b=N+1. This proves the same
sharp exponent for the actual eventual-unit condition.

The growing finite mortality is therefore certified by actual maps,
not merely by support or an Euler matrix. No ordinary extension's
self-injective dimensions are asserted here.

## 5. Finite reduced support: paths versus cycles

The same construction works for a finite reduced divisor D of rational
points and a projective-line automorphism sigma, with U=sigma_* and
Q=U Cone(s:O->O(D)). Its rank-one formula has edges

    p -> sigma(p),       p in D.                        (11)

Since sigma is injective, the resulting finite graph on D union sigma(D)
has only path components exiting D and cycle components contained in D.
If it has no cycle, every path exits after at most |D|+1 applications;
the rank-one expansion proves Q is globally nilpotent. Both actual
tests are then finite.

If a cycle is present, let C_cycle be the thick category generated by
its R_p. The restrictions of Q and Q^R to this category are conservative:
their coefficients detect all the R_p, and these objects generate the
category. They also preserve it. At any cycle vertex, Q Q^R(R_p) is
R_p tensor (k direct_sum k[-1]) tensor (k direct_sum k[1]), up to
irrelevant one-dimensional fiber choices. This object has four total
cohomology copies of R_p, whereas R_p has one. Therefore the actual
counit at R_p cannot be invertible. Its cone is a nonzero object of
C_cycle, which survives every Q-power by conservativity. The identical
argument with Q^R Q and the unit proves failure of the opposite test.

Thus every member of this finite reduced-support family has either
two finite tests (no cycle) or two infinite tests (a cycle). This is an
exact closure of this construction family, not an inference about
wild Kronecker algebras or arbitrary noncommutative support.

The section-support picture agrees with (9): the surviving support
after n factors is D intersect sigma^(-1)D intersect ... intersect
sigma^(-(n-1))D, followed by sigma^n. In a fixed noetherian geometric
support space these descending closed subsets stabilize; in the
finite reduced family their path/cycle decomposition determines the
actual tests as above.

## 6. Scope and provenance

All maps are given either as the ordinary bimodule map (5), the
explicit arrow automorphism, or the actual adjunctions of (7).
The path family and sharp exponent proof are this strand's
construction; root proposed recording the general finite
reduced-divisor closure. Serre invariance in section1 is a separate
new adjoint argument. No unbounded-lifetime finite source, asymmetric
test, finite-field specialization, or GSC counterexample is claimed.
