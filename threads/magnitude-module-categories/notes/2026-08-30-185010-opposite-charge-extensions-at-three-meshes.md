# Opposite charge extensions at three-arm meshes

Date: 2026-08-30T18:50:10+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue in Claim 30's terminal category.  This note identifies the exact
module carried by an opposite upper/lower turn at a three-middle almost-split
sequence.  The result is `proved/agent` and uses only exactness of the
almost-split sequence.  It uses no covering or finite-hammock theorem.

The result orients every opposite turn strictly by charge length.  It does
not orient a turn between two upper ports, two lower ports, or the upper and
lower ports belonging to the same middle summand.  Hence it narrows, but does
not finish, the incidence-forest or Hall no-exit lemma.

## 1. The monic extension

Write a three-middle almost-split sequence as

```text
0 -> A --(a_1,a_2,a_3)--> B_1 direct_sum B_2 direct_sum B_3
     --(b_1,b_2,b_3)--> X -> 0.                         (1)
```

Fix distinct indices `i,j`, and let `k` be the remaining index.  Suppose
`a_i` and `b_j` are monomorphisms.  Their mono charges are

```text
U_i=coker(a_i),                 V_j=coker(b_j).
```

The map `b_i` induces an isomorphism

```text
B_i/a_i(A)  ->  X/(b_j(B_j)+b_k(B_k)).                  (2)
```

Indeed, it is surjective because `(b_1,b_2,b_3)` is surjective.  If `b_i(x)`
belongs to `b_j(B_j)+b_k(B_k)`, choose `y,z` so that

```text
b_i(x)+b_j(y)+b_k(z)=0.
```

Exactness of `(1)` gives `(x,y,z)=(a_i(t),a_j(t),a_k(t))`, up to the harmless
mesh signs, so the kernel in `(2)` is exactly `a_i(A)`.

Now quotient first only by `b_j(B_j)` and then by `b_k(B_k)`.  This gives an
epimorphism `V_j->U_i`.  Its kernel is the image of `B_k` in `V_j`, and the
map

```text
B_k -> V_j=X/b_j(B_j)
```

is monic.  For if `b_k(z)` belongs to `b_j(B_j)`, exactness gives
`(0,y,z)=(a_i(t),a_j(t),a_k(t))`; since `a_i` is monic, `t=0` and hence
`z=0`.  We have proved the exact sequence

```text
0 -> B_k -> V_j -> U_i -> 0.                            (3)
```

It is nonsplit: `V_j` is indecomposable by the irreducible-monomorphism
cokernel theorem, while `B_k` and `U_i` are nonzero.  In particular,

```text
length(V_j)=length(U_i)+length(B_k)>length(U_i).         (4)
```

Thus an opposite monic turn from the lower port `b_j` to the upper port
`a_i` carries a canonical proper quotient of charges.

## 2. The epic extension

Suppose instead that `a_i` and `b_j` are epimorphisms, again with `i!=j`,
and put

```text
K_i=ker(a_i),                    L_j=ker(b_j).
```

Apply `(3)` to the dual almost-split sequence and dualize back.  The upper
and lower indices interchange under duality, and one obtains the nonsplit
exact sequence

```text
0 -> L_j -> K_i -> B_k -> 0.                            (5)
```

Consequently

```text
length(K_i)=length(L_j)+length(B_k)>length(L_j).         (6)
```

Thus an opposite epic turn has the dual strict charge direction.

## 3. Consequence for incidence crowns

Two-arm smoothings preserve the mono cokernel or epi kernel.  Therefore a
path inside one fixed-charge strand has constant charge, while `(3)` and
`(5)` give strict inequalities at an opposite turn through a three-arm mesh.
It follows immediately that there is no closed monochromatic incidence walk
which contains a three-mesh turn and whose every three-mesh turn follows the
corresponding strict direction:

```text
monic: lower charge V_j -> opposite upper charge U_i,
epic:  upper charge K_i -> opposite lower charge L_j.
```

Such a walk would make the positive integer `length(charge)` decrease
strictly around a cycle.  A walk with no three-mesh turn is contained in one
of Claim 30's two-arm strands and is already excluded by Liu's strict degree
descent.

The unoriented cases are now exact.  Any incidence cycle which survives this
argument must contain a turn of at least one of the following forms:

1. upper--upper;
2. lower--lower; or
3. upper--lower on the same middle-summand index.

Those turns, together with the resource shortage in Claim 55, are the
remaining input for a Liu--Brenner no-exit argument.  No claim is made that
an arbitrary occurrence of one of these turns is forbidden.

## Canonical implications

- Add `(3)` and `(5)` as Claim 56.
- In the crown/no-exit target, treat only same-level and same-index turns as
  genuinely unoriented; opposite upper/lower turns already have a strict
  intrinsic charge direction.
