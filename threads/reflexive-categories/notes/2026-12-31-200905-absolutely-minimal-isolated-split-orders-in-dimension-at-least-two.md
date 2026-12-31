Date: 2026-12-31T20:09:05+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent. No independent audit or owner check. Symbolic
counterexamples, with no computation or novelty claim.

# Infinitely many minimal isolated split orders in every dimension at least two

Use finite right modules and duality into the regular algebra for ref.
Let R be any complete regular local ring of dimension d≥2 with maximal
ideal m, residue field k and fraction field K. Call an R-free order Λ
an isolated singularity as in the
[surface-order note](2026-09-24-083012-isolated-order-singularities-and-nonunique-minima.md)
if gl.dim Λ_p=dim R_p for p≠m and equality fails at m.

**Theorem.** A single R-linear reflexive-equivalence class contains
infinitely many pairwise non-Morita-equivalent local R-free orders with
center R, split central simple generic fibers, and isolated singularities.
All of these are minimal even in the unrestricted compatible order.
In particular imposing isolated singularities does not restore leastness
in any dimension d≥2.

We use a common order Γ whose projectives are indexed by a cube. Source
reflections of a bipartite orientation of the cube give projective
presentations over Γ. The cokernels are local progenerators away from m.
At m the cube symmetries force their endomorphism rings and certain
mutual Hom modules to be free over R. Those Hom modules witness singularity.

## 1. Dimension tests used below

We record the elementary arguments to handle the noncomplete local
rings that occur at nonmaximal primes.

Let T be regular local of dimension h, with maximal ideal n, and Λ
nonzero and finite free over T. If gl.dim Λ=h, every finite T-free right
Λ-module W is projective. Indeed if its projective dimension is t>0
then Ext^t_Λ(W,Λ)≠0, since vanishing splits the last differential in a
finite resolution by finite projectives. Successively kill a regular
system of parameters on W. At each step the short exact multiplication
sequence raises the projective dimension by exactly one, by the long
Ext sequence and Nakayama on the nonzero top Ext into Λ. Freeness makes
the parameters a regular sequence on W. This contradicts gl.dim Λ=h.
Conversely gl.dim Λ≥h by restricting a projective resolution of a
simple Λ-module to T.

We will also use the following sufficient condition for gl.dim Λ=h.
Suppose Λ/J is semisimple, with J the Jacobson radical, and has left
projective dimension at most h. In our uses J contains nΛ and is
nilpotent modulo nΛ. After completion of T the same assertions hold
for the completed algebra and ideal by flatness, and the completed
algebra is semiperfect. Every finite right module over the completed
algebra has a minimal projective resolution. Tensoring with the
semisimple quotient kills the differentials and the Tor groups above h
vanish. Thus its projective dimension is at most h. This descends for
every finite right Λ-module by faithful flatness, using finite terms of
a projective resolution and the base change of Ext against finite
modules to split the h-th syzygy presentation. Finally cyclic quotients
by all right ideals are finite, so the bound applies to right global
dimension by dimension shifting and Baer's criterion. In our uses the
opposite-side proof is identical.

## 2. The cube order

If d≥3, take n=d for d even and n=d+1 for d odd. Choose regular
parameters x₁,…,x_d, adding x_{d+1}=Σ x_i (sum over i≤d) in the
second case. Any d of these form a system of regular parameters.
If d=2, take n=4 and use x₁,x₂,x₁+x₂,x₁+x₂² for regular parameters
x₁,x₂. These four prime elements are pairwise nonassociate, as one
sees by reducing modulo each in turn. Thus n is always even and at
least four. Put

    Γ = ⊗_{i=1}^n H_{x_i},       H_x = [ R   R ]
                                        [ xR  R ],

with tensor products over R. Label the rows by a∈{0,1}^n and write
P_a=e_aΓ for the right projectives. The entry in row a and column b
is the principal ideal

    (∏_{i:a_i=1,b_i=0} x_i) R.

Thus Γ is free over R with generic algebra M_{2^n}(K). The canonical
map p_{a,b}:P_a→P_b is left multiplication by the displayed generator
for row b and column a, times the corresponding matrix unit. It is a
basis of the rank-one R-module of such maps. Composition satisfies

    p_{b,c} p_{a,b} = (∏_{i:a_i=c_i≠b_i} x_i) p_{a,c}.        (1)

