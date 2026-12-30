# Regular pencils and surviving largest Jordan blocks

Normalization correction: [the one-step argument in Section 0 of the following note](2026-10-15-101620-matched-negative-rows-and-three-arrow-source-returns.md)
replaces Section 5's incorrect inference from right b=0 to a_i(bx)=0.
The normalized form and all stated conclusions are retained: the inverse
right a_0 removes bx and xa_0 simultaneously.

Date: 2026-10-15T09:57:55+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: two forward arrows, a single paired socle path, and an invertible
right forward action. We first restrict the possible finite LEFT regular
side, then exclude a family by an actual injective-syzygy summand.

## 1. Conventions and the finite-side restriction

Use the two-arrow base

    S=k(0 --a_0,a_1-->1 --b-->0)/(ba_0,ba_1), B=S/(a_1b).

Let h:M->S be crossed with image k a_1b, K=ker h, E=(M->S), and
A=[[S,S],[M,S]] with its actual pairings. Assume right a_0 identifies
K e_0 with K e_1, and the left b-action on K is nonzero. Identify both
columns with H and write

    U=e_0H, V=e_1H, W=ker(b:U->V),
    A_0,A_1:V->W for the left forward maps.

The preceding [invertible-arrow theorem](2026-10-15-093910-invertible-right-arrows-and-the-left-reverse-action-obstruction.md)
proves id(A_A)=infinity. We now prove the necessary conditions

    id(_A A)<infinity implies
    soc(_B H) is supported only at 0,
    rank(b:U->V)=1, dim W=dim V,
    det(A_0+t A_1) is not the zero polynomial.                 (1)

The determinant uses arbitrary bases of W,V. Thus the two maps form a
square regular matrix pencil. This is a necessary condition, not a
finite-side construction. It holds over every field and for all lifts.

## 2. Euler and socle constraints

Put u=dim U, v=dim V. The integer Euler vectors of the two right dg
projectives are

    (2-u,2-u), (1-v,1-v).

The Euler vector of DE is (4-2u,2-2v). Right perfection therefore forces

    u=v+1.                                                  (2)

If the left socle of H is sincere, claim89 makes right dual perfection
imply left dual perfection, contrary to the preceding theorem. If its
socle is supported only at 1, then b:U->V is injective, since every
vector in ker b is a vertex-0 socle vector. This contradicts (2).
Thus the left socle is supported only at 0. In particular v>0 because
bH!=0, and W is this nonzero socle space.

Every K-row cohomology module of any right cell model still has an
invertible right a_0-action and zero right b-action: all its differentials
are right B-linear. Such a module receives no nonzero map from the
right simple L_0.

## 3. Negative cells are unavoidable

Suppose a finite minimal right model of DE had only cell degrees zero
and one. Its highest cells are copies of e_0E, by the left socle just
found. A degree-zero e_0E cell would leave a negative socle cycle with
no incoming differential. Thus the model is

    degree zero: (e_1E)^h;
    degree one:  (e_0E)^z.

Its K-row differential is injective. Hence the scalar a_0,a_1 matrices
are jointly injective. In the B-row this makes the degree-zero kernel
supported only at right vertex 0. The cohomology filtration gives

    0 -> C -> DB -> ker(B-row map) -> 0,

where C is the K-row cokernel. Since dim(DB)e_1=2, we have dim Ce_1=2.
But right b kills C, so it has two copies of L_1 in its socle. It cannot
embed in DB, whose L_1 socle multiplicity is one. The contradiction
proves that the lowest cell degree g is negative.

## 4. The lowest block forces a regular pencil and reverse rank one

All cells of degree g are e_1E: an e_0E cell would leave an unremovable
left-socle cycle in degree g-1. Write p>0 for their number and q for the
e_0E cells in degree g+1. The first K-row map has the form

    F=A_0 tensor X + A_1 tensor Y : V^p -> U^q.              (3)

It is injective. Its image lies in W^q. Every vector of W^q is a K-row
cycle at degree g+1. There is no incoming d_2 from degree g-1, and its
total degree g is negative. Hence (3) must have image exactly W^q:

    F: V^p -> W^q is an isomorphism.                         (4)

The scalar matrices X,Y are jointly injective. The bottom B-row kernel
is therefore precisely L_0^(dim ker X): the e_1 top maps through
 a_0X+a_1Y, whereas its b-multiple maps through a_0b X.
Its only possible later differential has target a K-row cohomology
module. That target has invertible a_0, so receives no nonzero L_0 map.
Negative B-row cohomology cannot survive, and consequently X is
injective. In particular p<=q.

