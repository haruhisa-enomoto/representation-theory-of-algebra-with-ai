# Self-extension descent through central polynomial extensions

Date: 2026-09-26T06:09:46+09:00
Agent: codex
Status: proved/agent; author checked, not independently or owner-checked
Scope: finite-dimensional algebras and finite left modules over the stated fields

## Statements

Let R be a finite-dimensional algebra over any field k, let n>=2, and put
S=R[t]/(t^n), with t central. For a finite S-module M write V for its
restriction to R. For every i>=1,

```text
dim Ext_R^i(V,V)
  <= (2n-1)(dim Ext_S^i(M,M)+dim Ext_S^(i+1)(M,M)).       (1)
```

There is also a natural comparison

```text
Ext_R^i(V,R) ~= Ext_S^i(M,S).                            (2)
```

In particular, two consecutive zero self-Ext groups descend to a zero
self-Ext group in the lower degree. More strongly,

```text
Ext_S^1(M,M)=Ext_S^2(M,M)=0
  => M ~= S tensor_R X for an R-module X.                (3)
```

Here X is unique up to isomorphism and can be recovered as M/tM. For an
induced module, self-Ext and regular Ext in each degree over S are n
copies of the corresponding groups over R. Thus induction bijects the
isomorphism classes of modules with self-Ext vanishing through q over
R and S, for every q>=2, including all positive degrees.

In characteristic two, when n=2^r with r>=1, there is a stronger estimate:

```text
dim Ext_R^i(V,V) <= n dim Ext_S^i(M,M),  i>=1.            (4)
```

Then (3) needs only Ext_S^1(M,M)=0. In particular every rigid module over
R[t]/(t^(2^r)) is induced from a unique rigid R-module.

For q a positive integer, write ARC_q(R) for the assertion that
Ext_R^i(X,X direct_sum R)=0 for 1<=i<=q forces every finite X to be
projective. ARC_infinity uses all positive degrees. The consequences are

```text
ARC_q(R) <=> ARC_q(R[t]/(t^n)),  q>=2 or q=infinity;      (5)
```

and, in characteristic two with n a power of two, (5) also holds for q=1.
When R is self-injective, the same statements hold with only self-Ext
in the hypotheses: these are the corresponding finite and all-degree
forms of Tachikawa's second conjecture.

Sections below also prove descent for central purely inseparable root
extensions, and, over an algebraically closed field, all monic central
polynomial extensions. None of these statements supplies a central
polynomial presentation for an arbitrary algebra. The universal
Auslander--Gorenstein conjecture remains open.

## An exact sequence for every monic central polynomial

Temporarily let

```text
f(t)=t^n+c_(n-1)t^(n-1)+...+c_0 in Z(R)[t],
S=R[t]/(f(t)),
N:V->V the R-linear action of t on M,
P=S tensor_R V.
```

Set c_n=1. The operators t tensor 1 and 1 tensor N commute on P.
Define S-linear maps

```text
mu:P->M,        mu(s tensor v)=s v,
delta:P->P,     delta=t tensor 1 - 1 tensor N,
j:M->P,         j(v)=sum_(b=1)^n sum_(a=0)^(b-1)
                         t^a tensor c_b N^(b-1-a)v.
```

The formula for j is the divided difference
(f(t)-f(N))/(t-N), applied to 1 tensor v. It gives an exact sequence

```text
0 -> M --j--> P --delta--> P --mu--> M -> 0.             (6)
```

Indeed, f(N)=0, so delta j=0; the same identity gives t j(v)=j(Nv),
which checks S-linearity. The coefficient of t^(n-1) in j(v) is v,
so j is injective. Write a general element of P as
sum_(a=0)^(n-1) t^a tensor v_a. The equations for its membership in
ker delta are

```text
v_(a-1)=N v_a+c_a v_(n-1),       1<=a<=n-1,
N v_0+c_0 v_(n-1)=0.
```

The first equations determine every coefficient from v_(n-1); the last
then follows from f(N)=0. Hence ker delta=j(M). Finally mu is onto,
mu delta=0, and both im delta and ker mu have dimension (n-1) dim M.
This proves (6). Put K=im delta=ker mu.

For f=t^n-a with a central, the inclusion simplifies to

```text
j(v)=sum_(b=0)^(n-1) t^b tensor N^(n-1-b)v.              (7)
```

These are actual module sequences. P is projective over S only when
V is projective over R; no such assumption has been made.

## Frobenius adjunction and the commutator on Ext

Let lambda:S->R extract the coefficient of t^(n-1). It is an R-bimodule
map, and the pairing (s',s) |-> lambda(s's) is perfect. In the basis
1,t,...,t^(n-1), the entry at (a,b) is zero when a+b<n-1 and is one
when a+b=n-1. Reversing columns gives a triangular matrix with unit
diagonal, so it is invertible over R.