Modulo m a product is zero as soon as any coordinate changes twice.
Thus the off-diagonal maps generate a nilpotent ideal modulo m, and
the semisimple quotient is k^{2^n} with the stated row labels.

Fix p≠m. Let T=R_p have dimension h and put J={i:x_i∈p}, the set
of active coordinates. At most d−1 are active and these parameters
extend to a regular system on T. Indeed for d≥3 they are part of such
a system on R and their quotient remains regular after localization.
For d=2 at most one of the four primes can be active, and it generates
the maximal ideal of the corresponding DVR. The other
factors H_{x_i} become matrix rings. Hence Γ_p is Morita equivalent
to the tensor product of the active factors over T. The isomorphism
types of the localized rows correspond to projections on J, with each
row still indecomposable. On an edge of the cube the canonical map
is an isomorphism if its coordinate is inactive, by (1). It induces
zero on the tops if its coordinate is active.

Here gl.dim Γ_p=h. Indeed the two rows P₀=(T,T) and P₁=(x_i T,T)
of each active factor give inclusions P₁→P₀ and P₀→P₁ by ordinary
inclusion and multiplication by x_i respectively. Their cokernels
are copies of T/(x_i) supported at one or the other vertex. Tensor
these two-term resolutions over T, choosing one for each active
parameter. Exactness off degree zero follows by Tor independence since
the active parameters are a regular sequence. Tensor also with the
Koszul resolution for the remaining parameters of T. The resulting
complexes resolve the simples of the active tensor order by projectives
in length h. These are all the simples by the nilpotence argument
after (1). Transposing and interchanging the labels identifies each
factor with its opposite, so the same holds for left simples. Section 1
applies, also for the empty active set.

## 3. Representations of the oriented cube

Use addition modulo two on the cube, with edges joining vertices that
differ in one coordinate. Initially orient the edges from the even
vertices (sources) to the odd ones (sinks). For each odd vertex b take
the representation V₀(b) over R with R at b and zero elsewhere. Define
V_{j+1}(b) by reflecting at every source of V_j(b), reversing all arrows.
Explicitly, if the current representations have spaces F_v at sources,
G_u at sinks and arrows A_{v,u}:F_v→G_u, keep the G_u as new source
spaces and put

    coker(F_v → ⊕_{u∼v} G_u),       z ↦ (A_{v,u}z)_u,        (2)

at the new sink v. Use the maps from the summands to this quotient as
new arrows.

Every space is finite free, every individual arrow is split injective,
and the direct sum of any two distinct incoming arrows at the same sink
is split injective. These properties hold initially. In (2) the map
out of F_v splits using any one neighbor. For any chosen two neighbors
one can use a third to split that map. Subtracting the projection onto
the image of F_v along this splitting fixes the chosen two summands.
Projection to them now gives a left inverse from the cokernel. This
proves all the properties by induction. The construction commutes with
base change to any field over R.

For a sink u at stage j write r_j(u) for its rank, suppressing b.
Sources at this stage have ranks r_{j−1}(v), with r_{−1}=0. We have

    r_{j+1}(v) = Σ_{u∼v} r_j(u) − r_{j−1}(v).

An individual arrow gives r_j(u)≥r_{j−1}(v), whence

    r_{j+1}(v) − r_j(u) ≥ (n−2)r_{j−1}(v)      for every u∼v.

In particular positivity spreads along paths from b. At stage j≥n
all sinks have positive rank, since the cube has diameter n and paths
can be lengthened by two. Fix any even t≥n+2. At stage t all spaces
are nonzero and every edge v→u has rank G_u strictly larger than rank F_v.
If s_j denotes the sum of all sink ranks, then

    s_{−1}=0,   s₀=1,   s_{j+1}=n s_j−s_{j−1}.

In particular m_t=s_t−s_{t−1} is positive, strictly increasing in t,
and independent of b.

We will use the following facts over k for the representations at
the same stage t. They have endomorphism ring k, no nonzero Hom
between distinct seeds b,c, and zero mutual Ext¹, including self Ext¹.
At stage zero this holds since the sink simples are projective.
Reflection is an exact equivalence between the full subcategory
where each joint source map in (2) is injective and the corresponding
subcategory after reversal where each joint incoming map at a sink
is onto. Its inverse takes the kernels of these incoming maps with
their component projections. The kernel and cokernel sequences show
exactness on short exact sequences in the indicated subcategories,
and both subcategories are extension-closed. Consequently Hom and
Yoneda Ext¹ are preserved at every step for our representations.

