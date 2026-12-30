Date: 2026-07-12 15:30 JST
Agent: codex
Type: counterexample

# Green coproduct detects Q/S closure exactly, but the Hall antipode is non-coordinate already in A2

## Outcome

Let `H=kQ` be hereditary over a finite field and let `A=H/I` be
representation finite.  The `A`-modules form a finite indecomposable window
inside `mod H` which is closed under submodules, quotients, and direct sums.
Green's coproduct gives an exact coalgebraic reformulation:

```text
quotient-closed coordinate classes = coordinate left coideals;
submodule-closed coordinate classes = coordinate right coideals.       (0.1)
```

This statement includes quotients of arbitrary direct sums; it is not an
objectwise approximation.

However, the Hall antipode does not carry these coordinate coideals to
coordinate coideals.  This fails already for hereditary `A2`, even for a
subcategory which is simultaneously quotient and submodule closed.  Thus
the Hopf identity exchanges abstract left and right coideals but supplies no
bijection, graded or ungraded, between the **coordinate** coideals counted by
`L_Q` and `L_S`.

The commutative diamond gives a second independent obstruction.  Its
`A`-module window is a Green subcoalgebra of the hereditary Hall coalgebra,
but it is not a Hall subalgebra: a nonsplit hereditary extension of two
window modules can violate the commutativity relation.  Hence the window has
no inherited Hall Hopf algebra or internal antipode.

These are obstructions to the proposed hereditary-cover/Hall route, not
counterexamples to OP or weak OP.

## 1. Exact source and conventions

For a finitary hereditary category, use the unnormalized Hall basis `[M]` and

```text
[M]*[N] = sum_[L] F^L_(M,N) [L],                            (1.1)
```

where `F^L_(M,N)` counts subobjects `N` of `L` with quotient `M`.  Green's
coproduct is

```text
delta([L]) = sum_[M],[N] h_L^(M,N) [M] tensor [N],           (1.2)
```

and `h_L^(M,N)` is nonzero exactly when an exact sequence

```text
0 -> N -> L -> M -> 0                                       (1.3)
```

exists.  The multiplication, coproduct, iterated flag coefficients, and
antipode formula are stated in Jie Xiao, Fan Xu, and Minghui Zhao,
*Ringel--Hall algebras beyond their quantum groups I: Restriction functor and
Green formula*, at

```text
references/items/arxiv/1609.03678/source/arxiv.tex:228-313.
```

In particular, lines `262-284` give the iterated-flag formula

```text
sigma([M])
 = delta_(M,0)
   + sum_(r>=1) (-1)^r
       sum_(N,M_1,...,M_r nonzero)
       h_M^(M_1,...,M_r) F^N_(M_1,...,M_r) [N].              (1.4)
```

The anti-algebra and anti-coalgebra identities, including the tensor flip,
are at lines `301-313`.  Twisting changes nonzero coefficients but does not
repair the support obstructions below.

## 2. Coordinate coideal theorem

Let `W=ind A`, viewed inside `mod H`.  For `C subset W`, define the full
graded coordinate space

```text
H_C = span{[M] : M in add C}.                               (2.1)
```

The use of `add C` is load-bearing: (2.1) contains every multiplicity vector,
so it sees quotients of arbitrary direct sums.  Put `H_W` for the same space
with `C=W`.

Every submodule and quotient of an `A`-module is annihilated by `I`.  Since
`A` is representation finite, it follows that

```text
delta(H_W) subset H_W tensor H_W;                           (2.2)
```

thus `H_W` is a graded subcoalgebra of the hereditary Hall coalgebra.

### Theorem 2.1

For every `C subset W`:

```text
add C is quotient closed
 iff delta(H_C) subset H_C tensor H_W;                       (2.3)

add C is submodule closed
 iff delta(H_C) subset H_W tensor H_C.                       (2.4)
```

### Proof

Suppose `add C` is quotient closed and let `[L]` be a basis element of
`H_C`.  Every nonzero summand `[M] tensor [N]` of `delta([L])` comes from
(1.3).  The first factor `M` is a quotient of `L in add C`, hence lies in
`add C`.  This proves the forward implication of (2.3).

Conversely, let `L in add C` and let `L ->> M` be any quotient, with kernel
`N`.  The exact sequence contributes a nonzero coefficient of
`[M] tensor [N]` to (1.2).  The coordinate left-coideal condition forces
`[M] in H_C`, equivalently every indecomposable summand of `M` belongs to
`C`.  Thus `M in add C`.  This is quotient closure under arbitrary direct
sums.  The proof of (2.4) is identical using the second, submodule factor.
QED

Theorem 2.1 is the strongest unconditional consequence of Green's coproduct
for this problem.  To deduce OP from it, one would still need the antipode or
another map to preserve coordinate spaces.  It does not.

