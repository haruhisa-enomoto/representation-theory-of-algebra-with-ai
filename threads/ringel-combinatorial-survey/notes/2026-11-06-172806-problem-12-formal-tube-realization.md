# Formal realization of a homogeneous tube

Date: 2026-11-06T17:28:06+09:00
Agent: Codex

Status: proved/agent. This is a constructing-agent argument, not
independently audited or owner-checked. No historical novelty is claimed.
It proves local realization, not the global controlled embedding required
by Problem 12.

Let A be a finite-dimensional algebra over an algebraically closed field k.
Let T be a homogeneous stable Auslander–Reiten tube, and write M_n for its
indecomposable of quasi-length n, with M_0=0. All modules are right modules.
Set d=dim_k M_1 and R=k[[t]].

## 1. Statement

There exists an R–A-bimodule W, free of rank d over R, such that

```text
W/tⁿW ≅ M_n       as A-modules, for every n≥1.          (1)
```

In particular, tensoring with W is a faithful exact k-linear functor
from finite-length R-modules to mod A whose image contains the whole T.
The first-order deformation in (1) is the almost split self-extension
of M_1. The construction requires neither tameness nor standardness
of T, and does not require M_1 to be a brick.

Moreover, this formal family is not generically isomorphic to any fixed
finite-dimensional A-module, even after a finite extension of k((t)).
Consequently the orbit of M_1 is not open in its module variety, and
that variety has infinitely many module isomorphism classes. The latter
assertion concerns all modules of dimension vector dim M_1; it does not
assert infinitely many indecomposables of that exact vector.

## 2. Normalize the meshes inductively

The almost split sequences of T have middle terms M_{n+1}⊕M_{n−1}.
Their dimension equations give dim M_n=nd. Every irreducible map
M_n→M_{n+1} is therefore injective, and every irreducible map in the
reverse direction is surjective.

We construct irreducible maps

```text
i_n:M_n→M_{n+1},       p_n:M_{n+1}→M_n
```

so that, for all n≥1,

```text
0 → M_n --(i_n,p_{n−1})→ M_{n+1}⊕M_{n−1}
        --(p_n,−i_{n−1})→ M_n → 0                    (2)
```

is almost split. Interpret i_0 and p_0 as the zero maps involving M_0.
In particular,

```text
p_n i_n = i_{n−1} p_{n−1}.                            (3)
```

For n=1 choose the maps of the almost split sequence
0→M_1→M_2→M_1→0.

Here is the factorization observation needed for induction. Suppose
the choices have been made through mesh k. Then, for every m>k,

```text
Hom_A(M_m,M_k) = p_k Hom_A(M_m,M_{k+1}),
Hom_A(M_k,M_m) = Hom_A(M_{k+1},M_m) i_k.               (4)
```

To prove the first equality induct on k. Every map f:M_m→M_k is
a non-retraction, so the right almost split map in (2) gives
f=p_k a−i_{k−1}b. For k=1 there is no second term. For k>1, the
induction hypothesis gives b=p_{k−1}c. Equation (3) at k then yields

```text
f = p_k(a−i_k c).
```

The second equality follows dually, using the left almost split maps.
This proof is about all morphisms, including those in the infinite
radical; it does not assume a standard tube.

Now assume meshes 1 through n−1 have been normalized. Take any almost
split sequence at M_n, written

```text
0 → M_n --(a,v)→ M_{n+1}⊕M_{n−1} --(b,w)→ M_n → 0.
```

