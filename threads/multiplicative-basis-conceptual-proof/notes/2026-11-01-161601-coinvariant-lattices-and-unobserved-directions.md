# Coinvariant lattices recognize invariant rank-one outputs

Date: 2026-11-01T16:16:01+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent proof, not independently
audited or owner-checked. No computational or novelty claim.

## 1. Removing the spanning condition in a natural class

The [mixed-transport criterion](2026-11-01-160211-binary-transport-monodromy-and-splitting-recognition.md)
requires observed functional and forced dual image lines to span each dual
fiber. This note removes that condition when the rank-one outputs are
invariant functionals on a local system. The monodromy is unrestricted
at input; in particular it need not be cyclic or have order prime to the
characteristic.

The criterion uses the coinvariant space, its endomorphism-invariant
subspace lattice, binary circuit homology and integer character equations.
A descent lemma proved with injective envelopes extends the observed
binary form to unobserved directions. No splitting of the original
coinvariant quotient is required. An explicit normed example shows why
such a splitting requirement would be incorrect.

Throughout k is algebraically closed of characteristic two. Let Q be a
nonempty connected finite poset and let P be obtained by adjoining r≥1
pairwise incomparable vertices z_1,...,z_r, each greater than every
vertex of Q. Let M be a diagram on P whose restriction to Q is a local
system of constant positive rank n, and whose fiber at each z_i is k.
The maps to z_i may be zero. Define

    A(P,M) = [ k  M ]
             [ 0  I(P,k) ].

This is a proper class of algebras. The theorem below does not cover
arbitrary placements of rank-one maps or general higher-rank kernels.

## 2. Reduction to invariant functionals on the actual monodromy module

Choose a base vertex and transport tree in Q. The local system gives a
representation ρ of π₁(|Q|) on V=k^n. Write G for its actual image in
GL(V), initially allowed to be infinite. The maps to z_i become
G-invariant functionals f_i:V→k. They are invariant because all maps
from Q to the same upper vertex commute with the transports. Conversely,
these invariant functionals specify precisely the added module maps.

There is no remaining character twist of ρ in the basis problem. To see
this, suppose an incidence basis has been rescaled by s_xy with
s_xy s_yz=s_xz. For x∈Q put a_x=s_x,z1. Then s_xy=a_x/a_y on Q.
For another upper vertex z_i, the ratio s_x,zi/a_x is constant on the
connected comparability graph of Q. Choose a_zi to make this ratio
1/a_zi. Thus the entire scalar cocycle on P is a coboundary. Rescaling
the M-corner bases by a_x absorbs it.

Consequently A(P,M) has a normed basis if and only if V has a G-permuted
basis on which each nonzero f_i takes values in {0,c_i} for some c_i≠0.
The corresponding target basis vector is c_i∈M_zi. This observation
is only the starting reduction; the criterion below eliminates the
choice of that basis.

First, a necessary condition is that G be finite with |G|≤n!. The
image of a group permuting n basis vectors embeds into S_n. This is
a finite rejection test: enumerate products and inverses of the finite
monodromy generating set, stopping if more than n! distinct matrices
appear. If this does not happen, closure stabilizes in finitely many steps.

For the resulting finite G, test whether V is an actual permutation
kG-module. This is equivalent to

    m(V)=Σ_{H≤G} a_H m(k[G/H]),       a_H∈Z_{≥0},          (2.1)

where H runs through subgroup conjugacy classes and m records
Krull–Schmidt multiplicities. Only the finitely many modules displayed
in (2.1) need be decomposed. No classification of all kG-modules is
required, and semisimplicity is not assumed. Dimensions bound each a_H.
Orbit decomposition and Krull–Schmidt prove both directions.

If this test fails, A is not normed. Assume from now on that it passes.

## 3. The intrinsic lattice on coinvariants

