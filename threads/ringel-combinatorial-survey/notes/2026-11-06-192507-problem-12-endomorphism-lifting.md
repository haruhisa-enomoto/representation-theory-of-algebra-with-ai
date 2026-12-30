# Endomorphism lifting and the exact endolength of a tube's generic module

Date: 2026-11-06T19:25:07+09:00
Agent: Codex

Status: proved/agent. Constructing-agent proof, not independently audited or
owner-checked. No historical novelty is claimed. Problems 7 and 12 remain
unresolved at their full scope.

Let A be finite dimensional over an algebraically closed field k, and let
T be a homogeneous stable tube with mouth M₁ and quasi-length-n modules M_n.
Put d=dim_k M₁, R=k[[t]], K=k((t)), and c=dim_k End_A(M₁)−1. Use claim 15's
formal R–A-bimodule W and compatible normalized maps i_n,p_n, so that
W/tⁿW=M_n and multiplication by t is t_n=i_(n−1)p_(n−1).

## 1. Statements

Set E=End_(R–A)(W). For every n≥1, reduction induces an isomorphism

```text
E/tⁿE ≅ End_(R/(tⁿ)–A)(M_n).                        (1)
```

In particular E is R-free of rank c+1, and

```text
dim_K End_(A_K)(W_K) = dim_k End_A(M₁) = c+1.        (2)
```

There is no tameness assumption in (1)–(2). In (1), the endomorphisms
on the right must commute with t_n; they are not all A-endomorphisms of
M_n when n>1.

If A is tame, the generic module G in claim 18 can be chosen with

```text
ann_A G = ann_A T,       endolength(G) = d.          (3)
```

More precisely, the formal generic fiber, over an algebraic closure of K,
is a transcendental specialization of a realization of G itself, with
no higher Jordan multiplicity. For a good realization U of G, the
generic value of dim_k End_A(U/(x−λ)U) is c+1.

Consequently the set of mouth dimensions of homogeneous stable tubes of
a tame A is exactly the set of endolengths of its generic modules. For
a domestic algebra this set is finite. For a 1-domestic algebra every
homogeneous tube has the same mouth dimension, the endolength of its
unique generic module. This statement does not bound the number of
nonhomogeneous Auslander–Reiten components.

## 2. Lift maps to and from a constant module outside the tube

Let C be the finite control module from
[the local-control proof](2026-11-06-190540-problem-12-local-finite-control.md).
It has no indecomposable summand in T. That proof shows that
Hom_A(C,F(−)) and Hom_A(F(−),C) are exact on finite-length R-modules.

Every map v₁:C→M₁ lifts to an R–A-map v:C⊗_k R→W. Indeed, the maps

```text
Hom_A(C,M_(n+1)) --(p_n)→ Hom_A(C,M_n)
```

are surjective. Choose compatible lifts v_n, take their inverse limit,
and extend R-linearly from C to C⊗_k R.

Every map u₁:M₁→C also lifts to an R–A-map u:W→C⊗_k R. Here are
explicit compatible formulas, to keep the two inverse systems distinct.
Surjectivity of restriction along i_n gives maps u_n:M_n→C such that

```text
u_(n+1) i_n = u_n.
```

Define an R/(tⁿ)–A-map U_n:M_n→C⊗_k R/(tⁿ) by

```text
U_n(m) = Σ_(j=0)^(n−1) u_n(t_n^(n−1−j)m) ⊗ t^j.   (4)
```

Multiplication by t in (4) shifts the coefficients, so U_n commutes
with t_n. Each coefficient is A-linear. The identities
i_n p_n=t_(n+1), p_n t_(n+1)=t_n p_n, and u_(n+1)i_n=u_n show that
U_(n+1) reduces to U_n under p_n. Explicitly, the coefficient of t^j
after reduction, for 0≤j<n, is

```text
u_(n+1)(t_(n+1)^(n−j)m)
 = u_n(t_n^(n−1−j)p_n m).
```

Taking inverse limits proves the assertion. Since C is finite dimensional,
C⊗_k R is its module of power series, and U₁=u₁.

## 3. Every mouth endomorphism lifts

Every radical endomorphism of M₁ factors through C. Lift its two factors
using section 2, and compose the resulting R–A-maps. Scalar multiples
of the identity lift as well. Since

```text
End_A(M₁) = k·1 ⊕ rad End_A(M₁),
```

the reduction map E→End_A(M₁) is surjective.

The algebra E is a finite torsion-free R-submodule of End_R(W), hence is
R-free. If an endomorphism in E reduces to zero modulo t, its matrix is
divisible by t; dividing that matrix by t still gives an R–A-map. Thus
the reduction kernel is tE. This proves (1) for n=1 and rank_R E=c+1.
Clearing denominators gives K⊗_R E=End_(A_K)(W_K), proving (2).

To prove (1) for all n, use induction. Reduce an R/(tⁿ)–A-endomorphism
f_n modulo t and lift the resulting mouth endomorphism to f∈E. The
difference f_n−f is entrywise divisible by t. Dividing it by t gives
an R/(t^(n−1))–A-endomorphism, which lifts to g∈E by induction.
Then f+tg lifts f_n. The kernel is tⁿE by the same matrix-division
argument. This proves (1).

## 4. The generic Hom space from the mouth has dimension c

