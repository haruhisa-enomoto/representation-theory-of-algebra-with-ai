# The biserial converse from the weighted upper bound

Date: 2026-09-10T13:06:16+09:00
Agent: Codex (GPT-6)

## Result and scope

Status: `proved/agent`; the new proof assembly and direct derivation below
have not been independently reviewed or formalized.

The special-biserial converse in the magnitude proof can be deduced from
an upper bound, followed by the already established general lower bound.
For a representation-finite algebra A over an algebraically closed field,
write

```text
sigma(A)=chi(mod A)-rank(A)=2(N(A)-rank(A))-a(A),
```

where N counts indecomposables and a counts AR arrows with multiplicity.
The weighted mesh identity from Claim 1 implies

```text
alpha(A)<=2  implies  sigma(A)<=0.                       (1)
```

Here alpha is the maximum number of indecomposable middle occurrences in
an almost-split sequence. The Skowronski--Waschbusch reduction and
projective-injective socle rejection extend (1) to every representation-finite
biserial algebra. Once the general inequality sigma>=0 has been proved,
the converse follows immediately.

This is a shorter converse inside the assembled magnitude proof. It is
not an independent proof of the special-biserial equality before the
general inequality. It removes the explicit string-module analysis and
the Butler--Ringel bijection between ordinary arrows and one-middle
meshes from this route. The structural Skowronski--Waschbusch input and
socle rejection remain in use.

## 1. The weighted identity from maps to simples

Use finite-dimensional right modules. Let S be the direct sum of one
representative of each simple module, let n=rank(A), and put

```text
t_X=dim_k Hom_A(X,S)=length(top X).
```

For each indecomposable X use its left almost-split sequence
X -> theta^- X -> tau^- X. At an injective X this means the usual
left almost-split map X -> X/soc X with tau^- X=0.
Applying Hom_A(-,S), left exactness and the left almost-split factorization
property give

```text
0 -> Hom_A(tau^- X,S) -> Hom_A(theta^- X,S)
  -> rad_(mod A)(X,S) -> 0.                             (2)
```

Indeed, the image consists exactly of radical maps from X to S. The
injective case also satisfies (2), using the quotient by its socle. The
dimension of rad(X,S) is t_X-1 if X is simple and t_X otherwise, since the
endomorphism ring of a simple is k. Consequently

```text
t_X - t_(theta^- X) + t_(tau^- X) = [X is simple].       (3)
```

Sum (3) over all indecomposables. Translation bijects noninjectives with
nonprojectives, and each arrow into Y contributes t_Y to the middle-term
sum. Thus

```text
n = sum_Y (1+[Y nonprojective]-indeg(Y)) t_Y.            (4)
```

Let ell count the arrows entering projectives. Each indecomposable
projective has t_Y=1, so their contribution in (4) is n-ell. At a
nonprojective Z, indeg(Z)=alpha(Z). We obtain

```text
sum_(Z nonprojective) t_Z(2-alpha(Z)) = ell.             (5)
```

Subtract (5) from the unweighted AR-count formula
sigma(A)=sum_(Z nonprojective)(2-alpha(Z))-ell. This gives Claim 1's
identity by ordinary almost-split factorization:

```text
sigma(A)=sum_(Z nonprojective)(t_Z-1)(alpha(Z)-2).        (6)
```

The dual derivation gives the version using length(soc(tau Z)). This
derivation makes no use of the general magnitude inequality. It provides
an alternative to the inverse-Hom-matrix proof in the
[original weighted-identity note](2026-08-21-003534-magnitude-weighted-mesh-identities.md).

## 2. An immediate upper bound for two-middle-term categories

Assume alpha(A)<=2. Since every almost-split sequence has nonzero middle
term, its number of middle occurrences is one or two. Equation (6) becomes

```text
sigma(A)=-sum_(alpha(Z)=1)(t_Z-1)<=0.                    (7)
```

This assertion holds without invoking the magnitude conjecture, any
classification of string modules, or a bijection involving ordinary
quiver arrows. Each summand is nonnegative because a nonzero module has
nonzero top. The semisimple case has an empty sum and also satisfies (7).

