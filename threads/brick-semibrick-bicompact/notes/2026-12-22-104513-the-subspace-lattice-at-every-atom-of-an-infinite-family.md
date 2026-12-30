# The subspace lattice at every atom of an infinite family

Date: 2026-12-22T10:45:13+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Continue with A finite-dimensional E-finite over k,
I=[u,s] a maximal wide interval avoiding functorially
finite torsion classes, 𝒝=B_s(t) for t∈I and L its
center field. Use the [atom conventions](2026-12-22-104039-monoform-objects-at-a-tilted-heart-and-right-fractions-of-countable-algebras.md)
and put κ=|k|^ℵ₀.

The [construction by a triangular algebra](2026-12-22-104204-maximum-semibricks-in-one-atom-with-one-common-pure-submodule.md)
gave an atom with prescribed residue and additional
coherent vanishing tests. We now fix **any atom of 𝒝**
in advance. Even the atom represented by a given simple
will do. We show its full set of representatives admits
a subspace description on a large interval, and deduce
the same maximum semibricks in that particular atom.

## Statement

Let E be the injective envelope of the atom in 𝒝,
V its largest monoform subobject and D=End(V) its residue
division ring. In particular V is an ordinary A-brick.

1. Every indecomposable injective in 𝒝 has k-dimension κ,
   including those coming from no atom. For the chosen
   atom, dim_D V=κ.
2. There is a D-stable subobject 0≠X⊆V with dim_D X=ℵ₀.
   Take **any** D-stable subobject 0≠X⊆V with dim_D X<κ.
   Then End_A(X)=D. For every simple T of 𝒝 write
   D_T=End_A(T). For T outside the given atom we have
   a natural isomorphism of D–D_T bimodules

       Hom_A(T,V/X) ≅ PExt¹_A(T,X)                              (1)

   with left and right dimensions both κ. A T representing
   the atom itself has zero Hom into V/X. Thus the socle
   of V/X in 𝒝 has every other simple type with multiplicity κ.
3. The subobjects between X and the preimage of this socle
   are indexed by tuples of right D_T-subspaces P_T of
   (1). Write Y(P) for the corresponding module. With the
   fixed identification of D,

       Hom_A(Y(P),Y(Q)) = {d∈D | d P_T ⊆ Q_T for all T}.         (2)

   Every nonzero subobject of V is monoform, and the
   subobjects in 3 represent the prescribed atom. When
   X is critical at a positive step, so is every Y(P).
   One can take X of countable D-dimension critical there
   whenever the atom occurs at a positive step.
4. In this **one prescribed atom** there are semibricks
   of |k|^μ ordinary modules of dimension μ with endomorphism
   ring D for every

       max(ℵ₀,dimₖ D) ≤ μ ≤ κ.

   They are all pure submodules of the single brick V,
   may all contain the same X, and one may take their
   quotients by X isomorphic sums of copies of **any one**
   simple T outside the atom with D_T=L. Endomorphisms of
   monoform representatives of this atom run through
   exactly the unital L-subalgebras of D up to isomorphism.

The subobjects, quotients, extension spaces and the
Hom description transport under the
[equivalences along I](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md).
These equivalences can change the underlying ordinary
modules. For the choices in 4 the stated dimensions and
purity hold at every t∈I. Taking shifts also gives the
same atom relations, Gabriel steps and Hom description
in the corresponding large hearts.

## Extensions counted over a division ring

We first record a version of the
[extension calculation](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md)
that permits uncountable k-dimension. Let 0≠N∈𝒝 have an
action of a division k-algebra Δ by A-endomorphisms.
Suppose |Δ|≤max(ℵ₀,|k|) and dim_Δ N<κ. Then for every
simple T of 𝒝,

    dim_Δ Ext¹_𝒝(T,N) = κ.                                     (3)

In particular dim_Δ N must be infinite. The group equals
PExt¹_A(T,N) by the category theorem. Indeed take a
finite-submodule exhaustion U_i of T with U_i nonzero
and T/U_i∈Gen t, so the successive quotients can be
taken in t. The spaces Z_i=Hom_A(U_i,N) descend under
monic restriction, with dimensions over Δ bounded by
finite multiples of dim_Δ N. They cannot stabilize.
Otherwise all maps from a late U_i would extend to T.
Choose a simple subquotient K of N in 𝒝 and a subobject
N′ giving that quotient. Any map U_i→K lifts to N′ by
purity. Its extension into N has image in N′ since
T/U_i∈Gen t and N/N′∈t^⊥. Thus all maps U_i→K extend
to T at every late step. This is impossible for K≠T
up to isomorphism by the common finite submodules and
orthogonality, and for K=T by the
[nonzero pure self-extension](2026-12-22-034456-free-bimodules-in-pure-extension-spaces-between-infinite-bricks.md)
and the telescope below.