Consequently induction and coinduction agree, through

```text
theta:S tensor_R V -> Hom_R(S,V),
theta(s tensor v)(s')=lambda(s's)v.                       (8)
```

Here Hom_R uses left R-linear maps; S acts by precomposition with right
multiplication on its argument. Restriction of an S-projective is
R-projective. Applying (8) to a projective resolution therefore gives

```text
Ext_S^i(M,P) ~= Ext_R^i(V,V)=:E_i,
Ext_S^i(M,S) ~= Ext_R^i(V,R).                             (9)
```

Under the first isomorphism the map induced by delta is

```text
D_i=N^* - N_* : E_i -> E_i,                              (10)
```

where N^* is the action in the source and N_* the action in the target.
They commute. To check the direction and sign, let Q be an S-projective
resolution of M. The adjunction on cochains sends h:Q->P to lambda h.
Since h is S-linear,

```text
lambda(delta h)(x) = (lambda h)(t x)-N((lambda h)(x)).    (11)
```

Multiplication by t on Q restricts to an R-linear chain map lifting N.
Thus (11) proves (10) on Ext, without assuming V projective.

Set U_i=Ext_S^i(M,M). Splitting (6) at K gives two long exact sequences,
whose relevant portions are

```text
E_i --alpha_i--> Ext_S^i(M,K) -> U_(i+1),
Ext_S^i(M,K) --beta_i--> E_i -> U_i.
```

The composite beta_i alpha_i is D_i. It follows that

```text
dim coker D_i <= dim U_i+dim U_(i+1).                    (12)
```

For completeness, E_i/im(beta_i alpha_i) maps onto E_i/im beta_i;
its kernel is a quotient of coker alpha_i. This proves the inequality
even when none of the displayed maps is onto.

If D_i^ell=0, the filtration by powers of D_i gives

```text
dim E_i <= ell dim coker D_i.                            (13)
```

Indeed, each quotient D_i^a E_i/D_i^(a+1) E_i is an image of
E_i/D_i E_i. Combining (12) and (13) is the descent mechanism.

For f=t^n, both N^* and N_* have nth power zero, so
D_i^(2n-1)=0 in every characteristic. This proves (1).

## Relative projectivity and the induced-module conclusion

Continue with f=t^n. If U_1=U_2=0, (1) implies E_1=0. Ordinary
induction adjunction, in the other variable, gives

```text
Ext_S^1(P,M) ~= Ext_R^1(V,V)=0.
```

Apply Hom_S(-,M) to 0->K->P->M->0. Its long exact sequence contains

```text
Ext_S^1(P,M) -> Ext_S^1(K,M) -> Ext_S^2(M,M).
```

Both outside groups vanish. Hence 0->M->P->K->0 splits, and M is a
direct summand of an induced module. This conclusion does not require
V projective or R self-injective.

If X is an indecomposable finite R-module, then

```text
End_S(S tensor_R X) ~= End_R(X)[t]/(t^n)                 (14)
```

with ordinary composition. The algebra on the right is local: its
quotient by the nilpotent ideal generated by rad End_R(X) and t is the
division algebra End_R(X)/rad End_R(X). Thus induction preserves
indecomposability. Decompose V into indecomposables and use
Krull--Schmidt on the split inclusion M into S tensor_R V. This proves
(3). Taking the quotient by t proves uniqueness of X.

For any finite R-module X, exact induction and adjunction give

```text
Ext_S^i(S tensor_R X,S tensor_R X) ~= Ext_R^i(X,X)^n,
Ext_S^i(S tensor_R X,S) ~= Ext_R^i(X,R)^n.                (15)
```

Induction preserves projectivity and reflects it: restriction of an
induced module is X^n, and restriction of an S-projective is
R-projective. Equations (3) and (15) prove (5), including its finite
q>=2 assertion. The converse direction uses (15) alone.

There is also a useful observation for the general polynomial (6).
If V is R-projective, P is S-projective, so
Ext_S^1(K,M)~=Ext_S^2(M,M). Therefore

```text
V projective and Ext_S^2(M,M)=0 => M projective.          (16)
```

## Characteristic two: a self-extension and no degree loss

Suppose char k=2 and S=R[t]/(t^2-a), with a in Z(R). For every M, (7)
itself gives a short exact sequence

```text
0 -> M --j--> S tensor_R V --mu--> M -> 0,
j(v)=t tensor v+1 tensor Nv.                             (17)
```

The kernel of mu consists precisely of these elements. S-linearity
uses N^2=a; the sign in characteristic two is essential.

The long exact sequence from Hom_S(M,-), together with (9), contains