In particular, given two such representations X,Y over k, every
collection of edge maps B_{v,u}:F_v^X→G_u^Y can be written

    B_{v,u} = g_u A^X_{v,u} + A^Y_{v,u} f_v                 (3)

for maps f_v:F_v^X→F_v^Y and g_u:G_u^X→G_u^Y. Indeed put B into
the off-diagonal blocks of an extension of X by Y and split it,
absorbing a minus sign into f.

## 4. Modules that generate off the closed point

At our fixed even stage t, form for each b the two-term complex X_b

    ⊕_{v even} P_v⊗_R F_v  ─D_b→  ⊕_{u odd} P_u⊗_R G_u

in degrees −1 and 0, with blocks p_{v,u}⊗A_{v,u} on edges and zero
elsewhere. Write M_b=coker D_b.

At each p≠m the map D_b is split injective and (M_b)_p is a
progenerator. To see this, work on tops over Γ_p. Within each fixed
projection to the active coordinates J, identify the isomorphic simple
tops. On multiplicity spaces over the residue field of R_p the map
then sends a tuple (z_v)_v to

    (Σ_{v∼u} λ_{vu} A_{v,u} z_v)_u

where λ_{vu} is zero for the active edges and nonzero on all the
inactive ones. Here and below we use the spaces and arrows after
residue-field base change. If this tuple of sums vanishes, the
definition (2) at the final reflection shows that for each u the
tuple (λ_{vu}z_v)_{v∼u} is the image of a single vector at the
previous source u under its joint map to the F_v.

If there is an active coordinate, one component is zero at each u,
so the previous vector is zero by injectivity of an individual arrow.
Since some coordinate is inactive, every z_v vanishes. If there is
no active coordinate, each z_v belongs to the image of every previous
incoming arrow at v. Already two such images have zero intersection,
again giving z_v=0.

This proves injectivity on tops. In every label the cokernel on tops
is nonzero by pairing even and odd vertices along one fixed inactive
coordinate and using the strict rank inequality of §3. A left inverse
on tops lifts to a map between projectives, and its composite with
D_b is invertible by Nakayama and the Hopfian property of finite
modules over a noetherian ring. Thus D_b splits locally. The projective
cokernel generates because its top contains every simple type.

Generic injectivity and R-freeness of the source now give injectivity
over R. In particular X_b is a projective resolution of M_b. Generically
M_b is a sum of m_t copies of the unique simple for Γ_K. The module
M_b is R-free off m and has depth at least d−1 at m by its resolution.
In dimension two the latter bound alone does not give R-reflexivity.
We will only pass to R-reflexive hulls after treating the Hom modules.

## 5. Freeness of the Hom modules

For X=X_b and Y=X_c at the same t, consider the three-term complex
Hom^•_Γ(X,Y) of finite free R-modules, in degrees −1,0,1. Its degree-zero
cohomology is Hom_Γ(M_b,M_c) by the projective resolutions. We show
that after reduction modulo m its cohomology in both outer degrees
vanishes. The complex then splits over R as contractible pairs and a
finite free module in degree zero. Explicitly, surjectivity on the
right lifts by Nakayama and splits. The remaining left map is injective
modulo m, so a maximal minor is a unit and gives a splitting there too.

After reduction we work on sums of the reduced rows, using (1) over k,
and suppress bars. For any even vertex h, translation τ_h sends P_a
to P_{a+h} and p_{a,b} to p_{a+h,b+h}. This respects composition by
(1). It carries Y to the same construction with seed c+h, up to the
natural identifications in (2). There is a natural transformation
τ_h→Id with components p_{w+h,w}. For each p_{a,b} the two composites
are zero if a changed coordinate also occurs in h, and otherwise are
the same canonical map. In particular this gives a chain map τ_hY→Y.

Take one degree-one block P_v⊗F_v^X→P_u⊗G_u^Y. It is a canonical
map times a linear map. Choose a coordinate i where v and u differ
and set h=u+v+e_i, where e_i is the i-th unit vector. This h is even,
and the block factors through the edge v→u+h followed by the component
p_{u+h,u}, with no repeated change of coordinate. As a degree-one map
X→τ_hY the first factor is a boundary by (3) applied to that edge and
zero on all others. Indeed the f_v and g_u there are diagonal blocks
of degree-zero maps, up to the differential sign. Postcomposing with
the chain map τ_hY→Y preserves boundaries. This proves vanishing in
degree one for all pairs.

