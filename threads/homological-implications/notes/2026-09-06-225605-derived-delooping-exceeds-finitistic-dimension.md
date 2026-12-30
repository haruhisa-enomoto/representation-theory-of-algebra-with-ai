# Derived delooping level can exceed the opposite big finitistic dimension

Date: 2026-09-06T22:56:05+09:00
Agent: codex
Status: proved/agent; authoring-agent proof audit, not owner-checked

## The question and the answer

Guo–Igusa, *Derived delooping levels and finitistic dimension*,
Advances in Mathematics 464 (2025), 110152, conjecture that
`ddell B = Findim B^op`. The proposal appears immediately before the
derived-delooping inequality theorem and again in Question 5.1(2).
The exact source is arXiv:2311.00661v2, `GIrevise3.tex`, lines 794–800
and 1144–1153. Modules in that source are right modules; `Findim B^op`
therefore measures arbitrary left B-modules of finite projective dimension.

**Theorem.** Over any field k, let r≥2 and set

```text
A = k<x_1,...,x_r>/(all words of length three),
I = D(_A A),
B = [ k  I ]
    [ 0  A ].
```

Then B is connected, basic, has two simple modules and dimension
`2r²+2r+3`, and satisfies

```text
Findim B^op = 1 < 2 = ddell B = dell B.
```

In fact `q-ddell B = q-dell B = 2` for every positive delooping degree q.
Taking r=2 gives a 15-dimensional counterexample, over C in particular.
The finiteness conjecture for derived delooping level is unaffected.

The proof below is independent of computational classification or a bounded
search through exact-sequence certificates.

## Conventions and the value-one obstruction

All modules in the delooping argument are finitely generated right modules.
A module is **torsionless** if it embeds in a finite projective module.
For finite-dimensional algebras this is equivalent to being a first syzygy
up to projective summands. Torsionless modules are closed under submodules
and direct summands.

Write `q-dell M≤a` when, stably, `Omega^a M` is a direct summand of
`Omega^(a+q) N` for some N. A derived certificate of value m is an exact
sequence

```text
0 -> C_n -> ... -> C_0 -> M -> 0,      n≤m,
```

with `(i+1)-dell C_i≤m-i`. These are the source definitions at
lines 266–310 and 731–748. A bound at an earlier syzygy stage propagates
to every later stage by applying Omega.

We first prove a criterion for an arbitrary one-point extension
`B=A[M]=[[k,M],[0,A]]`. Its right modules are triples
`(V,X,f:V tensor_k M -> X)`. The new simple is `T=(k,0,0)`, the new
indecomposable projective is `Q=(k,M,id)`, and the other projectives
are `(0,P,0)` with P projective over A. Every minimal first B-syzygy
is supported on A: the projective cover is an isomorphism at the source
vertex. Consequently every second B-syzygy is torsionless over A.

Define the A-module

```text
R_A(M) = intersection of ker(h), over all h in Hom_A(M,A).
```

Every map from M to a torsionless A-module kills `R_A(M)`, by composing
with an embedding into a finite sum of copies of A.

**Lemma.** If `ddell_B T≤1`, then `R_A(M)` is torsionless over A.

**Proof.** A value-zero certificate also gives a value-one bound. Allowing
`C_1=0` covers a length-zero value-one certificate. Thus there is an exact
sequence

```text
0 -> C_1 -> C_0 -> T -> 0
```

such that `C_1` is stably a summand of a second B-syzygy and
`Omega_B C_0` is also stably a summand of a second B-syzygy.
By Krull–Schmidt, projective summands can be separated as actual summands.
We may therefore write

```text
C_1 = Q^t direct-sum (0,X,0)
```

with X torsionless over A. Moreover `Omega_B C_0`, being supported on A,
is torsionless over A; its possible projective summands are A-projectives.

The sequence is exact at each vertex. Choose a vector-space splitting at
the source vertex and use its A-component to identify `C_0` with

```text
(k^(t+1), M^t direct-sum X, F),
F(m_1,...,m_t,m) = ((m_1,...,m_t)+g(m), h(m)),
```

