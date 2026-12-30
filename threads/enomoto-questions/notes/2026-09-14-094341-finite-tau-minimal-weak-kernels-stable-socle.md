# Minimal weak kernels and the stable socle in finite τ-categories

Date: 2026-09-14T09:43:41+09:00
Agent: /root
Status: proved/agent for the reduction and stated cases; general graph determination open

## Established scope

Let C be a Hom-finite k-linear Krull–Schmidt τ-category over a field k,
with finitely many indecomposable isomorphism classes. For a minimal right
add M-approximation f:E→X let K→E be its minimal weak kernel. Such a map
exists and is unique up to an isomorphism over E. The problem is whether
the valued AR τ-quiver, with both valuations and intrinsic translations,
determines K with summand multiplicities.

This note proves an exact stable-socle formula, and proves graph
determination in two cases: C is strict; or the target representable has
simple socle. The latter covers all targets in finite triangulated
categories, using the intrinsic τ-quiver without suspension labels.
A seven-object finite τ-category refutes the uncorrected quotient-socle
formula, even for a nonzero approximation of an indecomposable target.
This is not a counterexample to graph determination itself. The general
problem remains open in this record.

## 1. The minimal weak kernel

Write h_U=C(−,U) and h^U=C(U,−). A weak kernel g:K→E of f is a map such
that h_K→h_E→h_X is exact at h_E. It is minimal if g is right minimal.
The finite functor category mod C is equivalent to finite modules over a
finite-dimensional algebra. Taking the projective cover of ker h_f gives
h_K→ker h_f, and Yoneda gives g. Projective covers prove uniqueness up to
isomorphism over E. These statements require only the finite additive
hypotheses, not τ-category structure.

If an ordinary categorical kernel exists, its representable is already
ker h_f, so it is the minimal weak kernel. A triangulated fibre is always
a weak kernel, but can have a redundant summand. For example, 0→X has
minimal weak kernel zero and fibre Σ⁻¹X. More generally, split off the
maximal zero target summand f=f'⊕(0→X₀), with f' left minimal. The fibre
is K_min⊕Σ⁻¹X₀. To see this, remove the zero source summands of the
fibre map; each gives a split triangle L→0→ΣL. The remaining fibre map
is right minimal. In particular, the fibre equals the minimal weak kernel
when X is indecomposable and f≠0.

For indecomposable X outside add M put Q=C/[add M] and F=Q(−,X), inflated
to mod C. The approximation property and minimality give the beginning
of a minimal projective resolution

```text
… → h_K → h_E → h_X → F → 0.
```

Set d_T=dim_k(End(T)/rad End(T)). Then

```text
[K:T] d_T = dim_k Ext²_mod C(F,S_T),                    (1)
```

where S_T=h_T/rad h_T. Identity approximations handle X in add M, and
direct sums of projective covers handle decomposable targets.

## 2. The stable-socle formula

For an indecomposable T let T→V→Y be its left τ-sequence, so
V=θ⁻T and Y=τ⁻T, with Y=0 permitted at the intrinsic left boundary.
If Y=0, dualizing the covariant defining sequence gives an injective
resolution of S_T of length at most one. Therefore [K:T]=0.

Suppose Y≠0. The map μ:V→Y is right almost split. Define the covariant
functor

```text
A_Y(U)=Hom_mod C(S_Y,h_U)
      =ker(C(Y,U)→C(V,U)).
```

Choose a projective cover h^W→A_Y. Its inclusion into h^Y is induced
by a morphism b:Y→W. Evaluating at U shows that every map S_Y→h_U
factors through the map S_Y→h_W induced by b. Continuing the covariant
simple resolution and dualizing gives

```text
0 → S_T → D h^T → D h^V → D h^Y → D h^W → … .
```

This continuation is essential in the non-strict case. For any finite
contravariant functor L, applying Hom(L,−) and k-duality identifies the
dual of Ext²(L,S_T) with

```text
ker(L(Y)→L(V)) / im(L(W)→L(Y)).
```

