Date: 2026-07-14T16:31:02+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; endpoint reduced-basis transgression; factor-tau ladder death geometry

# Reduced-basis homotopy and the weighted contact obstruction

## 1. Outcome

The endpoint reduced-basis construction has a canonical support-uniform
extension, but at two different chain levels.

1. On the order nerve of any finite antimatroid interval, the canonical
   basis map and the constant bottom-base map have a canonical prism chain
   homotopy.  No path is chosen.
2. On the actual Hasse graph, every comparable nerve edge can be replaced
   naturally by the rational average of all saturated feasible paths.
   Different saturated paths differ by boundaries of actual feasible
   diamonds.  A single integral path is not canonical in general.
3. Under a change of feasible family/contact, the homotopy commutator and
   the coefficient-current commutator are different objects.  In the
   elementary side square, the Hasse-path commutator is one half of the
   boundary of the real square, hence exact.  The localized coefficient
   jump is

   ```text
   -1/3 [B]+1/2 [A]=+1/6.                             (1.1)
   ```

   Its augmentation is nonzero, so it cannot be the boundary of any chain
   made only from real Hasse edges.  No choice of path, canonical or not,
   can remove it.

Thus the static endpoint transgression in
`2026-07-14-160904-codex-endpoint-reduced-basis-cech-transgression.md`
extends canonically as an order-homotopy and up to real-square boundaries
as a Hasse homotopy.  The remaining `+1/6` side atom is a genuine weighted
contact commutator requiring a separate sigma occurrence of augmentation
`-1/6` or a proved richer contact differential.  It is not a path-choice
defect.

## 2. Canonical order-nerve homotopy

Let `G` be a finite antimatroid and let `B in G`.  Work on any relative
support poset `P` whose supports contain `B`, and put

```text
b(X)=bas_G(X),       c_B(X)=B.                        (2.1)
```

The canonical basis is monotone:

```text
X subset Y  ==>  bas_G(X) subset bas_G(Y).            (2.2)
```

Indeed, every feasible subset of `X` is a feasible subset of `Y`, and
`bas` is their union.  Also `B subset b(X)` throughout the relative
domain.  Hence `c_B<=b` is a natural transformation of poset maps.

On normalized nerve chains, define the cone/prism operator

```text
K_B[X_0<...<X_m]
 =[B<=b(X_0)<=...<=b(X_m)],                           (2.3)
```

with repeated vertices deleted as degenerate simplices.  The standard cone
calculation gives

```text
partial K_B+K_B partial=b_*-c_(B,*).                  (2.4)
```

For a vertex `X`, this says

```text
partial K_B[X]=[b(X)]-[B].                            (2.5)
```

This is a canonical support-uniform chain homotopy.  It is natural under
every antimatroid isomorphism preserving the relative base.  In the strict
endpoint, `[B,b(X)]` is the actual cover edge `B->T`, so (2.5) is exactly
the reduced-basis path used in the 16:09 note.

For a general interval, `[B,b(X)]` is an edge of the order nerve but may
skip several Hasse ranks.  Therefore (2.3) is not yet a statement that one
canonical saturated Hasse path exists.

## 3. Actual Hasse paths: canonical rational lift, no canonical single path

Fix feasible sets `B subset T`.  Let `Words_G(B,T)` be the saturated
feasible words from `B` to `T`, and let `p(w)` be the sum of their oriented
Hasse edges.  Define

```text
bar H_G(B,T)
 =1/|Words_G(B,T)| sum_(w in Words_G(B,T)) p(w).       (3.1)
```

Then

```text
partial bar H_G(B,T)=[T]-[B].                         (3.2)
```

The average is canonical over `Q` and natural under every decorated
antimatroid isomorphism.  It uses only actual feasible cover edges.

Every two words are related by adjacent swaps through actual feasible
diamonds.  To see this, take two words and move the first letter `y` of the
second word leftward through the first.  If `P`, `P+x`, and `B+y` are
feasible, union closure gives both `P+y` and `P+x+y`; hence swapping `x,y`
uses the literal diamond

```text
P -> P+x -> P+x+y,
P -> P+y -> P+x+y.                                   (3.3)
```