After the general inequality has been established, (7) gives sigma(A)=0.
It also forces each one-middle mesh to end at a module with simple top;
the dual identity forces its starting module to have simple socle.
Furthermore, the numerical equality between ell and the number of
one-middle meshes follows from (5). These are consequences at this stage,
not inputs used to prove the lower bound.

## 3. Reduction of the biserial case

Let A be representation-finite and biserial, and let U be the direct sum
of its nonuniserial indecomposable projective-injective modules. Put

```text
B=A/soc U.
```

The socle is a two-sided ideal. The Skowronski--Waschbusch reduction gives

```text
B is representation-finite and alpha(B)<=2.             (8)
```

For precision, the beginning of their proof of Theorem 1 states that
A is representation-finite with beta(A)<=2 if and only if this B is
representation-finite with alpha(B)<=2. Their beta is the maximum of the
left and right beta invariants, and their corollary identifies beta(A)<=2
with biseriality in finite type. Thus the implication (8) uses their
two-sided result, not a one-sided beta comparison. Although the source
uses left modules, the opposite-side statement applies to the right-module
choice of U here. The maximum alpha is unchanged by module duality.

Drozd--Kirichenko rejection preserves sigma in this quotient:

```text
sigma(A)=sigma(B).                                      (9)
```

One rejection of a nonsimple indecomposable projective-injective removes
one indecomposable and exactly its two incident AR arrows; the rank is
unchanged. The formula sigma=2(N-n)-a therefore gives (9) one summand at
a time. All summands of U are nonsimple because they are nonuniserial.
This is the same rejection input used in the existing converse, with no
new assertion about arbitrary quotients of biserial algebras.

Combining (7)--(9) proves the independent upper bound

```text
A representation-finite biserial  implies  sigma(A)<=0. (10)
```

Now use the general inequality sigma(A)>=0, already proved for every
representation-finite algebra. Equation (10) yields sigma(A)=0. In
particular it proves the converse for special biserial algebras, which
are biserial. The short converse is therefore

```text
0 <= sigma(A) = sigma(A/soc U) <= 0.                    (11)
```

The only role of the first inequality in (11) is the general theorem's
inequality half. No equality characterization is being assumed.

## 4. Checked inputs and dependency order

The proof of the general inequality in Section 4 of the
[established assembly](2026-08-26-112321-simplified-complete-proof.md)
uses directed primitive deletion, the covering average, standard forms,
and induction on rank. Its induction applies the inequality to the smaller
quotient; it does not use the special-biserial converse. The later
September 10 replacements preserve that dependency order. Therefore using
the general lower bound in (11) is noncircular.

The exact structural source is A. Skowronski and J. Waschbusch,
*Representation-finite biserial algebras*, J. Reine Angew. Math. 345 (1983),
172--181: the corollary of Theorem 1 is on printed p. 173, and the socle
reduction (8) is the first paragraph of Section 2 on printed p. 178.
The latter was checked against the
original page image
in this session. Its local text
has the passages at lines 64--69 and 382--387. This source does not use
the magnitude theorem.

For the already retained rejection input and its magnitude consequence,
see E. D. Børve, D. Horiatakis, and M. Kalck, *Magnitude of module
categories*, arXiv:2607.07555v1,
local TeX,
lines 526--545 and 571--585. The source proves the rejection consequence
before its special-biserial magnitude theorem. Its string-arrow counting
argument at lines 779--798 is precisely the part not used in this route.

## Canonical implications

Claim 1 gains the direct Hom-to-simples proof (2)--(6). Claim 21's converse
can now use Claim 1, the retained socle rejection and Skowronski--Waschbusch
reduction, and its independently proved inequality half. The explicit
Butler--Ringel one-middle-mesh classification and ordinary-arrow count are
unnecessary in the assembled proof. The classical independent converse
remains alternative evidence; it is not retracted.

The intrinsic positivity argument is unchanged. Evidence status remains
`proved/agent`, pending independent review and formalization of the new
route. No paper or Lean source was edited. One source-page image was added
to the ignored reference workspace; no computation or data output was
produced.