For degree minus one let σ translate by the all-ones vector. As n is
even, σX is again among the complexes just considered. On reduced
rows there is a perfect pairing

    Hom(U,V) × Hom(V,σU) → k,       (f,g) ↦ tr_U(gf).

For U=P_a the trace is the coefficient of p_{a,σa}, extended by
summing diagonal coefficients on sums of rows. Perfection holds
since the canonical map from a to b followed by that from b to σa
changes every coordinate exactly once. The same computation gives

    tr_U(gf) = tr_V(σ(f)g)

on rows, hence also on sums by matrix multiplication.
A degree-minus-one cycle z:X⁰→Y^{−1} satisfies zD_X=0=D_Y z.
It pairs to zero with all maps of the form

    gD_Y + σ(D_X)f : Y^{−1} → σX⁰

by the displayed trace identity. These are all such maps by degree-one
vanishing for Y and σX. Thus z=0, completing the proof that every
Hom_Γ(M_b,M_c) in this family at stage t is free over R.

## 6. Local endomorphism rings and singularity

Every map M_b→M_c lifts to a chain map. Its two component maps on tops
at m give a morphism of the corresponding representations over k.
Indeed, reduce the chain map equation modulo m and take the blocks
on edges. Only the diagonal top maps can contribute there, since
nonzero products in (1) add the numbers of changed coordinates.
Nullhomotopies induce zero on tops because D_b and D_c are radical
maps. Thus taking these components respects identities and composition
on module maps.

For distinct b,c the top maps are zero by §3, so the modules are not
isomorphic. For b=c the top maps are scalar. A nonzero scalar gives
an isomorphism on the top of M_b, which is the top of X_b⁰, hence an
automorphism by Nakayama and finiteness. The kernel of the resulting
scalar map to k consists of all nonunits. Therefore

    L_b = End_Γ(M_b)

is local. It is R-free by §5, with generic algebra M_{m_t}(K). Its
center is R since R is integrally closed and L_b is finite over R.
For p≠m, §4 gives a Morita equivalence with Γ_p, proving nonsingularity
there by §2.

Choose a distinct odd seed c at the same t. The right L_b-module

    N = Hom_Γ(M_b,M_c)

is R-free of rank m_t², the same as L_b. If it were projective, it
would be free of rank one over the local ring L_b. A generator
f:M_b→M_c would therefore induce an isomorphism by postcomposition

    Hom_Γ(M_b,M_b) → Hom_Γ(M_b,M_c).

Off m, the source module M_b is a progenerator, so f is an isomorphism
there. Its generic inverse belongs to Hom_Γ(M_c,M_b) at every
height-one prime, hence belongs to this module globally by its
R-freeness from §5 and the normal-domain intersection criterion.
The composites are identities since the endomorphism modules are
R-torsionfree. This contradicts the distinction of the seeds.
Section 1 applied to N gives singularity at m.

## 7. The common reflexive class and absolute minimality

Write U for the R-double dual of M_b with its induced Γ-action.
It is R-reflexive and agrees with M_b off m. Use the common algebra

    Δ = End_Γ(Γ⊕U).

It is R-reflexive. Indeed Hom into an R-reflexive finite module is
R-reflexive here by taking a finite Γ-presentation of the source and
using closure under kernels over the normal domain. Double duality
induces an algebra map L_b→End_Γ(U) which is an isomorphism at every
height-one prime, hence globally since both sides are R-reflexive
by §5 and this kernel argument. The corners on Γ and U are full at
every height-one prime by §4. The
[height-one theorem](2026-09-24-081502-free-orders-height-one-corners-and-minima.md)
applies even though we have only claimed R-reflexivity for Δ, and gives

    ref Γ ≃_R ref Δ ≃_R ref L_b.

Each L_b has just one indecomposable projective type, hence no
proper nonzero compatible representative below it. This remains true
in the larger class allowing non-isolated representatives. A Morita
equivalence of two such local rings would identify the endomorphism
rings of their indecomposable projective generators and thus the
rings themselves. An abstract isomorphism preserves the ranks over
the centers, whereas these ranks m_t² grow strictly as t ranges over
the even integers ≥n+2. This proves the theorem.
