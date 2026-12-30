# Minimal Pagoda support cannot split across complementary blocks

Date: 2026-08-10T00:46:17+09:00
Agent: codex
Type: proof and support-coupling obstruction

## Statement

Retain the minimal bounded one-loop hypotheses of claims 39--40. Put

```text
B=k[z]/(z^d),       Gamma=fAf,       U=pAf,       V=fAp,
Q=A /^L AfA.
```

Suppose that the complementary corner has a central product decomposition

```text
Gamma=Gamma_F times Gamma_P,
U=U_F direct-sum U_P,       V=V_F direct-sum V_P.          (1)
```

Assume that the two pieces separate the first relation from the periodic
bridge class in the following sense:

```text
the multiplication U tensor_Gamma V -> pAp is zero on
    U_P tensor_(Gamma_P) V_P;

Tor_1^(Gamma_F)(U_F,V_F)=0;
Tor_1^(Gamma_P)(U_P,V_P)~=B.                              (2)
```

Then

```text
dim_k Ext_A^3(S,S)>=2.                                   (3)
```

Consequently (1)--(2) are impossible under the vector `(1,1,1,1)`. In a
hypothetical minimal counterexample, the loop-power nullhomotopy and the
degree-minus-two periodic class cannot be supported on orthogonal central
blocks of `fAf`. Some common indecomposable block must simultaneously carry
a nonzero component of the forward relation data and the first positive
bridge-Tor generator.

Indeed, the regular bimodule `B` is indecomposable over `B^e`: its
endomorphism ring is the local ring `B`. Since bridge Tor decomposes over
the central blocks of `Gamma`, claim 40 therefore puts the whole nonzero
`Tor_1` summand on a single indecomposable block. Applying the statement
with that block as `Gamma_P` shows that forward multiplication cannot
vanish there.

The point is higher rather than numerical. Under (1)--(2), homotopy transfer
cannot produce an `A_infinity` operation whose inputs all lie in the local
degree-zero algebra `B` and whose output is the periodic generator
`eta in H^(-2)(Q)`. In the continuous Koszul dual, the ordinary degree-three
residue extension over `B` and the shifted dual of `eta` therefore survive
as two independent classes. Pagoda identifies these directions through its
nonformal higher operation and has only one degree-three class.

## The block decomposition of the relative-bar model

Let `c_F,c_P` be the central idempotents of (1). Then

```text
U_i=Uc_i,       V_i=c_iV                    (i=F,P).
```

Claim 30's normalized relative-bar model has negative chain words

```text
U tensor (rad Gamma)^(tensor n) tensor V.
```

Central orthogonality decomposes every such word uniquely into an `F` word
or a `P` word. The bar differential never changes the block. Moreover the
product of a negative `F` word and a negative `P` word is zero: their
junction uses the ambient reverse multiplication

```text
V_i tensor_(pAp) U_j -> c_i Gamma c_j=0       (i!=j).     (4)
```

Write the two negative subcomplexes as `I_F` and `I_P`. The only part of
their differential which can leave negative degree is the ordinary forward
multiplication in degree minus one,

```text
U_i tensor_(Gamma_i) V_i -> pAp.
```

The first line of (2) makes this map zero on the `P` part. Hence `I_P` is a
dg ideal concentrated in negative degrees, while

```text
Q=(pAp direct-sum I_F) direct-sum I_P                      (5)
```

as a complex. The first summand in (5) is unital; the second is an
orthogonal negative ideal, acted on by degree zero but not reached by
products or differentials from `I_F`.

By Booth's triangle,

```text
H^(-2)(I_i)~=Tor_1^(Gamma_i)(U_i,V_i).
```

Thus (2) says

```text
H^(-2)(pAp direct-sum I_F)=0,
H^(-2)(I_P)~=B eta.                                      (6)
```

Claim 40 identifies the total degree-minus-two group with the regular
`B`-bimodule, so `eta` is its unique generator up to a unit of `B`.

## Transfer cannot couple `B` to the periodic block

