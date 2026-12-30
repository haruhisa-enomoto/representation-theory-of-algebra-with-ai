# Cartan-pencil parity and the limit of repetitive K0

Date: 2026-07-21T08:20:19+09:00
Agent: codex

## Statement

Use the notation of `proj-inj:6`. For an Artin algebra `A` with `n=|A|`,
define its repetitive Cartan polynomial

```text
q_A(t)=det(C_A^P+t C_A^I),
```

where `C_A^P` and `C_A^I` are the projective and injective composition
matrices with compatible indexing.

1. If `T_A` is a good Wakamatsu tilting module, `Gamma=End_A(T)`, and
   `q_A(t)` is nonzero, then

   ```text
   |T|-|A| is even.
   ```

   Thus a good Wakamatsu counterexample with regular Cartan pencil has defect
   of absolute value at least two.

2. The full shift-equivariant stable Grothendieck module of the repetitive
   algebra does not determine the number of simples in the Cartan-singular
   case. There are Artin algebras with arbitrarily many simples for which this
   Grothendieck module is zero. Consequently no use of its higher Fitting
   ideals alone can extend `proj-inj:6` to all good Wakamatsu modules.

## Parity proof

As in `proj-inj:6`, after matching simples by Artin duality there is a positive
diagonal rational matrix `D` such that

```text
C_A^I=D^{-1}(C_A^P)^T D.
```

Taking transpose and conjugating by `D` shows that the Cartan polynomial is
reciprocal with center `n/2`:

```text
q_A(t)=t^n q_A(t^{-1}).                         (1)
```

If the support interval of the nonzero polynomial `q_A` is `[a,b]`, equation
(1) gives `a+b=n`.

For a good Wakamatsu module, `proj-inj:6` proves equality of the principal
Fitting ideals

```text
(q_A(t))=(q_Gamma(t)).                          (2)
```

Hence `q_A(t)=+/- t^s q_Gamma(t)` for an integer `s`. If the support interval
of `q_Gamma` is `[c,d]`, then `[a,b]=[c+s,d+s]`. Reciprocity gives

```text
|A|=a+b=c+d+2s=|Gamma|+2s.
```

Since `|Gamma|=|T|`, the defect is even.

## A zero-K0 family

Let `B=kQ/J^2`, where `Q` has two vertices, one arrow `1 -> 2`, two arrows
`2 -> 1`, and one loop at vertex `2`; `J` is the arrow ideal. With columns
given by the composition vectors of the indecomposable right projectives, the
Cartan matrix is

```text
C = [1 2].
    [1 2]
```

Indeed, `e_1B` has factors `S_1,S_2`, while `e_2B` has its top `S_2`, two
copies of `S_1` from the two arrows to vertex `1`, and a second copy of `S_2`
from the loop. The algebra is split, so `C_B^I=C^T`, and direct calculation
gives

```text
C+t C^T = [1+t   2+t  ],
           [1+2t  2+2t]

det(C+t C^T)=-t.
```

The determinant is a unit in `Z[t,t^{-1}]`. Therefore the presentation in
`proj-inj:6` has invertible presentation matrix and

```text
K_0(underline(mod hat B))=0
```

even as a module equipped with the degree-shift action.

For every `r>=1`, take the direct product `B^r`. Its repetitive Cartan matrix
is the block sum of `r` copies of the matrix above. Its stable Grothendieck
module is still zero, while it has `2r` simple modules. Thus the number of
simple modules cannot be reconstructed from this invariant, even using its
entire module structure or any collection of Fitting ideals.

This does not rule out stronger invariants of the full repetitive category.
It rules out only the current Grothendieck-module route as a universal
extension of `proj-inj:6`.

## Canonical implications

- Add the regular-pencil parity filter and the zero-`K_0` family as
  `proj-inj:7`, status `proved/agent`.
- A proposed good Wakamatsu witness of odd defect must have identically zero
  repetitive Cartan determinant polynomial.
- Close higher Fitting ideals of the stable repetitive `K_0` module as a
  universal repair of the singular-Cartan gap. Any continuation must use
  more of the repetitive category or a different invariant.
