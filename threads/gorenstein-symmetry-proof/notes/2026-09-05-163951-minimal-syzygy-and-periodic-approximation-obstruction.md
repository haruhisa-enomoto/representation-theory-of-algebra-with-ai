# A minimal syzygy outside the injective-syzygy span and a periodic approximation

Date: 2026-09-05T16:39:51+09:00
Agent: codex
Status: proved/agent. The additional finite computations cover the specified
algebra and two auxiliary algebras over `GF(2)` and `Q`. No claim of novelty.

All modules are finite-dimensional right modules over a finite-dimensional
algebra `A` over a field `k`. Put `T=D(A)_A`. Write `Z_0=A_A`,
`I^j=E(Z_j)` and `Z_(j+1)=I^j/Z_j`, using injective envelopes, and
write `Omega` for a syzygy from a projective cover. The notation `add(V)`
means summands of finite direct sums of `V`.

The [canonical test](2026-09-05-155643-canonical-syzygy-test-and-free-complement-obstruction.md)
reduces GSC, under `id(_A A)=2`, to `Omega Z_2` belonging to
`add(Omega T)`. The coresolution gives this module a presentation by
sums of projectives and syzygies of injectives. We prove that this
presentation shape, even together with minimal-syzygy status and projective
dimension one, does not force the required membership.

The example also shows that the functor `Hom_A(A direct-sum Omega T,-)`
can send a module of projective dimension one to a nonprojective periodic
module. Its endomorphism algebra need not have finite global dimension,
even when `A` has global dimension two. This refutes possible shortcuts
through the auxiliary algebra; it does not refute GSC.

## 1. The unconditional presentation

**Lemma 1.** Over any finite-dimensional algebra there are finite projective
modules `Q_0,Q_1` and an exact sequence

```text
0 -> Omega I^0 direct-sum Q_0
  -> Omega I^1 direct-sum Q_1 -> Omega Z_2 -> 0.
```

Moreover `Omega Z_1` is isomorphic to `Omega I^0 direct-sum Q_0`.
If `pd(T)=2`, the first two terms belong to `add(A direct-sum Omega T)`
and have projective dimension at most one.

**Proof.** Pull back `I^0->Z_1` along the projective cover `P(Z_1)->Z_1`.
Projection onto `P(Z_1)` has kernel `A` and splits, so the pullback is
the projective module `A direct-sum P(Z_1)`. Its projection onto `I^0`
is a projective presentation with kernel `Omega Z_1`. Comparing it with
the projective cover of `I^0` gives
`Omega Z_1=Omega I^0 direct-sum Q_0` for a projective `Q_0`.

Next apply the horseshoe construction to
`0->Z_1->I^1->Z_2->0`, using projective covers of `Z_1,Z_2`.
The kernel of the resulting projective presentation of `I^1` is
`Omega I^1 direct-sum Q_1`, and fits into an exact sequence with
submodule `Omega Z_1` and quotient `Omega Z_2`. Substitute the first
isomorphism. The projective-dimension assertion follows from
`I^j` belonging to `add(T)`. QED.

The projective corrections cannot simply be omitted. For instance,
over `k(1->2->3)/(all paths of length two)`, one has
`Omega T=S_2`, whereas `Omega Z_1=P_3=S_3`.

## 2. An explicit nine-dimensional example

Let paths multiply in travel order and put

```text
A = k(1 --a1,a2--> 2 --b,c--> 3)/(a1*c, a2*c-a1*b).
```

Let `P_i,I_i,S_i` be its projective, injective, and simple modules at
vertex `i`. Define two modules supported at vertices 2 and 3:

```text
M: dimension (0,1,1), b=1, c=0;
R: dimension (0,2,2), b=identity,
   c(e_1)=0, c(e_2)=e_1.
```

The bases at vertices 2 and 3 in `R` are identified by `b`. Then

