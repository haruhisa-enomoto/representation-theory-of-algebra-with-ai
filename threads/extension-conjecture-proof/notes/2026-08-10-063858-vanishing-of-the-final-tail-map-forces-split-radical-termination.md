# Vanishing of the final tail map forces split radical termination

Date: 2026-08-10T06:38:58+09:00
Agent: codex
Type: exact zero-restriction criterion

## Statement

Retain claim 61's bounded right-module dual-numbers setup. Let

```text
F_M:P_M^S -> Q_(M-1)^I,
bar(F):X_S -> X_I,                                     (1)

X_S=Omega_A^(M+1)(S_p),       X_I=Omega_A^M(I),
I=pA(1-p)A.
```

Put

```text
b=mult_(pA)(P_M^S)>0.                                  (2)
```

After projective basis changes, choose decompositions

```text
P_M^S=(pA)^b direct-sum C,
Q_(M-1)^I=(pA)^b direct-sum D                          (3)
```

for which

```text
F_M = [ I_b  0 ]
      [  0   G ].                                      (4)
```

If the restricted tail map `bar(F)` is zero, then the last simple
differential restricts to a split monomorphism

```text
d_M^S|(pA)^b:(pA)^b -> Omega_A^M(S_p),                (5)
```

and its image is a projective direct summand of `Omega_A^M(S_p)`. Since the
resolution is minimal, (5) is a radical embedding into `P_(M-1)^S`.

Thus ordinary vanishing of the canonical tail map is possible only if every
final marked projective branch terminates by embedding, as a projective
summand of the preceding syzygy, into the radical of the previous
projective. The infinite continuation then lies entirely in the
complementary summands.

The statement is characteristic-free.

## Diagonalizing the marked unit block

Claim 61 says that the marked block of `F_M` has full column rank modulo the
radical. Choose `b` matching marked target summands. Over the local ring
`pAp`, that block is a split injection between finite free modules.
Invertible row and column operations put it in the form `[I_b,0]^T`.

Maps between marked and complementary projective summands lie in the
radical. Once the identity block is present, triangular automorphisms of
the source and target eliminate both cross blocks. Absorb every unmatched
marked target summand into `D`. This gives (3)--(4).

These basis changes are projective automorphisms and may be applied to the
neighboring differentials, so they preserve minimality and the actual
syzygies.

## Factoring the marked projection through the preceding syzygy

Let

```text
pi:P_M^S -> (pA)^b,       j:(pA)^b -> P_M^S            (6)
```

be the projection and inclusion from (3). Equation (4) says that projection
of `F_M` to the matched marked target is exactly `pi`.

If `bar(F)=F_M|X_S` is zero, then

```text
pi(X_S)=0.                                             (7)
```

The differential induces an isomorphism

```text
P_M^S/X_S ~= Omega_A^M(S_p).                           (8)
```

Therefore (7) makes `pi` factor uniquely through (8): there is a map

```text
h:Omega_A^M(S_p)->(pA)^b
```

such that

```text
h d_M^S=pi.                                            (9)
```

Composing (9) with `j` gives

```text
h d_M^S j=pi j=I_b.                                   (10)
```

Hence `d_M^S j` is a split monomorphism, and its image is a projective
direct summand of `Omega_A^M(S_p)`. Minimality gives

```text
d_M^S(P_M^S) subset P_(M-1)^S J,                      (11)
```

so the embedding is radical as asserted.

The left-module version follows by passage to `A^op`.

## Boundary exposed

A marked unit comparison cannot vanish on the final syzygy by a scalar or
rank cancellation. It can vanish only because the final marked projective
summands have zero intersection with that syzygy: they inject into the
preceding syzygy and terminate as finite projective branches.

Such radical projective embeddings can occur in finite-dimensional
algebras, so this is not yet a contradiction. The remaining
finite-dimensional input must show that the particular `b` simultaneous
embeddings selected by the dual-numbers comparison are incompatible with
the `x`-stable correction ideal, or else that their complementary remainder
still carries claim 57's marked strand.

Projective triviality of `bar(F)` is weaker than ordinary vanishing and is
not settled by this argument.

## Canonical implications

- Ordinary vanishing of the exact final-tail comparison forces all final
  marked branches to terminate as split radical embeddings.
- The permanent complementary tail is disjoint from the matched marked
  summands already inside `P_M^S`.
- The next obstruction is simultaneous radical termination compatible with
  the `x`-stable correction ideal; generic unit-block cancellation has been
  eliminated.
