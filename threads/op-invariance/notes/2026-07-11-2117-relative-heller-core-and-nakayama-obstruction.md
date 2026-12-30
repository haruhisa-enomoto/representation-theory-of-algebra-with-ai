Date: 2026-07-11 21:17 JST
Agent: codex
Type: proof

# Relative Heller equivalence at a PI rejection, and why it does not count the rooted filters

## 0. Outcome

Let `A` be a finite-dimensional algebra, let

```text
X=P_i^A=I_j^A
```

be an indecomposable projective-injective right module, put

```text
K=soc X,        B=A/K,
P=X/K=P_i^B,    I=rad X=I_j^B.
```

The exact rejection theorem gives `XK=K` and
`ann_X K=rad X`.  There is a canonical proof-side compensation which is
stronger than equality of the two forced-core sizes.

> **Relative Heller core theorem.**  Put
>
> ```text
> T=Fac_B(P),             F=Sub_B(I).
> ```
>
> Minimal `A`-syzygy and minimal `A`-cosyzygy induce quasi-inverse
> equivalences
>
> ```text
> Omega_X : T/[add X]  <->  F/[add X] : Sigma_X,      (0.1)
> ```
>
> where `[add X]` is the ideal of maps, between the displayed `B`-modules,
> which factor through an object of `add_A X`.  On objects they give mutually
> inverse, direct-sum-preserving bijections.  In particular they give a
> bijection
>
> ```text
> ind Fac_B(P)  <->  ind Sub_B(I).                    (0.2)
> ```

Consequently, if `B` is representation-finite and

```text
Phi_Q(B,P;q)=sum_(C in L_Q(B), P in C) q^|C|,
Phi_S(B,I;q)=sum_(D in L_S(B), I in D) q^|D|,
```

then the two polynomials have the same valuation and the same leading term:

```text
ord_q Phi_Q(B,P;q)=ord_q Phi_S(B,I;q)=d,
[q^d]Phi_Q=[q^d]Phi_S=1,                              (0.3)

d=|ind Fac_B(P)|=|ind Sub_B(I)|.
```

This is field-independent and uses the actual legal PI insertion, not merely
the four-term equality in the Grothendieck group.

The tempting upgrade through Iyama's Nakayama pairs is nevertheless invalid.
In `mod B`, the Nakayama pair ending at `P_i` begins at

```text
nu_B(P_i)=I_i,                                        (0.4)
```

whereas a legal rejection supplies `I_j`; usually `i != j`.  The `A2`
singleton insertion already has different endpoints.  Moreover Iyama's
supports `s^+(P_i)` and `s^-(I_i)` record that the marked summand occurs in a
projective cover or injective envelope.  The forced cores in (0.2) require
the *whole* cover or envelope to consist of the marked summand.  These are
strictly different conditions in a legal five-vertex example below.

For the newly prioritized weak identity (`q=1`), (0.1) is still not a rooted
filter bijection.  It acts only on the forced cores.  Already for the legal
`A3` path rejection, extending `Omega_A` to the optional objects is
noninjective.  Thus forgetting rank removes no Nakayama/Heller obstruction:
the equality

```text
Phi_Q(B,P;1)=Phi_S(B,I;1)                             (0.5)
```

still needs an aggregate theorem on the contracted closure systems outside
the two cores.  No full weak-OP theorem is claimed here.

## 1. Proof of the relative Heller core theorem

All modules below are right modules, and every `B`-module is inflated to an
`A`-module.

### 1.1 Characterizing the two sides by covers and envelopes

For a `B`-module `M`, the following are equivalent:

```text
M in Fac_B(P)
<=> the A-projective cover of M belongs to add X.      (1.1)
```

Indeed, a quotient of a sum of copies of `P=X/K` is a quotient of a sum of
copies of `X`.  Conversely, every map `X^r -> M` kills `X^rK`, because
`MK=0`, and therefore factors through `P^r`.

Dually,

```text
N in Sub_B(I)
<=> the A-injective envelope of N belongs to add X.   (1.2)
```

One direction uses `I=rad X subset X`.  Conversely every map from a
`B`-module to `X` has image in

```text
ann_X K=rad X=I,                                     (1.3)
```

so an embedding into a sum of copies of `X` factors through a sum of copies
of `I`.

### 1.2 Syzygy lands in the cogenerated core

Take `M in T` and its minimal `A`-projective-cover sequence

```text
0 -> Z -> X_M -> M -> 0,       X_M in add X.          (1.4)
```

Since `M` is killed by `K`,

```text
soc X_M=X_M K subset Z.
```

Minimality gives `Z subset rad X_M`, and (1.3) gives

```text
ZK=0,             Z subset (rad X)^r=I^r.             (1.5)
```

Thus `Z` is a `B`-module in `F`.  Moreover

```text
soc Z=soc X_M.                                       (1.6)
```

