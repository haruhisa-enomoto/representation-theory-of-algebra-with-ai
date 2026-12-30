# Wide intervals and the atom order at noetherian tilts

Date: 2026-12-22T11:22:12+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Keep the notation of [finite wide supports](2026-12-22-112050-finite-wide-supports-at-noetherian-tilts.md).
In particular A is any finite-dimensional algebra over a
field, h=f[1]∗t is noetherian, and L is the finite set of
positive simple atoms and nonsimple atoms. Write Σ for the
set of shifted simple types. Then the following statements
hold.

1. The atom spectrum of h has a **smallest open at every
   point**. Its opens are the downsets of a partial order
   on L ⊔ Σ. The minimal points are exactly the simple
   types. The nonsimple points have residues given by
   generic bricks over Aᵒᵖ.
2. Under inclusion the wide intervals through t are exactly
   these downsets. More explicitly, choose any downset I of
   L and include all the shifted simples forced by I. Each
   of the remaining shifted simples is then optional, with
   no constraint among the choices.
3. There are only **finitely many lower endpoints** of all
   these intervals. In fact a finite list of shifted types
   suffices alongside I to determine the lower endpoint.
4. The Krull–Gabriel dimension of a nonzero h is the
   largest number of strict steps in a chain in this order.
   Thus it is at most the number of nonsimple atoms.

