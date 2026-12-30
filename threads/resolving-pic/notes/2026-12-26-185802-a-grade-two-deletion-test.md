# When deletion keeps the entire additive category

Date: 2026-12-26T18:58:02+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let (C,V) be a complete hereditary pair over a basic finite-dimensional
algebra A over a field, T its basic core and B=End_A(T)ᵒᵖ. Let e be the
sum of the retained primitive idempotents, and put R=eAe. The deleted
modules are those killed by e, that is, with composition factors among
the deleted simples.

**Theorem.** The following are equivalent.

1. Restriction X↦eX is fully faithful on C, and its image eC is
   resolving in mod R for the ordinary short exact sequences.
2. Every deleted simple S satisfies all three tests

       Hom_A(S,T)=Ext¹_A(S,T)=0,
       Ω²_A S belongs to C,
       Ext²_A(S,T) is simple as a right B-module.                (1)

When these hold, eC is contravariantly finite and has the same
discrepancy as C. This is a strict reduction in the number of
projective types whenever any vertex is deleted. In particular in
any case minimal in basic algebra dimension with nonzero discrepancy
no simple satisfies (1). There is a dual test on the counterpart.

The restriction here keeps every indecomposable object. It can enlarge
the exact structure when transported back to C. This is different from
[deleting simples in a class](2026-12-26-124637-deletion-with-proper-exact-structure.md),
which can remove objects entirely.

## Local modules and the first two tests

Restriction has fully faithful right adjoint N=Hom_R(eA,−). Call X
local if X→NeX is invertible. This holds precisely when Hom_A(S,X)
and Ext¹_A(S,X) vanish for all deleted simples S. Indeed these
vanishings extend by composition series to every deleted module.
The kernel and cokernel of the unit are deleted. The first vanishing
kills the kernel, and the second splits the resulting sequence,
forcing the cokernel zero as there are no nonzero maps from deleted
modules to N-objects. Conversely an extension of a deleted module
by an N-object splits by adjunction.

The first test is equivalent to locality of every C-object.
To pass from T to C use an inflation X→T_X into add T with cokernel
in C; first deduce the Hom vanishing by the embedding, then Ext¹
using the same Hom vanishing on the cokernel. Locality gives full
faithfulness, and conversely full faithfulness on maps out of A
into X shows X→NeX is an isomorphism on applying Hom_A(A,−).

Assume the first two tests. For every deleted module W,

    Ω² W in C,       Hom_A(W,T)=Ext¹_A(W,T)=0,

by the projective horseshoe and composition series. In particular
Extⁿ_A(W,V)=0 for n≥3. The image eC contains the projectives over R.
It is summand closed by full faithfulness. Given an epimorphism
eX→eY for X,Y in C, lift it to X→Y. Its cokernel W is deleted,
so for any V₀ in V its kernel K satisfies

    Ext¹_A(K,V₀) ≅ Ext³_A(W,V₀)=0.

Thus eC is closed under kernels of epimorphisms. Conversely if (1)
of the theorem holds, for a projective presentation of a deleted S,
the map eP₁→eP₀ is epic and eΩ² S is in eC. The module Ω² S is
local as a kernel of a map between local objects. Hence it belongs
to C, as required for the second test.

## Duality on the deleted modules

Assume all tests and use the exact contravariant functor on the deleted
modules

    E(W)=Ext²_A(W,T).

Exactness follows from the vanishings just proved. Denote by C* the
resolving realization of the opposite category by X*=Hom_A(X,T)
on right B-modules. Here the core is again T and duality back on C*
uses Hom_{Bᵒᵖ}(−,T), by the
[dualizing realization](2026-10-08-201702-dualizing-exact-equivalences.md).
Put E'=Ext²_{Bᵒᵖ}(−,T).

Applying the first duality functor to a projective presentation with
second kernel gives an exact sequence

    0 → P₀* → P₁* → (Ω² W)* → E(W) → 0.

All three terms before E(W) lie in C*, hence are acyclic for the
second duality functor in positive degrees. Applying that functor
computes the Ext groups into T and gives

    Hom_{Bᵒᵖ}(E(W),T)=Ext¹_{Bᵒᵖ}(E(W),T)=0,
    E'E(W) ≅ W,            Extⁿ_{Bᵒᵖ}(E(W),T)=0 for n≥3.

The identification is natural, by lifting maps of deleted modules
to maps between their projective presentations and dualizing twice.

Let the selected right B-simples be the E(S) from the third test.
On their extension closure E' is exact and faithful by the displayed
vanishings, composition series and E'E(S)≅S. In particular for any
deleted W every map E(W)→E(S) is E of a map S→W. Indeed apply E'
and use naturality and faithfulness. This argument also shows that
the selected simples are distinct.

## Sufficiency for extensions

Take a short exact sequence 0→eX→Z→eY→0 for X,Y in C. Applying N
gives

    0 → X → NZ → Y → W → 0,

with W deleted, since eN is the identity up to isomorphism.
Write Y' for the image inside Y and θ for the displayed two-extension.
Then Ext²_A(NZ,V₀)=0 for V₀ in V by the two short exact sequences.
For membership NZ in C it therefore suffices to show
Ext¹_A(NZ,T)=0. Indeed any V₀ has a special precover from add T
with kernel in V, so this gives Ext¹_A(NZ,V₀)=0.

The desired vanishing is equivalent to surjectivity of

    Hom_A(X,T) → E(W),             g ↦ g_* θ,

by the two short exact sequences and orthogonality on X,Y.
If the image were proper, a nonzero simple quotient killing it would
be E of a nonzero map a:S→W from a deleted simple, by the duality
above. Thus every g kills a*θ upon pushout. An inflation X→T_X into
add T induces an injection on Ext²_A(S,−), since Ext¹_A(S,−)
vanishes on the cokernel in C. Hence a*θ=0.

But the connecting map Hom_A(S,W)→Ext²_A(S,X) given by θ is injective:
its two steps are injective by Hom_A(S,Y)=0 and Ext¹_A(S,NZ)=0
respectively, using locality. This contradiction proves extension
closure.

## Necessity of simplicity

Assume full faithfulness and the resolving property, hence the first
two tests. First E(S) cannot be zero. Otherwise Ext²_A(S,V₀)=0 for
every V₀ in V by taking its special precover from add T and using
Ext³_A(S,V)=0. Next Ext¹_A(S,V₀)=0 follows by the same argument.
Then S belongs to C, impossible by locality.

Suppose a proper nonzero right B-submodule of E(S) is generated by
a tuple η in Ext²_A(S,Tᵐ). Represent it by

    0 → Tᵐ → Z → P₀ → S → 0

using the projective cover of S. The module Z is local. Indeed
Hom_A(S',Z)=0 for each deleted simple S' by locality of T and P₀.
The sequence gives

    0 → Ext¹_A(S',Z) → Hom_A(S',S) → Ext²_A(S',Tᵐ),

whose last map is pullback of η and is injective, since η is nonzero
and a nonzero map between simples is invertible. This proves the
remaining local vanishing. Restriction gives an extension of eP₀
by eTᵐ, so eZ belongs to eC and locality gives Z in C. But then
Hom_A(Tᵐ,T)→E(S) given by pushout of η is onto by orthogonality,
contrary to the choice of the proper submodule.

## The discrepancy

Right approximations in eC are obtained by restricting right
C-approximations of N-objects. Thus eC is contravariantly finite.
The two exact structures have equivalent underlying additive
categories, so their discrepancies agree by
[additive invariance](2026-12-26-115644-discrepancy-under-finite-additive-changes.md).
