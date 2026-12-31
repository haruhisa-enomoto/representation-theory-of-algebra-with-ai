# A single exchange with an acyclic interval and a six-step detour

Date: 2026-12-30T22:41:02+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The detour

A natural weakening of acyclicity of a whole component is to
ask just that there be no directed cycle at any vertex between
the endpoints being compared. This is insufficient even for a
single exchange over the preprojective algebra of type A₃.
In particular, after collapsing mutually reachable vertices
the image of a single exchange can be a **strict comparison
which is not a cover**, even if both endpoints remain singletons.

The example was found in an exploratory QPA search. We give
a direct proof over any field. Use the [hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
for right modules over

    1 ⇄ 2 ⇄ 3.

Kill the two paths of length two returning to an outer vertex
and equate the two returning to 2. All paths of length three
then vanish. Put

    a = 1,   b = 2,   c = 3            (the simples),
    d = 1 → 2,          e = 2 → 3,
    l = 1 ← 2,          w = 2 ← 3,
    x = 1 ← 2 → 3,      y = 1 → 2 ← 3.

Every displayed vertex stands for one basis vector and each
arrow sends its source basis vector to its target. All other
actions vanish. Denote the projectives at 1,2,3 respectively
by p,q,h. Thus p is the chain 1 → 2 → 3, h the chain
3 → 2 → 1 and q the commutative diamond, with 2 at the top
and bottom and 1,3 in the middle.

Take families of size seven, always including p and q.
Suppress these two terms, and write a string of letters for
the remaining five summands. Here is a single exchange

    acdex → acdey,         y → a ⊕ c ⊕ q → x.

Here is another path between the same ends. The middle
column records which summand leaves and which enters.

    acdex    a ↦ b    bcdex
    bcdex    e ↦ a    abcdx
    abcdx    d ↦ e    abcex
    abcex    x ↦ y    abcey
    abcey    c ↦ d    abdey
    abdey    b ↦ c    acdey.

In particular the summands a and c of the middle term of
the direct exchange are each missing somewhere on this path.
The detour also passes through the exchange x ↦ y itself,
but with a different set of five other terms besides q.

We will verify that the **whole** interval for reachability
consists of the eight vertices

    acdex, bcdex, abcdx, abcex, abcdy, abcey, abdey, acdey,

in the indicated topological order. In contrast the local
interval inside H(acdex,acdey), with p,q understood, has
just the two endpoints.

## 2. All the necessary sequence tests

The twelve modules above are all the indecomposables.
Indeed the projectives are injective, as seen by dualizing
the left projectives with the same socles. If a length-two
path acts nontrivially on a vector, the map given by that
vector from the corresponding projective is injective on
its simple essential socle. It therefore splits off that
projective. The remaining module has all length-two actions
zero. Choose complements to the radical at each vertex.
The maps from the complements into the radical give two
diagrams of vector spaces

    1 → 2 ← 3,              1 ← 2 → 3,

with sources in the complements and targets in the radical.
For the first, choose a basis of the intersection of the
two images and extend in each image, then lift these bases
and include bases of the two kernels. Use its dual for the
second. This gives exactly the listed nonprojectives.

We give a small table for checking which exchanges are
possible. For an entry u ↦ v the sequence is v → m → u,
where the letters in m denote a direct sum. For this step
the family of unchanged summands must contain all types
in m and avoid all types in the last column. The table is
up to swapping vertices 1 and 3 and up to duality.

    step     m      forbidden among the unchanged summands
    a ↦ b    d      w,y
    a ↦ e    p      b,d,w,y
    a ↦ w    y      —
    b ↦ y    q      a,c,l,e,x
    b ↦ x    le     —
    d ↦ e    bp     —
    d ↦ x    lp     b,e
    l ↦ w    q      a,c,y,x
    l ↦ y    aq     c,x
    y ↦ x    ph     b,d,l,e,w
    x ↦ y    acq    —

The swap interchanges (a,c), (d,w), (e,l), (p,h).
Duality reverses each step and interchanges (d,l), (e,w),
(x,y), (p,h). These rules also act on the other two columns.

Here are details to reproduce the table. The dimensions
H(u,v) of the Hom spaces, with rows the sources, are

        a b c d l e w p h y x q
    a   1 0 0 0 1 0 0 0 1 0 1 0
    b   0 1 0 1 0 0 1 0 0 1 0 1
    c   0 0 1 0 0 1 0 1 0 0 1 0
    d   1 0 0 1 1 0 0 0 1 1 1 1
    l   0 1 0 1 1 0 1 0 1 1 0 1
    e   0 1 0 1 0 1 1 1 0 1 0 1
    w   0 0 1 0 0 1 1 1 0 1 1 1
    p   1 0 0 1 1 0 0 1 1 1 1 1
    h   0 0 1 0 0 1 1 1 1 1 1 1
    y   1 0 1 0 1 1 0 1 1 1 2 1
    x   0 1 0 1 1 1 1 1 1 1 1 1
    q   0 1 0 1 1 1 1 1 1 1 1 2

For projective sources and injective targets read vertex
dimensions. Otherwise use one scalar at each common vertex,
set the others to zero and equate the two composites along
each arrow. These instructions also give the two free scalars
for y → x.

For u = a,b,d,l,y,x the projective covers and kernels are

    u       a    b    d    l     y     x
    P       p    q    p    q     ph    q
    Ωu      e    y    c    w     x     b.

Use the swap for the other three nonprojectives. Hence
H(Ωu,v) − H(P,v) + H(u,v) gives the following list of all
nonzero Ext¹(u,v), each of dimension one.

    u       a      b       d      l      y       x
    v       bew    acyx    cex    cwy    blex    bdwy

These are precisely the pairs in the step table and its
images under the two symmetries. To check the middle terms,
for a single summand in m use its indicated quotient. For
m with several summands use the following maps onto u.

* For b ↦ x take the difference of the top maps l,e → b.
* For d ↦ e and d ↦ x use p → d and the map through the
  socle b of d from the other summand.
* For l ↦ y use q → l and the socle inclusion a → l.
* For y ↦ x use p → d → y and h → w → y.
* For x ↦ y use q → x and the inclusions of a and c.

The kernels are the displayed v. For example the kernel
for x ↦ y has one vector at each outer vertex given by the
difference between the corresponding vectors of q and the
simple summand. Both map to the same socle vector of q.
All sequences are nonsplit by their middle terms.

Finally, against a kept summand t, require both

    H(t,v) + H(t,u) − H(t,m) = 0,
    H(v,t) + H(u,t) − H(m,t) = 0.

The unions of the failures are the last column. The additional
test that all maps v → u factor through m holds for each row,
by the first equality at t=v. These are exactly the [exchange
tests](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#2-fix-n1-summands). This derives
the table and checks it for arbitrary ground fields.

## 3. Why no cycle meets the interval

By finite type [every arrow factors into single exchanges](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md#2-the-lattice-at-one-vertex).
The projective-injectives cannot enter or leave. Thus we may
keep p,q and omit h throughout.

The only ways to insert l require h. Dually the only ways
to remove w require h. Hence l and w must both be absent on
a path from acdex to acdey, including any excursion returning
to an endpoint. With those two types forbidden the table
gives these outgoing single exchanges from the reachable
vertices.

    family   steps
    acdex    a ↦ b, x ↦ y
    bcdex    e ↦ a
    abcdx    d ↦ e, x ↦ y
    abcex    x ↦ y
    abcdy    d ↦ e
    abcey    c ↦ d
    abdey    b ↦ c
    acdey    —

This proves §1. In particular the alternative at abcdx
gives the eighth vertex abcdy. A cycle at any vertex of
the interval would stay within the interval, which the
table excludes. There is a cycle beyond it. From acdey
one may exchange a ↦ w, then take

    cdewy → bcdew → bcdwy → bcewy → bdewy → cdewy.

Thus acyclicity of the interval and acyclicity of the
component are different hypotheses here.

## Canonical implications

An interval can be acyclic and still contain a six-step
detour bypassing a single exchange. Even the quotient by
mutual reachability can send an exchange between singleton
classes to a comparison with intermediate classes.