Put

    T=V_G=V/⟨gv−v:g∈G,v∈V⟩,
    R=im(End_kG(V)→End_k(T)),
    L=Lat(R)={L⊆T:R L⊆L}.                              (3.1)

Each f_i descends uniquely to T*. These spaces and the endomorphism
algebra are intrinsic to the given monodromy module.

### Lemma 3.1

If V is a permutation module, L is a finite distributive lattice,
R is exactly the algebra of endomorphisms of T preserving every member
of L, and

    Aut_kG(V) → R× = Aut(T,L)

is surjective. Moreover Aut(T,L) acts transitively on the unordered bases
of T that make every member of L coordinate.

**Proof.** For the proof only, fix a decomposition of a G-permuted basis
into orbits. Their classes give a basis of T, one vector per orbit.
The projections onto the orbit modules are G-endomorphisms; on T they
are all the coordinate projections. Thus R contains the full diagonal
algebra in this basis.

Multiplying on the left and right by coordinate projections shows that
R is spanned by those matrix units it contains. Their allowed positions
form a reflexive transitive relation, because R is an algebra. Hence R
is a structural matrix algebra. Its invariant subspaces are precisely
the coordinate spans of downsets in this relation. They form a finite
distributive lattice. Conversely, preservation of all those downsets
forces exactly the same allowed matrix positions, proving R=Alg(L).

To lift a unit r∈R, choose a G-endomorphism a inducing it and take the
Fitting decomposition V=V_nil⊕V_inv for a. Coinvariants preserve this
direct sum. The induced action on (V_nil)_G is nilpotent, whereas r is
invertible, so (V_nil)_G=0. Replace a on V_nil by the identity and
leave it unchanged on V_inv. The result is a G-automorphism inducing r.

Finally, in any common coordinate basis for L each vector has a least
member of L containing its line. These least members are join-irreducible;
the number assigned to each is its dimension increment over its lower
cover. Thus two such bases can be matched with these labels preserved.
The linear map matching them preserves all of L, proving transitivity. □

The structural-matrix statements are classical; §9 gives precise credit.
The lemma also explains why this lattice is usable without searching over
permutation bases: it is defined directly by the image R of a linear
endomorphism calculation. Its finiteness is a consequence of the already
tested permutation-module property.

## 4. Extending a field form across a distributive subspace lattice

The following lemma is valid over any extension K/F of fields, including
finite F. An F-form S_0 of S means K⊗_F S_0≅S under the given inclusion.

### Lemma 4.1

Let D be a finite distributive subspace lattice in a finite-dimensional
K-space E, containing 0,E. Let S⊆E and let S_0 be an F-form of S.
There is a basis of E making every member of D coordinate and with
S_0 contained in its F-span if and only if

    S∩D = K(S_0∩D)       for every D∈D.                    (4.1)

**Necessity.** Relative to such a basis, both S and D have F-forms.
Solving their intersection equations over F gives (4.1).

**Sufficiency.** A finite distributive subspace lattice has a common
coordinate basis: choose complements at its join-irreducibles to their
lower covers, and take bases of those complements. Let J be the poset
of join-irreducibles, with multiplicity m_a the dimension increment at a.
Identify D with the order ideals I of J, so

    E=⊕_{a∈J} K^{m_a},       E_I=⊕_{a∈I}K^{m_a}.

Fix the corresponding coordinate model over F. On the finite poset of
order ideals of J, consider the quotient diagram

    Z(I)=E/E_I.

It is injective as a representation of that poset. Indeed a coordinate
of grade a contributes the thin diagram supported on ideals not containing
a. These are exactly the ideals contained in I_a=J\↑a, so that summand
is the standard indecomposable injective at I_a. This description holds
over both F and K.

Condition (4.1) defines an F-diagram

    Y_0(I)=S_0/(S_0∩E_I).

Its scalar extension Y embeds naturally into Z, by the original inclusion
S⊆E. The multiplicity of the indecomposable injective at I in the
injective envelope of a poset representation is the dimension of its
socle at I: the intersection of kernels of its outgoing structure maps.
These dimensions do not change under extension from F to K.

