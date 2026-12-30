# Finite control for the formal realization of a homogeneous tube

Date: 2026-11-06T19:05:40+09:00
Agent: Codex

Status: proved/agent. This constructing-agent proof is not independently
audited or owner-checked. No historical novelty is claimed. It proves finite
control on a single source tube, not on the whole Kronecker subcategory L,
and therefore does not resolve Problem 12.

Let A be finite dimensional over an algebraically closed field k, and let
T be a homogeneous stable tube with mouth M₁ and modules M_n of quasi-length
n. Put R=k[[t]], let D be the category of finite-length R-modules, and take
the exact faithful functor F:D→mod A constructed in claim 15. Thus
F(R/(tⁿ))=M_n, with the source maps given by the compatible normalized meshes.

## 1. Statement

Choose a k-basis r₁,…,r_c of rad End_A(M₁), where
c=dim_k End_A(M₁)−1, and set

```text
C = ⊕_(j=1)^c im(r_j).
```

If c=0 take C=0. Then, for all X,Y∈D,

```text
Hom_A(FX,FY) = F Hom_R(X,Y) ⊕ [C](FX,FY),
[C](FX,FY) = rad_A^∞(FX,FY).                         (1)
```

Here [C] denotes maps factoring through finite direct sums of C, and
rad_A^∞ is the infinite radical of the ambient module category. In
particular F is finitely controlled, even with the usual additional
requirement that the control ideal lie in the radical. Every indecomposable
summand of C has dimension strictly less than dim_k M₁, so lies outside T.
If ℓ is the composition length of M₁, then length(C)≤c(ℓ−1).

The restriction of rad_A^∞ to add T is a nilpotent ideal. More explicitly,
if C≠0 and (rad End_A(C))^s=0, then

```text
(rad_A^∞|_(add T))^(s+1) = 0.                        (2)
```

There is no tameness or standardness assumption in either assertion.

## 2. Hom dimensions from the almost split sequences

Write h_(m,n)=dim_k Hom_A(M_m,M_n), setting h_(m,0)=h_(0,n)=0. Applying
Hom_A(M_m,−) to the almost split sequence at M_n gives

```text
h_(m,n+1)+h_(m,n−1) = 2h_(m,n)−δ_(m,n).              (3)
```

Indeed, its right-hand Hom map is onto unless m=n, and in that case its
image is the radical of End_A(M_n), of codimension one. Applying
Hom_A(−,M₁) to the same sequences first gives

```text
h_(m,1) = 1+mc.
```

Solving (3) with that initial value yields

```text
dim_k Hom_A(M_m,M_n) = min(m,n)+cmn.                 (4)
```

