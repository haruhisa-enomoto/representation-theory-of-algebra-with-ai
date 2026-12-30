# The full rad Z0 cover and its split kernel

Date: 2026-10-24T22:49:26+09:00
Agent: /root/field_reductions

The quotient-cover strategy and the two explicit simple sections were supplied by /root. The source and first radical kernel are constructing inputs of /root/geometric_orientation and /root/graded_realization.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or source search is used.

This is a new relative-cover calculation for the current W42 generator.
Its source action and quotient are the constructing input of
[`2026-10-24-222652-a-quotient-chain-extension-supplies-the-missing-source-operators.md`](2026-10-24-222652-a-quotient-chain-extension-supplies-the-missing-source-operators.md).
The full R0 cover and its 56-dimensional kernel are the input of
[`2026-10-24-224926-both-source-operators-give-an-exact-next-projective-kernel.md`](2026-10-24-224926-both-source-operators-give-an-exact-next-projective-kernel.md).
The separate zero-attached N summand and D_x cover are constructed in
[`2026-10-24-224926-an-unused-evaluation-target-splits-from-the-coupled-kernel.md`](2026-10-24-224926-an-unused-evaluation-target-splits-from-the-coupled-kernel.md).
The present note proves the Rbar source factorizations and the exact
kernel comparison needed to connect those inputs.

## 1. The map to Rbar

Put

```text
R0=rad P0,
Z0=P0/(kac plus kad),
Rbar=rad Z0=R0/(kac plus kad).
```

The quotient map is denoted pi. Its kernel is the actual inflated
simple module S2_ac plus S2_ad. Let eta:W42->R0 send the original
generators p,q to a,b and kill the fiber, including the five added
vectors. The source construction makes this an actual B_N-map.
Set bar_eta=pi eta. We consider

```text
qbar=(a,b,bar_eta):P1 plus P1 plus W42 -> Rbar.    (1)
```

This is epic, since a,b already generate Rbar. Its domain has
dimension 74 and its target dimension 16, so its ordinary kernel
has dimension 58. We next establish the required Hom-surjectivity
on every summand of the chosen generator G.

## 2. All old-source maps lift through the two projectives

The coefficient-ideal annihilator of Rbar is exactly its full
coefficient row J0. Indeed the a,b directions at vertex 1 have
independent coefficient actions t and xt, and the aa',ba' directions
at vertex 2 have the same independence. The other two directed
terminal vectors ac,ad have been removed. Thus no further direction
annihilated by J_R remains. Both a:Rbar_0->Rbar_1 and
a':Rbar_1->Rbar_2 are injective.

Multiplication by a identifies the coefficient submodule J1 of P1
with J0. Hence any map with coefficient-row image lifts through the
first P1 in (1), by the inverse of this restricted isomorphism.

The projective sources P0,P1,P2 lift through the epimorphism
P1^2->Rbar. Each of Z,S0,S2,J,X and each X_i is annihilated by
J_R, so its maps have coefficient-row image and lift as above.
The nonprojective vertex-zero-generated modules Axy and Z0 also
have coefficient-row image: their top images already lie in
(Rbar)_0=J0_0, whose generated submodule stays inside J0. A Y map
is zero because the target a is injective.

For every enlarged coefficient source F_i^N, an inflated target
map factors through the established quotient

```text
D_i=O_i plus X_i plus S2^(b_i).
```

The O_i are sums of the projectives and the Y,Axy,Z0 modules just
treated. Thus every F_i^N->Rbar map also lifts through P1^2.
This includes X2=S0 plus J without deleting its S0 component.
These arguments cover all sixteen old summands of G.

## 3. The actual W42 maps

The action image of W42 is N, and its inflated quotient is the
actual direct sum Etr plus V5. Every map W42->Rbar therefore factors
through that quotient. Since V5 J_R=0, its image lies in J0 and
lifts through the first P1 as in Section 2.

We now determine the remaining Etr maps. Its first fiber row is
(T/xT,T/xT,0). Injectivity of the target a' forces the row-1 image
of that fiber to vanish, and injectivity of a forces its row-0
image to vanish. Hence the entire first fiber has zero image.

Write the images of the original p,q generators at vertex 1 as

```text
v=A a+B b+t, w=C a+D b+s,
```

where t,s are coefficient-row vectors in T. The relation
q J(r)=p J(xr), valid after the first fiber is killed, gives
C=0 and D=A. The second fiber is an identity chain Q, so its
terminal image must be in kz inside the coefficient row. The
relation qc=p J(1)+h2_2 gives

```text
h2_2=sx-Bx.
```

Its x coefficient vanishes, so B=epsilon(s). The relation
qd=p J(y) gives sy=Bz. Writing
s=s0+s_x x+s_y y+s_z z, this is

```text
s0 y+s_x z=Bz.
```

It follows that s0=B=0 and s_x=0. Thus every map has exactly
the form

```text
p |-> A a+t,
q |-> A b+s, s in span{y,z},
h1 |->0, h2 |->-s_y z.                         (2)
```

After subtracting A times the induced eta map, (2) has coefficient-row
image and lifts through the first P1. This proves that every W42 map
factors through (1). Together with Section 2, qbar is a full right
add(G)-approximation.

## 4. The two actual simple sections

Let

```text
K_R0=ker[P1^2 plus W42 --(a,b,eta)-->R0],
K'=ker qbar.
```

The first kernel is the specified 56-dimensional module in the
companion construction. These two maps have the same domain, and
the quotient R0->Rbar gives an exact B_N-sequence

```text
0 -> K_R0 -> K' -> S2_ac plus S2_ad -> 0.        (3)
```

The parent supplied the following actual section vectors in the W42
coordinate of the common domain:

```text
s(ac)=(0,0,pc),
s(ad)=(0,0,pd-h_a').                           (4)
```

Here h_a'=h a a' belongs to the original L2 fiber, not to the new
h_x chain. Both pc and pd-h_a' are actual inflated S2 vectors in
the repaired W37 annihilator, and the W42 extension leaves their
actions unchanged. This was explicitly established in
[`2026-10-24-222652-the-active-second-chain-host-and-its-corrected-annihilator-pairing.md`](2026-10-24-222652-the-active-second-chain-host-and-its-corrected-annihilator-pairing.md),
Section 3. Their eta images are ac and ad. Therefore (4) gives a
B_N-linear section of (3), proving

```text
K' ~= K_R0 plus S2^2.                          (5)
```

This is an actual module splitting, not a comparison of Euler classes.
The p-detecting 56-dimensional module K_p from
[`2026-10-24-224926-the-internal-cover-kernel-has-four-explicit-inflated-summands.md`](2026-10-24-224926-the-internal-cover-kernel-has-four-explicit-inflated-summands.md)
is a different module and is not substituted for K_R0 here.

## 5. The represented first-kernel comparison

Let H=Hom_BN(G,-). The fullness of (1) and the supplied fullness of
the corresponding R0 map give exact sequences with the same projective
middle module:

```text
0 -> H(K_R0) -> H(P1)^2 plus H(W42) -> H(R0) -> 0,
0 -> H(K_R0) plus H(S2)^2
  -> H(P1)^2 plus H(W42) -> H(Rbar) -> 0.
```

Since S2 is retained in G, the first syzygies of H(R0) and H(Rbar)
are isomorphic modulo projective summands. No minimality of the
displayed covers is needed. This is the exact link supplied to the
parent's separate N-to-D_x-to-Q-to-Rbar return construction. The
full recurrence and its nonprojectivity argument are not inferred
from this single syzygy comparison alone.
