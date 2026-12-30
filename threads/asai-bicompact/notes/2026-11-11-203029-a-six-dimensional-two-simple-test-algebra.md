# A six-dimensional test algebra with two simple modules

Date: 2026-11-11T20:30:29+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

k is an algebraically closed field. Modules are finite-dimensional right
modules; paths are written in traversal order. Let

    A = k<x,a,b>/(x^2, xb),

with vertices 1, 2, a loop x at 1 and arrows a, b: 1 -> 2. A basis is
e_1, x, a, xa, b, e_2. A module is X = (X_1, X_2; x, a, b) with x^2 = 0 and
b zero on the image of x. E_1, E_2 are the simple modules, P_1 = e_1 A has
dimension vector (2,3), and R = k[x]/(x^2) = e_1 A e_1.

This note does not settle Asai, not even for A. It records why A is a
natural smallest open case and what a counterexample on A must look like.

## 1. A is not covered, and every proper quotient is

A is wild (the Z-cover for deg x = 1 contains a Kronecker quiver with one
more arrow leaving its source), has infinite global dimension, is not
gentle (three arrows leave vertex 1), and its module varieties are
reducible (the rank of x separates components). The two-sided socle of A is
spanned by xa and b. So every proper quotient of A is a quotient of
A/(b) or A/(xa - cb) with c != 0, both isomorphic to k<x,a>/(x^2), or of
A/(xa), which has radical square zero. The first is gentle and
representation-finite. So Asai holds for every proper quotient of A
([Claim 4](../CLAIMS.md#4-asai-holds-for-gentle-geometrically-irreducible-radical-square-zero-piecewise-hereditary-and-tame-algebras)).

Notation. K = A/(x) is the Kronecker algebra with arrows a, b;
P_n^K, I_n^K are its preprojective and preinjective modules of dimension
vectors (n,n+1), (n+1,n), and R_lambda, lambda in P^1, its regular modules
of dimension vector (1,1); R_infty is the one with b = 0, and
R_infty = xA inside P_1. For beta in k put

    Y_beta = P_1/(a, b - beta xa),

of dimension vector (2,1): basis e, ex and u = exa, with ea = 0,
eb = beta u.

## 2. Shape of a counterexample on A

**Proposition 1.** Let (T,F) = (T(M),F(N)) be a bicompact torsion pair in
mod A that is not functorially finite. Then:

1. E_1 is in T, E_2 is in F, A is in F and DA is in T.
2. Every R_lambda is in F, and T intersect mod K = add(I_0^K,...,I_j^K)
   for some j >= 0.
3. Either all Y_beta are in T or all are in F.
4. If j >= 1, all Y_beta are in T. If j = 0, all Y_beta are in F.

Proof. (1) By Section 1 and
[Claim 27](../CLAIMS.md#27-a-torsion-pair-is-functorially-finite-iff-no-module-of-any-dimension-is-orthogonal-to-both-classes),
a nonzero common orthogonal W has WI != 0 for every nonzero ideal I, so W
is faithful, and
[Claim 29](../CLAIMS.md#29-in-a-least-counterexample-all-projectives-are-torsion-free-and-all-injectives-are-torsion)
gives A in F and DA in T. Then E_2 = P_2 is in F, and E_1 is in T by
[Claim 26](../CLAIMS.md#26-rank-two-asai-reduces-to-one-simple-module-and-apr-tilts-at-torsion-free-simple-projectives-keep-the-heart).

(2) The only proper nonzero submodule of R_lambda is E_2, with quotient
E_1. So the torsion part of R_lambda is 0 or R_lambda: each R_lambda is in
T or in F. The R_lambda form an irreducible family, and in a bicompact
pair the loci "in T" and "in F" of such a family are open and not both
nonempty
([Claim 28](../CLAIMS.md#28-chains-inside-a-common-orthogonal-and-the-weyl-localization-is-not-a-witness-ring)).
R_infty = xA lies in P_1, which is in F. So all R_lambda are in F. The
restricted pair on K is bicompact
([Claim 6](../CLAIMS.md#6-quotient-detection-and-boundary-annihilator-reduction-for-asai)),
hence functorially finite, contains
I_0^K = E_1 in its torsion class and all R_lambda in its torsion-free
class; so it is a preinjective cut.

(3) The submodules of Y_beta are 0, E_2, the copy (ex, u) of R_infty, and
Y_beta. A nonzero torsion submodule has top in add E_1, so it is that copy
of R_infty, which is in F, or Y_beta. So each Y_beta is in T or in F, and
the family over the affine line is irreducible.

(4a) Suppose all Y_beta are in F. The proper nonzero quotients of Y_beta
are (R,0) and E_1, both in T. Y_beta is in Filt(Sub N), so Y_beta embeds in
N. So for every beta there is v_beta in N_1 with v_beta a = 0 and
v_beta b = beta v_beta xa != 0. Consider the Kronecker module
(ker a, N_2) with the two maps v -> vxa and v -> vb. It contains a regular
module of dimension vector (1,1) for every eigenvalue beta in k, and k is
infinite, so it has a preinjective direct summand of dimension vector
(n+1,n) with n >= 1: there are v_0,...,v_n in ker a and independent
u_1,...,u_n in N_2 with v_i xa = u_{i+1} for i < n, v_n xa = 0,
v_i b = u_i for i >= 1, v_0 b = 0. The element v_n x is killed by x, a and
b; N has no E_1 in its socle, so v_n x = 0. Put w = v_{n-1} x. Then
wx = 0, wa = u_n, wb = 0, v_n a = 0, v_n b = u_n. So (w, v_n; u_n) spans a
submodule of N isomorphic to I_1^K. Hence I_1^K is in F and j = 0.

(4b) Suppose j = 0 and all Y_beta are in T. For X in T the K-module
X/XxA is in add E_1, so X_2 = X_1 xa. Y_beta has no proper nonzero
submodule in T, so it is a quotient of a direct sum of copies of M; its
top is simple, so it is a quotient of M itself. I show that a module M
with M_2 = M_1 xa has a surjection onto Y_beta for at most dim M_2 values
of beta, which is a contradiction. Write M_1 = L + Lx + K' (direct sum) with K' inside ker x and x
injective on L. Since M_2 = (Lx)a, after changing L and K' by elements of
Lx we may assume La = 0 = K'a. A surjection g: M -> Y_beta sends l in L to
gamma(l)e and K' to 0 (the conditions g(l)a = 0, g(k')x = 0, g(k')a = 0).
Its component psi on M_2 is a nonzero functional with
psi(lxa) = gamma(l) and psi(lb) = beta gamma(l), psi(K'b) = 0. So psi
vanishes on the image of B - beta A, where A, B: L -> M_2 are l -> lxa and
l -> lb. A is surjective, so some maximal minor of B - beta A is a nonzero
polynomial in beta of degree dim M_2, and B - beta A is surjective for all
but at most dim M_2 values of beta. ∎

**Lemma 2 (extension families).** Let (T,F) be a bicompact torsion pair
over any finite-dimensional algebra and X', Y' modules. The classes in
Ext^1(X',Y') with middle term in T and those with middle term in F are not
both nonempty.

Proof. The middle terms form a family of modules over the affine space
Ext^1(X',Y'); apply Claim 28. ∎

## 3. A compact class that is not cocompact

Let X be the module with basis e, ex, f of X_1 and u, u' of X_2, and

    ea = 0, eb = u, (ex)a = u', fa = u, fb = 0, fx = 0.

X has dimension vector (3,2). It is a brick: an endomorphism sends f to
gamma f + gamma' ex (because fx = 0) and e to alpha e + alpha' f +
alpha'' ex; then u = eb goes to alpha u and u = fa goes to
gamma u + gamma' u', so gamma = alpha and gamma' = 0, and ea = 0 gives
alpha' = alpha'' = 0. The submodule (ex, u') is a
copy of R_infty with quotient I_1^K, and for every beta the submodule
(f - beta ex, u - beta u') is a copy of R_infty with quotient Y_beta.

**Proposition 3.** T(X) is compact, not cocompact and not functorially
finite.

Proof. Hom(X, I_2^K) = 0 and Hom(X, R_infty) = 0, because a map from X
kills ex (x is zero on the target), then kills u', and then
(e,f) -> (alpha, phi) must satisfy alpha a = 0, phi a = alpha b,
phi b = 0, which has only the zero solution in I_2^K and in R_infty. So
I_2^K and R_infty are in X^perp. I_1^K is a quotient of X, so it is in
T(X). Both X and I_2^K are extensions of I_1^K by R_infty. If
(T(X), X^perp) were bicompact, this would contradict Lemma 2. A
functorially finite pair is bicompact. ∎

So Proposition 1 does not come from a lack of compact classes that are
not functorially finite: they exist on A, and the question is whether one
of them is cocompact.

## 4. The case j = 0 does not occur, and for j >= 1 the class T is large

Let K' be the Kronecker algebra; write a K'-module as Z = (Z_1, Z_2; alpha,
beta) with alpha, beta: Z_1 -> Z_2. I'_n are its preinjective modules of
dimension vector (n+1,n), and R'_beta = (k,k; 1, beta) for beta in k. Define

    P(X) = (ker a, X_2; v -> vxa, v -> vb)          for an A-module X,
    L(Z) = (Z_1 tensor R, Z_2)                       for a K'-module Z,

where in L(Z): (z tensor 1)a = 0, (z tensor x)a = alpha z,
(z tensor 1)b = beta z, (z tensor x)b = 0. Then L(R'_beta) = Y_beta and
L(I'_0) = (R,0).

**Lemma 4.**

1. Hom_A(L(Z), X) = Hom_K'(Z, P(X)).
2. If Z_2 = alpha Z_1 + beta Z_1 and X_1 a = X_2, then
   Ext^1_A(L(Z), X) = Ext^1_K'(Z, P(X)).
3. P is exact on short exact sequences whose submodule X' has
   X'_1 a = X'_2.
4. Let X satisfy X_2 = X_1 xa. Then alpha is surjective on P(X), the counit
   L(P(X)) -> X is surjective, and if X has no E_1 in its socle then X is
   determined by P(X): X_1 = ker a + X_2 (direct sum) with x = alpha on
   ker a, x = 0 and a = id on X_2, b = beta on ker a, b = 0 on X_2.

Proof. (1) A map L(Z) -> X is given by f: Z_1 -> X_1 and f_2: Z_2 -> X_2
with f(z)a = 0, f_2(alpha z) = f(z)xa, f_2(beta z) = f(z)b. (2) L(Z) is
generated by Z_1 and the kernel W of its projective cover P_1 tensor Z_1
is concentrated at vertex 2, hence projective: W = (a tensor Z_1) + W',
with W' the kernel of <xa,b> tensor Z_1 -> Z_2. So Ext^1_A(L(Z),X) is the
cokernel of Hom(Z_1,X_1) -> Hom(Z_1,X_2) + Hom(W',X_2). The first component
is composition with a, which is surjective with kernel Hom(Z_1, ker a); the
remaining cokernel of Hom(Z_1, ker a) -> Hom(W',X_2) is Ext^1_K'(Z,P(X)),
computed from the resolution 0 -> P'_0 tensor W' -> P'_1 tensor Z_1 -> Z.
(3) Snake lemma for a. (4) Write X_1 = L + Lx + K' (direct) with K' in
ker x and x injective on L. X_2 = (Lx)a; changing L and K' by elements of
Lx gives La = 0 = K'a. So ker a = L + K' + A_0 with A_0 the kernel of a on
Lx, alpha(L) = X_2, and X_1 = ker a + (ker a)x. A_0 is in the socle; if it
is zero, a maps Lx isomorphically to X_2. ∎

**Proposition 5.** In Proposition 1 the case j = 0 does not occur.

Proof. Suppose j = 0, so all Y_beta are in F and X_2 = X_1 xa for X in T.

(i) P(X) is preinjective for X in T. Otherwise, alpha being surjective on
P(X), there is a surjection g: P(X) -> R'_beta with beta in k. With the
decomposition of Lemma 4(4), g_1 vanishes on K' and on A_0, and
l + k' + l'x -> g_1(l)e + g_1(l')ex, with g_2 on X_2, is a surjection
X -> Y_beta. Then Y_beta is in T, a contradiction.

(ii) Let U_n be the module of Lemma 4(4) with P(U_n) = I'_n; it is
L(I'_n) modulo its socle element at vertex 1. If I'_n is a direct summand
of P(X) for some X in T and n >= 1, then U_n is in T: the quotient X^red
of X by its iterated E_1-socle is in T, has no E_1 in its socle, P(X) =
P(X^red) + copies of I'_0 by Lemma 4(3), and U_n is a direct summand of
X^red by Lemma 4(4). A submodule of U_n in T is of the form U' with P(U')
a preinjective submodule of I'_n, so it is 0 or U_n. So U_n is a relative
T-simple of dimension vector (2n+1,n), and these dimensions are bounded by
[Claim 2](../CLAIMS.md#2-bounded-relative-simples-acyclic-dependencies-and-semibrick-obstructions-to-asai).
Let m >= 0 be the largest n with I'_n a summand of some P(X), X in T.

(iii) G = L(I'_m) is in T (an extension of U_m by E_1, or (R,0) if m = 0),
and for X in T, by Lemma 4(2),
Ext^1_A(G,X) = Ext^1_K'(I'_m, P(X)) = D Hom_K'(P(X), I'_{m+2}) = 0,
because P(X) is in add(I'_0,...,I'_m). So G is a nonzero tau-rigid module
with Fac G subset T subset ^perp(tau G). By
[Claim 8](../CLAIMS.md#8-tau-tilting-reduction-preserves-bicompact-counterexamples)
the pair corresponds to a bicompact pair that is not functorially finite
over an algebra with at most one simple module, which does not exist. ∎

**Proposition 6.** In Proposition 1 (so j >= 1 and all Y_beta are in T),
T contains every module X with X_2 = X_1 xa. This class is ^perp(I_1^K);
so F is contained in Filt(Sub I_1^K). Moreover T is contained in
^perp(I_{j+1}^K), and the classes ^perp(I_n^K) increase with n.

Proof. The class of K'-modules Z with L(Z) in T is the left orthogonal of
all P(Y), Y in F, by Lemma 4(1); so it is a torsion class. It contains
R'_beta for all beta in k and I'_0, hence all preinjective modules and all
regular modules in the tubes of the R'_beta; these are exactly the modules
on which alpha is surjective. By Lemma 4(4) every X with X_2 = X_1 xa is a
quotient of L(P(X)) with alpha surjective on P(X). X_2 = X_1 xa means
Hom(X, D(Ae_2/Axa)) = 0, and D(Ae_2/Axa) = I_1^K. I_{j+1}^K is in F. If
Hom(X, I_n^K) = 0 and g: X -> I_{n+1}^K is nonzero, its image is a
K-module with no map to I_n^K, so it is in add(I_0^K,...,I_{n-1}^K), and
such a module does not embed in I_{n+1}^K. ∎

## 5. What is open on A

A counterexample on A has j >= 1, all Y_beta in T, and

    ^perp(I_1^K)  properly inside  T  inside  ^perp(I_{j+1}^K).

^perp(I_1^K) is not compact (proof of Proposition 1(4b)) and
^perp(I_2^K) is not compact (it contains X of Section 3, and I_2^K is in
its torsion-free class). Open: describe the torsion classes between
^perp(I_1^K) and ^perp(I_{j+1}^K) that contain I_j^K, and decide whether
one of them is compact and cocompact.

## Computational check

Hom dimensions used above (End X = k; Hom(X, I_2^K) = 0 = Hom(X, R_infty);
Hom(X, I_1^K) = k; Hom(X, Y_beta) = k for beta = 0, 1, 2;
Hom(Y_beta, P_1) = 0; Hom(DA, A) = 0) were recomputed over Q by a scratch
linear-algebra script, not by the QPA engine and not kept as a durable
result. The proofs above do not depend on it.

## Canonical implications

- New Claim 34: Propositions 1, 3, 5 and 6, Lemmas 2 and 4.
- Asai stays open, including for A.
