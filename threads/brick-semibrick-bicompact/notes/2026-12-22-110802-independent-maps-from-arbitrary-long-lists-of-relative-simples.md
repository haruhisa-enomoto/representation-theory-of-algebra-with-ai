# Independent maps from arbitrary lists of long relative simples

Date: 2026-12-22T11:08:02+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field k. Fix a torsion
pair (t,f) in mod A. A positive label is a nonzero P∈t
with all proper submodules in f. A negative label is a
nonzero N∈f with all proper quotients in t. Thus every
nonzero map from t into a positive label is epic, and
every nonzero map from a negative label into f is monic.
All these labels are ordinary bricks. Write |M|=dimₖ M.

## Two copies suffice to detect E-finiteness

The following are equivalent.

1. A is E-finite.
2. At every pair, for each fixed positive label P, all but
   finitely many positive label types U admitting an
   epimorphism to P admit an epimorphism

       U ⊕ U → P       with kernel in f.

3. At every pair, for each fixed negative label N, all but
   finitely many negative label types V admitting a
   monomorphism from N admit a monomorphism

       N → V ⊕ V       with cokernel in t.

A stronger assertion holds in 1. Fix **any** X∈t and
any integer m≥1. There are c>0 and a finite exceptional
list of positive labels such that for **any** m positive
labels U₁,…,U_m outside the list, repetitions allowed,
with Hom_A(U_i,X)≠0 for all i, there is a subspace

    B ⊆ Hom_A(⨁_i U_i,X),       dimₖ B ≥ c min_i |U_i|,

all of whose nonzero elements have kernel in f. If X is
itself a positive label, all those elements are epic
and each component is epic. One can take the exceptional
list to consist of all labels up to a finite dimension
bound. There is a dual assertion with an arbitrary fixed
Y∈f mapping to sums of negative labels. This makes the
conditions strictly about **ordinary** kernels and cokernels.

For example any set of fewer than c min_i |U_i| homogeneous
linear equations on a map can be imposed simultaneously,
with a nonzero solution with kernel in f. The constants
depend on the pair, X and m. No uniformity in these choices
is needed.

## Proof of sufficiency of the two-copy test

In E-infinite type take the [one-atom heart](2026-12-22-110545-one-generic-atom-built-from-finite-bricks-and-a-wide-subcategory.md)
and P∈℘ there. Every nonzero subobject of P in the
small heart h_t is another member of ℘, given by an
ordinary epimorphism onto P with kernel in f. There are
infinitely many such positive labels U of strictly
increasing ordinary dimension along a chain. But P is
uniform in h_t. Thus **no** U⊕U→P with kernel in f
is possible. In fact a map in t with ordinary kernel
in f is a monomorphism in h_t by the cohomology sequence.
This contradicts 2. Apply the same argument to the
opposite algebra to treat 3, using self-duality of
E-finiteness.

## The possible infinite families

Now assume 1. At t take the finite list of maximal
intervals I=[u_I,s_I] through t avoiding functorially
finite classes. Write W_I=s_I∩u_I^⊥. By the
[description of the maximal ideals of positive labels](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md),
every positive label outside a finite list belongs to
some u_I. Indeed the remaining principal ideals consist
of label quotients of finitely many fixed modules, so
are finite by bounded-dimension finiteness. If U∈u_I
and Hom(U,X)≠0 then X∉u_I^⊥. Use only those I with this
last property. If there are none the assertion is vacuous.

We need a uniform estimate on each such list. For every
fixed Y∉u_I^⊥ there is b>0 so that, for all sufficiently
long positive labels U of t lying in u_I,

    dimₖ Hom_A(U,Y) ≥ b |U|.                                    (1)

Indeed such a U is positive at u_I as well. It has no
maps to u_I^⊥, and for fixed Z∈s_I the maps Z→U factor
through Z/u_I Z once U is long. The restriction to the
u_I-radical would otherwise surject onto U. The quotient
belongs to W_I. These Hom dimensions are uniformly
bounded by [the estimates at both ends](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md).
Now use the [finite estimates for interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md),
specifically the inequality with Hom(M,Y) for Y∉u_I^⊥,
to obtain (1).

## Obtaining all the copies at once

Use the opposite heart h_tᵒᵖ identified by finite duality
and shift with h_{D f} for the opposite algebra. Thus Xᵒ
is (DX)[1]. The opposite interval for I has endpoints
D(s_I^⊥) and D(u_I^⊥). Choose one infinite simple shift
G_I[1] for that interval at D f. They are pairwise
nonisomorphic by [the interval classification](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md).
For each selected I, DX∉D(u_I^⊥), so

    Hom(Xᵒ,G_I[1])=Hom_{Aᵒᵖ}(DX,G_I)

is nonzero and has infinite dimension over End(G_I)
by [the annihilator theorem](2026-12-22-015310-the-finite-annihilator-of-every-infinite-almost-torsion-brick.md).

Present each G_I[1] by an increasing exhaustion of G_I
by finite nonzero submodules C with G_I/C∈Gen(D f)
and successive quotients in D f. Such exhaustions exist
by the almost torsion property, taking finite torsion
parts modulo the preceding submodule. The transition
maps C[1]→C′[1] are epic in the heart. The proof of the
[uniform dimension formula](2026-12-22-105931-uniform-dimension-and-simple-objects-in-the-opposite-ind-category.md) gives
a single monomorphism

    ⨁_I Y_I^m → X    in h_t,        Y_I=D C_I

using sufficiently late stages C_I. Thus Y_I∈t. Also
Y_I∉u_I^⊥, since C_I embeds in G_I and the latter is
annihilated on the left by D(u_I^⊥).

Assign each U_i one eligible I. Use (1) for this Y_I
and take the minimum of the finitely many constants.
Every nonzero map U_i→Y_I is monic in h_t since its
proper kernel belongs to f. For each i choose a linear
injection of one common k-space of dimension
min_i dimₖ Hom_A(U_i,Y_{I(i)}) into its indicated Hom
space. On any nonzero vector take the direct sum of
these maps and follow by the displayed monomorphism,
using different copies for the different i. This
composite depends linearly on the vector and is monic
in h_t. Hence it is nonzero with kernel in f. This
proves the subspace assertion and 2, and duality gives
3 and the other subspace assertion.

The ordinary comparison used throughout follows also
directly by factoring through the ordinary image. For
a map between objects of t the image and cokernel are
in t. The heart kernel is the torsion radical of the
ordinary kernel. Dually for a map between objects of f
shifted by one the heart cokernel is the shift of the
torsion-free quotient of its ordinary cokernel.
