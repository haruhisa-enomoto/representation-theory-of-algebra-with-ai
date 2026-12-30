# Betti growth excludes the commutative rigid syzygy orbit

Date: 2026-09-12T07:41:15+09:00
Agent: /root
Status: proved/agent from the identified literature example; AUS-036 remains open

Let R and M be the thirty-dimensional commutative local self-injective
F₂-algebra and its thirty-one-dimensional module in Section 3 of
Böhmler–Marczinzik, arXiv:2608.09701v1.
All modules here are finite right modules.

**Theorem.** For every field extension F₂⊆K, put R_K=R⊗K and M_K=M⊗K.
Then M_K is indecomposable and nonprojective, and

```
Extⁿ_{R_K}(M_K,M_K) = 0  exactly when n=1 or n=2,   for n≥1.
```

Its minimal Betti numbers grow exponentially. Its minimal syzygies
and cosyzygies ΩᵃM_K, a∈Z, are pairwise nonisomorphic indecomposable
rigid modules. Nevertheless, no two different members can belong
to the same rigid subcategory: at least one of the two cross-Ext¹
groups is nonzero.

Consequently each relative family P(C) or I(C), for any
extension-closed C⊆mod R_K, contains at most one member of this
whole two-sided syzygy orbit. This does not require approximations
and allows arbitrary additional objects in C. In particular, taking
a sparse infinite subsequence of this orbit cannot provide an
AUS-036 counterexample.

The all-degree nonvanishing is proved by inequalities; it is not
inferred from a finite computed prefix. No new resolution calculation
is needed.

## A general Betti-growth estimate

Let A be a split local finite-dimensional k-algebra with radical J,
dimension a and embedding dimension e=dim_k(J/J²). Let N be a finite
module, N_n=ΩⁿN for n≥0, and b_n=dim_k top N_n. Thus the nth term
of its minimal projective resolution is A^{b_n}.

For a minimal projective cover P=A^{b_n}→N_n with kernel N_{n+1},
the induced epimorphism

```
PJ/PJ² → N_n J/N_n J²
```

has kernel (N_{n+1}+PJ²)/PJ². Since N_{n+1}J⊆PJ², the top of
N_{n+1} maps onto that kernel. It follows that

```
b_{n+1} ≥ e b_n − dim(N_n J/N_n J²)
        ≥ (e+1)b_n − dim N_n.                                 (1)
```

For n≥1 the previous projective-cover sequence gives
dim N_n=a b_{n−1}−dim N_{n−1}. Hence

```
b_{n+1} ≥ (e+1)b_n − a b_{n−1} + dim N_{n−1}
        ≥ (e+1)b_n − a b_{n−1}.                               (2)
```

In particular, if r>0 satisfies e+1−a/r≥r and
b_n≥r b_{n−1}, then b_{n+1}≥r b_n. This gives an invariant lower
bound on successive ratios without requiring a linear resolution,
a Koszul algebra, or eventual periodicity.

There is a corresponding cross-Ext estimate. For any finite module Y
of dimension m and socle dimension s, every k-linear map
top N_n→soc Y is A-linear. Thus dim Hom_A(N_n,Y)≥s b_n. Applying
Hom_A(−,Y) to the projective-cover sequence gives, for n≥1,

```
dim Extⁿ_A(N,Y)
 = dim Hom_A(N_n,Y) − m b_{n−1} + dim Hom_A(N_{n−1},Y)
 ≥ s b_n − (m−s)b_{n−1}.                                     (3)
```

In particular, a successive Betti ratio greater than (m−s)/s
forces the corresponding Ext group to be nonzero. The estimate uses
ordinary vector-space dimensions and the split-local hypothesis.

## The published graded presentation starts the growth

The algebra R is standard graded, and the published module is given
by a linear presentation. Their Hilbert series are

```
H_R(t) = 1+14t+14t²+t³,
H_M(t) = 2+25t+4t².
```

These are the radical-layer dimensions in the source: the modules
are generated in degree zero and the algebra is generated in degree
one. Write N_n=ΩⁿM. Subtracting H_M from 2H_R gives

```
H_{N_1}(t)=3t+24t²+2t³,       dim N_1=29.
```

The three degree-one presentation columns are its minimal generators,
so its graded projective cover is R(−1)³. Therefore

```
H_{N_2}(t)=3t H_R(t)−H_{N_1}(t)=18t²+40t³+3t⁴,
dim N_2=61.
```

Since N_2 has no degree below two, its eighteen-dimensional degree-two
part injects into top N_2. In particular

```
b_0=2,       b_1=3,       b_2≥18.                             (4)
```

