# A sixth-power strict dg realization of the three-cell model

Date: 2026-09-05T10:33:05+09:00
Agent: codex
Status: proved/agent

## Statement and scope

Over every characteristic-zero field there exists a nonpositive augmented
dg algebra `C` with all of the following properties:

```text
C^0=k[t]/(t^6),
dim_k C^(-n)=36*7^(n-1)                         for n>=1,
H^0(C)=k[t]/(t^2),
H(C)=k<t,eta>/(t^2, eta t+t eta),               |eta|=-1,
RHom_C(k,k) ~= k[u]/(u^3),                      |u|=1,
k in perf(C).
```

If `I` is its augmentation ideal, then

```text
I^r intersect C^(-n)=0                         for r>6n+5. (1)
```

Thus finite-dimensional chain spaces and degreewise nilpotence of the
augmentation ideal do not supply a dg no-loop theorem. The auxiliary
no-loop proposal in the 2026-08-08 strict-corner note is refuted, while
that note's construction of the actual corner of an ordinary algebra
remains valid.

This is not a counterexample to the Extension Conjecture for ordinary
finite-dimensional algebras. The construction below is a dg algebra;
no ordinary algebra with this idempotent derived quotient is constructed.
In particular, it does not realize the bridge modules and the two
associative Morita pairings required by such an ordinary algebra.

The construction is recursive over `Q`, and scalar extension gives the
assertion over every characteristic-zero field. No finite computation is
being extrapolated to an infinite construction.

## A homotopy map from the sixth-order thickening

Let

```text
D_0=k<X,Y>,       |X|=0,       |Y|=-1,       dY=X^2,
H=k[u]/(u^3),    |u|=1,
R=k[t]/(t^6).
```

Give `X,u` weight one and `Y` weight two. Claim 28 identifies `D_0`
with the cobar model whose continuous Koszul dual is `H`. Its completed
version `D=k<<X,Y>>` has the same cohomology; the weight pieces are
finite and cohomology in degree `-i` occurs only in weights `3i,3i+1`.

The minimal Yoneda A-infinity algebra of `R` is

```text
T=Lambda(a) tensor k[b],       |a|=1,       |b|=2,
wt(a)=1,       wt(b)=6.
```

Its only operations are the ordinary product and the sixfold operation
on six `a` factors, with value `b`, extended `k[b]`-multilinearly.
This is the same truncated-polynomial example used in the
[fourth-power obstruction](2026-09-05-101920-fourth-power-obstruction-to-terminal-degree-two.md):
Keller, *A-infinity algebras, modules and functor categories*,
arXiv:math/0510508v3, `AinfProcICRA.tex` lines 693--706.

Consider the graded algebra map

```text
f_1:H->T,       u|->a,       u^2|->0.
```

It preserves weight. We prove that it extends to a weight-preserving
strictly unital A-infinity morphism.

## All the relevant obstruction groups vanish

View `T` as an `H`-bimodule via `f_1` and the ordinary products. The
standard graded bimodule resolution of `H` has one free generator in
each Hochschild degree, with internal degree and weight

```text
e_(2q):   3q,
e_(2q+1): 3q+1.
```

These shifts are the same ones used in the intrinsic-formality proof of
Claim 81. The usual alternating difference and norm maps, with their
graded signs, give a resolution homogeneous in both gradings. The bar
comparison therefore computes each auxiliary-weight component of
Hochschild cohomology using this resolution.

For an A-infinity morphism, the obstruction in arity `n>=3` lies in

```text
HH^(n,2-n)(H,T),
```

and, for a weight-preserving partial morphism, in its weight-zero
component. Explicitly, the known terms in the first unfulfilled
Stasheff morphism identity form a Hochschild cocycle; changing the
component `f_(n-1)` changes it by its Hochschild coboundary. The next
Stasheff identity, or equivalently the square-zero bar coderivations,
gives the cocycle assertion. This argument uses reduced bar complexes,
so it also preserves augmentation and strict units.

If `n=2q` or `n=2q+1`, a cochain of internal degree `2-n` on `e_n`
would have output of degree `q+2` in `T`. Its available weight never
matches the weight of `e_n`:

| Value of `q` | Possible input weights | Target degree | Target weight |
|---|---|---|---|
| `q=2s` | `6s`, `6s+1` | `2s+2` | `6s+6` |
| `q=2s+1` | `6s+3`, `6s+4` | `2s+3` | `6s+7` |

The target has only one vector in each of these degrees. Thus even the
weight-zero cochain group on `e_n` is zero, and

```text
HH^(n,2-n)(H,T)_(weight zero)=0                  for n>=3. (2)
```

Starting with the algebra map `f_1`, arity induction using (2) chooses
each `f_(n-1)` so that the next morphism identity holds. Every equation
is linear in this new component. Choices can be made over `Q`, and
the completed arity filtration gives an A-infinity morphism in the
limit: each individual identity involves only finitely many components.
This proves existence at all arities, rather than only compatibility
of a finite prefix.

Continuous bar duality now gives a homotopy morphism

```text
R -> D
```

taking `t` to `[X]`. In fact the construction supplies an ordinary
weight-preserving dg map `F:P->D_0`, as follows. Let `P` be the
weight-direct-sum form of the continuous bar dual of `T`. Its generators
`z_i`, for `i>=0`, have degree `-i`, and weights

```text
wt(z_(2q-1))=6q,       wt(z_(2q))=6q+1,
wt(z_0)=1.
```

