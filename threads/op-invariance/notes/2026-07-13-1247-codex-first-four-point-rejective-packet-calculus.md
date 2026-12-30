Date: 2026-07-13 12:47 JST
Agent: codex
Type: proof

# The first four-point rejective packet: a direct-sum Horn calculus and its exact Q/S compensation

## 0. Outcome

The first genuinely multi-point two-sided rejective packet already carries a
non-unary restoration law.  Let

```text
A = k(1 <- 2 -> 3)
```

and use finite-dimensional **right** modules.  Equivalently, write the modules
as representations of `1 -> 2 <- 3`.  Denote the six indecomposables by

```text
a=(1,0,0),   p=(0,1,0),   c=(0,0,1),
x=(1,1,0),   y=(0,1,1),   i=(1,1,1),                 (0.1)
```

where every nonzero arrow in `x,y,i` is the identity.  The central-vertex
quotient gives the two-sided rejective subcategory

```text
C' = mod(A/Ae_2A) = add{a,c},
S  = ind A-ind C' = {p,x,y,i}.                          (0.2)
```

No point of `S` is projective-injective in `mod A`, so this packet cannot even
begin a singleton rejective filtration.  Its source/sink ladder is the
Auslander--Reiten sequence

```text
0 -> p -> x direct_sum y -> i -> 0.                    (0.3)
```

The exact quotient-restoration Horn system over a base `B subset {a,c}` is

```text
x -> a,       y -> c,       i -> a,c,       x AND y -> i,       (Q)
```

with `p` free.  The exact submodule-restoration Horn system is

```text
x -> p,       y -> p,       i -> x,y.                         (S)
```

The binary Q rule is indispensable: it is the epimorphism
`x direct_sum y ->> i` in `(0.3)`.  Omitting it gives the familiar erroneous
single-summand count `26` instead of `24`.

The packet fibers are not pointwise Q/S equal.  Nevertheless their weighted
compensation is exact:

```text
R_Q(A;q)=R_S(A;q)
        =1+3q+5q^2+6q^3+5q^4+3q^5+q^6
        =[4]!_q.                                         (0.4)
```

This is not a new algebra class beyond hereditary Dynkin.  It is, however, the
first complete direct-sum-safe restoration calculus for an irreducible
multi-point Iyama packet.  It shows concretely how an epic left-approximation
boundary and one source-map toppling combine: the former supplies the unary
boundary rules, while the middle-to-end map of the invertible ladder supplies
the higher-arity rule.

The proof is valid over every field.

## 1. Rejectivity, the ladder, and why singleton restoration cannot apply

The modules killed by `Ae_2A` are exactly `p,x,y,i`, so `(0.2)` is the module
category of a factor algebra.  It is therefore closed under factors and
submodules, and its inclusion has epic left and monic right adjoints; hence it
is two-sided rejective.

For the representation `1 -> 2 <- 3`, the indecomposable projectives are

```text
p,x,y,
```

and the indecomposable injectives are

```text
a,c,i.
```

The two lists are disjoint.  Iyama's one-point criterion therefore excludes
every singleton rejection at the first step.  A checkable source is Iyama,
*Rejective subcategories of artin algebras and orders*,

```text
references/derived/text/iyama-rejective-subcategories.txt,
lines 1027--1044.                                        (1.1)
```

The maps in `(0.3)` are, explicitly, the two inclusions of the central simple
into `x` and `y`, followed by the sum of the inclusions `x,y -> i`.  The kernel
of the latter map is one copy of `p`, with the sign adjusted harmlessly in
characteristic two.  This is the almost-split sequence beginning at the unique
packet projective and ending at the unique packet injective.

In Iyama's language it is the first nontrivial invertible ladder/Nakayama-pair
packet.  The definition and support pairing are in

```text
references/derived/text/iyama-tau-categories-II.txt,
lines 501--538,                                           (1.2)
```

and the associated two-sided exact ladder complex is at lines `554--577`.
The fact that the ladder construction preserves direct sums is explicit in
Iyama, *tau-Categories I: Ladders*,

```text
references/derived/text/iyama-tau-categories-I.txt,
lines 465--474.                                           (1.3)
```

These sources explain the shape and its source-map toppling, but they do not
state the closure enumeration below.

## 2. Epic left approximations and the complete quotient trace table

The epic left `C'`-approximations of the packet vertices are

```text
p -> 0,
x ->> a,
y ->> c,
i ->> a direct_sum c.                                   (2.1)
```

Consequently selection of `x,y,i` forces respectively `a,c,{a,c}` in the
residual base.  This is exactly the full-packet boundary mechanism of
`2026-07-13-1132-codex-singleton-rejection-shell-horn-theorem.md`, but it
does not yet control proper packet subsets.

The missing internal datum is `(0.3)`: if both `x` and `y` are selected, their
direct sum has the indecomposable factor `i`.  There are no other internal or
mixed generators.  Here is the complete list of inclusion-minimal supports of
an epimorphism onto each indecomposable:

```text
target    inclusion-minimal epic source supports
 a        {a}, {x}, {i}
 p        {p}
 c        {c}, {y}, {i}
 x        {x}
 y        {y}
 i        {i}, {x,y}.                                   (2.2)
```

This table is checked directly in the three vertex spaces.  Every Hom space
between the displayed indecomposables has dimension at most one, and its
nonzero image is fixed.  A map from an arbitrary finite direct sum is epic
exactly when these component images span the one-dimensional target space at
each nonzero vertex.  Hence repetitions of a source type create no extra
support, and `(2.2)` covers arbitrary finite direct sums, not merely quotients
of individual indecomposables.

