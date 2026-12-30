# Rigidity over central polynomial deformations

Date: 2026-09-26T06:23:42+09:00
Agent: codex
Status: proved/agent; author checked, not independently or owner-checked
Scope: finite-dimensional algebras and finite left modules over the stated fields

## The extension and its relation to existing results

Let R be a finite-dimensional algebra over any field, and let

```text
f(t)=t^n+c_(n-1)t^(n-1)+...+c_0 in Z(R)[t],  n>=2,
S=R[t]/(f(t)).
```

A module is rigid when its first self-Ext is zero.

1. Every rigid S-module is a direct summand of a module induced from R.
2. If all c_i are nilpotent, induction gives a bijection on isomorphism
   classes of rigid R-modules and rigid S-modules. It preserves and
   reflects indecomposability and projectivity. In this case every finite
   Auslander--Reiten test, including the first-degree test, is equivalent
   for R and S.
3. More generally, those Auslander--Reiten tests are equivalent whenever
   f splits into linear factors after reduction modulo the radical of
   the center of each block of R. This includes every monic central f
   over an algebraically closed field.
4. If k is perfect of characteristic p>0, the rigid-module bijection in
   assertion 2 holds for every central root extension
   S=R[t]/(t^(p^r)-a), with a in Z(R) and r>=1. No nilpotence of a
   is required in this assertion.

Here a finite Auslander--Reiten test through degree q asserts that
Ext^i(X,X direct_sum R)=0 for 1<=i<=q forces X projective; q=infinity
means all positive degrees. All assertions about these tests include
q=1. For self-injective R, the regular Ext condition is automatic,
so the same transfers apply to the corresponding Tachikawa-II tests.