Every fixed weight contains finitely many words. Continuous Koszul
biduality for the finite local algebra `R` identifies `P->R` as a
quasi-isomorphism, because the completed quasi-isomorphism can be read
weight by weight and then summed. Similarly the dual morphism restricts
to `F:P->D_0`: the image of a generator is a finite polynomial of its
specified weight. Its degree-zero generator maps exactly to `X`.
For the completed tensor and bidual constructions see Booth,
arXiv:2009.01590v2, `part1.tex` lines 691--739, together with the local
biduality used in Claim 1.

## An explicit relative-cylinder construction

We next replace the homotopy morphism by a strict map out of `R` without
introducing new degree-zero generators. This step is needed: a map in
the homotopy category by itself does not yet give the claimed chain model.

Construct a dg algebra `L` which, as a graded algebra over `P`, is free
on `Y` of degree minus one and one generator `h_i` of degree `-i-1`
for every `i>=1`. Set `dY=z_0^2`. Give `Y` weight two and `h_i` the
weight of `z_i`. We arrange a quasi-isomorphism

```text
epsilon:L->D_0,
z_i|->F(z_i),       Y|->Y,       h_i|->0.
```

Here is an inductive construction of its differential. Start with the
algebra on `z_0,Y`, which is `D_0`. Suppose the pairs `z_j,h_j` for
`j<i` have been adjoined and `epsilon` is a surjective
quasi-isomorphism on this preceding algebra. In that algebra choose
`c_i` of degree `-i` and weight `wt(z_i)` such that

```text
dc_i=dz_i,       epsilon(c_i)=F(z_i).
```

Such `c_i` exists: start with the polynomial `F(z_i)(z_0,Y)`.
The error in its differential is a cycle in `ker(epsilon)`, and this
kernel is acyclic in every weight. Correct by a primitive in the same
weight. Now put

```text
dh_i=z_i-c_i.
```

After the change of variable `z_i'=z_i-c_i`, the new pair has
`dz_i'=0`, `dh_i=z_i'`. It is a free contractible pair over the
preceding algebra. Thus `epsilon` remains a surjective
quasi-isomorphism. Positivity of all generator weights makes the
construction finite at each weight. Passing to the union gives `L`
and the asserted quasi-isomorphism. Relative to `P`, the added
generators are ordered as `Y,h_1,h_2,...`, and each differential uses
only preceding added generators; hence `P->L` is a semifree extension.

Finally form the ordinary pushout

```text
C=R amalgamated-over-P L.
```

The map `L->C` is a quasi-isomorphism. One can check this without a
properness assumption on a model category: at each relative cell,
filter the free extension by the number of occurrences of the newly
adjoined generator. The differential lowers that number when it acts
on the new generator. On the associated graded, the map is a direct
sum of tensor products of the preceding quasi-isomorphism over `k`,
and is therefore a quasi-isomorphism. The filtration is finite in
each weight. Iterate and pass to the union; only finitely many cells
contribute at any fixed weight. Starting with the quasi-isomorphism
`P->R` proves the assertion.

We have obtained quasi-isomorphisms

```text
D_0 <- L -> C.
```

The construction also shows directly that, as a graded algebra,

```text
C=R<Y,h_1,h_2,...>,
|Y|=-1,       |h_i|=-i-1.
```

There are no new degree-zero generators or relations, so `C^0=R`
and `t` has strict nilpotency index exactly six. This also explains
why the construction remains degreewise finite despite having
infinitely many negative generators.

## Chain dimensions and nilpotence

There is one free added generator in each strictly negative degree.
A graded word is an alternating sequence of elements of `R` and these
generators. With a variable `z` counting minus the cochain degree,
its dimension series is

```text
6 / (1-6(z+z^2+z^3+...)) = 6(1-z)/(1-7z).
```

This gives the dimensions stated above. It is a count of the explicit
graded basis of the free extension, not a computer census.

In a product of `r` homogeneous augmentation elements of total degree
`-n`, at most `n` factors have negative degree. Thus at least `r-n`
degree-zero radical factors lie in at most `n+1` consecutive blocks.
Six such factors in a block multiply to zero in `R`. If
`r-n>5(n+1)`, every summand vanishes. This proves (1), including the
case `n=0`. In particular `C` is already complete degree by degree
for its augmentation filtration.

All the cohomology, self-Ext, and perfect-residue assertions now follow
from `C~=D_0` and Claim 28. Finite dg global dimension, in the
quasi-isomorphism-invariant sense used there, also transports. Thus
the auxiliary strict dg no-loop proposal is indeed refuted; no
finite-dimensional total-cohomology assertion is being used.

## What remains specific to the Extension campaign

Claim 27 gives the actual corner of an ordinary algebra in the form

```text
C_A^0=pAp,
C_A^(-n)=pAf tensor (fAf)^(tensor(n-1)) tensor fAp.
```

Its differential and multiplication come from a single ordinary
associative algebra, including its bridge actions and both Morita
pairings. Our relative-cylinder construction proves none of that
additional structure for `C`. Even a numerical match of chain
dimensions would not identify these multiplications and contractions.

The fourth-power theorem and the present construction place the smallest
possible strict nilpotency exponent for this abstract dg model in
`{5,6}`. Resolving the fifth-power case could refine that abstract
boundary, but cannot restore a no-loop theorem based only on
degreewise finiteness and nilpotence: the sixth-power model already
rules it out.

## Canonical implications

- Retain Claim 27's strict model of an ordinary idempotent quotient;
  withdraw its proposed abstract degreewise-nilpotent no-loop route as
  a possible universal lemma.
- Add this strict dg realization as Claim 84, alongside the independent
  fourth-power exclusion of Claim 83.
- Focus further `M=2` realization work on the actual finite-dimensional
  Morita context, rather than on nilpotency exponents alone.
- The Extension Conjecture remains open. No ordinary algebra
  counterexample or complete proof has been obtained.