It follows at once that, for `B subset {a,c}` and `T subset S`, `B union T` is
quotient-closed if and only if

```text
x in T => a in B,
y in T => c in B,
i in T => a,c in B,
x,y in T => i in T.                                     (2.3Q)
```

The point `p` has no proper nonzero factor and is independent on the Q side.
Thus `(2.3Q)` is the desired exact finite Horn restoration system.

The source-map/Euler interpretation is particularly transparent.  The packet
mesh column is

```text
phi^-(p)=p-x-y+i.                                       (2.4)
```

The negative middle support says that simultaneous presence of both middle
summands activates the positive terminal `i`; the residual compressions in
`(2.1)` record where each selected packet object exits the packet.  In this
four-point case no extra Green value or Schur response row is needed: the
support of one ladder and its boundary approximations is the complete state.

## 3. The complete submodule cotrace table

The inclusion-minimal supports of a direct sum into which a given
indecomposable embeds are

```text
source    inclusion-minimal monic container supports
 a        {a}
 p        {p}, {x}, {y}, {i}
 c        {c}
 x        {x}, {i}
 y        {y}, {i}
 i        {i}.                                           (3.1)
```

Again, componentwise injectivity in the three one-dimensional vertex spaces
proves completeness for arbitrary finite direct sums.  In particular, although
`x` and `y` both embed into `i`, there is **no** embedding

```text
i -> x direct_sum y.                                    (3.2)
```

The two arrow-commutativity equations would force the central component of
such a map to lie simultaneously in the two distinct direct summands.

Therefore the exact S Horn system is

```text
x in T => p in T,
y in T => p in T,
i in T => x,y in T.                                     (3.3S)
```

There is no boundary condition on `B`: the residual simples `a,c` have no
nonzero maps into a packet object.  Notice that naively transposing the binary
Q implication would be wrong.  Duality exchanges the whole algebra and the
handed packet, not the two Horn tables pointwise inside this fixed algebra.

## 4. Exact packet fibers and polynomial compensation

Let `f_B(q)` be the Q rank polynomial of packet subsets restorable over `B`.
From `(2.3Q)`,

```text
f_empty(q) = 1+q,
f_{a}(q) = f_{c}(q) = (1+q)^2,
f_{a,c}(q) = 1+4q+5q^2+3q^3+q^4
             = (1+q)(1+3q+2q^2+q^3).                   (4.1)
```

The four terms in the first line correspond to whether only the free point
`p` and the one permitted arm are chosen.  In the last line, start with all
subsets of `{x,y,i}` and delete the single forbidden pattern
`x=y=1,i=0`, then multiply by the free choice of `p`.

Consequently

```text
R_Q(A;q)
 = f_empty(q)+q f_a(q)+q f_c(q)+q^2 f_{a,c}(q)
 = (1+q)+2q(1+q)^2
   +q^2(1+4q+5q^2+3q^3+q^4)
 = 1+3q+5q^2+6q^3+5q^4+3q^5+q^6.                       (4.2)
```

On the S side, `(3.3S)` permits exactly

```text
empty,
{p},
{p,x}, {p,y},
{p,x,y},
{p,x,y,i}.
```

Thus the packet polynomial, independently of `B`, is

```text
h(q)=1+q+2q^2+q^3+q^4.                                  (4.3)
```

The two residual simples are free, and hence

```text
R_S(A;q)=(1+q)^2h(q)
        =1+3q+5q^2+6q^3+5q^4+3q^5+q^6.                 (4.4)
```

Equations `(4.2)--(4.4)` prove `(0.4)` without ORT, a Coxeter formula, or OP
as an input.

## 5. The reusable marked transfer and the circularity audit

The Q fibers in `(4.1)` have the compact indicator form

```text
f_B(q)=(1+q)[1+q(1_{a in B}+1_{c in B})
                    +q(1+q)^2 1_{a,c subset B}].        (5.1)
```

Therefore any rejective extension with this same packet trace table has the
formal transfer

```text
R_Q^{new}
 =(1+q)[P_Q+q(P_a+P_c)+q(1+q)^2P_ac],                  (5.2)

P_U=sum_{B in L_Q(C'), U subset B} q^{|B|}.
```

If its S cotrace table also has no residual boundary interaction, then

```text
R_S^{new}=h(q)R_S(C';q).                                (5.3)
```

For the present semisimple residual,

```text
P_Q=(1+q)^2,
P_a=P_c=q(1+q),
P_ac=q^2,
R_S(C';q)=(1+q)^2,                                     (5.4)
```

and direct substitution proves the compensation.

The circularity boundary is exact.  Equating the right sides of `(5.2)` and
`(5.3)` for an arbitrary residual category is a **marked** identity involving
`P_a,P_c,P_ac`; ordinary OP for the residual does not imply it.  Asserting
that marked identity uniformly would therefore leave a target-strength gap,
not complete an induction.  The noncircular achievements here are:

1. the full multi-point restoration rules `(2.3Q)` and `(3.3S)`;
2. the finite four-state transfer `(5.1)`;
3. the explicit compensation for the semisimple residual, with no appeal to
   OP.

For a broader Iyama induction, the next independent statement needed is a
ladder law controlling the three residual membership moments
`P_a,P_c,P_ac` (and the dual boundary states), rather than equality of whole
Q/S fibers.  This is strictly more precise than asking for an unspecified
"packet symmetry", and it retains the conjunction forced by the source
middle in `(0.3)`.

## Proposed ledger changes

None without owner instruction.  If later recorded, the four-point packet
Horn calculus, marked transfer, and direct proof of its Q/S compensation are
`proved/agent`.  The arbitrary-residual marked identity in Section 5 is not
claimed and remains an open, potentially target-strength condition.