Since Y embeds in the injective Z, its injective envelope is a direct
summand of Z. The same multiplicity bounds therefore hold over F, and
Y_0 embeds into the coordinate quotient diagram Z_0 over F. Extending
scalars gives a second embedding Y→Z.

Any two embeddings of the same finite module Y into the same finite
injective module Z are conjugate by Aut(Z). To prove this, extend each
embedding to its injective envelope. Essentiality makes the extensions
injective, and injectivity makes their images direct summands. Identify
these images by the identity on Y and match the complementary injectives,
which are isomorphic by their indecomposable multiplicities.

A natural endomorphism of Z is determined by its component at the empty
ideal: the maps E→E/E_I are surjective. Its component there is exactly
an endomorphism of E preserving every E_I. Therefore the conjugating
automorphism is induced by some g∈Aut(E,D). It takes S_0 into the
coordinate F-model of E. Pull back its coordinate basis along g to
obtain the required basis. □

This proof avoids an invalid argument by generic specialization over a
finite field. Its extension step is controlled by injective-envelope
multiplicities, not by assuming a nonempty open set has an F-rational point.

## 5. Binary normalization and the finite scalar test

Discard zero f_i when forming their indexed linear matroid N in T*.
Parallel forms are allowed. Put S=span_k{f_i} and s=dim S. First require

    dim_F₂ H_circ(N;F₂)=s.                               (5.1)

The circuit homology and binary normalization lemmas from Claim 106
give scalars d_i such that Ω=span_F₂{d_i f_i} is an F₂-form of S.
Write Ω=⊕_a Ω_a by matroid connected components. Every possible
normalization is Ω_α=⊕_a α_a Ω_a, α_a∈k×.

Choose an F₂-basis ω_1,...,ω_s of Ω respecting its components, and
write a(j) for the component of ω_j. For each L∈L form

    S_L=S∩L^⊥ ⊆ S.

If q_L=dim S_L, choose any nonzero exterior coordinate vector for
Λ^{q_L}S_L in Λ^{q_L}S and write its Plücker coordinates as p_L,I
in the ω basis. Choose I_0 with p_L,I0≠0. For every nonzero p_L,I impose

    ∏_a α_a^{w_a(I)−w_a(I_0)} = p_L,I/p_L,I0,
    w_a(I)=|{j∈I:a(j)=a}|.                              (5.2)

There are no effective equations when q_L=0 or q_L=s. All choices of
the exterior vector and pivot give equivalent equations.

The monomial system (5.2) is solvable exactly when its constants multiply
to one on every integer relation among its exponent vectors. This follows
by extension of a character from a subgroup of a free abelian group to
the divisible group k×, as in Claim 106.

To explain the test, relative to the rescaled basis α_a ω_j a Plücker
coordinate becomes p_L,I ∏_a α_a^{−w_a(I)}. A subspace is defined over
F₂ exactly when all its nonzero Plücker coordinates are equal up to one
common scalar. Necessity is immediate from an F₂-matrix. Conversely,
normalize a nonzero pivot minor to one and row-reduce: the remaining
matrix entries are signed ratios of Plücker coordinates, hence belong
to F₂. This proves the assertion in characteristic two.

Thus (5.2) is exactly the requirement that every S_L be defined over
F₂ relative to the single normalized form Ω_α. It is a scalar character
test on intrinsic subspaces, not a search over bases of V or T.

## 6. Recognition theorem

### Theorem 6.1

Under the hypotheses in §1, A(P,M) has a normed multiplicative basis
if and only if:

1. the monodromy image G is finite and V passes the permutation-module
   test (2.1);
2. the functional matroid passes (5.1);
3. the constants of (5.2) satisfy all their integer-character relations.

No spanning hypothesis on S⊆T*, or on the original forms in V*, is
required. The result covers modular monodromy of arbitrary finite groups.

