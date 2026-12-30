# Finite support does not preserve the boundary Grothendieck rank

Date: 2026-10-20T23:58:57+09:00
Agent: /root/nakayama_extension; integrated by /root
Status: proved/agent for the matrix calculation. Not independently audited
or owner-checked. This is an obstruction to a proposed invariant, not a
counterexample to resolving PIC or stable simple-count invariance.

## Window groups

Let A be a split finite-dimensional algebra with Cartan matrix C, and put
n=s(A). The rational exact Grothendieck group of modules supported in
a repetitive window with N+1 slices has basis the simples in those
slices. Kill the classes of repetitive projective-injectives whose
two-slice supports lie wholly inside the window. The resulting group
K_N has presentation

```text
Q^(Nn) --M_N--> Q^((N+1)n) → K_N → 0.
```

The matrix M_N is block bidiagonal, with C and C^transpose in adjacent
block rows of each block column. Equivalently it is multiplication by
M(t)=C+tC^transpose from polynomial vectors of degree less than N to
polynomial vectors of degree at most N.

These groups retain some information lost by the full Laurent
presentation coker(C+tC^transpose). However, that information need
not survive even a one-slice enlargement at each end.

## A rank-two boundary annihilated by enlargement

Take

```text
C = [[1,1],
     [2,2]].
```

This is the Cartan matrix used in the
[fixed-extension note](2026-10-20-232729-fixed-frobenius-extension-counting.md):
it is realized by the split radical-square-zero algebra with two arrows
1→2, one arrow 2→1, and one loop at vertex 2, in the convention of
left-module projective columns. Then

```text
M(t) = [[1+t, 1+2t],
        [2+t, 2+2t]],
det M(t) = -t,

M(t)^(-1) = -t^(-1) [[2+2t, -1-2t],
                     [-2-t, 1+t]].
```

Every entry of the inverse is supported in Laurent degrees -1 and 0.
In particular M_N is injective, since a polynomial vector in its kernel
also vanishes after multiplication by this Laurent inverse. Hence

```text
dim_Q K_N = 2(N+1)−2N = 2
```

for every N≥0.

Now include the window [0,N] in [-1,N+1]. A class in the first window
has a representative v(t) supported in [0,N]. The vector
w(t)=M(t)^(-1)v(t) is supported in [-1,N]. Its entries index
repetitive projectives wholly supported in [-1,N+1]. Therefore
v(t)=M(t)w(t) vanishes in the enlarged window group. The inclusion

```text
K_[0,N] → K_[-1,N+1]
```

is the zero map.

Thus every window has rank two, while all its classes disappear after
one enlargement. The full Laurent Grothendieck module is zero.

## Canonical implications

Bounded grading-support displacement of an equivalence and its inverse
does not by itself preserve these finite-window ranks: a bounded
interleaving can lose the entire group in this example. Such support
control cannot replace the missing goodness-ascent step in the current
argument simply by passing to window Grothendieck groups.

An invariant using additional structure of the actual Wakamatsu
equivalence remains possible. The calculation neither constructs an
equivalence with unequal simple counts nor excludes all refinements
of the repetitive invariant.