This lower bound suffices. We do not assume that those eighteen
elements generate all of N_2, or that later syzygies are linear.
Formula (1), with e=14, gives

```
b_3 ≥ 15b_2−61 ≥ 209,
b_3 ≥ 10b_2,
```

where the second inequality follows from 5b_2≥90>61. Formula (2),
with a=30, now shows that whenever b_n≥10b_{n−1},

```
b_{n+1} ≥ 15b_n−30b_{n−1} ≥ 12b_n.
```

Induction yields

```
b_n≥10b_{n−1}       for every n≥3,
b_{n+1}≥12b_n       for every n≥3,
b_n≥209·12^{n−3}    for every n≥3.                            (5)
```

Because MJ³=0, the four-dimensional space MJ² is contained in
soc M. Thus m=31 and s≥4. Applying (3) with Y=M gives

```
dim Extⁿ_R(M,M) ≥ 4b_n−27b_{n−1} > 0             (n≥3).       (6)
```

For example the first lower bound is already
4(15b_2−61)−27b_2=33b_2−244≥350. The earlier repository audit
reports the exact value dim Ext³_R(M,M)=404; that calculation is
not needed for (6). The vanishings in degrees one and two are
the published theorem. This proves the full positive-degree support.

## Absolute indecomposability and field extension

The source gives dim_F₂ M=31 and dim_F₂ End_R(M)=47, and proves
M indecomposable. Hence E=End_R(M) is a finite-dimensional local
F₂-algebra. Write d=dim_F₂(E/rad E). Every composition factor of
an E-module has F₂-dimension d. Applying this to E and to the
natural E-module M shows

```
d divides 47,        d divides 31,        hence d=1.
```

Thus E/rad E=F₂. After any scalar extension K, the nilpotent ideal
(rad E)⊗K has quotient K, so E⊗K is local. Since
End_{R_K}(M_K)=E⊗K, the module M_K is indecomposable. The algebra
R_K remains local of dimension thirty, while dim_K M_K=31, so
M_K is nonprojective. The same argument also strengthens the
field-extension boundary in the
[local-Hopf note](2026-09-12-072949-local-hopf-extension-categories-have-only-ordinary-relative-projectives.md):
add(R_K⊕M_K) has exactly two relative indecomposables of each kind
over every field of characteristic two.

Scalar extension preserves the graded Hilbert functions and all
finite-dimensional Ext groups. Minimality of projective resolutions
is preserved because rad R_K=(rad R)⊗K. Hence (4)–(6) and the
two initial vanishings hold over every K.

## No pair of different syzygies is rigid

Fix K and omit subscripts. Since R is self-injective, Ω is an
autoequivalence of its stable category. The minimal representatives
ΩᵃM, a∈Z, remain indecomposable, nonprojective, and individually
rigid. Periodicity would bound the Betti numbers of M, contrary to
(5). Thus the representatives are pairwise nonisomorphic.

Take a<b and put d=b−a. If d≥2, stable shift cancellation and
dimension shifting give

```
Ext¹_R(ΩᵇM,ΩᵃM) ≅ Ext^{d+1}_R(M,M) ≠ 0.
```

If d=1, the other direction gives

```
Ext¹_R(ΩᵃM,Ωᵃ⁺¹M) ≅ underline End_R(M) ≠ 0,
```

because M is nonprojective. These two cases exhaust all different
members of the two-sided orbit. Relative projectives are mutually
Ext¹-orthogonal, and the same holds for relative injectives. Each
relative family therefore meets this orbit in at most one object,
regardless of other objects in the ambient subcategory.

## Sources, provenance and canonical implications

The base presentation, its Hilbert functions, the two initial
vanishings, indecomposability, and the End dimension are from
Bernhard Böhmler and René Marczinzik, *Tor and Ext vanishing results
for commutative Artinian rings*,
[arXiv:2608.09701v1](https://arxiv.org/abs/2608.09701v1).
In the exact local source
`references/items/arxiv/2608.09701v1/source/Mainfilenew_revised_1_.tex`,
see lines 885–907 for R, 909–941 for the graded module presentation
and radical layers, and 943–963 for the initial syzygies and Hom
dimensions. This session does not claim an
independent rerun of those computations.

The new assertions are the all-degree nonvanishing deduced from
(1)–(5), absolute indecomposability, and the complete syzygy-orbit
exclusion. The QPA preflight passed while a further computation was
being considered; the graded estimate then made that computation
unnecessary. No new experiment or data file was produced.

This closes the construction from arbitrary syzygies and cosyzygies
of this particular commutative rigid module. Other rigid modules over
R_K and other symmetric algebras remain outside the obstruction.
The full AUS-036 goal is unchanged and unresolved.
