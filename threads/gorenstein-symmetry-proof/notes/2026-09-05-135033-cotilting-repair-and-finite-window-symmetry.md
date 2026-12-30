# Cotilting repair and a finite initial-window criterion for Gorenstein symmetry

Date: 2026-09-05T13:50:33+09:00
Agent: codex
Status: proved/agent, using the source-checked Auslander--Reiten Theorem 5.4
and the classical tilting summand count. No claim of novelty.

Let `A` be a finite-dimensional algebra over an arbitrary field `k`, and
let `D=Hom_k(-,k)`. Write `n=id(_A A)<∞`. Left and right modules are
distinguished below. The full Gorenstein symmetry conjecture remains open.

## 1. A false derived-category lemma in the previous argument

Lemma W0 in
[`2026-07-24-193422`](2026-07-24-193422-one-triangle-form-and-first-step-calculus.md)
claims, for a module `N` and a perfect complex `Y` with `H^{>0}(Y)=0`, that

```text
Hom(N,Y) = Hom(N,H^0(Y)),
Hom(N,Y[1]) -> Ext^1(N,H^0(Y)) is injective.
```

Both assertions are false. Use right modules over

```text
A=k(1 --a--> 2 --b--> 3)/(ab),
```

where paths multiply in travel order. The simple modules have resolutions
`0->P_3->P_2->S_2->0` and `0->P_3->P_2->P_1->S_1->0`.
Consequently `Ext^1(S_2,S_3)=k` and `Ext^2(S_1,S_3)=k`. Set `Y=S_3[1]`;
it is perfect and `H^0(Y)=0`. The first assertion fails for `N=S_2`, and
the second fails for `N=S_1`.

The incorrect step is `Hom(D^{>=0},D^{<=-1})=0`. Standard t-structure
orthogonality has the other direction. Lemma AA1's proof in
[`2026-07-24-195742`](2026-07-24-195742-approximation-form-and-the-dual-locked-simple.md)
repeats this error. This refutes W0, not GSC, and does not by itself refute
AA1's more restrictive conclusion. The approximation implication used
downstream has the following replacement proof, valid for every finite `n`.

There is a separate repair to Lemma U3 in
[`2026-07-24-192141`](2026-07-24-192141-completability-collapse-and-the-two-triangle-form.md).
Its assertion that every perfect complex becomes a bounded complex of free
modules after adding contractibles is false, as the Grothendieck group of
`k times k` already shows. Its generator reduction nevertheless survives:
the class of objects admitting `(^perp V,V)` decompositions is closed under
direct summands. Indeed a decomposition gives a left `V`-approximation;
restrict it to a summand and minimalize. The triangulated Wakamatsu argument
then puts its shifted cone in `^perp V`, since `V` is extension-closed.
In detail, push out a map from the shifted cone to an object of `V`.
The middle term stays in `V`; factor its map from the source through the
minimal approximation. Minimality splits the resulting extension, and
the approximation property forces the original cone map to be zero.
Extension closure of the decomposition class follows from the octahedral
axiom and `Hom(^perp V,V[1])=0`. Thus decompositions for shifts of `A`
give them for projective summands and then for every bounded projective
complex. This replaces the free-complex sentence in U3 without changing
the finite-generator or one-triangle conclusions.

## 2. One approximation suffices, in every injective dimension

Put

```text
X = {left M : Ext_A^i(M,A)=0 for every i>0},
Q = _A D(A).
```

A right `X`-approximation of `Q` is a map `f:E->Q`, with `E` in `X`,
through which every map from a member of `X` to `Q` factors.

**Theorem 1.** Under `id(_A A)<∞`, the following are equivalent:

1. `A` is Gorenstein.
2. `Q` has a right `X`-approximation by a finite-dimensional module.
3. The projective cover `P(Q)->Q` is a right `X`-approximation.

**Proof of 2 => 1.** Minimalize `f`; it is onto, since a projective cover
of `Q` factors through it. Put `K=ker(f)`. The Wakamatsu lemma gives
`Ext^1(X,K)=0`; dimension shifting through projective resolutions in the
resolving category `X` gives `Ext^{>0}(X,K)=0`. From
`0->K->E->Q->0`, with `Q` injective, also `Ext^{>0}(X,E)=0`.
Thus

```text
U=A direct-sum E belongs to X intersect X^perp,
```

where `X^perp` means vanishing of every positive Ext from `X`.
In particular `U` is self-orthogonal.