The numerator is Hom(S_Y,L). The denominator consists precisely of
maps S_Y→L factoring through a projective functor: the universal property
of S_Y→h_W proves both inclusions. Write P(S_Y,L) for that subspace.
Thus, at the level of dimensions, and up to the choices identifying the
dual simple with S_T, the result is

```text
D Ext²(L,S_T) ≅ Hom(S_Y,L)/P(S_Y,L).                    (2)
```

For the approximation quotient F, every map from a projective functor to
F lifts along h_X→F. Consequently

```text
P(S_Y,F)=im(Hom(S_Y,h_X)→Hom(S_Y,F)).
```

Put s_Q(Y,X)=dim_k(soc F)(Y) and let ρ_M(Y,X) be the dimension of this
last image. Combining (1)–(2) gives

```text
[K:T] d_T = s_Q(τ⁻T,X) − ρ_M(τ⁻T,X)      if τ⁻T≠0,
[K:T]     = 0                             if τ⁻T=0.     (3)
```

Equivalently, using the ideal of maps through add M,

```text
ρ_M(Y,X)=dim_k im(
  {a:Y→X : a·rad_C(−,Y)=0} → C(Y,X)/[add M](Y,X)).     (4)
```

The graph already computes the numerator socle multiplicities in (3),
the ambient socle multiplicities, and the factor-Hom dimensions. Formula
(4) additionally asks for the intersection of the ambient socle subspace
with the factor-through-M ideal. Dimensions of the two spaces separately
do not identify that intersection. The reduction (3) is an exact
reformulation, not a general reconstruction algorithm.

## 3. Cases in which the correction is controlled

If C is strict, μ:V→Y is a categorical epimorphism whenever Y=τ⁻T≠0.
Thus A_Y=0 and every correction in (3) vanishes. The previous reverse
ladders compute s_Q, proving weak-kernel reconstruction. In fact these
weak kernels are ordinary categorical kernels: strictness gives
pd S≤2 for every functor simple, hence gl.dim(mod C)≤2. The second
syzygy ker(h_E→h_X) is projective and therefore representable.

More generally suppose h_X has simple socle. If f=0, right minimality
forces E=0 and its minimal weak kernel is zero. If f≠0, the trace
I=im(h_E→h_X) is nonzero. The simple socle of the finite-length
indecomposable h_X is essential, so soc h_X⊆I. Every ambient socle map
therefore maps to zero in F, and ρ_M(Y,X)=0 for every Y. Hence

```text
f≠0 and soc h_X simple  ⇒
K ≅ ⊕_(Y with τ⁺Y≠0) (τ⁺Y)^(s_Q(Y,X)/d_(τ⁺Y)).       (5)
```

Whether f is zero is graph-computable from factor/Hom ladders, or from
the established approximation-source theorem. Simplicity of soc h_X is
also graph-computable using the ambient reverse socle ladders. Thus (5)
is a graph-recognizable positive case, not an extra unknown oracle.
All residue-degree ratios in these formulas are recovered from the two
valuations exactly as in claim 12; component scales cancel.

For finite triangulated C, mod C is Frobenius, so each indecomposable
representable is injective and has simple socle. Consequently this gives
minimal weak-kernel reconstruction for every approximation from the
intrinsic τ-quiver alone. At zero approximations the answer is zero,
regardless of any missing suspension data at isolated vertices.

## 4. A seven-object example with a nonzero correction

Consider the additive mesh category on vertices U₀,…,U₆ with arrows

```text
U₀ --a--> U₁ --b--> U₃,
U₃ --c_i--> U_i --d_i--> U₂       (i=4,5,6),
```

and relations, with paths written in traversal order,

```text
ab=0,     bc₆=0,     c₄d₄+c₅d₅+c₆d₆=0.
```

Its nonzero intrinsic translations are

```text
τ⁺U₃=U₀,     τ⁺U₆=U₁,     τ⁺U₂=U₃.
```

These are precisely its three meshes. The translation conditions hold,
and the corresponding complete mesh category is a τ-category by Iyama I,
8.4. Here completion does nothing: the quiver is acyclic, its path algebra
modulo the relations has dimension 20, and paths of length at least four
vanish. The split field computations below work over any field.

