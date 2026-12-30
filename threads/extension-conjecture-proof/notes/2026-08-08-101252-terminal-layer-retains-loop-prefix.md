# The terminal power layer retains the original loop prefix

Date: 2026-08-08T10:12:52+09:00
Agent: codex
Type: proof and reduction

## Statement

Keep the notation of claim 11. Thus `A` is a finite-dimensional split basic
algebra, `p` is primitive, `S=Ap/rad(A)p`,

```text
a in p rad(A) p,              a notin p rad(A)^2 p,
U_i=Aa^i,
W=U_j/U_(j+1),               a^j!=0,
```

and `W` is the terminal recurrent power layer. Define the left annihilator

```text
L_j={x in Ap : x a^j=0}.
```

Then the projective cover `Ap -> W` induced by right multiplication by
`a^j` has kernel

```text
K=Omega_A(W)=Aa+L_j.                                      (1)
```

Moreover,

```text
K subseteq rad(A)p,
a notin rad(K),                                            (2)
```

so `top(K)` contains a copy of `S` represented by the original loop
generator `a`. The natural top quotient

```text
q: W=Ap/K -> Ap/rad(A)p=S
```

therefore pulls the loop class dual to `a` back nontrivially:

```text
q^*: Ext_A^1(S,S) -> Ext_A^1(W,S),
q^*([a]^vee) != 0.                                        (3)
```

Equivalently, the minimal projective resolutions of `W` and `S` can be
chosen with the same marked projective in degrees zero and one and with
the same loop entry `a` in the first differential.

## Proof

The cover map is

```text
pi_j: Ap -> W,
x |-> x a^j mod Aa^(j+1).
```

If `x` is in its kernel, write

```text
x a^j=b a^(j+1)=(ba)a^j
```

for some `b in A`. Then `x-ba` belongs to `L_j` and `ba` belongs to `Aa`,
so `x in Aa+L_j`. The reverse inclusion is immediate: `Aa` maps into
`Aa^(j+1)`, while `L_j` maps to zero. This proves (1).

Certainly `Aa subseteq rad(A)p`. To see that `L_j` is also contained in
`rad(A)p`, suppose that `x in L_j` has nonzero image in the simple top of
`Ap`. After scaling, write `x=p+y` with `y in rad(A)p`. Left multiplication
by `p` and the equation `x a^j=0` give

```text
(p+pyp) a^j=0.
```

The element `p+pyp` is a unit of the local algebra `pAp`, contradicting
`a^j!=0`. Hence `K subseteq rad(A)p`.

Now `a in Aa subseteq K`. Since `K subseteq rad(A)p`,

```text
rad(K)=rad(A)K subseteq rad(A)^2p.
```

But `a notin p rad(A)^2p`, so `a notin rad(K)`. This proves (2).

Finally, minimality identifies

```text
Ext_A^1(S,S)=Hom_A(rad(A)p,S),
Ext_A^1(W,S)=Hom_A(K,S).
```

The map induced by `q` is restriction along `K -> rad(A)p`. A functional
on `top(rad(A)p)` dual to the loop direction `a` restricts nontrivially to
`top(K)` by (2), proving (3).

## Boundary exposed

Claim 8 showed that an abstract recurrent module with marked top and the
right corner-tail properties need not be a syzygy of `S`. The present
module `W` is substantially less arbitrary: it maps canonically to `S`, and
that map preserves the marked loop column through degree one.

This still does not prove Extension. Under eventual self-Ext vanishing,
`Ext_A^n(W,S)` remains nonzero in infinitely many degrees while the source
of

```text
q^*:Ext_A^n(S,S) -> Ext_A^n(W,S)
```

is zero for all large `n`. Thus a comparison map which is a marked unit in
degrees zero and one must lose every later recurrent marked summand. Claim
12 identifies the only available first mechanism: the pure loop component
must mix with several excursion components of a polynomial relation. The
new local target is to show that a finite-dimensional relation system cannot
keep annihilating this fixed marked comparison at every later return.

## Canonical implications

- The terminal recurrent layer is canonically tied to the original simple,
  not merely supported at the same vertex.
- Its first syzygy contains the original loop as a top generator, and the
  corresponding degree-one class is the pullback of the original self-loop.
- A hypothetical bounded counterexample must destroy an initially marked
  unit comparison through polynomial branching and must do so at every
  later marked return of `W`.