Every `M` in `X` embeds into an object of `add(U)` with cokernel still
in `X`. Indeed, choose an embedding `M->Q^s`, lift it to `M->E^s` using
`f^s`, and append a left `add(A)`-approximation `M->A^t`. The resulting
map `M->E^s direct-sum A^t` is injective. Applying `Hom_A(-,A)` shows that
its cokernel `M'` satisfies `Ext^1(M',A)=0`, by the approximation property,
and `Ext^{>=2}(M',A)=0`, by dimension shifting. Hence `M'` lies in `X`.

Iterating gives every object of `X` an infinite `add(U)`-coresolution
whose successive cokernels are in `X`, hence in `^perp U`. In the notation
of Auslander--Reiten, `X` is contained in `X_add(U)`. Every module has
an `X`-resolution of length at most `n`, because its `n`-th syzygy lies
in `X`. Therefore every module has a finite `X_add(U)`-resolution.

Auslander--Reiten Theorem 5.4(a) now says that `add(U)` is the additive
closure of a cotilting module. A basic cotilting module has exactly as
many indecomposable summands as there are simple modules. But `U`
already contains `A`, which has that many nonisomorphic indecomposable
projective summands. Consequently `add(U)=add(A)`, and `A` is cotilting.
Its cotilting axiom supplies a finite projective resolution of the left
injective cogenerator `Q`. Thus `id(A_A)=pd(_A Q)<∞`.

**Proof of 1 => 3.** If `A` is Gorenstein, `pd(_A Q)<∞`. Every positive
Ext from `X` to a module of finite projective dimension vanishes: prove
this by induction along a finite projective resolution of the second
variable. Apply this to `Omega Q` in
`0->Omega Q->P(Q)->Q->0`. It gives the lifting property in 3. The
implication 3 => 2 is immediate. This proof includes `n=0`. QED.

This is an equivalent-strength reformulation, not a resolution. It repairs
the old approximation implication and removes its artificial `n<=2`
restriction. The finite approximation remains the missing object.

### Consequences for the earlier criteria

Let `B={right M : Ext^{>0}(D(A)_A,M)=0}`, `I^0=E(A_A)` and
`Z_1=I^0/A`. Duality identifies `B` with `X`. Theorem 1 implies, for
every finite `n`, the equivalence of GSC with each of:

```text
A_A has a left B-approximation;
A_A -> I^0 is a left B-approximation;
Ext^1(Z_1,B)=0;
Ext^1(X,Omega Q)=0.
```

The middle equivalence follows directly from the long exact sequence
and `Ext^1(I^0,B)=0`. A sequence `0->A->E->G->0` with `E` in `B` and
`Ext^1(G,B)=0` supplies a left approximation and therefore suffices.
In particular the old finite-filtration criteria remain valid, without
using the false truncation lemma.

The carrier condition in old claim 25 also works for every finite `n`:
`0->Omega Q->W->X'->0`, with `X'` in `X` and `Ext^1(X,W)=0`, gives a
right approximation of `Q` by pushout with `P(Q)`. Conversely, once GSC
holds, take `W=Omega Q` and `X'=0`. The earlier pushout proof itself
needs no correction.

For completeness, the injective-envelope triangle test can be recovered
without W0. Write

```text
V={Y in per(A): H^{>0}(Y)=0 and Hom(D(A),Y[i])=0 for i>0}.
```

If `Z_1[-1]->A->I^0` is a `(^perp V,V)` decomposition, then every module
`M` in `B` can be replaced by a sufficiently long brutal truncation `Y`
of its projective resolution. Taking the truncation length `r>n` gives
`Y` in `V`, `Hom(A,Y)=Hom(A,M)` and `Hom(I^0,Y)=Hom(I^0,M)`;
the last equality uses `pd(I^0)<=n` and the truncation triangle, not
t-structure orthogonality for arbitrary modules. The decomposition
therefore makes `A->I^0` a left `B`-approximation. Conversely, Theorem 1
makes `A` Gorenstein; a finite injective resolution of `Z_1` then puts
`Z_1[-1]` in the extension closure of negative shifts of `D(A)`, hence
in `^perp V`.

At `n=2`, the earlier equality `{H^0(Y):Y in V}=B` has a valid direct
proof: in `W->Y->H^0(Y)->W[1]`, where `W` has cohomology in degrees
at most `-1`, the groups `Hom(D(A),W[i+1])` vanish for `i>=1` by
`pd(D(A)_A)<=2`. Thus `Hom(D(A),Y[i])->Ext^i(D(A),H^0(Y))` is onto.
The reverse inclusion follows from long brutal truncations as above.
This recovers the module form of the candidate test at `n=2`.