The relation A_1 b=0, together with (2), gives

    rank A_1 <= v-rank b = dim W-1.                         (5)

If p<q, project the multiplicity space k^q onto coker X. Surjectivity
of (4) would make A_1 tensor the induced Y surject onto
W tensor coker X. This forces A_1 surjective, contradicting (5).
Thus p=q. Equation (4) now gives dim V=dim W and rank b=1.

Normalize X to the identity. Over an algebraic closure, an eigenfunctional
of X^(-1)Y projects (4) to A_0+theta A_1 for an eigenvalue theta.
This square map is surjective and hence invertible. Its determinant
polynomial is consequently nonzero already over k. This proves (1)
without an appeal to the classification of Kronecker modules.

For example H=Be_0 direct_sum D(e_0B) has vector (4,3) and rank b=2.
It therefore gives BOTH regular infinities for every coupled right
action identifying the columns and every lift. This closes the new
mixed dimension-36 construction, not merely its sampled matrices.

## 5. A family meeting all the necessary conditions

Let V have dimension n, let J,N be commuting nilpotent endomorphisms,
and choose 0!=v_0 in ker J intersect ker N. Let W be a copy of V,
with w(v) denoting the copy of v. Give H the left action

    e_0H=kp direct_sum W, e_1H=V,
    bp=v_0, bW=0, a_0v=w(v), a_1v=w(Jv).                    (6)

Choose lambda in k and beta,alpha in V. Set K e_0=K e_1=H, with right
 a_0=1, b=0, and right a_1=Phi given by

    Phi(v)=lambda v+Nv, Phi(w(v))=lambda w(v)+w(Nv),
    Phi(p)=lambda p+w(beta).                              (7)

The commuting and annihilator conditions make Phi left B-linear.
Use a primitive x with h(x)=a_1b and normalized actions

    bx=xa_0=0, xa_1=w(alpha) in K e_1.                    (8)

These are actual crossed data. Every compatible lift has this form:
right b=0 forces a_i(bx)=0, and injectivity of left a_0 gives bx=0;
then xa_0 lies in W and can be removed using the invertible right a_0.
The remaining alpha is arbitrary. The ordinary dimension is 24+4n.

Let d>=1 be the nilpotency index of N. If

    N^(d-1)V is not contained in k v_0,                    (9)

then BOTH regular injective dimensions are infinite. More precisely,
the upper regular module R_d with a_0=1, a_1=lambda+J_d(0), b=0
has infinite pd and is a direct summand of Omega_A^2 D(Ae_1).
Condition (9) says that the largest Jordan size of N survives in
V/k v_0. It is meaningful over every field because N is nilpotent.

## 6. The rank-one regular source has infinite pd

Write R_lambda for the upper module (k --1,lambda--> k), b=0,
and Q_i=e_iA, P_i=f_iA. The projective vectors are

    Q_0=(3,2,3,2), Q_1=(1,1,1,1),
    P_0=(n+2,n+1,3,2), P_1=(n,n,1,1).

They annihilate (1,-1,-1,1), while the upper simple L_0 does not.
Thus pd L_0=infinity.

If lambda=0 and R_0 were perfect, every upper regular module with
nilpotent a_1 and invertible a_0 would be perfect, by its finite
filtration with factors R_0. This includes U=e_0K. The actual sequence

    0 -> U -> P_0 --g--> Q_0 -> bar(e_0B) -> 0

would make bar(e_0B) perfect. But the inflated B-sequence

    0 -> L_0 direct_sum L_1 -> bar(e_0B) -> R_0 -> 0

would then make L_0 perfect, a contradiction. All these are sequences
of actual ordinary modules; no splitting of a_0b inside Q_0 is used.

If lambda!=0, the minimal cover of Omega R_lambda is P_0 direct_sum Q_1,
with generators g and a_1-lambda a_0. The kernel contains P_1, via

    g(c_1-lambda c_0) - (a_1-lambda a_0)tau.

On its negative part this map is J-lambda, an isomorphism V->W.
The lower ordinary part injects through the tau coordinate. Modulo this
projective submodule, the remaining negative quotient is U/W=R_lambda.
There are no remaining upper b or primitive x coordinates: lambda!=0
makes (a_1-lambda a_0)b generate the unpaired a_0b path. Thus

    0 -> P_1 -> Omega_A^2 R_lambda -> R_lambda -> 0.         (10)

The same kernel calculation as in the
[corrected source-return proof](2026-10-15-092039-regular-source-returns-correct-and-extend-the-coupled-action-theorem.md)
uses only J-lambda invertible and U/W=R_lambda; no scalar action on V
is needed. Equation (10) contradicts every finite positive pd, and
R_lambda is nonprojective because it has only upper support. Therefore
R_lambda has infinite pd for every lambda.