The inclusion in (1.4) is therefore an injective envelope: the socle of the
finite-length injective `X_M` is essential and is already contained in `Z`.
Consequently the minimal cosyzygy of `Z` is `M`.

### 1.3 Cosyzygy is the inverse

Conversely, take `N in F` and its minimal `A`-injective-envelope sequence

```text
0 -> N -> X_N -> Y -> 0,       X_N in add X.          (1.7)
```

Equation (1.3) puts `N` inside `rad X_N`.  Essentiality puts every simple
submodule of `X_N` inside `N`, hence

```text
soc X_N=X_NK subset N subset rad X_N.                 (1.8)
```

It follows that `YK=0`, so `Y` is a `B`-module.  Since the kernel in (1.7)
is contained in the radical, `X_N -> Y` is a projective cover.  By (1.1),
`Y in T`, and its syzygy is `N`.

The constructions are additive and mutually inverse on object isomorphism
classes.  They preserve indecomposability: if, for example,
`Omega_X(M)=N_1 direct-sum N_2`, applying the inverse construction decomposes
`M`; neither inverse summand can be zero, since a nonzero `B`-module cannot
be an `A`-injective summand of `add X` (such a summand would be `X`, which is
not killed by `K`).

On morphisms, lift a map in `T` between the projective-cover sequences (1.4)
and restrict the lift to their kernels.  Two lifts differ by a map factoring
through an object of `add X`.  Dually, extend a map in `F` between the
injective-envelope sequences (1.7) and pass to cokernels; two extensions have
the same ambiguity.  These are quasi-inverse functors after quotienting by
`[add X]`, proving (0.1)--(0.2).

### 1.4 The leading rooted coefficient

The smallest quotient-closed class containing `P` is uniquely

```text
ind Fac_B(P),                                         (1.9)
```

because this is precisely the direct-sum factor closure of the singleton.
The smallest submodule-closed class containing `I` is uniquely
`ind Sub_B(I)`.  Equation (0.2) now proves (0.3).  Notice that all quotients
of finite direct sums occur in (1.9); this is not a single-module quotient
argument.

## 2. The Nakayama-pair index obstruction

For a basic algebra `B`, the ordinary Nakayama functor sends

```text
P_i=e_iB  |->  D(Be_i)=I_i.                           (2.1)
```

Thus the Nakayama pair in the orderlike Auslander--Reiten category
`mod B` ending at `P_i` is `(I_i,P_i)`.  A singleton rejection instead gives

```text
0 -> S_j -> I_j -> P_i -> S_i -> 0,                  (2.2)
```

with `rad P_i isomorphic to I_j/soc I_j`.  There is no reason for `j=i`.
Since indecomposable injectives of a basic algebra are distinguished by their
socles, `(I_j,P_i)` is the Nakayama pair only when `j=i`.

This agrees with Iyama's definitions: the invertible ladder gives a
`tau^-`-bijection between `s^-` and `s^+` after deleting its endpoints
(`references/derived/text/iyama-tau-categories-II.txt`, lines 499--538),
and the projective endpoint is paired by the Nakayama functor
(same file, lines 790--806).  These statements concern the canonical
`I_i/P_i` pair, not the crossed `I_j/P_i` splice (2.2).

The smallest witness is the arrow algebra `A=k(i->j)`.  Its arrow module is
`X=P_i^A=I_j^A`; rejecting its socle gives the semisimple algebra
`B=k e_i direct-product k e_j`, with legal roots `P_i=S_i` and `I_j=S_j`.
Here `i != j`, so the legal roots are not an Iyama Nakayama pair even though
their two rooted filters agree.

## 3. Nakayama supports are larger than the forced cores

Even for a canonical pair, Iyama's support has a different quantifier.  For
an indecomposable `M`,

```text
M in s^+(P_i)  <=>  P_i is a summand of the projective cover of M,
M in Fac(P_i)  <=>  the whole projective cover of M lies in add P_i,  (3.1)
```

and dually

```text
M in s^-(I_j)  <=>  I_j is a summand of the injective envelope of M,
M in Sub(I_j)  <=>  the whole injective envelope of M lies in add I_j. (3.2)
```

The cover/envelope description of `s^+/-` is the one in Iyama, lines
801--806 cited above.  The second equivalences are elementary projective-cover
and injective-envelope criteria.

Both inclusions can be strict in one exact legal example.  Let

```text
Q:  h -> u <- i,       u -> j,       u -> t,
B=kQ/(all paths of length two).
```

Its separated graph is `2A3 disjoint-union 4A1`, so `B` is
representation-finite.  Let `A` have the same quiver, with every length-two
path zero except the path `i->u->j`.  Then

```text
X=P_i^A=I_j^A,
K=k(i->u->j),
B=A/K,
rad P_i^B=S_u=I_j^B/soc I_j^B.                       (3.3)
```