The stronger standalone conclusion of old Lemma AA1 is unnecessary for
these repairs and is not certified by its old proof. Do not reuse that
proof as a general lemma about truncation.

## 3. A finite initial-window sufficient condition

Let

```text
0 -> _A A -> I^0 -> I^1 -> ... -> I^n -> 0
```

be the minimal left injective coresolution, with `n>=1`.

**Theorem 2.** If `pd(_A I^j)<=j+1` for `0<=j<=n-2`, then
`id(A_A)=n`. For `n=1` the condition is empty. No condition on the last
two injectives is assumed.

**Proof.** Dualize the coresolution. Put `T=D(A)_A`, and let
`P_j=D(I^j)` be the terms in its minimal right projective resolution.
Then `pd(T)=n`, and the hypotheses say `id(P_j)<=j+1` for `j<n-1`.
Put `r=n-1`, `K_j=Omega^j T`, and

```text
U = K_r direct-sum P_0 direct-sum ... direct-sum P_{r-1}.
```

For `r=0`, this means `U=T`. The following verifies the cotilting
axioms and `pd(U)<=1`:

- `pd(K_r)<=1`, and every `P_j` is projective.
- `id(K_j)<=j` for `j<=r`, by induction in
  `0->K_{j+1}->P_j->K_j->0`, starting with the injective module `T`.
  Thus `id(U)<=r`.
- For `i>0`,
  `Ext^i(K_r,P_j)=Ext^{i+r}(T,P_j)=0`, because `id(P_j)<=j+1<=r`.
  Positive Ext with a projective first variable vanishes as well.
- Dimension shifting in the first variable gives
  `Ext^i(K_r,K_r)=Ext^{i+r}(T,K_r)` for `i>0`. In the second variable,
  each sequence `0->K_{j+1}->P_j->K_j->0` makes
  `Ext^{i+j}(T,K_j)->Ext^{i+j+1}(T,K_{j+1})` surjective, since
  `id(P_j)<=j+1<i+j+1`. Starting with `Ext^i(T,T)=0` proves the
  required self-orthogonality.
- The sequence `0->K_r->P_{r-1}->...->P_0->T->0` is an
  `add(U)`-resolution of the injective cogenerator.

Therefore `U` is cotilting and has projective dimension at most one.
Its basic form has the full number of indecomposable summands. Bongartz
completion and the tilting summand count show that `U` is also a
classical tilting module of projective dimension at most one. There is
an exact sequence `0->A_A->U_0->U_1->0` with `U_i` in `add(U)`.
Since `id(U)<=r`, this gives `id(A_A)<=r+1=n`. Equality follows from
the usual equality of the two finite self-injective dimensions. QED.

In particular `domdim(A)>=n-1` implies GSC: the relevant `I^j` are
projective. Thus any counterexample with finite side `n>=1` has
`domdim(A)<=n-2`. More precisely, some `j` with `0<=j<=n-2` must satisfy
`pd(I^j)>j+1`, where infinite projective dimension is permitted.

The special cotilting construction when the `P_j` are projective-injective
is the coshift construction of Pressland--Sauter. The proof above allows
the weaker bounds `id(P_j)<=j+1`. The exact assembly is recorded as an
agent proof, without claiming it is new in the literature.

### Why the initial-window hypothesis cannot simply be omitted

Even a Gorenstein algebra of global dimension two can fail it. Take

```text
A=k(1 --a--> 2 --b--> 3, 1 --c--> 3)/(ab).
```

For right modules, `rad(P_1)=S_2 direct-sum S_3`,
`rad(P_2)=S_3`, and `P_3=S_3`, so the global dimension is two.
The injective `J_3=D(Ae_3)` has a projective cover
`P_1 direct-sum P_2 -> J_3` whose kernel is generated by `a` and
`(c,-b)`. It is `S_2 direct-sum S_3`, so `pd(J_3)=2`.
Since `S_3` occurs in `soc(A_A)`, `J_3` occurs in `E(A_A)`.
The opposite algebra therefore fails the left `j=0` bound in Theorem 2,
despite being Gorenstein of dimension two. This works in characteristic
two as well, with `(c,-b)=(c,b)`.

