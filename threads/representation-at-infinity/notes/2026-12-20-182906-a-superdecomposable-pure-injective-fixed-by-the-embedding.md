# A superdecomposable pure-injective fixed by the embedding

Date: 2026-12-20T18:29:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A,F satisfy the [splitting theorem](2026-12-20-181113-a-splitting-criterion-for-tests-on-iterated-embeddings.md) with
positive multiplicity matrix. Thus A is split basic with at least
two vertices, has one simple projective, and F:mod A→mod A is exact,
fully faithful and k-linear. Extend F by tensor to all left modules.
Let h be its unique limiting profile. For a coherent test H, use H
on all modules by the same finite presentation, equivalently by
filtered colimits.

**Theorem.** There is a canonical isomorphism class of nonzero
pure-injective A-modules I with the following properties.

* F I≃I. Every nonzero direct summand of I is isomorphic to I, and
  I≃I⊕I. In particular it is superdecomposable, meaning it has no
  indecomposable direct summand.
* H(I)=0 if and only if h[H]=0. Evaluation on I is a faithful exact
  functor on D_h. Every nonzero A-module on which the zero-size
  tests vanish has the same vanishing tests.
* End_A(I) is simple von Neumann regular with center k. The module I
  is injective in the abelian category of modules with arbitrarily
  deep predecessors under F. If F also preserves first extensions
  bijectively on all modules, then Ext¹_A(X,I)=0 for **every** such
  X, in particular for X=I.