The infinitely many strict drops prove first that
dim_Δ N cannot be finite. Pass to a subsequence with
strict drops and take v_i∈Z_i outside Z_{i+1}.
The [telescope](2026-12-22-004054-the-quiver-of-pure-extensions-of-an-infinite-semibrick.md)
expresses the extension space as the cokernel on ∏ Z_i
of (z_i)↦(z_i−z_{i+1}). Map Δ^ℕ into this cokernel
by (c_i)↦[(c_i v_i)]. On the kernel a choice of z₁
determines the entire solution and the c_i by strict
drops. The kernel thus has Δ-dimension at most that of
Z₁, strictly below κ. Since Δ^ℕ has left Δ-dimension κ
by the [coordinate count](2026-12-22-104204-maximum-semibricks-in-one-atom-with-one-common-pure-submodule.md), and ∏ Z_i
has cardinal at most κ, (3) follows.

Every nonzero injective in 𝒝 consequently has dimension
at least κ by taking Δ=k, and the
[uniform size bound](2026-12-22-104204-maximum-semibricks-in-one-atom-with-one-common-pure-submodule.md) proves the
assertion on indecomposable injectives.

## The largest monoform object

For any nonzero subobject H of V one has

    Hom_A(H,V)=D

by restriction. Indeed every such map extends to E,
where the radical kills V. Every nonzero residue acts
invertibly on V. For D-stable X this proves End_A(X)=D.
One can start with a nonzero finitely generated subobject
of V and take the sum X of its D-translates. This is a
subobject in 𝒝. Such a starting subobject has at most
countable k-dimension and the sum is computed in ordinary
modules. Thus dim_D X≤ℵ₀. Since |D|≤max(ℵ₀,|k|) by the
[residue bound](2026-12-22-104039-monoform-objects-at-a-tilted-heart-and-right-fractions-of-countable-algebras.md), (3) excludes finite
D-dimension. If the atom occurs at step α, take the
starting object inside a critical representative embedded
in V. It is still critical, and so is the sum of the
translates, by the common-intersection argument in
[the construction of M](2026-12-22-104204-maximum-semibricks-in-one-atom-with-one-common-pure-submodule.md).

Fix any X as in 2. For T outside the atom, Hom(T,E)=0
by uniformity. We show Ext¹_𝒝(T,V)=0. If there were a
nonsplit extension of T by V, the inclusion of V would
be essential since T is simple. Embed its middle term
Y in E over V. Every element of rad End(E) annihilates V,
hence its restriction to Y factors through T and must
be zero. By the definition of V this forces Y⊆V, a
contradiction. Applying Hom(T,−) to the sequence for
X⊆V gives (1). Its left dimension follows from (3) and
its right dimension follows since D_T has at most
countable k-dimension. For a simple T representing the
atom, V contains T and X contains that same T by
uniformity. Monoformness rules out this common simple
in V/X. There are κ choices outside the atom with
D_T=L by [simple realization](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md).
For the X of countable D-dimension the multiplicity in
(1) yields dim_D V≥κ. In detail the T-isotypic part
for D_T=L is Hom(T,V/X)⊗_L T with D acting on the
first factor. The upper bound follows from the uniform
size bound.

The subobjects of a semisimple object are classified by
the right subspaces on Hom from its simple types. This
gives 3, using (1) to identify the action of D on them.
All maps in (2) are restrictions of elements of D by
the formula for Hom(H,V). The D-action preserves X, so
containment can be tested modulo X. This proves (2).
For criticality at a positive step the quotients by X
are killed by step one, while any nonzero subobject
meets X.

## The semibricks and transport

Choose X by the countable construction, and take any
one simple T as in 4. Fix the other components of P
at zero. Now (2) gives exactly the subspace formula
on a D-space of dimension κ. The
[graph construction and subalgebra calculation](2026-12-22-104204-maximum-semibricks-in-one-atom-with-one-common-pure-submodule.md)
give 4. The sequences are pure because they are exact
in 𝒝. Necessity for endomorphism algebras again follows
by embedding every representative in V. At a different
pair the equivalence preserves finite generation and
the sum of D-translates. The same countable upper and
infinite lower bounds hold for that X over D. Simple
types have countably infinite k-dimension everywhere,
so all dimensions asserted in 4 are unchanged. This
proves the transport assertions.