**Necessity.** By §2 a normed basis supplies a G-permuted basis of V
and scales of the f_i with values 0 or 1. The orbit classes form a basis
of T. Its coordinate projections lie in R, so every L∈L is coordinate
in that basis. The normalized f_i span an F₂-form Ω' of S; their matroid
is binary. By uniqueness of binary normalization Ω'=⊕α_a Ω_a for
some component scalars. Both S and every L^⊥ are defined over F₂
relative to the dual orbit-class basis. Their intersections therefore
are too. The Plücker calculation gives (5.2).

**Sufficiency.** Solve (5.2) and use Ω_α. Apply Lemma 4.1 with
E=T*, D={L^⊥:L∈L}, S and S_0=Ω_α. It gives a basis of T* making
that dual lattice coordinate and containing Ω_α in its F₂-span. The
dual basis of T makes L coordinate and gives each α_a(i)d_i f_i only
0–1 values.

Start with any permutation basis of V, whose existence is certified by
(2.1). Its orbit classes are another coordinate basis for L. Lemma 3.1
gives an automorphism of T carrying these orbit classes to the desired
basis, and lifts it to a G-automorphism of V. The transported permutation
basis of V has the required 0–1 values for the scaled f_i, since the
forms factor through T and are constant on each orbit.

Transport this basis through Q and choose the leaf basis vector
(α_a(i)d_i)^{-1} for a nonzero output f_i. Zero outputs allow any leaf
basis. All transports are now basis permutations, rank-one pointed maps,
or zero. Together with the standard incidence basis and the new identity,
these give a multiplicative basis of A. It is normed: each transport
image is coordinate, so every M-corner of every radical power, being
a sum of such composite images, is coordinate. The incidence radical
powers are already coordinate. □

The theorem is invariant under transport trees, representative functionals,
binary normalizations and Plücker pivots. Each is only a temporary way
to compute the invariant tests proved necessary and sufficient above.

## 7. Two useful specializations

If |G| is odd, Maschke splitting identifies T with the trivial isotypic
summand of V, and every endomorphism of T extends to a G-endomorphism.
Thus R=End(T) and L={0,T}. The Plücker conditions are empty: permutation
type of V and binary representability of the f_i are sufficient. The
permutation test is then the usual integer system on simple multiplicities.

If G is cyclic, generated on V by R_0, the lattice has an explicit form.
Only the generalized 1-eigenspace contributes to T. Put N=R_0−1 and

    F_d=(ker N^d+NV)/NV ⊆ V/NV=T.

These spaces form a flag. A map from a Jordan block of length a to one
of length b can induce a nonzero map on coinvariants precisely when a≥b.
Every allowed top entry lifts, so the image endomorphism algebra is the
full algebra preserving this flag. Consequently L consists of its distinct
members. Criterion (5.2) only tests S∩F_d^⊥.

Permutation type itself is read from the Jordan form: an m-cycle, with
m=2^a b and b odd, contributes one block of size 2^a for each b-th root
of unity. The Jordan multiplicity vector of R_0 must be a nonnegative
integer sum of those cycle vectors, with m≤n. For unipotent R_0 this
reduces to all Jordan block lengths being powers of two.

The cyclic description is a corollary, not the scope of Theorem 6.1.

## 8. Nonsplitting is allowed, but relative position still matters

### 8.1 A normed example with a nonsplit unobserved kernel

Take Q to be the four-element crown x_1,x_2<y_1,y_2. Put V=k² at
each old vertex, with three identity transports and the transposition
R_0(a)=b, R_0(b)=a on x_2→y_2. Adjoin one upper vertex z above all
four old vertices and use the invariant functional f(a)=f(b)=1.

The displayed bases are multiplicative and normed. However the sequence

    0→k(a+b)→k²→V_G→0