After moving `y` to the front, contract it and continue inductively.  Thus
all path differences are sums of boundaries of real squares.  The Hasse
homotopy class of (3.1) is canonical even when a particular filling is not.

There is no natural single saturated path in general.  In the symmetric
Boolean diamond

```text
       A
     /   \
    B     T
     \   /
       C                                               (3.4)
```

with `B` bottom and `T` top, the automorphism interchanging `A,C` fixes the
endpoints.  An invariant Hasse 1-chain with boundary `T-B` must put a common
coefficient `lambda` on all four edges.  Its boundary is
`2 lambda(T-B)`, so `lambda=1/2`.  Hence the rational average is forced;
there is no invariant integral path and no equivariant choice of one side.

## 4. Exact homotopy commutator under a contact

Let `G^-` and `G^+` be two feasible families on the same support domain,
with reduced-basis homotopies `K^-` and `K^+` and possibly different bottom
bases `B^-`, `B^+`.  Subtracting (2.4) gives the exact order-chain formula

```text
partial(K^+-K^-)+(K^+-K^-)partial
 =(b^+_*-b^-_*)-(c_(B^+,*)-c_(B^-,*)).               (4.1)
```

At a vertex `X`,

```text
partial(H_X^+-H_X^-)
 =[bas_+(X)]-[bas_-(X)]-[B^+]+[B^-].                 (4.2)
```

Thus a basis or bottom-base change is the complete unweighted commutator.
If both endpoints agree, the Hasse-path difference is a cycle and, inside
an antimatroid interval containing both routes, is a sum of real-square
boundaries by Section 3.

This formula is support-uniform.  It does not yet see the localized
coefficient, because that coefficient depends on the outgoing degree and
on the full spectator colors, not only on `bas(X)`.

## 5. Exact decorated coefficient commutator

For a five-support and a good base `D`, put

```text
A_G(D)={x:D+x good},
r_G(D)=|A_G(D)|.                                     (5.1)
```

Assume the representation-theoretic factor-ladder data further split the
unavailable coordinates into

```text
L_G(D)=rooted ladder deaths,
S_G(D)=inaccessible spectators.                       (5.2)
```

Write

```text
xi_G(D)=(|D|,r_G(D); A_G(D),L_G(D),S_G(D);
         root/contact/return labels).                 (5.3)
```

The localized base coefficient is

```text
w_5(e,r)=
  1       for (e,r)=(4,1),
  1/2     for (e,r)=(3,1),
  1/6     for (e,r)=(2,1),
 -1/6     for (e,r)=(2,2) or (1,2),
  0       otherwise.                                 (5.4)
```

Let `C=G^- cap G^+`, `N^+=G^+-G^-`, and `N^-=G^--G^+`.  The exact
decorated current commutator is

```text
Comm_w(G^-,G^+)
 =sum_(D in C)
    (w_5(|D|,r_+(D))[D;xi_+(D)]
     -w_5(|D|,r_-(D))[D;xi_-(D)])

  +sum_(D in N^+) w_5(|D|,r_+(D))[D;born,xi_+(D)]
  -sum_(D in N^-) w_5(|D|,r_-(D))[D;died,xi_-(D)].   (5.5)
```

Formula (5.5) is an identity, not a proposed cancellation.  It separates:

```text
degree change on a persistent actual base;
birth/death of an actual base;
pure A/L/S or root/contact/return decoration change. (5.6)
```

After forgetting the decorations, its scalar augmentation is exactly
`kappa_5(G^+)-kappa_5(G^-)`.  The same formula works for any support size
and any chosen weight function `w(e,r)`; only (5.4) is corank-five specific.

## 6. The Boolean side square

Use the actual one-sided activation row from the fifth-wave synchronization.
Before the contact, the feasible interval from `B` to `T` has the route

```text
p_C=(B->C)+(C->T).                                    (6.1)
```

After the contact, the real side route

```text
p_A=(B->A)+(A->T)                                    (6.2)
```

is born, producing a Boolean square.  The canonical Hasse lifts are

```text
H^-=p_C,
H^+=(p_C+p_A)/2.                                     (6.3)
```

Orient the actual square `Q` by

```text
partial Q=p_A-p_C.                                   (6.4)
```

Then

```text
H^+-H^-=1/2 partial Q.                               (6.5)
```