The criterion is sufficient, not necessary. It neither proves the
unrestricted `n=2` case nor supplies a necessary-and-sufficient search
test by itself.

## 4. Why finiteness of the ground field does not give the approximation

Theorem 1 does not become automatic merely because a finite module `Q`
over a finite field has finitely many submodules. Images of maps are
not their factorization classes.

Here is an elementary obstruction to that general argument, over any
field including `F_2`. For the Kronecker quiver `1 ==> 2`, let `P_m`
have spaces `k^m,k^{m+1}`, with the two arrows the inclusions into the
first and the last `m` coordinates. Let `J=(k,0)`, the simple injective
at vertex 1. Matrix compatibility gives

```text
Hom(P_m,P_j)=0 for m>j,
Hom(P_m,J)=k^m.
```

For the first assertion, write the arrow equations for a map as
`v i_m=i_j u`, `v s_m=s_j u`. Their successive columns force `u` to
have constant diagonals with zero boundary diagonals; when `m>j`
all entries vanish, and the two arrow images span the target space
of `P_m`, so `v=0` too. The second assertion follows because the map
at vertex 1 is arbitrary and the map at vertex 2 is zero.

Any finite direct sum of the `P_j` involves only bounded `j`. Taking
larger `m` gives nonzero maps `P_m->J` which cannot factor through that
sum. Thus `J` has no right approximation from `add{P_j:j>=0}`, although
every nonzero map in question has the same image `J`.

This is not a GSC counterexample: the Kronecker algebra is hereditary,
and this chosen subcategory is not `^perp A`. It refutes only the proposed
finite-image mechanism for producing the missing approximation. A proof
must use the specific Ext-orthogonal category in Theorem 1.

## 5. Sources and scope of the literature check

- Maurice Auslander and Idun Reiten, *Applications of Contravariantly
  Finite Subcategories*, Advances in Mathematics 86 (1991), 111--152.
  Theorem 5.4(a), printed pp. 140--141, is the criterion for a
  self-orthogonal additive category `omega` to be `add(C)` for a
  cotilting module: every module has a finite `X_omega`-resolution.
  The definition of `X_omega` is on p. 137. Reusable derivative:
  `references/derived/text/auslander-reiten-applications-contravariantly-finite-1991.txt`,
  lines 2690--2728 and 2928--3017. The load-bearing statement and
  its application were checked against images of PDF pages 30 and 31.
- Bongartz completion is reproved over arbitrary fields in
  [`2026-07-24-110711`](2026-07-24-110711-gsc-holds-at-injective-dimension-one.md).
  The same note audits Miyashita, *Tilting modules of finite projective
  dimension*, Math. Z. 193 (1986), Theorem 1.19 and Corollary 1. The
  cotilting summand count is its dual and is also used explicitly in
  Auslander--Reiten's proof on p. 141.
- Matthew Pressland and Julia Sauter, *Special tilting modules for
  algebras with positive dominant dimension*, arXiv:1705.03367v3,
  source `Special_tilting_modules_for_algebras_of_positive_dominant_dimension.tex`,
  definitions and Proposition `shifting` at lines 516--600. This is
  supporting context for the projective-injective special case, not
  an attribution of Theorem 2's exact weaker hypothesis.
- The current versions inspected of arXiv:2608.13898v2 and
  arXiv:2609.03365v1 do not claim an unrestricted GSC proof. The former's
  sum identity becomes the identity obtained by swapping the two sides
  for finite-dimensional algebras; the latter supplies conditional
  transport statements. These observations are not whole-paper audits.
  The forward-citation request for arXiv:2607.28011v1 was incomplete:
  Semantic Scholar returned HTTP 429, and OpenAlex did not resolve the
  exact title. No complete forward-citation coverage is claimed.

## Canonical implications

- Replace the invalid truncation argument for the approximation criterion
  with Theorem 1; its scope is every finite self-injective dimension.
- Preserve W0's refutation explicitly so the same vanishing error is not
  reused. The stronger isolated AA1 statement remains unaudited here.
- Extend the initial-window sufficient criterion to Theorem 2. This
  supplies a restricted positive result over every field, not a campaign
  resolution.
- The earlier claim that the route census excluded every formal proof,
  or forced a particular bimodule invariant, was unsupported. The precise
  biduality identities remain useful without that methodological claim.
- The remaining approximation problem is exactly GSC. The finite-field
  image argument does not solve it; the unrestricted `n=2` case remains
  open.
