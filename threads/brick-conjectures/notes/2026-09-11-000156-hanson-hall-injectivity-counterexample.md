# A kernel element for Hanson's interval-heart Hall morphism

Date: 2026-09-11T00:01:56+09:00
Agent: /root
Status: proved/agent; the source conjecture is refuted

## Statement and source

Hanson conjectures that the canonical homomorphism from the interval-heart
group of the torsion lattice of a finite-dimensional algebra over a finite
field to the units of its completed finitary Ringel–Hall algebra is injective.
It is not: the four-dimensional algebra

```text
Λ = k(1 --a--> 2 --b--> 1)/(ab,ba),     k = F_q,
```

is a counterexample for every finite field. Products of paths are written in
traversal order, and modules are finite-dimensional right modules.

The source is Erlend D. Børve and Maximilian Kaipel, with an appendix by
Eric J. Hanson, *Bricks and τ-tilting theory under base field extensions*,
[arXiv:2508.01040v1](https://arxiv.org/abs/2508.01040v1), submitted August 1,
2025. The exact source is
`references/items/arxiv/2508.01040v1/source/main.tex`:

- line 251 fixes right modules;
- lines 1741–1754 define the interval-heart group;
- lines 1869–1883 fix the finite-field, completed untwisted integral Hall
  algebra and characteristic-series conventions;
- lines 1936–1938 state Proposition `thm:MapToHall`, the homomorphism below;
- lines 1957–1959 state the formally labelled injectivity conjecture.

The official arXiv page still lists v1 as the only version at the September
10–11 audit. The displayed Hall-number definition has an evident repeated-N
typo: the submodule is N and the quotient is M, as in the standard Hall
product used by the source's factorization proposition. The proof below uses
that intended Hall algebra. It does not rely on that typo or on the separate
picture-group presentation's apparent typo.

## The four modules and the torsion lattice

Write S1,S2 for the simples and P1,P2 for the projectives. Their dimension
vectors and nonzero arrow maps are

| Module | Dimension | a | b |
|---|---|---|---|
| S1 | (1,0) | 0 | 0 |
| S2 | (0,1) | 0 | 0 |
| P1 | (1,1) | 1 | 0 |
| P2 | (1,1) | 0 | 1 |

These are all the indecomposables over any field. Indeed, for any
representation choose decompositions

```text
V1 = im b ⊕ H1 ⊕ L1,     ker a = im b ⊕ H1,
V2 = im a ⊕ H2 ⊕ L2,     ker b = im a ⊕ H2.
```

The maps a:L1→im a and b:L2→im b are isomorphisms. Choosing matched bases
splits the representation as
`P1^(rank a) ⊕ P2^(rank b) ⊕ S1^(dim H1) ⊕ S2^(dim H2)`.
Each listed module has endomorphism ring k. Also P1=I2 and P2=I1 are
injective, as can be seen from the bases of paths ending at vertices 2 and 1.

The two nonsplit simple extensions have middles P1 and P2. Consequently a
torsion class containing both simples is all of mod Λ. A torsion class
containing Pi contains its simple top Si. Conversely, each of the following
six additive subcategories is quotient- and extension-closed:

```text
0,    A=add S1,    B=add S2,
C=add(S1⊕P1),    D=add(S2⊕P2),    1=mod Λ.
```

For extension closure, the only nonsplit extensions between the four
indecomposables are the two simple extensions just described: Pi are
projective and injective, and the simples have no self-extensions. Quotients
of sums of S1 and P1 cannot have S2 or P2 summands, because Hom(S1,S2) and
Hom(P1,S2) vanish; the other case is symmetric. This proves both completeness
of the list and the two maximal chains
`0<A<C<1` and `0<B<D<1`.

With row the source and column the target in order S1,S2,P1,P2, the Hom
dimension matrix is

```text
1 0 0 1
0 1 1 0
1 0 1 1
0 1 1 1.
```

For a torsion interval [U,T], its heart means U^perp∩T, where U^perp
consists of modules M satisfying Hom(U,M)=0. The full interval list is:

| Interval | Indecomposables in its heart |
|---|---|
| [T,T], for each of the six torsion classes | none |
| [0,A], [D,1] | S1 |
| [0,B], [C,1] | S2 |
| [A,C] | P1 |
| [B,D] | P2 |
| [0,C] | S1,P1 |
| [0,D] | S2,P2 |
| [A,1] | S2,P1 |
| [B,1] | S1,P2 |
| [0,1] | S1,S2,P1,P2 |

Each entry denotes the additive closure of the indicated objects. There are
17 intervals, including six diagonal intervals; the table therefore also
checks that no extra equality of hearts has been omitted.

## A nontrivial commutator in the interval-heart group

Let G be the source's interval-heart group. It has one generator Z_[U,T]
for each interval. Diagonal generators are 1, equal hearts give equal
generators, and each V⊆U⊆T gives

```text
Z_[U,T] Z_[V,U] = Z_[V,T].
```

Let x,y,p,z be the generators whose hearts are add S1, add S2, add P1,
add P2, respectively. The two maximal chains give

```text
y p x = x z y.
```

This is a complete presentation:
`G = <x,y,p,z | y p x = x z y>`.
To check completeness directly, set Y_T=Z_[0,T]. Chain relations express
every interval generator as Y_T Y_U^(-1). The heart table leaves precisely
the repeated simple hearts in addition to the diagonal equalities. Set
`Y_A=x`, `Y_B=y`, `Y_C=p x`, `Y_D=z y`, and
`Y_1=y p x=x z y`; these assignments satisfy all heart equalities in the
table and hence every defining relation. They also express every generator.

Eliminating z gives `z=x^(-1)y p x y^(-1)` and identifies G with the free
group on x,y,p. Thus the commutator `w=p z p^(-1) z^(-1)` is nonidentity:
its substituted word

```text
p x^(-1) y p x y^(-1) p^(-1) y x^(-1) p^(-1) y^(-1) x
```

is freely reduced of length twelve. For a separate finite certificate,
send x to (12), y to the identity, p to (23), and z to (13) in the symmetric
group S3, with products composed right to left. The relation holds, while
w maps to the nonidentity cycle (132). The verification program checks this
assignment on all original interval generators, all 36 chains V⊆U⊆T,
and all 51 ordered pairs of intervals with equal hearts.

## Its Hall image is the identity

Write Hhat(Λ) for the completed finitary untwisted Ringel–Hall algebra over
Z. Its basis consists of module isomorphism classes [M], and the coefficient
of [E] in [M][N] counts submodules isomorphic to N with quotient isomorphic
to M. The completion allows arbitrary series in module classes; the product
is well-defined since every finite module has finitely many submodules.

The source's map φ sends each interval generator to the characteristic
series of its heart. Therefore

```text
φ(p) = sum_(r>=0) [P1^r],       φ(z) = sum_(s>=0) [P2^s].
```

We prove these two series commute in every degree. Let M=P1^r and N=P2^s,
with r,s nonnegative. Since M and N are projective, every extension in
either direction splits. Moreover,

```text
End(M)=Mat_r(k),     End(N)=Mat_s(k),
dim Hom(M,N)=dim Hom(N,M)=rs.
```

Both compositions between Hom(P1,P2) and Hom(P2,P1) vanish: each nonzero
map factors from the top of its source onto the socle of its target, and
the reverse map kills that socle. Thus the off-diagonal blocks form a
square-zero ideal in End(M⊕N). An endomorphism of M⊕N is invertible exactly
when both diagonal blocks are invertible, giving

```text
|Aut(M⊕N)| = |GL_r(q)| |GL_s(q)| q^(2rs).
```

For completeness, the number of submodules N'≅N in M⊕N with quotient M
is

```text
|Aut(M⊕N)| / (|Aut(M)| |Aut(N)| |Hom(M,N)|).
```

Indeed all such exact sequences split, so Aut(M⊕N) is transitive on these
submodules. The stabilizer of the standard N consists of block triangular
automorphisms with invertible diagonal blocks and an arbitrary map M→N.
The same argument in the reverse order uses Hom(N,M), of the same size.
We obtain the uniform identity

```text
[P1^r][P2^s] = q^(rs)[P1^r⊕P2^s] = [P2^s][P1^r]
```

for all r,s≥0, including zero. Summing coefficientwise gives
`φ(p)φ(z)=φ(z)φ(p)`. These series have constant term [0] and therefore
are units: the geometric inverse of their positive-length parts converges
in the length completion. Consequently φ(w)=1 although w≠1. This proves
failure of injectivity over every finite field, already over F2.

## Source audit and allocation

This is a new selection from the broader brick and torsion-label pool,
under the existing permission to pivot freely. The target is the general
finite-field Hall-injectivity conjecture, not a problem specific to bricks
over preprojective algebras. It does not overlap the parallel classical
pool, the four separately allocated brick conjectures, or the excluded
sources. No theorem about preprojective bricks is used.

The internal settled-conjecture index, ledgers, claims and notes were
searched for the source identifier, interval-heart groups, and Hall
injectivity. The existing Hanson–Igusa resolution, paper-conjecture
Claim 13 from arXiv:1904.03166v5, concerns existence of a different 0-Hall
homomorphism under Hall-polynomial hypotheses. It does not assert the
injectivity refuted here. Hanson's heart-controlled-generator theorem in
the present source is also unaffected: distinguishing individual interval
generators is weaker than injectivity on all group elements.

Forward-citation checks were attempted with both repository providers.
Semantic Scholar returned HTTP 429 twice. OpenAlex first failed on TeX
title normalization, then resolved the exact title
`Bricks and $τ$-tilting theory under base field extensions` to
`W4417162789` and exhausted its citation list, reporting zero citations.
The combined audit remains incomplete because Semantic Scholar failed;
zero OpenAlex citations is not evidence of universally absent citations.
Focused public searches found the original paper and a bibliographic
mention in Kaipel's doctoral thesis, but no identified settlement.
Publication priority remains uncertified. These limitations do not replace
or weaken the explicit proof above.

## Computational evidence

The [verifier](../../../experiments/brick-conjectures/verify_hanson_hall_kernel.py)
uses qpa-rust 0.1.0 through its Python binding for all algebra and module
operations. The session's qpa preflight passed. Over GF(2) and GF(3) it
exhausts AR knitting, matches all four indecomposables, checks the complete
Hom and Ext^1 matrices, verifies the two projective-injective modules and
zero cross compositions, and computes the six torsion classes by double
perpendicular closure on the complete indecomposable list. Python then
checks every interval relation in S3 and the free-group word.

The exact commands and certificate are in the
[computation record](../../../results/brick-conjectures/hanson-hall-kernel.md).
The finite computations independently check the concrete module data used
in the proof; the proof of the Hall identity for all multiplicities and
all finite fields is symbolic, not an extrapolation from those checks.

## Canonical implications

Hanson's injectivity conjecture in arXiv:2508.01040v1 is refuted, with a
proved/agent counterexample awaiting owner review. This closes one eligible
full-scope target of the September 10 broader-brick campaign. It is union
allocation 47 and resolution 34, bringing the recorded split to 16 positive
and 18 negative answers. The other brick questions retain their statuses.