Take M=U₁, X=U₂, and f=bc₄d₄. The space C(U₁,U₂) is one-dimensional,
with bc₄d₄=−bc₅d₅≠0, so f is the minimal right add U₁-approximation.
The functor h_U₁ is supported at U₀ and U₁, with one-dimensional values.
The map h_f is nonzero at U₁ and zero at U₀ because ab=0. Hence

```text
ker h_f=S_U₀=h_U₀,
minimal weak kernel: U₀ --a--> U₁.
```

Now kill U₁ and put F=(C/[U₁])(−,U₂). Let p_i=c_i d_i. At U₃ its
value is the two-dimensional span of p₄,p₅,p₆ modulo p₄+p₅+p₆=0.
The only incoming arrow to U₃ was b, now killed. Consequently

```text
soc F ≅ S_U₃².
```

The uncorrected translated-socle formula therefore predicts 2U₀.
But the ambient socle at U₃ is the line spanned by p₆: precomposing
with b kills p₆, whereas bp₄=−bp₅≠0. This line survives the quotient,
since C(U₃,U₁)=0. Thus ρ_M(U₃,U₂)=1 and (3) gives

```text
[K:U₀]=2−1=1.
```

The full ambient socle of h_U₂ is S_U₁⊕S_U₃. The trace of U₁ is just
S_U₁, so this example exhibits exactly the overlap issue in (4).
It refutes dropping the correction term even when X is indecomposable
and f is nonzero. It does not compare two realizations of the same
τ-quiver and does not refute graph determination of the corrected answer.

## 5. Verification and sources

The exact QPA check is
[finite_tau_weak_kernel_check.py](../../../experiments/enomoto-questions/finite_tau_weak_kernel_check.py),
with the [computation manifest](../../../results/enomoto-questions/finite-tau-weak-kernel-check.md).
It constructs the opposite mesh algebra over GF(2), verifies all seven
representable dimension vectors against the graph ladders, computes the
minimal approximation, and takes a projective cover of its module kernel.
It finds source U₁, weak kernel U₀, uncorrected candidate 2U₀, and the
socle vectors above. The certificate is
`data/enomoto-questions/finite-tau-weak-kernel-check.json`.
The path argument in Section 4 establishes the field-independent example;
the software check itself has only the stated GF(2) scope.

- Henning Krause, *Morphisms determined by objects and flat covers*,
  arXiv:1403.6039v2, source arxiv-source.tex lines 556–577, gives the
  minimal weak-kernel terminology and uniqueness. Its locally finitely
  presented existence theorem is not imported into the small category;
  Section 1 gives the finite projective-cover proof directly.
- Iyama, *τ-Categories I: Ladders*, Algebr. Represent. Theory 8 (2005),
  297–321, DOI 10.1007/s10468-005-0968-5, 2.1 and 2.3 supply the dual
  τ-sequence resolutions. The source checks for 3.3, 4.1 and 7.1 and
  the quotient-socle algorithm are inherited from the ENO-018 and
  [finite τ-category note](2026-09-14-091124-finite-tau-approximations-and-extriangulated-mesh-closure.md).
  Section 8.4 supplies the mesh-category realization used in the example
  (local text `references/derived/text/iyama-tau-categories-i.txt`,
  lines 1561–1600 for the τ-species hypotheses and realization).
  The extra differential in Section 2 is constructed in the finite functor
  category and is not omitted on the basis of a strictness assumption.

This checkpoint establishes the stable-socle reduction, the stated positive
cases, and the failure of the uncorrected formula. No general invariance of
ρ_M under valued τ-quiver isomorphisms, no general algorithm for that rank,
and no counterexample to such invariance has been established. The next
mathematical issue is precisely to reconstruct (4), or to exhibit two
τ-category realizations with different ranks.

## Canonical implications

The source/target reconstruction theorem in claim 12 remains proved/agent.
Claim 14 records the exact weak-kernel reduction and the positive cases.
General minimal weak-kernel reconstruction for finite τ-categories remains
open. Original Enomoto question counts and the established module-kernel
and triangulated-fibre claims are unchanged.