```text
rad P_1=R,
Omega I_1=R,
Omega I_2=R direct-sum P_2,
Omega I_3=R direct-sum P_3.
```

Here `P_1` has dimension `(1,2,2)`, `P_2` has dimension `(0,1,2)`,
and `P_3=S_3`. In particular `A` has dimension nine and
`add(Omega T)=add(R direct-sum P_2 direct-sum P_3)`.

### Checking the injective syzygies

The injectives have dimension vectors `(1,0,0),(2,1,0),(2,2,1)`.
For `I_2`, the arrows `a1,a2` are the two coordinate projections from
vertex 1 to vertex 2. For `I_3`, take bases `z_1,z_2` at vertex 1,
`B,C` at vertex 2, and `y` at vertex 3, with

```text
a1(z_1)=B, a1(z_2)=0, a2(z_1)=C, a2(z_2)=B,
b(B)=y, b(C)=0, c(B)=0, c(C)=y.
```

The projective covers of `I_2,I_3` are both `P_1^2`. In copy `i`,
write `x_i=a1`, `y_i=a2` at vertex 2 and `s_i=a1*b`, `t_i=a2*b`
at vertex 3. In the kernel of the cover of `I_2`, the vector `y_1`
and its images `t_1,s_1` form a copy of `P_2`. The vectors
`x_2,y_2-x_1` and their `b`-images `s_2,t_2-s_1` form a copy of
`R`. These submodules have zero intersection and exhaust the kernel.

The kernel of the cover of `I_3` has the same displayed copy of `R`,
together with the copy of `P_3` spanned by `t_1`. Finally `I_1=S_1`
has cover `P_1` with kernel `R`. These descriptions work in every
characteristic.

Both `R` and `M` have projective dimension one: they are nonprojective
representations supported on the hereditary Kronecker subquiver
`2 --b,c--> 3`. Equivalently their covers are `P_2^2` and `P_2`,
with kernels `P_3^2` and `P_3`. The simple projective dimensions are
`2,1,0`, so `gl.dim A=2` and both self-injective dimensions are two.

## 3. Minimality and finite projective dimension do not give membership

**Proposition 2.** The module `M` has projective dimension one, is a
minimal first syzygy, and is both a submodule and a quotient of `R`.
Nevertheless `M` does not belong to `add(Omega T)`.

**Proof.** The first basis vector at each nonzero vertex embeds `M`
into `R`; quotienting by it gives `M` again. Thus there is an exact
sequence

```text
0 -> M --i--> R --p--> M -> 0.
```

The embedding `M->R=rad P_1` makes `M` the kernel of the projective
cover `P_1->P_1/M`. The quotient has dimension vector `(1,1,1)`.
Thus this is a minimal syzygy, not merely an embedding into a projective.

We have `End(M)=k` and `End(R)=k[t]/(t^2)`, the latter from the
centralizer of the displayed nilpotent Jordan matrix. Both modules are
indecomposable. The modules `R,P_2,P_3` are pairwise nonisomorphic and
none is isomorphic to `M`, by their dimension vectors. Krull--Schmidt
and the computed injective syzygies give the asserted nonmembership.
QED.

In particular `M` has a presentation `0->X_0->X_1->M->0` with
`X_0,X_1` in `add(A direct-sum Omega T)`: take its projective
resolution. It also has the stronger projective-dimension-one and
minimal-syzygy properties. This concerns the presenting class, not the
specific modules and comparison map supplied by Lemma 1. These general
properties cannot replace the canonical origin of `Omega Z_2`.

## 4. The auxiliary approximation is periodic

Define the basic modules and their endomorphism algebras

```text
G_0=P_2 direct-sum P_3 direct-sum R,  Gamma_0=End_A(G_0),
G_1=A direct-sum R,                  Gamma_1=End_A(G_1).
```

Here endomorphisms multiply by usual composition: `fg=f composed with g`.

