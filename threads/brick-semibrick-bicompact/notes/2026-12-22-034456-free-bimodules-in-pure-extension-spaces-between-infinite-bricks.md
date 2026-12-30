# Free bimodules in pure extension spaces between infinite bricks

Date: 2026-12-22T03:44:56+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field k. Fix a torsion pair (t,f)
in mod A and one group Σ of infinite almost torsion modules
at this pair with common finite left Hom annihilator. Thus
their shifts are simple in the large tilted heart at Gen t.
Write L for the [center field of this group](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md)
and κ=|k|^{ℵ₀}. Let G,H be **any** members, possibly equal,
and put

    D=End_A(G),     E=End_A(H),      R=E⊗_L Dᵒᵖ.

These division rings can have countably infinite k-dimension.
Use their left actions on the modules. Pushout on H and
pullback on G make pure first extensions a left R-module,
since the central actions of L agree on extension classes.
Indeed the middle term is in the pure filtration category
on which L acts naturally.

## Theorem

There is an R-linear monomorphism

    R^{(κ)} ↪ PExt¹_A(G,H).                                     (1)

In particular there are κ classes ξ in independent free
copies with the scalar test

    e ξ = ξ d     ⇔     e=d∈L,         e∈E, d∈D.               (2)

The right side uses the prescribed central embeddings. In
particular all the pairs of endomorphisms intertwining **one**
such extension are accounted for, not just the pairs that
intertwine every extension.

## Choosing finite submodules

Recall from the field theorem that we can choose K∈Σ with
End(K)=L. All the modules in Σ have the same finite submodules
up to isomorphism. There is a nonzero finite L-stable submodule
X⊆K such that every map X→K is L-linear. Every map X→G
is L-linear as well, by the construction of the central
action. In particular choose an embedding and identify X
with its image in G. Fix 0≠x∈X.

Take increasing finite-dimensional division subalgebras
D_i,E_i over L exhausting D,E. They exist by the
[local finiteness theorem](2026-12-22-021825-module-categories-over-the-center-field-on-every-wide-interval.md) and a finite
subalgebra of a division ring is division. Put R_i=E_i⊗_L D_iᵒᵖ.
Choose an increasing exhaustion

    X⊆U₁⊆U₂⊆⋯⊆G

by finite submodules with U_i stable under D_i and U_i/X∈t.
In the case G=H with D infinite-dimensional also require
U_i to contain c_i x for an element c_i∈D outside D_i.
Indeed G/X∈Gen t, so one can take a finite enlargement
V with V/X∈t also containing D_i X and all the prescribed
data at the step. Summing its D_i-translates adds a torsion
quotient, since dX⊆V for d∈D_i and dV/dX∈t. The later
quotients U_j/U_i for j≥i thus belong to t.

Every embedding U_i→K is L-linear. Its restriction to X is
L-linear and the commutator with any element of L factors
through U_i/X, which has no maps to K. We will use another
consequence of the field theorem. Given any finite list
z₁,…,z_m of L-independent elements of U_i, there is a map

    v:U_i→H

such that v(z₁),…,v(z_m) are E-independent. Embed U_i in K
and use the [finite tuple test](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md#finite-tests-with-a-division-ring)
to take a finite Y⊆K containing its image and satisfying

    Y^m / A(z₁,…,z_m) ∈ t.

For any nonzero map g:Y→H, a left E-linear dependence
would give a row of maps e_j g killing that tuple, hence
zero since H∈t^⊥. Thus the restriction of any such g works.
We can impose any finite number of homogeneous k-linear
conditions on g, since Hom(Y,H) has infinite k-dimension
by [the annihilator theorem](2026-12-22-015310-the-finite-annihilator-of-every-infinite-almost-torsion-brick.md).

## Independence modulo restriction

Write V_i=Hom_A(U_i,H). Their restriction maps V_j→V_i are
injective, so regard them as decreasing subspaces of V₁.
Their intersection is Hom_A(G,H) by restriction. An element
of R_i acts on each V_j for j≥i and commutes with restriction
on this tail.

For each i there exists v_i∈V_i such that

    R_i → V_i / Hom_A(G,H),       r ↦ r v_i                       (3)

is injective. Take a left L-basis b₁,…,b_m of D_i. The
vectors b_j x are independent by division. Use the tuple
test on them. For r=Σ e_j⊗b_jᵒᵖ nonzero this gives

    (r v_i)(x) = Σ e_j v_i(b_j x) ≠ 0.

This suffices if G and H are nonisomorphic. If G=H and D is
finite-dimensional, choose g above so that its values on
the b_j x lie in a D-linear complement of Dx. This imposes
only finitely many k-linear conditions. The resulting
nonzero value at x cannot come from an endomorphism of G.

Finally if G=H and D is infinite-dimensional, include in
the list all b_j c_i x as well. The list is L-independent
by c_i∉D_i. Thus for nonzero r the two values at x and at
c_i x are **D-independent**. They could not arise from
one endomorphism, since both would then belong to Dx.
This proves (3) in all cases.

By finite dimension of R_i, (3) is already injective modulo
V_j for some j>i. Pass to a subsequence so that

    r v_i ∈ V_{i+1},  r∈R_i    ⇒    r=0                        (4)

at every step, relabeling the algebras as well.

## The telescope with coefficients

By the [telescope computation](2026-12-22-004054-the-quiver-of-pure-extensions-of-an-infinite-semibrick.md)
the pure extension group is the cokernel of

    ∏ V_i → ∏ V_i,        (z_i) ↦ (z_i−z_{i+1}).

Indeed use the pure presentation by the two sums of the U_i,
which are sums of finite modules. Finite initial segments of
a representative sequence can be discarded. The R-action is
the termwise action on any tail where the chosen coefficients
are defined, by naturality of that presentation on the stable
submodules. Use the R-linear map

    R⊗_k k^ℕ → PExt¹_A(G,H),
    r⊗(c_i) ↦ [(c_i r v_i)_i],

taking the displayed entries only on such a tail. On the
part R_m⊗_k k^ℕ its kernel has at most countable k-dimension.
In fact write the input as a sequence (r_i) in R_m, possible
since R_m is finite-dimensional. Starting at m a solution of

    z_i−z_{i+1} = r_i v_i

determines r_i and z_{i+1} from z_i by (4). Thus the kernel
on the tail is a linear image of a subspace of V_m, which
has at most countable dimension since H does. The initial
terms cost only finite dimension. Taking the union over m
shows the whole kernel has at most countable dimension.

It is contained in R⊗_k U for some at most countably
dimensional U⊆k^ℕ, by taking the coefficients of a basis.
Take a vector-space complement of U. Its dimension is κ,
using the cardinality of k^ℕ when κ>|k| and the Vandermonde
family when κ=|k|. Restricting the map proves (1). Finally
e⊗1=1⊗dᵒᵖ in a tensor product over a field forces e,d to
be the same scalar. This proves (2).