where `g:M->M^t` and `h:M->X` are A-linear. No scalar restriction on g
is made. Choose a projective epimorphism `p:P->X`. There is a projective
B-epimorphism `Q^(t+1) direct-sum (0,P,0) -> C_0`, whose kernel, viewed
over A, is

```text
K = { (m_1,...,m_t,m,z) : (m_1,...,m_t)+g(m)=0,
                              h(m)+p(z)=0 }.
```

The source dimensions of this projective module and a minimal projective
cover agree. Thus the surplus projective summands in K are supported on A:
`K ≅ Omega_B C_0 direct-sum P'` for an A-projective P'. In particular K
is torsionless over A.

Since h kills `R_A(M)`, the map

```text
u |-> (-g(u),u,0)
```

embeds `R_A(M)` in K. Hence `R_A(M)` is torsionless. This also handles
arbitrarily many copies of the new projective in `C_1`. QED.

## Applying the obstruction to the truncated free algebra

Let `J=rad A`. Use the word basis `1,x_i,x_ix_j` of A and its dual basis
`f_empty,f_i,f_ij` of I. The right action is

```text
(f a)(b)=f(ab),
f_ij x_h = delta_(i,h) f_j,
f_j x_h = delta_(j,h) f_empty,
f_empty J = 0.
```

Thus `rad I` is spanned by `f_empty,f_1,...,f_r` and has simple socle
`k f_empty`.

For each h, the kernel of `a |-> a x_h` in A is exactly J²:
appending `x_h` is injective on the span of words of length
zero and one. Since r≥2, every `f_ij` is killed by some `x_h`.
For an A-map `u:I->A`, it follows that `u(f_ij)` belongs to J².
The `f_ij` generate I, so every such map kills `rad I`. Conversely all
linear maps `I/rad I -> J²` are A-linear, and they separate the nonzero
elements of `I/rad I`. Therefore

```text
R_A(I) = rad I.
```

Every map `rad I -> A` kills `f_empty` as well. Indeed each `f_i` is killed
by an `x_h` with h≠i, so its image lies in J²; the equality
`f_i x_i=f_empty` then forces the image of `f_empty` to vanish.
The same holds for maps into any finite projective A-module. Since
`f_empty≠0`, `rad I` is not torsionless.

The lemma now proves `ddell_B T≥2`. It also excludes ordinary delooping
level at most one, but the exclusion of all derived certificates is the
essential point.

## The upper bound and all positive delooping degrees

Put `S=A/J` and `L=A/J²`. Directly from the word basis,

```text
Omega_A S = L^r,
Omega_A L = S^(r²).
```

Both S and L are therefore direct summands of syzygies of arbitrarily
high order, and hence of every prescribed order. Inflation to B preserves
their projective resolutions and this property.

The projective cover `A^(r²)->I` sends its generator e_ij to f_ij. Its
kernel has homogeneous degree-one part of dimension `r³-r`, because
the degree-one image is spanned by the r vectors f_j. Multiplication of
this kernel part by the r arrows is injective as a tensor product:
the degree-two words of each free summand are independent. It generates
a direct sum of `r³-r` copies of L. The degree-two kernel has dimension
`r⁴-1`, since its image is `k f_empty`. After subtracting the degree-two
part of those copies of L, there remain `r²-1` independent socle vectors.
Hence

```text
Omega_A I = L^(r³-r) direct-sum S^(r²-1).                 (*).
```

The truncated projective resolution of T is

```text
0 -> (0,Omega_A I,0) -> (0,A^(r²),0) -> Q -> T -> 0.
```

It is a derived certificate of value two for every positive degree q:
the first two terms are projective, and the leftmost term is a summand
of syzygies of every order by (*). The same computation shows
`q-dell T≤2`. The old simple has `q-dell S=0` for every q. Monotonicity
in q and the already proved ordinary lower bound yield

```text
q-ddell B = q-dell B = 2,       q≥1.
```

## The opposite big finitistic dimension

This argument concerns arbitrary left modules, not only finite modules.
Every module over a finite-dimensional local algebra that has finite
projective dimension is projective. For completeness, projective covers
exist for arbitrary modules over an Artinian algebra, and projectives over
a local Artinian algebra are free. In a minimal finite projective
resolution, a last nonzero differential in positive degree has all matrix
entries in J. A nonzero element of the right socle of A, placed in one
free generator of its domain, is killed by that differential. Thus it
cannot be injective, a contradiction. The argument applies to arbitrary
cardinalities, since each generator has finite support in a direct sum.