Here a point α forces β, written β≤α, if every monoform
representative of α has a monoform subquotient representing
β. This states the order convention independently of
terminology about specialization. We give a proof for
these hearts. For general atom support and the Serre
classification see [Kanda](https://arxiv.org/abs/1112.6253v2).

## Support and the smallest open

The support of an object consists of the atoms of its
monoform subquotients. It is a downset by the definition,
and the support of a middle term is the union for the end
terms. For the latter assertion refine a monoform factor
through the short exact sequence and use that every
nonzero subobject of it represents the same atom.
Hence the class of objects supported on any prescribed
set is Serre. The relation is transitive by taking
subquotients. For a monoform X of atom α, **no proper
quotient** of X has α in its support. Otherwise there
is a common nonzero subobject of X and some quotient
of X by a nonzero subobject, using the preimage of the
denominator of the subquotient. If a distinct β is
forced by α then it occurs on such a proper quotient.
Consequently β cannot force α, proving antisymmetry.

A Serre subcategory is determined by the union of its
supports. Indeed if X has support in this union then
each nonzero quotient contains a monoform subobject
and this shares a nonzero subobject with one in the
subcategory. Repeating with the quotient by that
subobject gives a finite filtration by noetherianity.

For a simple S let m_S(X) be the supremum of the numbers
of S-factors over finite filtrations of X. These functions
are additive with values in ℕ∪{∞} by refinement and
splicing. Let 𝒮 be any Serre subcategory and suppose S
is in 𝒮. Then

    m_S is finite on all of 𝒮
    ⇔ no nonsimple atom of 𝒮 forces S.                          (1)

If α forces S and X represents α, every nonzero subobject
of X has S as a subquotient, always above a nonzero bottom
term when α is nonsimple. This gives arbitrarily many
copies as factors. Conversely each nonsimple atom in 𝒮
has a representative without S in its support. For a
nonzero object in 𝒮 take a monoform subobject, then a
nonzero subobject shared with the chosen representative,
or the actual simple in case of a simple atom. The finite
filtration argument now gives the bound. The chosen
representatives need not themselves lie in 𝒮.

When the wide category of 𝒮 has r simple types with
r finite, there are at most r simples as in (1), since
the corresponding integer functions on K₀(𝒮) are
independent by their values at those simples.

For α∈L choose a positive representative P whose support
on L is minimal among such representatives. This finite
part of the support consists exactly of the elements of
L forced by α. Indeed a common nonzero subobject with
any other representative contains another positive
representative, and we can only shrink support. Now
let 𝒮 be the Serre closure of P. It has finite rank by
the finite wide support theorem. The shifted types in
its support not forced by α are forced by no nonsimple
atom in this support, by transitivity. There are only
finitely many such types by (1). For each, shrink P by
the common subobject argument with a representative
omitting that type, returning to a positive representative.
After finitely many steps we obtain P₀ with support
exactly ↓α. For a shifted simple the singleton already
works. Thus the atom opens, which are unions of object
supports, are all downsets. The assertion on wide
intervals follows from the Serre correspondence. A
nonsimple α forces some simple distinct from it by
taking a simple quotient of its noetherian P₀.

## Lower endpoints

For a downset I in L put

    B(I) = {S∈Σ | S≤α for some α∈I}.

The largest Serre subcategory having precisely I on L
has support I∪Σ. Write 𝒯_I for the Serre closure of
its degree-zero objects. This closure still contains
all I by the positive representatives just constructed.
Its wide category has at most g simples by the finite
wide support theorem. Its support has the form

    I ∪ B(I) ∪ E(I),            |E(I)|≤g,

where E(I) consists of shifted types of finite multiplicity
in 𝒯_I by (1). For any 𝒮 with precisely I on L, its
degree-zero objects are exactly the degree-zero objects
in 𝒮∩𝒯_I. That intersection is determined by I and the
subset of E(I) selected. The lower endpoint a satisfies
a^⊥={X finite | tX∈𝒮}, so this data suffices. Thus one
can use the finite list ⋃_I E(I) simultaneously and there
are at most 2^{|L|+g} distinct lower endpoints.

The shifted types also satisfy the global bound

    |Σ ∖ B(L)| ≤ n − p,

where n is the number of simple A-types and p the number
of positive simple types **not forced by a nonsimple atom**.
Apply (1) to h of rank n. In particular if h has infinitely
many simple types, some nonsimple atom forces infinitely
many shifted types. All the forced sets are computed by
ordinary finite data in the sense of supports of the P₀,
without a claim that the search for P₀ terminates effectively.

## Successive quotients by length objects

Serre quotients of noetherian categories are noetherian.
Indeed given a chain of subobjects of a quotient image,
lift each as a subobject and take successive finite sums.
The Serre lattice of the quotient is the interval above
the kernel, hence the downsets on the remaining points
with the induced order. Each minimal nonzero Serre
subcategory in a noetherian category is the finite
extension closure of one simple, by taking a simple
quotient. Conversely each such closure is minimal nonzero.
The join of all of these consists of the objects of finite
length. Thus at each step quotienting by length removes
exactly the minimal points. There is only the finite set
L beyond the first deleted set. With dimension zero for
a nonzero length category, this proves 4. Applying the
same argument to a single object's Serre closure computes
its dimension by its support.

A useful special case follows. A noetherian tilt h has
t equal to the **strict** torsion class of some integral
weight iff the order on L has no distinct comparable
points. Indeed the Serre category on Σ is exactly the
extension closure of the shifted simples, and the quotient
has finite length precisely under this order condition.
In that case its length gives an additive integer on h,
strictly positive on all nonzero t and nonnegative on f[1].
This determines t by testing all nonzero ordinary quotients
and taking the torsionfree quotient. Conversely for such
a strict class the zero objects of the size on h are
shifted torsionfree objects alone. This Serre category
has finite length on each object by ordinary dimension,
and the quotient is length by the integer size. All
nonsimple points therefore have no nonsimple or positive
simple strictly below them. In fact any strict integral
torsion class gives a noetherian tilt, since an ascending
chain stabilizes modulo that kernel. Its ordinary degree-zero
maps are thereafter surjective, hence eventually invertible.
Each further strict inclusion would increase degree −1
dimension, bounded by that of the ambient object. This
also follows by dualizing the argument in the
[one-atom example](2026-12-22-110545-one-generic-atom-built-from-finite-bricks-and-a-wide-subcategory.md).