Thus the unweighted reduced-basis path commutator is already exact.  In
the order nerve it is even invisible: both phases use the same comparable
edge `[B<T]`.

The coefficient current behaves differently.  The persistent two-base
`B` changes from one to two available extensions,

```text
w_5(2,2)-w_5(2,1)=-1/6-1/6=-1/3,                   (6.6)
```

and the born three-base `A` has one available extension,

```text
w_5(3,1)=+1/2.                                       (6.7)
```

Retaining the established colors, the exact relative current is

```text
Comm_side
 =-1/3 [B; e=2,r:1->2, a:L->A, d:S]
  +1/2 [A; e=3,r=1, born, d:L],                      (6.8)
```

and the new edge `B->A` carries

```text
d:S->L.                                              (6.9)
```

Its scalar augmentation is

```text
epsilon(Comm_side)=-1/3+1/2=+1/6.                   (6.10)
```

The literal route-cover Cech calculation gives the same decomposition.
The old route has weight `2/3`.  After the contact its changed copy has
weight `1/3`; the new route has weight `1/3`; their literal intersection
`{B,T}` has weight `-1/6`.  Hence

```text
(1/3+1/3-(-1/6))-2/3=1/6.                           (6.11)
```

Equivalently, the existing-route degree change is `-1/3` and the new-route
exclusive cell contributes `+1/2`.

## 7. The augmentation obstruction

Let `C_1^H->C_0^H` be the ordinary chain boundary of the actual Hasse
graph, and let

```text
epsilon:C_0^H->Q,       epsilon([D])=1.               (7.1)
```

For every Hasse 1-chain `z`,

```text
epsilon(partial z)=0.                                 (7.2)
```

But (6.10) gives

```text
epsilon(Comm_side)=1/6 !=0.                           (7.3)
```

Therefore:

> **Hasse-path no-go theorem.**  The one-sided `+1/6` contact current is
> not the boundary of any rational or integral chain made only from actual
> Hasse edges.  Changing the reduced-basis path, averaging paths, or adding
> boundaries of actual feasible squares cannot cancel it.

Indeed, square boundaries only change the Hasse 1-chain representing the
homotopy and have zero 0-boundary after a second application of `partial`.
The obstruction already survives after forgetting every color and role
label, so retaining `A/L/S` cannot remove it.

One may decompose (6.8), after forgetting decorations, as

```text
Comm_side=(1/3)partial[B->A]+(1/6)[A],               (7.4)
```

but the final `+1/6` vertex is unavoidable.  To close the current, a global
sigma component must supply a genuine decorated occurrence of augmentation
`-1/6`, or the chain complex must be enlarged by a proved contact/wall cell
whose boundary contains both terms.  Freely adjoining such a generator
would merely restate the target and is not authorized by the static
homotopy.

## 8. Scope and support-uniformity

The order-nerve homotopy (2.3)--(2.5), swap-connectivity of feasible words,
the averaged Hasse lift, and the general commutators (4.1)--(5.5) are
support-uniform.  They apply to every finite antimatroid and every literal
good-base chart cover.

The nonzero value in (6.10) uses the corank-five table (5.4).  At another
corank the same side square has the exact general jump

```text
w(e,r+1)-w(e,r)+w(e+1,s),                            (8.1)
```

with its actual degree and spectator decorations.  No all-corank vanishing
has been proved.

Accordingly the endpoint static map is closed, and its unweighted Hasse
extension is understood.  The active mathematical gate is now the sigma
partner or genuine occurrence boundary of the decorated side atom (6.8),
not construction of a more canonical path.  This does not trigger full-OP
escalation.

## Proposed ledger changes

- Strengthen the endpoint reduced-basis result by the canonical
  support-uniform order-nerve prism homotopy and the natural rational Hasse
  lift (2.3)--(3.2).
- Record that all Hasse path choices differ by boundaries of actual
  feasible diamonds; in the side square the commutator is exactly
  `(1/2)partial Q`.
- Add the decorated contact formula (5.5), specialized to the actual side
  atom (6.8)--(6.9).
- Record the augmentation no-go theorem: the `+1/6` side atom cannot be a
  boundary using only real Hasse edges.  Its sigma partner or a proved
  richer contact/wall cell remains open.