Choose a contraction of the complex (5) onto its cohomology which respects
the direct sum. This is possible over the field `k`. Choose all representatives
of `H^0(Q)=B` in the unital first summand.

Every tree in the homotopy-transfer formula whose inputs lie in `B` remains
inside the first summand: multiplication stays there, and the contracting
homotopy respects (5). Its projection to `H^(-2)(I_P)` is therefore zero.
By (6), the first summand has no degree-minus-two cohomology either. Hence in
this strictly unital minimal model,

```text
m_r(Bbar,...,Bbar) has zero eta-component       for every r>=3, (7)
```

where `Bbar=(z)` is the augmentation ideal of `B`.

This is exactly what fails for the Pagoda normal form. Booth's transferred
minimal model on

```text
H(Q)=B[eta]
```

has a nonzero four-ary operation on degree-zero augmentation elements. In
the notation of arXiv:1911.09626, `thesis.tex` lines 3388--3410, one may
take

```text
m_4(z^(d-1),z^(d-1),z,z)=+/- eta.                        (8)
```

For `d=2` all four inputs are `z`; for `d>2` their exponents sum to `2d`.
The Catalan coefficient is a unit in characteristic zero. Equation (8) is
the minimal-model shadow of the commutator differential
`d(theta)=x zeta-zeta x` in claim 40.

For completeness, the contradiction can be read without treating the
particular transferred formula as a preferred gauge. Pass to the continuous
Koszul dual of the block-respecting minimal model. The shifted dual of
`eta` is a degree-three generator. Equation (7) says its differential has
no word made solely from the degree-one generators dual to `Bbar`, so it
survives in degree three. To see this directly, an operation landing in
degree `-2` can contribute to its differential only when it is `m_4` on
four degree-zero inputs, or `m_2` with one degree-minus-two input; the
second possibility would require a strict unit and hence disappears in the
reduced bar construction. The first possibility is excluded by (7).

Independently, the pure-`B` part of the dual is the standard Koszul dual of
`k[z]/(z^d)`, whose residue Ext is one-dimensional in degree three. Claim
40 gives `H^(-1)(Q)=0`, so the full dual has no additional degree-two
generator from negative cohomology. Its degree-two boundaries are therefore
pure `B` words, and cannot identify the pure-`B` residue class with the
shifted dual of `eta`. This proves (3), invariantly.

## Relation to the finite boundary models

Claim 42 realizes the forward factorization and alternating Tor in a finite
Morita context by setting the reverse pairing to zero. A second elementary
two-cycle component can realize the reverse polynomial bar products. If the
two mechanisms are placed on orthogonal complementary blocks, the argument
above predicts an extra marked degree-three generator.

A disposable QPA probe of the simplest such orthogonal combination over
`Q` gives a 30-dimensional algebra whose marked projective multiplicities
begin

```text
1,1,1,2,2,2,2,2,2
```

through degree eight. This computation is only a sanity check and is not
used as evidence for the theorem; (3) is the bar-dual proof of its first
extra return.

## Boundary exposed

The forward and reverse requirements can each be realized over an Artinian
corner, but not on unrelated blocks in the minimal vector. The exact
remaining realization problem is therefore indecomposable: the same
complementary block must both absorb the loop-power relation and concatenate
the periodic Tor generator.

This improves the graph-theoretic conclusion of claim 33 in the minimal
case. A cyclic bridge component is not merely present somewhere in the
complement; it must overlap the component responsible for the first marked
relation. The next step is to replace central-block overlap by radical-layer
overlap inside that common block and test whether finite radical nilpotence
forces the second degree-three class to reappear.

## Canonical implications

- Orthogonally separating the forward loop relation from the periodic
  reverse bridge class forces at least two marked degree-three extensions.
- A minimal Pagoda realization must couple both mechanisms inside one
  complementary algebra block.
- The nonzero Pagoda four-ary operation is the precise coupling datum lost
  by the orthogonal finite boundary construction.