The tube modulo the ambient infinite radical is the standard nilpotent
one-variable category, compatibly with F. The precise argument using the
normalized meshes and Chaio–Le Meur–Trepode's radical-layer theorem is in
[the generic-annihilator note, section 2](2026-11-06-184726-problem-7-generic-annihilators.md#2-the-tube-modulo-the-infinite-radical).
In particular there is a multiplicative projection, split by F, from
Hom_A(FX,FY) to Hom_R(X,Y), with kernel

```text
I(X,Y) = rad_A^∞(FX,FY).
```

Subtracting the standard Hom dimension min(m,n) from (4), and using
additivity on direct sums, gives

```text
dim_k I(X,Y) = c·dim_k X·dim_k Y.                    (5)
```

## 3. Exactness of the infinite-radical bifunctor

The bifunctor I is contravariant in X and covariant in Y. It is exact
in each variable on D.

For example, let 0→Y′→Y→Y″→0 be exact in D. Since F is exact,
applying Hom_A(FX,−) gives a sequence exact at its first two terms.
Under the natural splitting

```text
Hom_A(FX,FY) = F Hom_R(X,Y) ⊕ I(X,Y),
```

all maps in this sequence preserve the two summands. Hence
0→I(X,Y′)→I(X,Y)→I(X,Y″) is exact at the first two terms as well.
Formula (5) makes its dimensions additive, so its last map is surjective.
The argument in the first variable is the same, with the arrows reversed.

We also need the following fact. If N is a finite-dimensional module with
no indecomposable summand in T, then both functors

```text
Hom_A(F(−),N),       Hom_A(N,F(−))
```

are exact on D. Applying Hom_A(N,−), or Hom_A(−,N), to the almost split
sequences has no one-dimensional defect, since no M_n is a summand of N.
Consequently

```text
dim_k Hom_A(N,M_n) = n·dim_k Hom_A(N,M₁),
dim_k Hom_A(M_n,N) = n·dim_k Hom_A(M₁,N).
```

Ordinary left exactness, together with these additive dimension formulas,
proves the claimed exactness on arbitrary short exact sequences of D.

## 4. Generate every extra morphism from the mouth

Every r_j is a noninvertible endomorphism of the finite-dimensional
indecomposable M₁, so its image has strictly smaller dimension and
composition length. Thus C has no summand in T, as claimed in section 1.
Every map between tube modules which factors through C lies in rad_A^∞:
maps between distinct Auslander–Reiten components belong to that ideal.

Consider the composition transformation of bifunctors on D:

```text
Hom_A(FX,C) ⊗_k Hom_A(C,FY)  →  I(X,Y),
                   u ⊗ v    ↦  vu.                 (6)
```

Its image consists exactly of the maps factoring through finite sums
of C. By section 3, both its source and its target are exact in each
variable; tensor products of vector spaces preserve exactness.

At X=Y=R/(t), the target is rad End_A(M₁). Each basis element r_j
factors through im(r_j), a summand of C. Therefore (6) is surjective
at the pair of simple objects.

Surjectivity extends to all pairs by induction on composition length.
First fix X=R/(t) and use short exact sequences in Y. The diagrams for
(6) have exact rows, and surjectivity on the two end terms implies it
on the middle term. Then fix any Y and perform the same induction in
the contravariant variable X. Every object of D has a finite filtration
by R/(t), so this proves surjectivity everywhere.

We have proved I(X,Y)=[C](FX,FY). The splitting in section 2 now gives
(1). Exactness and faithfulness of F were established by the formal
realization, completing the finite-control proof.

## 5. Uniform nilpotence of the infinite radical on the tube

Suppose C≠0. For every Z∈add T, every composite C→Z→C belongs to
rad End_A(C). To see this, decompose C into indecomposables. Between
nonisomorphic summands every map is radical. Between two isomorphic
summands C₀, a composite through an indecomposable summand of Z cannot
be invertible: an invertible composite would make C₀ a direct summand
of that tube module, which is impossible. Sums of these composites
still belong to the radical of the local ring End_A(C₀). This proves
the assertion for the full endomorphism ring of C, including repeated
isomorphic summands.

Now compose s+1 maps in the infinite radical between objects of add T.
By (1), each is a finite sum of factorizations through C. Expanding
the composite, every term has s consecutive intervening factors of
the form C→Z→C. Their product is zero when (rad End_A(C))^s=0.
This proves (2). For C=0 the infinite radical on T is already zero.

## 6. Literature comparison and the global gap

R. Bautista, Yu. A. Drozd, X. Zeng and Y. Zhang,
*On Hom-spaces of tame algebras*, Central European Journal of Mathematics
5(2) (2007), 215–263,
[DOI 10.2478/s11533-007-0002-8](https://doi.org/10.2478/s11533-007-0002-8),
Theorem 1.2 on printed p. 217, gives Hom decompositions and dimension
formulas for good realizations of finitely many generic modules. The
realizations and exceptional modules are chosen for a dimension bound;
the formulas then apply to their specified realization families. A
prescribed exceptional tube need not be one of those families. Also,
the statement's comparison with generic Hom-spaces is not itself the
factorization-ideal definition of finite control used in (1).

The source was checked in
`references/derived/text/bautista-drozd-zeng-zhang-hom-spaces.txt`,
PDF pages 1–5; Theorem 1.2 was visually checked on PDF page 3.
The original is the Benson copy under
`maths-papers/ba/bautista-drozd-zeng-zhang/on-Hom-spaces-of-tame-algebras.pdf`.
No versioned arXiv source was identified. This is related prior work,
not the source of the general finite-control assertion proved above.

The load-bearing quotient-by-infinite-radical statement is the application
of Chaio–Le Meur–Trepode already checked in the linked generic-annihilator
note. The remaining argument here uses the almost split sequences,
ordinary exactness of Hom, and finite-dimensional radical nilpotence.

For Problem 12, the local functor is now known to be finitely controlled
for every prescribed homogeneous tube, even over a wild algebra. This
rules out failure of local control as an obstruction. It does not extend
F from one nilpotent source tube to all of L. Images of the preprojective
and preinjective objects, and compatibility with all other regular
parameters, remain necessary for a global controlled embedding. The
quasi-length-four annihilator restriction for such a global embedding
is not established for arbitrary tubes by this local argument.

## Canonical implications

Claim 15 is strengthened to a finitely controlled local realization with
an explicit finite control module and a uniformly nilpotent infinite
radical on the whole tube. Its earlier formal and generic-fiber results
remain in force. The full target of Problem 12 remains unresolved, as
does the uniqueness implication in the generic formulation of Problem 7.
No computations or new data outputs are used.