```text
U_i -> E_i -> U_i,
```

and therefore dim E_i<=2 dim U_i for every i>=1. If U_1=0, (17) splits.
If V is projective as well, its middle term is projective and M is
projective. These facts and (15), which also holds for any monic central
polynomial, prove

```text
ARC_q(R) <=> ARC_q(R[t]/(t^2-a))                         (18)
```

for every q>=1 and for q=infinity.

Iterate quadratic extensions by adjoining successive square roots of
the central variable. This constructs R[t]/(t^(2^r)-a) from R in r
steps, so

```text
dim Ext_R^i(V,V) <= 2^r dim Ext_S^i(M,M),
ARC_q(R) <=> ARC_q(S),  q>=1 or q=infinity.              (19)
```

No perfectness or algebraic closure of k is required.

For a=0, a rigid module is actually induced from R, as claimed above.
To see this throughout the tower, write a step as B=A[t]/(t^2-u),
where u is central and nilpotent. Splitting (17) makes a rigid B-module
a summand of an induced A-module. For an indecomposable A-module X,
with local endomorphism algebra E, the induced endomorphism algebra is

```text
E[t]/(t^2-u_X),                                         (20)
```

where u_X is the central nilpotent endomorphism induced by u. Modulo
rad E this is (E/rad E)[t]/(t^2); the kernel is nilpotent. Thus (20)
is local, and induction preserves indecomposability at this step.
Krull--Schmidt makes the rigid module induced; (15) makes the module
below it rigid. Repeating reaches R. Transitivity of induction and
the quotient by t give the stated classification and uniqueness.

## Other central polynomial extensions

In characteristic p>0, take f=t^(p^r)-a, r>=1, with a central. Formula
(10) satisfies

```text
D_i^(p^r)=(N^(p^r))^*-(N^(p^r))_*=a^*-a_*=0.           (21)
```

The last equality holds already on the restricted resolution: for an
R-linear map h, h(a x)=a h(x). The centrality of a makes multiplication
by a an R-linear chain map. Consequently (1) holds with coefficient
p^r in place of 2n-1, and (2) still holds. It follows from (16) that

```text
ARC_q(R) => ARC_(q+1)(S),  q>=1,
ARC_q(S) => ARC_q(R),
ARC_infinity(R) <=> ARC_infinity(S).                    (22)
```

For p=2, (19) is stronger and has no degree loss. The relative
projectivity argument also applies in (21): U_1=U_2=0 makes M a
summand of an induced module. For general nonzero a, no classification
of such summands as entire induced modules is asserted here.

Finally, let k be algebraically closed and f any monic polynomial in
Z(R)[t] of degree at least two. Decompose M into generalized scalar
eigenspaces for the central operator N:

```text
M=direct_sum_lambda M_lambda.
```

These are S-submodules. On each M_lambda, N-lambda is nilpotent, so
the commutator (10) is nilpotent. The regular Ext comparison (9) and
self-Ext hypotheses pass to each summand. Equations (12)--(13) thus
give the required R-self-Ext vanishing on each restricted M_lambda.
Apply ARC_q(R) and then (16) separately to the summands. This proves
all three assertions in (22) for every such f over k.

This argument does not claim that the restriction of the whole M
is self-orthogonal: it need not control mixed R-Ext between different
generalized eigenspaces. Componentwise projectivity is sufficient.

## Self-injectivity and relevance to the campaign

Every monic central extension above is Frobenius over R. If R is
left self-injective, (8) shows that S is left self-injective, since
coinduction preserves injectives. Conversely, (15) with target S
shows that left self-injectivity of S forces Ext_R^1(X,R)=0 for every
finite X. The same argument for opposite algebras handles the right
side. Hence S is self-injective exactly when R is.

In this case the regular Ext conditions in ARC_q are automatic, so
all the stated transfers also apply to self-Ext projectivity tests.
For symmetric R, its ordinary trivial extension is R[t]/(t^2).
The result gives an exact descent of the hypothetical self-orthogonal
obstruction in that case, beyond the earlier theorem which assumed
projectivity on restriction to R.

The universal equivalence of the campaign target with universal ARC
and Tachikawa statements is recorded in
[homological-implications:27](../../homological-implications/CLAIMS.md).
It is not a dependency of the elementary extension argument. A proof
of ARC for the base R is still needed to conclude it for S; an
arbitrary algebra has not been expressed as one of these extensions.
No claim of literature novelty is made.

## Canonical implications

Add the self-extension descent and induced-module classification to
the campaign's claim catalog, with status proved/agent. Record the
characteristic-two improvement and the exact preservation of the
remaining ARC/TC2 obstruction. Preserve the full campaign target,
its active status, and its unresolved universal scope.