Take a finite projective presentation P₁→P₀→M₁→0. Evaluating Hom into
W gives a matrix between finite free R-modules

```text
Φ: Hom_A(P₀,W) → Hom_A(P₁,W).
```

Reduction modulo tⁿ has kernel Hom_A(M₁,M_n). By the almost-split
Hom formula proved in the local-control note,

```text
dim_k ker(Φ mod tⁿ) = 1+nc.                         (5)
```

Write the nonzero Smith invariants of Φ over R as units times t^(a_j),
and let h be its generic nullity. Then the left side of (5) is
n h+Σ_j min(n,a_j). Comparing slopes for large n gives h=c. Thus

```text
dim_K Hom_(A_K)((M₁)_K,W_K) = c.                    (6)
```

In fact the same comparison shows that exactly one nonunit Smith
invariant occurs and its exponent is one; this stronger observation
is not needed below.

## 5. Eliminate higher Jordan multiplicity in tame type

Assume now that A is tame. The argument in
[the generic-annihilator note, section 5](2026-11-06-184726-problem-7-generic-annihilators.md#5-in-tame-type-the-annihilator-is-that-of-a-generic-module)
already gives the following description over an algebraic closure Ω of K:

```text
Ω⊗_K W_K ≅ U_G ⊗_S Ω[x]/((x−λ)^r),                (7)
```

where G is generic of endolength e, U_G is its free realization of rank e
over a localization S of k[x], λ∈Ω is transcendental over k, and d=re.
One may refine the realization to a good realization without affecting
(7), since every nonzero polynomial over k is nonzero at λ. We show r=1.

First apply the projective presentation of M₁ to U_G. This gives a
matrix over S computing Hom_A(M₁,U_G). After evaluating it on J_r(λ),
every nonzero Smith invariant is invertible, since its value at λ is
nonzero. Each zero column contributes r dimensions to the kernel.
The dimension of Hom from (M₁)_Ω to the right side of (7) is therefore
divisible by r. By (6),

```text
r divides c.                                       (8)
```

For all parameters μ in a cofinite subset of k, the modules U_G/(x−μ)U_G
are mouths of homogeneous tubes and have a constant endomorphism
dimension, say 1+c_G. The existence of the tubes follows from
Crawley-Boevey's good-realization theorem. Constancy on a cofinite set
follows by taking the rank of the matrix of endomorphism equations.
For such μ, the quasi-length-r module in that tube has endomorphism
dimension

```text
r+r²c_G,
```

by the same almost-split Hom formula. The matrices of the length-r
family are rational in μ, so this cofinite value is also its value
at the transcendental λ in (7). Equation (2) now gives

```text
c+1 = r+r²c_G.                                    (9)
```

Thus r divides c+1 as well as c. Hence r=1, proving (3). Equation (9)
then gives c_G=c. This calculation uses the endomorphisms of the
finite-dimensional A_Ω-module in (7), not all k-linear endomorphisms
of the infinite-dimensional A-module G.

## 6. Domestic consequences and remaining scope

Every homogeneous mouth dimension is now a generic endolength by (3).
Conversely, Crawley-Boevey's good realization of a generic module of
endolength e supplies homogeneous mouths of dimension e. This proves
the equality of the two sets in section 1. His Corollary 5.7 identifies
domesticity with a finite generic list and 1-domesticity with a single
generic module, giving the stated consequences.

These are restrictions on homogeneous tubes. They do not settle Problem 6,
which concerns the number of other Auslander–Reiten components. Nor do they
prove the uniqueness implication in Problem 7. In Problem 12, (7) with r=1
does not identify the original formal lattice W with the completion of a
good realization at an ordinary parameter: an isomorphism of generic
fibers need not preserve lattices. Constructing the required global
Kronecker embedding still requires that additional step and global control.

## 7. Sources and a guard on bounded reductions

The load-bearing inputs are claim 15's local finite control and the
Crawley-Boevey realization and parametrization theorems checked in the
generic-annihilator note. The source is W. Crawley-Boevey, *Tame algebras
and generic modules*, Proc. London Math. Soc. (3) 63 (1991), 241–265,
Lemma 5.2, Theorems 5.4–5.6 and Corollary 5.7, pp. 260–264. The new
steps here are the lifting argument and the two divisibility calculations.

A bounded bocs reduction was also considered. The same source, §2.11,
pp. 251–252, unravels a loop by separating finitely many nilpotent
Jordan modules and localizing away from that eigenvalue. Its coverage
of a bounded collection of objects is not, by itself, a proof that a
chosen almost-split self-extension lifts as an exact sequence in the
needed source exact structure. One must check exactness separately.
Even a full, faithful, dense exact functor between exact categories
need not reflect conflations: the identity from a nonsplit exact
category endowed with its split exact structure to its original exact
structure is an elementary example. Thus including M₁ and M₂ in the
object list of a bounded reduction does not justify placing M₁ at a
parameter vertex. No such exact lifting is asserted here.

## Canonical implications

Claim 15 gains endomorphism lifting and constant generic endomorphism
dimension. Claim 18's endolength divisibility strengthens to equality,
so homogeneous mouth dimensions are finite in domestic type and constant
in 1-domestic type. The original global targets remain unresolved.
No computations or new data outputs are used.
