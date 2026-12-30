# Relative resolutions over short local and weakly Gorenstein algebras

Date: 2026-09-11T00:31:09+09:00
Agent: /root, /root/dell_generator_cogenerator, /root/last_layer_audit
Status: proved/agent, using the exact Ringel--Zhang theorem below.

## Statement and conventions

Let A be a finite-dimensional algebra over a field k, and let
D=Hom_k(-,k). All modules are finite. A left module M is
semi-Gorenstein-projective when Ext_A^i(M,A)=0 for every i>0.
A right module N is semi-Gorenstein-injective when
Ext_A^i(DA,N)=0 for every i>0. Duality identifies the latter condition
with semi-Gorenstein-projectivity of the left module DN.

The following statements hold.

1. If N is semi-Gorenstein-injective and has a finite ordinary
   add(A direct_sum DA)-resolution of length r, then
   Ext_A^n(N,N)=0 for every n>r. More generally, writing M=DN,
   Ext_A^n(X,M)=0 for every left semi-Gorenstein-projective X and n>r.
2. If DN is Gorenstein-projective, such a resolution forces N injective.
   Consequently left weak Gorensteinness of A implies the right
   resolution assertion, without a finite injective-dimension assumption.
3. If A/rad A=k and (rad A)^3=0, every semi-Gorenstein-injective
   right module with such a resolution is injective. The same holds
   on the left, over every field.

Here an ordinary resolution is an exact sequence with terms in the
displayed additive category. Marczinzik's SGIRes conjecture requires
the stronger approximation condition of a proper relative resolution.
Thus statements 2 and 3 imply the exact conjecture in their respective
classes. They do not resolve it for arbitrary finite-dimensional algebras.

## Dimension shifting through an ordinary coresolution

Dualize a resolution of N to an ordinary coresolution of M=DN:

    0 -> M -> G_0 -> G_1 -> ... -> G_r -> 0,
    G_i in add(_A A direct_sum D(A_A)).

For any left semi-Gorenstein-projective X, all positive groups
Ext_A^j(X,G_i) vanish. The projective summands use regular Ext
vanishing; the injective summands use injectivity in the second variable.
Put C_0=M and write the sequence as

    0 -> C_i -> G_i -> C_(i+1) -> 0,  0<=i<r,
    C_r=G_r.

The connecting maps give, for j>0,

    Ext_A^j(X,C_(i+1)) = Ext_A^(j+1)(X,C_i).

Hence for n>r,

    Ext_A^n(X,M) = Ext_A^(n-r)(X,G_r) = 0.

This also covers r=0 directly. Taking X=M proves the first
self-extension assertion, since duality reverses the two Ext arguments
and preserves their degree. No exactness after applying Hom is assumed
in this argument.

In particular, an algebra for which every nonprojective left
semi-Gorenstein-projective module has nonzero self-Ext in arbitrarily
large degrees satisfies the right ordinary-resolution assertion.

## Gorenstein-projective test modules

Suppose M is Gorenstein-projective. Choose a complete projective
coresolution and denote its successive cosyzygies by Y_i:

    Y_0=M,
    0 -> Y_i -> P_i -> Y_(i+1) -> 0,

with P_i projective and every Y_i Gorenstein-projective. Apply the
preceding vanishing to X=Y_(r+1). Dimension shifting in the first
variable gives

    0 = Ext_A^(r+1)(Y_(r+1),M) = Ext_A^1(Y_1,M).

Therefore 0->M->P_0->Y_1->0 splits and M is projective. This proves
statement 2. Left weak Gorensteinness means exactly that every finite
left semi-Gorenstein-projective module is Gorenstein-projective, so it
supplies the asserted sufficient condition. Apply the same argument to
A^op to exchange the module sides.

Thus any counterexample to SGIRes on the right must dualize to a left
semi-Gorenstein-projective module which is not Gorenstein-projective
and whose positive self-Ext vanishes eventually. These necessary
conditions alone do not produce a proper relative resolution.

## All split short local algebras

Let J=rad A, A/J=k and J^3=0. Suppose first that A is not selfinjective.
Ringel--Zhang's Theorem 1.5 states that every nonprojective finite
semi-Gorenstein-projective left module M has

    Ext_A^i(M,M) != 0 for every i>=1.

This contradicts the eventual vanishing proved above if DN is
nonprojective. Consequently N is injective. The theorem applies
directly to M; no torsionless or Loewy-length-two hypothesis is imposed.
It also includes decomposable M. Applying it to A^op proves the
left-module assertion.

If A is selfinjective, add(A direct_sum DA) consists of
projective-injective modules. Every finite exact resolution by such
modules splits successively from its leftmost injection, and its
terminal module is projective-injective. This includes the semisimple
case and completes statement 3.

In particular this covers every Ringel--Zhang six-dimensional algebra
Lambda(q) with q!=0. The earlier dual-numbers restriction argument is
unnecessary for the stronger class statement. The separate FAC
algebra was already excluded by the stronger two-Ext detector in
[the existing semi-Gorenstein-projective-freeness note](2026-09-09-165909-semi-gorenstein-projective-freeness-of-the-duplicated-algebra.md).

## Sources and audits

Claus Michael Ringel and Pu Zhang, *Gorenstein-projective modules over
short local algebras*, [arXiv:1912.02081v6](https://arxiv.org/abs/1912.02081v6),
`references/items/arxiv/1912.02081v6/source/arxiv-source.tex`:

- Lines 110--126 fix the arbitrary field, finite left modules,
  split locality and J^3=0; lines 166--174 define semi-Gorenstein-projectivity.
- Lines 340--346 state Theorem 1.5. The all-degree conclusion for
  nonselfinjective A is essential here.
- Lines 2602--2635 give Proposition 12.4 and the proof of Theorem 1.5.

Rene Marczinzik, *Gendo-symmetric algebras, dominant dimensions and
Gorenstein homological algebra*, [arXiv:1608.04212v2](https://arxiv.org/abs/1608.04212v2),
`references/items/arxiv/1608.04212v2/source/arxiv-source.tex`:
lines 217--224 define the proper approximation resolution; lines
624--648 state the conjecture; lines 651--668 prove its Gorenstein case.
Because A direct_sum DA is a generator, its proper approximation
resolutions are ordinary exact resolutions as required above.

/root/dell_generator_cogenerator supplied the eventual-self-Ext
argument and short-local consequence. /root supplied the
Gorenstein-projective test-module argument; the originating agent
checked it independently. /root/last_layer_audit independently read
the complete combined proof and exact sources and returned PASS.
/root checked the assembled argument and load-bearing source passages.
No owner-check or publication-novelty status is claimed.

## Canonical implications

Claim 51 gains the weak-Gorenstein and split-short-local sufficient
conditions. The universal SGIRes conjecture and the current resolution
goal remain open. No computation or data/ output was used.