The indecomposable representation on the `A3` fork `h->u<-i`, with a
one-dimensional space at each vertex and both maps nonzero, has top
`S_h direct-sum S_i`.  Its projective cover contains `P_i`, so it belongs to
`s^+(P_i)`, but it is not generated by copies of `P_i`.  Dually, the
indecomposable on `j<-u->t` has socle `S_j direct-sum S_t`; its injective
envelope contains `I_j`, but it is not a submodule of a sum of copies of
`I_j`.  Thus both strictness assertions occur while the legal PI insertion
is present.

Iyama's Part II results also do not bridge this gap: an arbitrary member of
the Q-rooted filter is only right rejective, while the ladder results invoked
for rejection use a two-sided rejective subcategory.  In the example above,
`Fac(P_i)` is not submodule-closed because `rad P_i=S_u` is not generated by
`P_i`.

## 4. What survives, and what fails, at `q=1`

The nonzero-heart `A3` control is completely explicit.  Take

```text
A=k(i->u->j),
B=A/k(i->u->j).
```

Then `B` is the radical-square-zero line, `X=P_i^A=I_j^A`, and

```text
T=ind Fac_B(P_i)={P_i,S_i},
F=ind Sub_B(I_j)={I_j,S_j}.                           (4.1)
```

The relative Heller bijection is

```text
Omega_A(P_i)=S_j,       Omega_A(S_i)=I_j.             (4.2)
```

However the optional middle simple satisfies

```text
Omega_A(S_u)=S_j=Omega_A(P_i).                        (4.3)
```

Thus `Omega_A` becomes noninjective immediately outside the forced core.
The Q-rooted contraction has six closed states (the optional rule is
`I_j -> S_u`), and the S-rooted contraction also has six (the optional rule
is `P_i -> S_u`), but (4.2) does not pair those states.  Equality here comes
from the extra line symmetry, not from the relative stable equivalence.

The fixed battery is consistent with this exact boundary:

- `A2`: legal with zero heart, but the crossed roots are not a Nakayama pair;
- the `A3` line above: legal with heart `S_u`, and (4.3) kills an ambient
  Heller bijection;
- the lollipop: no projective/injective pair satisfies
  `rad P_i isomorphic to I_j/soc I_j`, so its rooted mismatches are illegal;
- outward `D4`: the same-index rooted mismatches are illegal.  The legal
  pairs cross a simple projective arm with the simple injective center, have
  zero heart, and again have different Nakayama indices.

At `q=1`, the exact remaining problem for a legal pair is

```text
# Fix(cl_Q contracted by T) = # Fix(cl_S contracted by F). (4.4)
```

The equivalence (0.1) identifies the roots of these contractions but has no
action on their remaining ground sets.  Forgetting the ranks of the fixed
points therefore does not repair the Nakayama/rejective route.  A viable weak
proof would have to produce a new aggregate cancellation on the contracted
systems (or on the full faithful filters); it cannot be extracted from the
canonical Nakayama ladder or relative syzygy alone.

## 5. Adversarial audit

1. **Direct sums.**  `Fac_B(P)` is characterized by projective covers in
   `add X`, hence by quotients of arbitrary finite sums.  No list of
   single-module quotients is substituted.
2. **Right-module indices.**  `P_i=e_iB` has top `S_i`, while
   `I_j=D(Be_j)` has socle `S_j`; this is why (2.1) pairs equal indices and
   the legal splice (2.2) need not.
3. **No circular rooted theorem.**  Only the forced cores and leading rooted
   coefficient are paired.  Equation (4.4) is stated as the open gap, not as
   a reduction which has been solved.
4. **Weak-OP redirect.**  Setting `q=1` discards rank but not the collision
   (4.3) or the one-sided/two-sided rejective mismatch.  No polynomial
   obstruction is being used to dismiss the count problem.
5. **Scope.**  The theorem requires an actual PI rejection in `A`.  An
   arbitrary four-term sequence in `mod B` is not silently assumed to arise
   from an associative singleton insertion.

## Proposed ledger changes

1. Record the relative Heller core theorem (0.1)--(0.2) as `proved/agent`:
   every legal PI rejection explicitly pairs the indecomposable forced Q/S
   cores, and therefore their rooted polynomials have the same unique leading
   term (0.3).
2. Record the Nakayama-pair route in its exact scope: the legal roots
   `(I_j,P_i)` are generally not the canonical Nakayama pair `(I_i,P_i)`, and
   the `s^+/-` ladder supports are strictly larger than `Fac(P_i)` and
   `Sub(I_j)` even in a legal representation-finite example.
3. For the weak campaign, record that relative Heller/Nakayama data do not
   pair the contracted rooted filters: the legal `A3` collision (4.3) is the
   smallest obstruction.  The bare rooted-count identity remains open beyond
   the radical-square-zero theorem of
   `2026-07-11-2049-inverse-rejection-amplifier-cage.md`.