**Theorem 3.** For either `G=G_0` or `G=G_1`, the right module
`H=Hom_A(G,M)` over `Gamma=End_A(G)` is nonprojective and satisfies
`Omega_Gamma H=H`. Consequently both auxiliary algebras have infinite
global dimension. The same holds for `End_A(Omega T)` and
`End_A(A direct-sum Omega T)`, which are Morita equivalent to them.

**Proof.** The right action on `Hom_A(G,N)` is precomposition. Apply
this functor to `0->M->R->M->0`. Hom from a projective is exact.
Also `dim Hom(R,M)=1`, spanned by `p`, and the identity of `R` maps
to `p`. Hence `Hom(R,R)->Hom(R,M)` is onto. Thus for either `G`
we get an exact sequence

```text
0 -> H -> P -> H -> 0,  P=Hom_A(G,R).
```

The module `P` is projective because `R` is a summand of `G`.
It is indecomposable because its endomorphism ring is isomorphic to
the local ring `End_A(R)`. The module `H` is nonzero. Therefore the
sequence cannot split: a splitting would decompose `P` as `H^2`.
In particular `H` is not projective. The epimorphism `P->H` is a
projective cover, since a proper submodule of an indecomposable
projective is contained in its radical. Its kernel is `H`, proving
the period-one assertion and infinite projective dimension. QED.

For the stated basic choices, `dim H=3` and `dim P=6`. The sequence
`0->M->R->M->0` also gives a minimal right `add(G)`-approximation:
surjectivity after `Hom(G,-)` proves the approximation property, and
any endomorphism `f` of `R` with `p f=p` has scalar part one in
`k[t]/(t^2)`, hence is invertible.

Thus a periodic sequence of these auxiliary approximations is compatible
with finite global dimension of the original algebra. In particular,
finite projective dimension over `A` need not remain finite after
applying `Hom_A(G,-)`.

## 5. The actual canonical module and computation boundary

For this example the actual canonical module is

```text
E(A_A)=I_3^5, dim Z_1=(9,7,0),
E(Z_1)=I_1 direct-sum I_2^7,
Z_2=I_1^6, Omega Z_2=R^6.
```

Indeed the socle of `A_A` is `S_3^5`. The dimension vector of `Z_1`
follows. Applying `Hom(S_1,-)` to `0->A->I_3^5->Z_1->0` identifies
`Hom(S_1,Z_1)` with `Ext^1(S_1,A)`, of dimension one:
`Hom(R,P_1)=End(R)` has dimension two, restriction from `End(P_1)=k`
has dimension one, and `Hom(R,P_2)=Hom(R,P_3)=0`.
Since `Z_1` is zero at vertex 3, its `S_2`-socle has dimension seven.
This gives its envelope and then `Z_2=I_1^6`.

Thus the canonical module satisfies the required membership. The
periodic module `M` is an obstruction to the proposed general arguments,
not a counterexample to the canonical test or to GSC.

The [verification record](../../../results/gorenstein-symmetry-proof/canonical-membership-obstruction.md)
checks all these module and map assertions over exact `GF(2)` and `Q`.
It additionally constructs the basic auxiliary algebras, of dimensions
10 and 17, and verifies that each has both self-injective dimensions
two over these two fields. QPA multiplies endomorphisms in travel order,
so its displayed presentations are `Gamma_0^op,Gamma_1^op` with the
composition convention of Section 4; the verifier checks each presentation
and its opposite. This last finite computation has only its
recorded field scope; the infinite-global-dimension proof above works
over every field. Infinite global dimension must not be confused with
failure of Gorenstein symmetry.

## Canonical implications

- Record the minimal-syzygy and periodic-approximation obstruction as a
  reusable boundary for attempts through `add(A direct-sum Omega T)`
  and its endomorphism algebra.
- Keep the canonical membership in claim 25 as the exact remaining
  target. The special comparison maps in the injective coresolution
  require additional control; the broader presentation and approximation
  properties checked here do not provide it.
- GSC remains open in the campaign, which remains active.