does not split as a C_2-module in characteristic two. Its fixed space
is exactly k(a+b), so it has no invariant complementary line. Thus
removing the unobserved kernel cannot be replaced by requiring that
coinvariant sequence to split. Here dim I(P,k)=13, dim M=9, and dim A=23.
The previous spanning hypothesis fails on the old two-dimensional fibers.

### 8.2 A 39-dimensional family with a lattice-position obstruction

Use the same crown, now with V=ku⊕ka⊕kb, and monodromy fixing u
and swapping a,b. Adjoin three upper vertices above all of Q, with
invariant functionals

    f_1=(1,0,0),       f_2=(t,1,1),       f_3=(t+1,1,1).

Here t is any element of k. The monodromy module is always the same
permutation module. The three functional lines always have the same
binary matroid of rank two: f_3=f_1+f_2 and every pair is independent.

The coinvariant space T has basis ū,ā=b̄. Its short-block flag member
is F_1=kū. Let v* be the covector taking ū to zero and ā to one.
Then

    F_1^⊥=kv*,       v*=f_2+t f_1.

The functional matroid is connected, so binary normalization has only
one common scalar freedom. Relative to the F₂-basis f_1,f_2, the line
kv* has coordinates (t,1). It is defined over F₂ exactly when t=0 or 1.
The theorem therefore gives

    A_t has a normed multiplicative basis  ⇔  t∈{0,1}.     (8.1)

At those two values the original permutation basis and standard leaf
bases already work. For every other t the relative lattice position,
not the monodromy Jordan type or the functional matroid, obstructs
normedness. The poset has seven vertices and sixteen strict comparisons,
so dim I(P,k)=23, dim M=15, and dim A_t=39. Both examples have J⁴=0
and global dimension at most three by their four directed levels.

All statements here are symbolic, valid for the stated fields and parameters;
no finite experiment is being used as an unrestricted proof.

## 9. Literature comparison

The binary circuit and normalization lemmas are the classical mechanisms
identified precisely in Claim 106's evidence. Orbit decomposition of
permutation modules and the distinction from p-permutation summands are
compared with Lassueur's survey in Claim 107's evidence. The present
integer test uses Krull–Schmidt and does not require Maschke's theorem.

The structural-matrix facts in Lemma 3.1 are classical. Mustafa Akkurt,
George Phillip Barker and Marcel Wild, *Structural matrix algebras and
their lattices of invariant subspaces*, Linear Algebra and its Applications
394 (2005), 25–38, [DOI](https://doi.org/10.1016/j.laa.2004.05.009),
§3, Theorems 1–4, give the common-basis property for distributive lattices,
the invariant-lattice description of structural matrix algebras, and
their reflexivity. The original author-uploaded text was inspected at
[ResearchGate](https://www.researchgate.net/publication/222141061_Structural_matrix_algebras_and_their_lattices_of_invariant_subspaces),
including printed pp. 30–32. The publisher's direct page was unavailable;
the local catalog had no copy. The elementary special-case proof needed
here is included in §3, and no new structural-matrix theorem is claimed.

Lemma 4.1 uses standard injective envelopes in representations of a finite
poset; its proof supplies the complete descent argument, including the
finite-field issue and conjugacy of embeddings into one injective. No exact
prior version of this application was established, and no novelty claim is
made. No manuscript has been edited.

## Canonical implications

- Add the exact criterion for local systems with invariant one-dimensional
  common-upper outputs. The monodromy and dimensions are unrestricted;
  finiteness and permutation type are tests, not input assumptions.
- The unobserved directions in this class are controlled by an intrinsic
  distributive lattice on coinvariants and injective-envelope descent.
  Requiring the original unobserved-kernel sequence to split is false.
- Retain the mixed-transport theorem and its spanning hypothesis for its
  broader placement of rank-one maps. The new result does not settle
  unobserved directions for arbitrary mixed diagrams or intermediate ranks.
- Keep the full categorical-characterization goal active and unresolved.