The case f=t^n of the rigid-module classification was already proved,
with only first self-Ext vanishing in every characteristic, in
[homological-implications:169](../../homological-implications/CLAIMS.md#169-rigid-modules-and-arc-under-toral-truncated-extensions).
Its [proof](../../homological-implications/notes/2026-09-13-080318-rigid-modules-over-toral-truncated-extensions.md),
section 4, supplies the dimension argument used below. That earlier
result also treats noncentral toral skew extensions, which are not
subsumed here. The campaign's preceding
[commutator note](2026-09-26-060946-self-extension-descent-through-central-polynomial-extensions.md)
gives independent quantitative Ext comparisons and the exact sequence
for general f. Its weaker truncated-polynomial classification is not
a new catalog prerequisite alongside claim 169. The nonhomogeneous
extension proved here uses both mechanisms and removes the degree-two
assumption from the relative-projectivity conclusion.

## A dimension criterion for splitting the left end

Suppose an algebra has an exact sequence of finite modules

```text
0 -> X --j--> U -> V -> X -> 0,
Ext^1(X,X)=0.
```

Let K be the image of U->V and set

```text
e=dim End(X),  h_U=dim Hom(U,X),  h_V=dim Hom(V,X).
```

Applying Hom(-,X) to 0->K->V->X->0 gives
dim Hom(K,X)=h_V-e. The kernel of Hom(U,X)->Hom(X,X) is Hom(K,X),
so the image of restriction along j has dimension

```text
e+h_U-h_V.                                                (1)
```

In particular h_U<=h_V. Equality makes the restriction onto; the
identity of X extends to a retraction U->X. Thus

```text
h_U=h_V and Ext^1(X,X)=0 => j splits.                      (2)
```

Neither middle term needs to be projective, injective, or acyclic for
Hom(-,X). The only Ext vanishing used is the displayed first self-Ext.

## Relative projectivity for all central monic polynomials

Let M be an S-module, V its restriction to R, and N the action of t.
The exact sequence from the commutator note is

```text
0 -> M -> P --(t tensor 1-1 tensor N)--> P -> M -> 0,
P=S tensor_R V.                                           (3)
```

The left map is the divided difference (f(t)-f(N))/(t-N), applied
to 1 tensor v. Its coefficient of t^(n-1) is v. The right map is
the action map. The coefficient recurrence proves exactness for
every monic f with central coefficients, with no characteristic or
projectivity assumption.

The two middle terms in (3) are the same module, so (2) immediately
implies that every rigid M is a summand of P. This proves assertion 1.
It also explains why the higher Ext comparison was unnecessary for
relative projectivity in the truncated case.

## Central nilpotent coefficients

Assume each c_i is nilpotent. Let X be an indecomposable R-module
and E=End_R(X), a finite-dimensional local algebra. Write c_(i,X) for
the action of c_i on X. It is central in E and belongs to rad E,
since it is nilpotent. There is an isomorphism of algebras

```text
End_S(S tensor_R X)
  ~= E[t]/(t^n+c_(n-1,X)t^(n-1)+...+c_(0,X)).               (4)
```

The variable acts by multiplication by t and an element of E acts by
its induction. The formula follows by writing an S-endomorphism on
1 tensor X in the R-basis 1,t,...,t^(n-1); these n coefficients are
arbitrary endomorphisms of X.

The ideal in (4) generated by rad E is nilpotent. Modulo it, the
algebra is (E/rad E)[t]/(t^n), which is local. Hence (4) is local,
and induction preserves indecomposability. It also reflects isomorphism
classes: restriction of S tensor_R X is X^n, so an isomorphism of
two induced modules gives X^n~=Y^n and then X~=Y by Krull--Schmidt.

By assertion 1, a rigid M is a summand of an induced module. Decompose
that inducing module into indecomposables; their inductions remain
indecomposable. Krull--Schmidt now gives

```text
M ~= S tensor_R X                                          (5)
```

for a unique R-module X up to isomorphism. It can be recovered by
taking the nth Krull--Schmidt root of the restriction of M. For a
nonhomogeneous f, M/tM is generally NOT X: there need not be an
augmentation S->R.

Since S is free as an R-bimodule on a central basis, exact induction
and adjunction give, for all finite X,Y and every i>=0,

```text
Ext_S^i(S tensor_R X,S tensor_R Y) ~= Ext_R^i(X,Y)^n,
Ext_S^i(S tensor_R X,S) ~= Ext_R^i(X,R)^n.                 (6)
```

Thus rigidity of an induced module is equivalent to rigidity of X.
Induction preserves and reflects projectivity, and in fact preserves
projective dimension including infinity: induction gives one
inequality, while restriction and X as a summand of X^n give the other.
This proves the rigid-module bijection and all finite and all-degree
ARC equivalences in assertion 2.

## Splitting the residual central polynomial

First suppose R is a single block. Its center C is a commutative
Artinian local algebra; write m=rad C and l=C/m. Assume

```text
bar f(t)=product_lambda (t-lambda)^(n_lambda) in l[t]
```

with the lambda distinct. Let D=C[t]/(f). The ideal mD is nilpotent.
The central idempotents of

```text
D/mD ~= product_lambda l[t]/((t-lambda)^(n_lambda))
```

lift to D, giving a product D=product_lambda D_lambda. Each D_lambda
is a finite projective C-module, hence free because C is Artinian local;
its rank is n_lambda. Choose a lift b_lambda in C of lambda and let
u_lambda be the component of t-b_lambda in D_lambda. The elements

```text
1,u_lambda,...,u_lambda^(n_lambda-1)
```

form a basis modulo m and therefore a C-basis. Expressing
u_lambda^(n_lambda) in that basis yields

```text
D_lambda ~= C[u]/(h_lambda(u)),
h_lambda(u)=u^(n_lambda)+sum_(j<n_lambda) d_j u^j,
d_j in m.                                                 (7)
```

For clarity, the elementary facts used here are unaffected by
inseparability of l/k. Idempotents lift through a nilpotent ideal in
a commutative ring: starting from a lift a of an idempotent, 2a-1
is a unit modulo the nilpotent error, and Newton correction reduces
a^2-a to its square; finite iteration removes it. An idempotent
summand of C^n is projective. Lifting a residue-field basis gives a
surjection from a finite free module; the projective splitting and
Nakayama's lemma kill the remaining kernel. No field section l->C
is needed.

Central base change gives an algebra decomposition

```text
S=R tensor_C D ~= product_lambda S_lambda,
S_lambda ~= R[u]/(h_lambda(u)).                            (8)
```

Every coefficient d_j in (7) is a central nilpotent element of R.
Assertion 2 applies to each factor; a degree-one h gives a factor
isomorphic to R. Thus rigid S-modules are parametrized by independent
rigid R-modules X_lambda through the inductions into S_lambda. The
modules X_lambda need not be mutually Ext-orthogonal. Projectivity
and the ARC hypotheses are checked factor by factor, giving
ARC_q(S)<=>ARC_q(R) for every q>=1 and q=infinity.

For general R, first decompose it by its primitive central idempotents
and apply (7)--(8) to each block. ARC_q for a product is the conjunction
of ARC_q for its factors, which proves assertion 3. Over an algebraically
closed k, the residue field of each block center is k and every bar f
splits, giving the stated unrestricted central-polynomial case.

This proof does not claim self-orthogonality of the entire restriction
of an arbitrary S-module. Distinct factors in (8) can have nonzero
mixed Ext after restriction. The projectivity argument works on each
factor separately.

## Purely inseparable root extensions over perfect fields

Let k be perfect of characteristic p, a in Z(R), and m=p^r. The
residue field of the center of each block is a finite extension of k,
hence perfect. In that residue field,

```text
t^m-bar a=(t-lambda)^m
```

for a unique lambda. Choose a lift b of lambda in the block center.
Then a-b^m lies in its radical, and in characteristic p the substitution
u=t-b gives

```text
R[t]/(t^m-a) ~= R[u]/(u^m-(a-b^m)).                       (9)
```

The new constant coefficient is central and nilpotent. One can choose
b independently in the finitely many blocks and combine the choices
centrally. Assertion 2 therefore applies to the whole extension and
proves assertion 4. This includes every finite field and its algebraic
closure, so it applies to the campaign's current field choice.

The perfectness assumption in assertion 4 is not needed for the
characteristic-two Ext comparison or ARC equivalence proved in the
commutator note. Those retain their original arbitrary-field scope.
For arbitrary p over imperfect fields, that note's two-degree bound
and all-degree ARC equivalence also remain valid.

For all extensions here, coefficient extraction in degree n-1 is
a Frobenius functional over R. Thus self-injectivity is preserved and
reflected, as proved in the commutator note. This justifies replacing
ARC by the corresponding self-Ext-only projectivity test when the
base is self-injective.

## The canonical endomorphism quotient fails the dimension criterion

The extension argument does not apply automatically to the canonical
endomorphism algebra in the general conjecture. Let Gamma be symmetric,
N=Gamma direct_sum M, A=End_Gamma(N) with ordinary composition, and let
e project onto Gamma. Put B=A/AeA. Its evaluation sequence is

```text
0 -> DB -> DA -> A -> B -> 0.                              (10)
```

In contrast to (3), the two middle terms have different Hom dimensions
into B:

```text
Hom_A(DA,B)=0,       dim Hom_A(A,B)=dim B.                  (11)
```

To prove the first identity, embed N into a finite sum of copies of
Gamma, possible because Gamma is an injective cogenerator. Applying
Hom_Gamma(N,-) embeds the right regular A-module into (eA)^r for
some r. Dualizing gives a surjection D(eA)^r->DA. Symmetry of Gamma
identifies D(eA) with Ae, so DA is generated by Ae. Since eB=0,
Hom_A(DA,B)=0. The second identity is evaluation at 1.

The quotient B is rigid even without positive self-orthogonality of
N: the ideal AeA is generated on the left by Ae, so Hom_A(AeA,B)=0;
apply Hom_A(-,B) to 0->AeA->A->B->0. If B is Frobenius, then DB~=B
as left modules and (10) has the endpoint shape of the dimension
criterion. Nevertheless its difference h_U-h_V is -dim B. Formula
(1) gives restriction-map rank zero, not a splitting.

The full self-orthogonality hypothesis on N does not change (11).
Thus the new argument supplies no dimension equality at this canonical
reduction. Establishing the universal Auslander--Gorenstein conclusion
still requires another step; the polynomial presentations proved here
have not been obtained for arbitrary algebras or these endomorphism
hosts.

## Canonical implications

Strengthen the campaign's central-polynomial claim by the rigidity
criterion, nilpotent-coefficient classification, residual splitting,
and perfect-field root conclusion. Retain its independently useful
quantitative Ext comparisons. Cite homological-implications:169 for
the earlier central truncated classification instead of maintaining a
competing weaker prerequisite. The full campaign stays active and open;
no literature novelty, independent audit, or universal resolution is
claimed.