The components v and w are irreducible. Equation (4) gives
v=p_{n−1}h and w=h'i_{n−1}, with h,h' endomorphisms of M_n.
Irreducibility makes both h and h' automorphisms: p_{n−1} is not
a retraction, and i_{n−1} is not a section. Precompose the first
map of the sequence by h⁻¹ and postcompose its second map by
−(h')⁻¹. Setting

```text
i_n = a h⁻¹,       p_n = −(h')⁻¹ b
```

gives (2) at n. This completes the induction and proves simultaneous
mesh normalization.

## 3. The compatible truncated power-series modules

Put t_1=0 and t_n=i_{n−1}p_{n−1} in End_A(M_n) for n≥2.
Repeated use of (3) shows that, for 0≤r<n,

```text
t_n^r = i_{n−1}⋯i_{n−r} p_{n−r}⋯p_{n−1},
rank_k(t_n^r) = (n−r)d,
```

where the r=0 product is the identity. Also t_n^n=0. Thus t_n has
exactly d Jordan blocks, all of size n. Declaring t to act as t_n
makes M_n free of rank d over R/(tⁿ).

The p_n commute with these t-actions. Their kernels are
t_{n+1}^n M_{n+1}: inclusion follows from the mesh relations and
equality follows from their common dimension d. Therefore p_n
identifies

```text
M_{n+1}/tⁿM_{n+1} ≅ M_n                            (5)
```

as modules with their truncated R-action and their A-action. Iterating
(5) identifies M_n/tM_n with M_1. Equivalently, the composites of
the p maps onto M_1 have kernel i_{n−1}(M_{n−1}). In particular,
the short exact sequences

```text
0 → M_{n−1} --i_{n−1}→ M_n → M_1 → 0
```

exist with compatible choices; they are not an additional hypothesis.

Take W=lim←(M_n,p_n). Start with a basis of M_1 and lift it
successively through the p_n. At each stage Nakayama's lemma gives
an R/(tⁿ)-basis of M_n; the chosen bases are compatible. Their inverse
limit identifies W with R^d. The A-actions commute with transition
maps and hence act on W, commuting with R. Equation (5) gives (1).

For a finite-length R-module N, the A-module N⊗_R W is finite
dimensional. Since W is R-free, this tensor functor is exact and
faithful. It takes R/(tⁿ) to M_n. No fullness or control assertion
is made for this functor.

## 4. An isotrivial lattice would force decomposable long quotients

We first record an elementary lattice calculation. Let N be a nonzero
finite-dimensional A-module and let L be an A-stable k[[s]]-lattice
in N⊗_k k((s)). Choose a≥0 with

```text
sᵃ N[[s]] ⊆ L ⊆ s⁻ᵃ N[[s]].
```

Let L₀ be the intersection of L with the finite-dimensional space of
Laurent polynomials supported in degrees −a,…,a−1. Since all of
sᵃN[[s]] lies in L, truncating a series at degree a preserves L.
As A acts coefficientwise, this gives a decomposition of A-modules

```text
L = L₀ ⊕ sᵃN[[s]].
```

For m≥2a, the subspace sᵐL₀ is supported in degrees
m−a,…,m+a−1. Thus the coefficient range a,…,m−a−1 survives as
a direct A-module summand of L/sᵐL, and

```text
N^{⊕(m−2a)} is a direct summand of L/sᵐL.             (6)
```

Suppose now that W⊗_R K, with K=k((t)), becomes isomorphic to
N⊗_k K' for a finite field extension K'/K and a fixed A-module N.
Necessarily dim_k N=d. The integral closure R' of R in K' is a
complete discrete valuation ring, finite free of some rank r over R,
with residue field k. Choose a uniformizer s, so R'=k[[s]] and
tR'=sᵉR' for some e≥1. Under the proposed generic isomorphism,
W⊗_R R' is a lattice L of the preceding kind.

For every n, freeness of R' over R gives an A-module isomorphism

```text
L/s^{en}L = L/tⁿL ≅ M_n^{⊕r}.                       (7)
```

For n sufficiently large, (6) says that the left side has N as a
direct summand. Every indecomposable summand of N has dimension at
most d. The right side of (7) has only M_n as an indecomposable
summand, of dimension nd>d. Krull–Schmidt gives a contradiction.
This proves the non-isotriviality assertion.

If the orbit of M_1 were open in its module variety, the morphism
Spec R to that variety defined by W would have its generic point
in the same orbit: an open subset of Spec R containing its closed
point contains all of Spec R. After extending K to its algebraic
closure, the generic module would be isomorphic to M_1. Such an
isomorphism is defined over a finite extension, contradicting the
preceding paragraph.

Similarly, if there were only finitely many module isomorphism classes
of dimension vector dim M_1, their orbits would cover the variety.
This remains a cover after extension to an algebraically closed field:
a nonempty constructible complement over k would contain a closed
k-point. The generic module of W would therefore be isomorphic,
after a finite field extension, to one of those finitely many fixed
modules. This is again impossible.

## 5. Relation to the deformation literature and to Problem 12

Caranguay-Mainguez, Rizzo and Vélez-Marulanda,
*On universal deformation rings and stable homogeneous tubes*,
[arXiv:2507.03693v1](https://arxiv.org/abs/2507.03693v1), was checked
in the existing local source
`references/items/arxiv/2507.03693v1/source/UniversalDefRingsTubes.tex`.
Its Theorem 1.1, lines 172–180, includes both a stable-endomorphism
division-ring hypothesis and the existence of the long short exact
sequences. Its proof, lines 388–418, uses compatible tube maps to
construct truncated lifts and an inverse limit. The abstract alone
does not display all of the theorem's hypotheses.

The construction here proves the needed compatible mesh choices directly
over an algebraically closed field. It does not identify W as a universal
deformation, or assert that the versal deformation ring is k[[t]] when
the stable-endomorphism hypothesis is absent. The lattice argument is
separate from that source's deformation-ring conclusion.

For Problem 12, local realization of the chosen tube is consequently
available for every A. A failure to have a formal one-parameter family,
an open orbit of the mouth, or finiteness of all module orbits at the
mouth's dimension vector cannot provide a counterexample. What remains
is an exact functor defined on all of L with the required control ideal.
The formal R-module W supplies neither the preprojective and preinjective
images nor the other regular parameters of such a functor. It also
does not imply the quasi-length-four annihilator bound required by a
global realization. The general tame-algebra target remains unresolved.

## Canonical implications

The local-formal obstruction route is closed by this construction, not by
an assumption that the tube is standard. The global extension and control
conditions, including the recorded annihilator test, remain possible
obstructions. No computation or data file is used.