The last hypothesis holds for the auxiliary directed algebra in
the Gorenstein symmetry construction by the [predecessor theorem](../../gorenstein-symmetry-counterexample/notes/2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md),
claim 278 there, proved/agent. Compare the large first extensions
between [simple path modules](../../gorenstein-symmetry-counterexample/notes/2026-12-16-131001-infinite-bricks-on-a-full-measure-set-of-backwards-itineraries.md)
of that same predecessor algebra, claim 279 there, proved/agent.
The classical construction by an injective hull of a ring with no
nonzero uniform ideals occurs for the free algebra in
[Prest, Pure-injective modules](https://eprints.maths.manchester.ac.uk/1148/1/pimod.pdf),
§6, printed p. 11, local derivative prest-pure-injective-decomposition
lines 159–177. Here the challenge is to relate an injective hull over
a scalar subalgebra to the original finite algebra and its limiting
tests.

## 1. Two subalgebras of the completion

Let C=F A be the bimodule and

    E = colim_m End_{right A}(C^{⊗m}),      D=⋃_m D_m

where the transitions on E are tensoring on the right with C and
D_m consists of the scalar path matrices at stage m. Each C^{⊗m}
is a finite projective generator on the right, since all labels
occur. As in §1 of the predecessor theorem, A→E is a ring
epimorphism whose restriction image is the intersection of the
images of the Fᵐ. Indeed restriction at each stage is Fᵐ up to
Morita equivalence. The fully faithful adjunction extends from
finite to all modules since the tensor functors commute with
filtered colimits. Thus actions, when they exist, are unique and
automatically compatible. Full faithfulness also shows F acts by
an equivalence on the intersection.

Put M=𝓜_k, the rank completion of D with the Perron weights.
The construction of the [completion functor](2026-12-20-181625-rank-completion-and-a-constraint-on-morphisms-before-completion.md)
gives E→M extending D. Write R for its image. It is the simple
quotient E/rad E. Indeed an element whose expansion has nonzero
semisimple reduction at some stage generates the unit: extract
a corner entry invertible in the local algebra e_i A e_i, then
a matrix unit, whose expansion has a copy at every label.
The elements with zero reduction at every future stage form
a nilpotent ideal by multiplication at a common stage. They map
to zero and the map is unital. These arguments allow noninjective
transitions.

For every a∈R there exist idempotents p_m∈D with

    p_m a∈D,                    rank(1−p_m)→0.                        (1)

Indeed expand a representative to stage m. Outside the columns
which have missed the simple projective since the representing
stage, the entries are scalar. The remaining columns have their
images in a scalar space of width O(θᵐ) by the coefficient-vector
argument in §2 of the splitting theorem, with θ<λ. Project away
that space on the left. This proves (1), and in particular D
is an essential left D-submodule of R. For a≠0 some p_m a is
nonzero by the rank bound.

## 2. Changing the ring of injectivity

View M as a left E-module. For **any** left E-module X,

    Hom_D(X,M)=Hom_E(X,M).                                            (2)

For a D-linear map f and e∈E with image a∈R, apply the proof
of (1) to a representative of e. The remaining columns of the
actual matrix at stage m are killed by the projection, so
p_m e∈D already in E, even when E→R has nonzero kernel.
It follows that p_m(f(ex)−a f(x))=0 for all m. A vector in the
left regular module M killed by all p_m has rank zero. This
proves (2).

The left D-module M is injective. Indeed D is regular, so all
its right modules are flat (reduce any finite matrix at one
stage). Thus M⊗_D− is exact, and the regular left M-module is
injective by self-injectivity of the continuous factor, as in
§4 of the predecessor theorem. Use adjunction. Now (2) shows
that M is E-injective as well.

Take inside M an injective hull I of the left regular D-module,
using its given embedding. Such a hull embeds over D by injectivity
of M and essentiality, and the embedding splits. By (2) the
projection is E-linear, hence fixes the E-span R of 1. As D is
essential in I, the inclusion R⊂I is essential over E. Thus

    I ≃ injective hull of E/rad E over E.                              (3)

This proves canonicity. Restricting an injective E-module to A
gives a pure-injective. Indeed tensoring a pure exact sequence
of A-modules with E preserves exactness, so the extension property
follows by adjunction. Moreover End_A(I)=End_E(I)=End_D(I) by
full faithfulness and (2). The same holds for morphisms between
finite powers and summands.

Evaluation on M annihilates every h-null test by applying
Hom_M(M,−) on right projectives to the completion functor.
Evaluation on I therefore does too. Every evaluation on a module
is exact on coherent tests, by filtered colimits from finite
modules. The kernel of any nonzero such functor on D_h is zero
by Serre simplicity, proving the assertion on tests.

## 3. The size of an essential left ideal

We prove that the injective hull of D embeds over D in the
injective hull of every nonzero D e for e an idempotent of D.
Ranks in this section refer to the Perron weights. First, D
contains essential left ideals generated by countably many
pairwise orthogonal idempotents with total rank as small as
desired.

Take a summable sequence of positive bounds and work at stages
m increasing to infinity. At stage m arrange that the previous
sum p of chosen idempotents belongs to D_m. Far enough along
the system there is an idempotent z commuting with D_m such that

    D_m → D,   x ↦ x z

is injective and rank z is below the current bound. In the
multiplicity decomposition select one copy of each old block
in a late block. Positivity gives all the copies and the rank
of one primitive unit tends to zero. Adjoin q=(1−p)z to the
family. Then z belongs to D(p+q). For any nonzero x∈D_m,
xz=zx is nonzero, belongs to D x and also to the generated
ideal. As the stages are cofinal this proves essentiality.

Choose the total bound less than rank e. Embed the orthogonal
sum of these left ideals into D e, one summand at a time in
successive direct complements. At every finite step strict
rank inequality permits the next embedding as a summand, by
positivity of the difference of the late multiplicity vectors
under Perron convergence, as in the splitting theorem. The
union embeds. Extending this embedding to I with target the
injective hull of D e gives a monomorphism by essentiality.

Every nonzero summand N of I meets D in a left ideal containing
some D e≠0 by regularity. As N is injective we have just proved
that it contains a copy of I. Hence N≃I. To recall the argument
for the last step, write I=N⊕X and take a monomorphism f:I→N.
The sum of the fⁱX for i≥0 inside I is direct. Its tail for i≥1
has an injective hull H inside N, so N=H⊕Y. Then H⊕X is a hull
of the full sum, isomorphic to H by the shift f. Thus I≃N.
There is a nontrivial splitting of I since D has nontrivial
complementary summands and their injective hulls split off.
The equality of endomorphism rings transfers the conclusions to A.

## 4. Endomorphisms, the fixed point and extensions

The regular left D-module is nonsingular: a nonzero element
has a proper direct summand as left annihilator by regularity.
Its injective hull is nonsingular too. Indeed elements with
essential annihilator form a submodule, by taking intersections
and inverse images under right multiplication, so that submodule
must vanish by essentiality of D. A map I→I killing an essential
submodule is zero since its image would be singular. For any
endomorphism take the injective hull of its kernel inside I.
It kills that hull, so the kernel splits. The image is then
injective and splits too, proving regularity of End_D(I). Every
nonzero such image is isomorphic to I, so every nonzero
endomorphism generates the identity as a two-sided ideal.

For a central endomorphism f let x=f(1). The left ideal of
d∈D with d x∈D is nonzero by essentiality (or x=0). It is
two-sided: extend right multiplication by c∈D to I and use
centrality to get d c x=(d x)c for d in the ideal. Since D
is simple by positivity, x∈D and x is central. The center of D
is k by the same positivity, as scalars on the different blocks
must agree when viewed in a later full matrix block. Subtract
that scalar from f and use essentiality. This proves the
endomorphism assertions.

Under any equivalence of E-Mod with itself, the image P of
the regular module is a finite
projective generator, and the intersection of kernels of all
maps P→simple modules is (rad E)P, by splitting off from a finite
free module. Thus the image of R is P/(rad E)P, a nonzero
summand of a finite sum of R. Taking injective hulls shows
that the image of I is
a nonzero summand of a finite sum of I, hence isomorphic to I.
Apply this to the equivalence induced by F.

Finally if F induces isomorphisms on first extensions, the image
of each power is extension-closed, hence so is the intersection.
Any A-extension there by I therefore splits by E-injectivity
and full faithfulness.

## Canonical implications

At these points an actual infinite module realizes exactly the
same null category as the profile. In the Gorenstein symmetry
example it is rigid, fixed under the embedding and has no
indecomposable summand. No assertion of indecomposability or
rigidity for general modules realizing the same vanishing
tests is needed.