## 3. Exact A2 antipode obstruction

Take the hereditary quiver `1->2`.  Write `S_1,S_2` for the simples and `P`
for the nonsplit module in

```text
0 -> S_2 -> P -> S_1 -> 0,                                  (3.1)
```

and put `D=S_1 direct-sum S_2`.  Over `F_q`,

```text
[S_1]*[S_2]=[P]+[D],
[S_2]*[S_1]=[D].                                            (3.2)
```

The automorphism numbers are

```text
a_(S_1)=a_(S_2)=a_P=q-1,
a_D=(q-1)^2.                                                (3.3)
```

Therefore the flag coefficient for the unique composition flag of `P` is
`q-1`, while the two flag coefficients for `D` are both `1`.  Substitution
in (1.4) gives

```text
sigma([P])=(q-2)[P]+(q-1)[D],
sigma([D])=[P]+[D].                                         (3.4)
```

Now take

```text
C={S_1,S_2}.                                                (3.5)
```

The semisimple category `add C` is both quotient and submodule closed.  Its
coordinate space in degree `alpha_1+alpha_2` is the one-dimensional space

```text
(H_C)_(alpha_1+alpha_2)=span{[D]}.                          (3.6)
```

But (3.4) sends (3.6) to

```text
span{[P]+[D]},                                              (3.7)
```

which is not the coordinate degree slice of any subset of
`{S_1,S_2,P}`.  Indeed `sigma([S_i])=-[S_i]`, so any proposed target
coordinate space must contain both simples; its degree
`alpha_1+alpha_2` slice is then either `span{[D]}` or
`span{[D],[P]}`, never (3.7).

This proves:

### Proposition 3.1

The Hall antipode does not preserve coordinate left/right coideals, even for
the full hereditary `A2` window and even on bi-closed coordinate
subcategories.

There is also no generic leading-term repair.  For every `q>2`, both vectors
in (3.4) have support `{[P],[D]}`.  Under any total order of the Hall basis
they therefore have the same leading basis vector, so the associated leading
map cannot be a permutation or a bijection of coordinate labels.  The
special cancellation at `q=2` in the first line of (3.4) does not repair the
second line and is not a generic Hall mechanism.

## 4. The commutative diamond window is not a Hall subalgebra

Let `H=kQ`, where

```text
      1
     / \
    0   3
     \ /
      2
```

has arrows

```text
a:0->1,  b:0->2,  c:1->3,  d:2->3,
```

and let

```text
A=H/(c a-d b),                                              (4.1)
```

the commutative-diamond incidence algebra.

Define `A`-modules

```text
N=S_3,

M_0=M_1=M_2=k,  M_3=0,
M_a=M_b=1.                                                  (4.2)
```

Now define an `H`-module `E` with a one-dimensional space at every vertex
and arrow maps

```text
E_a=E_b=E_c=1,       E_d=0.                                 (4.3)
```

Then `N` is the submodule supported at vertex `3`, and quotienting it out
gives `M`.  Hence

```text
0 -> N -> E -> M -> 0                                      (4.4)
```

is exact in `mod H`.  Both end terms satisfy (4.1), but

```text
E_c E_a=1 != 0=E_d E_b,                                    (4.5)
```

so `E` is not an `A`-module.  Equivalently, the hereditary Hall product

```text
[M]*[N]
```

has a nonzero `[E]` term outside `H_W`.

Thus the diamond window is a subcoalgebra by (2.2), but not a subalgebra.
Green compatibility in the ambient hereditary Hall algebra cannot be
restricted to a Hopf structure on the window, and there is no internal
antipode whose coordinate coideals could be compared.

## 5. Campaign consequence

The hereditary cover gives a useful dictionary but no symmetry theorem:

```text
Q-closed  <-> coordinate left coideal
S-closed  <-> coordinate right coideal.
```

The Hopf antipode exchanges abstract sides only after taking non-coordinate
linear combinations, and the nonhereditary window is generally not stable
under the Hall multiplication used to define that antipode.  Consequently
neither the antipode nor Green's formula yields a graded Q/S bijection for
finite bi-closed windows without an additional, independent theorem forcing
coordinate preservation.  Proposition 3.1 shows that such preservation is
false in the smallest hereditary example.

## Proposed ledger changes

- Add `proved/agent`: Theorem 2.1, the exact Green left/right coordinate
  coideal characterization, explicitly including arbitrary direct sums.
- Add `refuted`: the Hall antipode preserves coordinate coideals or induces a
  Q/S coordinate bijection, by Proposition 3.1 in hereditary `A2`.
- Add `refuted`: the hereditary Hall Hopf structure restricts to the
  commutative-diamond `A`-module window; cite (4.2)--(4.5).
- Do not alter the main incidence OP target; these results close only the
  hereditary-cover/Hall-coalgebra route.
