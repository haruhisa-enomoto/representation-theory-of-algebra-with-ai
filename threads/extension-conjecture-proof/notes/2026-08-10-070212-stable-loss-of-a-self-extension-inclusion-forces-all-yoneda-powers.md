# Stable loss of a self-extension inclusion forces all Yoneda powers

Date: 2026-08-10T07:02:12+09:00
Agent: codex
Type: singular-triangle obstruction for the final tail comparison

## Statement

Let `A` be a finite-dimensional algebra, let `S` be a right `A`-module of
infinite projective dimension, and let

```text
0 -> S --i--> R -> S -> 0                              (1)
```

represent `alpha in Ext_A^1(S,S)`. For any `r>=0`, choose a comparison lift

```text
i_r:Omega_A^r(S) -> Omega_A^r(R).                     (2)
```

If `i_r` factors through a finite projective module for even one `r`, then

```text
alpha^n != 0 in Ext_A^n(S,S)              for every n>=1. (3)
```

Consequently, in a hypothetical bounded Extension-Conjecture pattern, every
syzygy comparison (2) is nonzero in the ordinary stable category. In
particular, claim 61's canonical dual-numbers tail map

```text
Omega_A^(M+1)(S_p) -> Omega_A^(M+1)(pA/I)
                       ~= Omega_A^M(I),
I=pA(1-p)A,                                             (4)
```

cannot factor through a projective module. This conclusion requires no
injective-dimension hypothesis. In the campaign scope, infinite projective
dimension follows from the Strong No Loop Theorem. The argument itself is
characteristic-free.

## Passage to the singularity category

Write

```text
D_sg(A)=D^b(mod-A)/perf(A).
```

The short exact sequence (1) gives the distinguished triangle

```text
S --i--> R -> S --alpha--> S[1].                       (5)
```

In `D_sg(A)`, the standard syzygy triangles identify

```text
Omega_A^r(S) ~= S[-r],       Omega_A^r(R) ~= R[-r].   (6)
```

Under these identifications the image of any comparison lift `i_r` is the
shift `i[-r]`; the ambiguity in a syzygy lift factors through a projective
and disappears in the quotient.

If (2) factors through a projective, its image in `D_sg(A)` is zero.
Equations (6) then imply that `i=0` in `D_sg(A)`.

## The connecting loop becomes a split epimorphism

A distinguished triangle whose first map is zero is split. Applied to (5),
this says that

```text
alpha:S -> S[1]
```

is a split epimorphism in `D_sg(A)`. Every shift `alpha[n]` is therefore a
split epimorphism, and their composites are split epimorphisms:

```text
alpha^n:S -> S[n]                         (n>=1).      (7)
```

Because `pd_A(S)=infinity`, the object `S` is nonzero in `D_sg(A)`, and so
is every shift `S[n]`. A split epimorphism onto a nonzero object cannot be
zero. Hence the image of (7) in `D_sg(A)` is nonzero.

The morphism (7) is the image of the ordinary Yoneda power

```text
alpha^n in Hom_(D^b(A))(S,S[n])=Ext_A^n(S,S).
```

The quotient functor cannot turn a zero morphism into a nonzero one, so the
ordinary Yoneda power itself is nonzero. This proves (3).

## Application to the dual-numbers comparison

For

```text
R=pA/I,       I=pA(1-p)A,
```

the sequence (1) is the nonsplit radical sequence of
`pA/I~=k[t]/(t^2)`. Claim 61 constructs (4) precisely by restricting the
degree-`M` lift of `i`; thus (4) is `i_(M+1)`.

If total self-Ext were bounded, (3) would be impossible. Therefore (4)
does not factor through any projective module. This strictly strengthens
the injective-dimension criterion formerly recorded as claim 64: the two
projective-target Ext defects from that argument are possible, but neither
can make this particular tail comparison stably zero.

Stable nonvanishing alone does not prove Extension. The remaining datum is
the distinguished triangle obtained from (5) after moving to the two
wholly complementary tails. Its connecting morphism is the shifted loop
class and is nilpotent under the bounded hypothesis, while its first map is
now known to be genuinely nonzero in the ambient stable category. The next
step must use the induced-corner structure of those two tails, rather than
try to absorb the map through ambient projectives.

The left-module version follows by passing to `A^op`.

## Canonical implications

- Stable loss of one syzygy of a self-extension inclusion forces every
  Yoneda power of the extension class to survive.
- Every bounded loop pattern has stably nonzero self-extension-inclusion
  comparisons in all syzygy degrees.
- Claim 61's final dual-numbers tail map is stably nonzero without any
  injective-dimension hypothesis.