For a left B-module N, restriction `N |-> e_o N` is exact and sends
B-projectives to A-projectives: it sends `Be_o` to A and `Be_v` to zero.
If N has finite projective dimension, `e_o N` is therefore A-projective.
Choose an epimorphism onto N from a projective left B-module whose
A-component maps isomorphically to `e_o N`; this is obtained from copies
of `Be_o`, then supplemented with copies of `Be_v` at the source vertex.
Its kernel is supported at v, hence is a sum of copies of the projective
left simple `Be_v`. Consequently `pd_B N≤1`.

The bound is attained. The left B-module inflated from `_A A` by the
quotient `B->A` fits in

```text
0 -> (Be_v)^(dim_k I) -> Be_o -> _A A (inflated) -> 0.
```

This sequence does not split: `Be_o` is indecomposable and both other
terms are nonzero. Thus the inflated module has projective dimension one,
and `Findim B^op=1`.

## The 15-dimensional bound-quiver presentation

Take vertices v,o, loops x,y at o, and arrows `a_ij:v->o`, for
i,j in {0,1}. Products are in traversal order. Impose all length-three
words in x,y and the relations

```text
a_0j y = 0,             a_1j x = 0,          j=0,1,
a_0j x = a_1j y,                              j=0,1,
a_00 x y = 0,           a_01 x x = 0,
a_00 x x = a_01 x y.
```

The paths starting at o give the seven basis words of A. The nontrivial
paths starting at v have basis `a_00,a_01,a_10,a_11`, the two paths
`a_00 x,a_01 x`, and their common final path `a_00 x x=a_01 x y`.
Their action is exactly the displayed dual-word action of I. Together
with e_v this proves the dimension and identifies the presentation with
the triangular algebra, without relying on a computed dimension alone.

## Verification and source screening

The [verifier](../../../experiments/homological-implications/verify_derived_delooping_gap.py)
passes over Q and F_2 using QPA's Rust port, Python package `qpa-rust`
0.1.0 and Python 3.12.11. It checks the presentation and its explicit
opposite, the dual module, all basis maps in the two Hom spaces used in
the obstruction, non-torsionlessness of `rad I` by the exact QPA decision,
the three syzygy identities, the source resolution, and the left
projective-dimension-one witness. The full command and finite scope are in
the [result](../../../results/homological-implications/derived-delooping-gap.md).
The certificate is `data/homological-implications/derived-delooping-gap.json`.
The general lower bound and the arbitrary-module upper bound are proved
above; the program does not enumerate derived certificates or arbitrary
modules. A redundant scratch test of whether the whole 21-dimensional
syzygy is a third syzygy was stopped; no result from that unfinished test
is used. The two explicit repeating syzygy identities suffice instead.

The local catalog and internal settled index, ledgers, claims, and notes
were searched before allocation. The source remains arXiv:2311.00661v2.
The forward-citation query completed both providers: Semantic Scholar
returned eight records and OpenAlex two, with nine merged bibliographic
records (including separate records for Guo's preprint and publication).
The closest sources inspected were Guo's symmetry and serial-algebra
papers, Chen's derived-equivalence counterexample, and the new
degree-shifted-invariance paper. None of their inspected statements
settles this equality. The two triangulated-category papers were screened
at title/abstract scope. Focused current searches found no matching
refutation. This is a selection audit, not publication-novelty certification.

The mathematical ingredients used above are the exact source definitions,
the standard projective-cover and triangular-module descriptions, and the
explicit arguments given here. None of the recent follow-up theorems is
needed for the proof.

## Canonical implications

- Guo–Igusa Question 5.1(2), equivalently their equality proposal at lines
  794–800, is refuted over every field, by a proof produced in the campaign.
- The separate derived-delooping finiteness conjecture remains open.
- The ordinary comparison `ddell≤sub-ddell` was already proved in
  `paper-conjecture-resolutions:9`; the homological map's assertion that
  the comparison was unknown is stale and is corrected at this checkpoint.
  Its general-degree extension remains refuted by that thread's Claim 10.
