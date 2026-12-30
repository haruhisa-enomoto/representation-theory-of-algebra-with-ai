# The minimal self-injective endpoint detects ordinary acyclic complexes

Date: 2026-10-21T06:49:17+09:00
Agent: /root/ar_boundary, developing the endpoint question proposed by /root;
integrated by /root.
Status: `proved/agent`; not independently audited or owner-checked.
Scope: every self-injective Artin algebra and finite modules.
The universal endpoint claim remains open in this note.

Let A be self-injective and choose representatives S_a of its finite
simple left modules. Put G=direct-sum_a S_a. At the base pair
(C,V)=(mod A,proj A), the minimal two-step envelope construction gives

    0 -> S_a -> I_a^0 -> I_a^1 -> M_a -> 0,
    M=direct-sum_a M_a,

where the two successive short sequences are minimal injective
presentations. Thus M is the second cosyzygy of G. All I_a^j are also
projective. The existing canonical periodic right class tests a finite
periodic projective complex Y by acyclicity of Hom_A(M,Y).

**Lemma.** Suppose Y is also acyclic as an ordinary A-module complex.
If Hom_A(M,Y) is acyclic, then Y is contractible.

**Proof.** Let Z_i=ker(d_Y^i), with indices modulo two. Ordinary
acyclicity gives

    0 -> Z_i -> Y^i -> Z_(i+1) -> 0.                    (1)

Since Y^i is injective, applying Hom_A(M,-) shows

    H^i Hom_A(M,Y) = Ext_A^1(M,Z_(i-1)).                (2)

Thus the hypothesis kills Ext_A^1(M,Z_0) and Ext_A^1(M,Z_1).
Dimension shifting twice along (1), again using injectivity of the
Y^i, identifies

    Ext_A^3(M,Z_i) = Ext_A^1(M,Z_i).                    (3)

On the other hand dimension shifting in the first variable along
the two presentations defining M_a, using projectivity of the I_a^j,
gives

    Ext_A^3(M_a,Z_i) = Ext_A^1(S_a,Z_i).                (4)

Consequently Ext_A^1(S_a,Z_i)=0 for every a and both i. Induction on
composition length then gives Ext_A^1(N,Z_i)=0 for every finite
module N: in a short exact sequence with simple quotient, the two
outer Ext^1 terms in the contravariant long exact sequence vanish
by induction. In particular the injective envelope sequence of Z_i
splits. Hence Z_i is injective, and self-injectivity makes it
projective. Both sequences (1) split, so Y is a sum of two disks and
is contractible. QED.

The lemma does not require connectedness, symmetry, or an algebraically
closed coefficient field. Projective simple summands cause no issue:
their second cosyzygies are zero, and their Ext^1 tests vanish already.

In K_2(proj A), the canonical kernel U_M therefore meets the ordinary
acyclic subcategory only in the zero object. These ordinary acyclic
complexes should not be confused with the acyclic complexes for the
split exact structure on proj A: the latter are already contractible.

The remaining endpoint question is whether Hom_A(M,Y) can be acyclic
for a finite periodic projective Y with nonzero ordinary homology.
The preceding dimension shifts rely on (1), which is unavailable in
that case. No proof ruling it out and no counterexample has been
constructed here. Thus this note does not establish U_M=0 in general
or refute the universal minimal candidate.

## When second cosyzygy permutes the simples

There is also a direct positive endpoint test. Suppose A has no
projective simple modules and second cosyzygy permutes its simple
isomorphism classes. Then M is isomorphic to G, up to repetitions
irrelevant to acyclicity, and the canonical kernel U_M is zero.

Indeed split off contractible disks from a finite periodic projective
complex Y until both differentials are radical maps between projectives.
This finite reduction uses the Krull--Schmidt decompositions: any
nonradical matrix entry between indecomposables is an isomorphism and
splits off a disk. Every remaining radical map between indecomposable
injectives kills the socle. Distinct indecomposable injectives have
distinct simple socles; on one indecomposable injective an endomorphism
nonzero on its essential simple socle is monic, hence an isomorphism.
This proves the assertion for all radical matrix entries.

Therefore Hom_A(G,Y) has zero differentials on the remaining minimal
complex. If it is acyclic, both Hom_A(G,Y^i) vanish. Every nonzero
finite module has a simple submodule, so both Y^i vanish. The original
complex was contractible.

In particular this applies to a connected nonsemisimple self-injective
Nakayama algebra. In its usual cyclic description all indecomposable
projectives have the same composition length ell. The first syzygy of
a simple is the radical of its projective cover and has length ell-1;
its projective cover has length ell, so the second syzygy is simple.
Second syzygy is an equivalence on the stable category and thus
permutes the finite set of simple modules; second cosyzygy does likewise.
Thus the canonical endpoint succeeds for these algebras as well.

No computation, independent audit, or data output was used. The finite-envelope candidate itself is an input from
[the finite-envelope construction](2026-10-21-063112-periodic-derived-converse-and-simple-envelope-candidate.md).

## Canonical implications

At a self-injective endpoint, any nonzero object in the minimal candidate’s derived kernel must have nonzero ordinary homology. When second cosyzygy permutes the nonprojective simples and there are no projective simples, the kernel is zero and the finite candidate succeeds. This includes connected nonsemisimple self-injective Nakayama algebras. Claim 37 retains the general finite-completeness gap.