If R_d were perfect, take the cone of a_1-lambda on it in the exact
subcategory of upper regular modules, equivalent to finite-dimensional
k[t]-modules. This cone is R_lambda direct_sum R_lambda[1] in its
bounded derived category, since k[t] has global dimension one.
The exact inclusion into A-modules preserves that splitting. It would
make R_lambda perfect. Hence pd R_d=infinity as well.

## 7. The actual second-injective-syzygy section

Put I=D(Ae_1). Select the n copies of P_0 in its minimal cover indexed
by the duals of the left-socle vectors w(v_i). In its first kernel,
the independent f_1 top vectors are, for f in a basis of V^*,

    F_f = c_1 in coordinate f - c_0 in coordinates J^*f.

The c_1 coefficients show these are independent top classes. They
supply n selected P_1 copies in the next cover. Other cover summands
do not change these coordinates.

For C in End_k(V), put eta_C=sum_i C(v_i) in the selected F_(v_i^*)
coordinates, with its right a_0 mate. Its differential is the tensor
corresponding to JC-CJ. Thus eta_1,eta_N,...,eta_(N^(d-1)) are cycles,
linearly independent, and together give an actual copy of R_d in
Omega_A^2 I. All products with forward bridges vanish.

By (9), V/k v_0 has a Jordan block of size d. Choose a k[t]-linear
surjection

    q: V/k v_0 -> k[t]/(t^d)

and u in V with q(u mod k v_0)=1, where t acts by N. Read the selected
P_1 coordinates with the coefficients of u, then apply q to their
negative V entries modulo k v_0, and kill their ordinary d entries.
This is an A-linear map on their radicals. It respects right a_0,a_1;
the only incoming negative action from d is dp=v_0, which q kills,
and dx=0. Minimality puts the second kernel in these radicals.
The resulting map rho satisfies

    rho(eta_(N^j))=t^j, 0<=j<d.

It retracts the displayed R_d. This proves its direct-summand assertion
and id(_A A)=infinity. The preceding invertible-arrow theorem proves
the opposite infinity. Neither proof depends on alpha or beta.

## 8. The rectangle is closed; a single largest block remains

Take V=k[s,t]/(s^2,t^2), J=multiplication by s, N=multiplication by t,
and v_0=st. Its dimension is four, and NV=span(t,st) is not contained
in k st. The entire dimension-40 family (6)--(8), for every lambda,
alpha,beta and every field, therefore has both regular infinities.
This includes the genuinely independent commuting-operator repair.
Two disposable GF(5) checks at lambda=0,1, alpha=beta=1 found the stated
R_2 summand in a second I_1 kernel of vector (39,28,39,28). The proof
above, rather than these checks, supplies the unrestricted result.

Condition (9) fails when N has a unique largest block whose last image
is k v_0. The old internal Jordan family is one such case. New examples
include J=0 with N a single size-two block (dimension32), and J=N^2
with N a single size-three block (dimension36), always v_0 its last
image and beta its cyclic generator. These meet (1) and escape (9).
Their RIGHT regular dimensions are infinite by the preceding theorem;
the LEFT dimensions remain open. These are eligible finite-side tests,
not constructed finite duals.

## 9. Disposable computation scope

All probes used qpa-rust 0.2.1 over exact GF(5), after a successful
preflight. They are scratch evidence only:

* coupled_projective28.py completed nine parameter points on both sides
  through degree seven; Section 4 of the preceding note proves their
  uniform exclusion.
* mixed36.py completed nine right-injective profiles through degree six;
  reverse rank two excludes their whole family by (1).
* regular_core.py completed six J=0,size-two-N profiles through degree six.
  Its first dimension-40 deep-prefix case was stopped once the structural
  source argument applied. No completed rectangle prefix is claimed.
* power-core36.jsonl contains six J=N^2,size-three-N profiles through degree
  five. Each retained two nonprojective right injectives. These prefixes
  give no left regular infinity or finite bound.

The stopped rectangle process exited with code143; no job remains running.
Scratch directory: .research-scratch/gorenstein-symmetry-counterexample/
2026-10-15-internal-jordan-dual/. No data/ file was produced.

## Canonical implications

Strengthen the invertible-arrow theorem with (1), including the uniform
rank-two mixed-column exclusion. Add the independent largest-block
source criterion (9) with its exact syzygy section. Close the rectangle
family over every field and lift. Keep the unique-largest-block inputs
open only in the finite LEFT regular orientation. No qualifying finite
regular side or GSC counterexample has been established.
