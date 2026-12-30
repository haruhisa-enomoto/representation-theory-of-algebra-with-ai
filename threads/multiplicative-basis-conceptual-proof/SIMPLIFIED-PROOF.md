Date: 2026-09-19T20:11:31+09:00
Updated: 2026-09-20T09:22:40+09:00
Agent: Codex (GPT-6)
Status: proved/agent; see the [September 19 audit](notes/2026-09-19-210800-correctness-audit-of-the-simplified-proof.md) and the [September 20 replacement audit](notes/2026-09-20-094329-correctness-audit-of-elementary-replacements.md) for their checked scopes and limitations (not isolated reviews or owner verification).

# A coherent proof of the multiplicative-basis theorem

Let k be an algebraically closed field. We prove that every
finite-dimensional representation-finite k-algebra has a normed
multiplicative basis. Outside characteristic two, we also identify a basic
algebra with the linearization of its ray category.

The starting material is finite-dimensional representation theory:
Krull–Schmidt decompositions, almost split sequences, projective
presentations, and elementary homological algebra. Radical induction
proves the graded-mesh statement, and socles and injective presentations
reconstruct its module category. Scalar normalization then uses one
universal walk cover and explicit equations on its objects.

The proof outside characteristic two ends in Section 3.4. It uses the
periodic calculations explained in Sections 11.1–11.3, followed by
corrections of arrow representatives inside the original module category.
It does not need the positive-deformation or coefficient-lifting theory
developed later. Section 3.5 proves the integral weight statement in all
characteristics; Sections 4–10 supply the characteristic-two extension.
The matrix enlargement in Section 10.4 applies in every characteristic.

The substantial calculation inputs are the periodic meshes and the local
ray restrictions in Section 7. Section 11 states their precise scope and
the optional exact exceptional certificate. It also links the proof
records and identifies the scope of the author-side checks. The
[alternative route through rigid quotients](notes/2026-09-19-213834-rigid-quotients-remove-realization-away-from-two.md)
remains available when one wants to avoid initial realization; the
main argument uses the elementary reconstruction shared by both branches.

## 1. Statement and conventions

A **normed multiplicative basis** of A is a basis containing a complete
set of primitive orthogonal idempotents, with every product of two basis
elements either zero or another basis element, and with every ordinary
radical power spanned by a subset of the basis.

For a basic algebra choose primitive idempotents e_x and write
`A(x,y)=e_x A e_y`. We use right modules and compose paths from left to
right. Thus the projective category has the opposite composition convention:
a vector in A(x,y) gives a map `e_y A → e_x A`.

Put `R_x=e_x A e_x`. For a nonzero f in A(x,y), define

```text
U(f)=R_x f R_y,
rad U(f)=(rad R_x)fR_y + R_x f(rad R_y).
```

In the present finite-type setting, the nonzero vectors in
`U(f)\rad U(f)` form one orbit under the endpoint units. This orbit is the
**ray** of f. A whole ray generates A(x,y); the subsequent endpoint layers
are its proper rays. The whole local ray is the identity. The product of
the rays of f:x→y and h:y→z is the ray of fh when

```text
fh ∉ R_x f(rad R_y)h R_z,
```

and is zero otherwise. A zero ray product can therefore have nonzero
products of representatives. Denote this ray table by ray(A), with a
zero morphism in each Hom. Its associativity will follow from the proof.
For an associative ray table Q, its **linearization** kQ has one vector
for every nonzero ray and the indicated zero-or-one product.

**Theorem.** Every finite-dimensional representation-finite k-algebra A
has a normed multiplicative basis. If A is basic, the basis can be chosen
to contain exactly one representative of every nonzero ray. If A is basic
and char k≠2, these representatives induce an isomorphism `k ray(A)≅A`.

The proof first constructs a graded algebra A₀=kP, using its own ray
category P=ray(A₀). Mesh corrections describe how A can differ from A₀.
Outside characteristic two all corrections disappear. In characteristic
two, we construct an associative family which realizes the surviving
corrections, preserves P, and has the required basis at binary fibres.
The comparison with the original rays is obtained when A is recovered.

For basic algebras we prove the theorem by strong induction on dim A,
together with two auxiliary assertions: initial forms identify ray(A)
with ray(A₀), and

```text
W(ray(A))=Z⟨[r]:r≠0,1⟩ / ⟨[rs]−[r]−[s]:rs≠0⟩
```

is free abelian. This group presentation makes sense before associativity
is proved. The one-dimensional connected algebra k is immediate. At
dimension N, induction is used only for the smaller cubic quotient in
Section 7.2 and the centralizer quotient in Section 8.1. Section 3 proves
W(P) free directly for the current graded companion; identifying ray(A)
with P at the end closes the induction.

We work with a connected basic algebra until the final enlargement in
Section 10.4. Disconnected algebras reduce to their smaller connected
factors: the bases combine by union and the groups W combine by direct sum.

## 2. The graded companion and its rays

### 2.1. Reconstructing an algebra from graded morphisms

Let E contain one representative of each indecomposable right A-module,
and let J be its categorical radical. Since E is finite, J is nilpotent.
Form the graded category

```text
C(X,Y)=⊕_{n≥0} Jⁿ(X,Y)/Jⁿ⁺¹(X,Y).
```

The irreducible spaces are one-dimensional whenever nonzero, and there
are no irreducible endomorphisms. Indeed an irreducible map is a
monomorphism or an epimorphism, so its endpoints have different lengths.
If two arrows X→Y were both epimorphisms, the almost split sequence at Y
would give `length(τY)≥2 length(X)−length(Y)>length(X)`. The paired
arrows and successive almost split sequences would continue this strict
growth, contradicting finiteness. The monomorphism case is dual.

For each nonprojective Y, write σa:τY→X for the mate of an arrow a:X→Y.
The quadratic mesh relation is

```text
r_Y=Σ_{a:X→Y} c_{Y,a}(σa)a,       c_{Y,a}∈k*.
```

The coefficients are part of the relation. A mesh relation says that
their sum vanishes; it does not equate its separate summands.

Here is a direct proof that these are all the graded relations and that
the mesh sequences remain exact. In this paragraph use f∘g for the
composition first g, then f, to read the block matrices without ambiguity.
For any direct sum Y, let p:E_Y→Y be the direct sum of its minimal
right almost split maps, using rad P→P at projectives. Then

```text
p∘J^n(W,E_Y)=J^(n+1)(W,Y)                     (n≥0).
```

Its kernel inclusion i:T→E_Y is a sum of left almost split maps.
Every h∈J²(T,Z) therefore has the form q∘i with q∈J(E_Y,Z):
factor the first radical factor through i and retain the second.

Consider radical monomorphisms a:U→Y for which every a+h, h∈J²,
is monic. Left almost split inclusions have this property, since
a+h=(1+q)∘a. Factoring a through p and splitting the invertible
part of that factor gives E_Y=V⊕U and p=(f,a). Indeed any remaining
radical part would give a component of a in J²; subtracting it would
make a perturbation zero on a nonzero summand. Write i=(b,c)^t.
Then b:T→V is monic and has the same property. To check it, write
h=q∘i with q=(q_V,q_U) radical and use the block automorphism

```text
L = [1+q_V  q_U; 0  1].
```

The kernel of p∘L^(-1) is (b+h,c)^t, and its U-component is
a−f∘(1+q_V)^(-1)∘q_U, a monomorphism by the property of a.
Projection of the kernel to V is therefore monic, as required.

Simultaneous induction on n for all these maps now proves

```text
a∘z∈J^n(W,Y)  if and only if  z∈J^(n−1)(W,U),       n≥1.
```

The base case follows from a∈J. If a∘z∈J^(n+1), write
a∘z=f∘v+a∘u with v,u∈J^n. Then (v,u−z)^t=(b,c)^t∘t
for some t. The induction hypothesis applied to b gives t∈J^(n−1),
so u−z=c∘t∈J^n and z∈J^n. This proves strictness on radical
layers for every left almost split inclusion. Combined with the
displayed surjectivity for p, it gives the exact graded mesh sequence.
At projectives p is monic, so the same surjectivity identifies its
layers directly. The opposite-module argument gives the left sequences
and the injective boundary.

Finally, these exact sequences show that the quadratic meshes generate
the graded relation ideal. Split a homogeneous relation by its final
arrows into Y. Exactness writes its prefix vector as a multiple of the
mesh at Y. Subtract that multiple; all remaining prefixes are relations
of lower degree and are in the mesh ideal by induction. At a projective
label every prefix is already zero. Degrees zero and one start the
induction. Thus C has precisely the displayed scalar mesh presentation,
with both boundary sequences exact. The
[radical-layer proof](notes/2026-09-20-090525-radical-layers-from-stable-monomorphisms.md)
checks the bottom degrees and records the specialization of Iyama's
complement construction used here. We now reconstruct its module category.

Let P_x denote the object labelled by e_x A. Set G=⊕_X X in add C and
Γ=End(G)^op, using left-to-right categorical composition. The modules
R_X=C(G,X) are the indecomposable right Γ-projectives. Let L_X be the
simple top of R_X, and let e be the sum of the primitive idempotents
labelled by the P_x. Put

```text
A₀=eΓe,       A₀(x,y)=C(P_y,P_x),       H(M)=Me.
```

At a nonprojective label X the strict right mesh gives

```text
0 → R_(τX) → ⊕_(Y→X) R_Y → R_X → L_X → 0.
```

The boundary resolutions have length at most one, so gl.dim Γ≤2.
The opposite mesh makes the dual complex exact at its first two terms;
hence Hom_Γ(L_X,Γ)=Ext¹_Γ(L_X,Γ)=0 for X nonprojective. These are
exactly the simple modules killed by e. Composition series therefore
give Hom_Γ(T,Γ)=Ext¹_Γ(T,Γ)=0 whenever Te=0.

The evaluation H is fully faithful on projectives. Indeed, the
multiplication map (Me)⊗_(A₀)eΓ→M has kernel and cokernel killed by e.
For a projective P, the preceding Hom and Ext¹ vanishing, followed by
tensor–Hom adjunction, gives

```text
Hom_Γ(M,P) ≅ Hom_Γ((Me)⊗_(A₀)eΓ,P) ≅ Hom_(A₀)(Me,Pe).
```

Let S_x=P_x/rad P_x be an original simple A-module. Its evaluation has
dimension vector

```text
dim_k C(P_y,S_x)=dim_k Hom_A(P_y,S_x)=δ_xy.
```

Thus it is the simple A₀-module S_x⁰ at x. Now let I_x=D(Ae_x) be the
original injective with socle S_x, where D=Hom_k(-,k), and put
N_x=H(R_(I_x)). Full faithfulness gives

```text
dim_k Hom_(A₀)(S_y⁰,N_x)=dim_k C(S_y,I_x)=δ_xy.
```

Hence soc N_x=S_x⁰. Also

```text
dim_k N_x e_y=dim_k e_y A e_x
            =dim_k C(P_x,P_y)=dim_k e_y A₀ e_x.
```

These are the dimensions of D(A₀e_x). Extend the inclusion of soc N_x
into this injective to a map N_x→D(A₀e_x). Its kernel is zero, since
every nonzero submodule meets the socle. Equal dimensions make the map
an isomorphism. Thus all injective A₀-modules belong to the image.

For any finite A₀-module N, choose an injective presentation
0→N→J⁰→J¹. Write Jⁱ=H(Qⁱ) with Qⁱ projective over Γ and lift the
map by full faithfulness to f:Q⁰→Q¹. Its kernel is a second syzygy,
hence projective because gl.dim Γ≤2. Exactness of H gives
N≅H(ker f). We have proved `add C≃mod A₀`, with X evaluated on
vertex spaces C(P_x,X).
In particular A₀ is representation-finite, its indecomposables are indexed
by those of A, and their labelled dimension vectors agree. The original
projective, simple and injective labels evaluate to those kinds of modules.

The [socle and injective-presentation proof](notes/2026-09-20-082415-graded-realization-from-socles-and-injective-presentations.md)
gives the details and source provenance. Full faithfulness is the retained
part of the earlier evaluation proof. Density now needs no extension-closure
or double-dual argument. Equal dimensions identify the injectives only
after the socle calculation has supplied the embedding.

The grading here is the radical grading of the entire module category.
Its restriction to projective morphisms need not be the ordinary radical
grading of A. For example, multiplication by t on k[t]/(t²) factors through
the simple module and has categorical degree two.

### 2.2. Endpoint chains and homogeneous rays

We first establish the endpoint facts for both A and A₀.
There are only finitely many ideals of A: an ideal I is recovered as the
annihilator of A/I, and finite representation type gives only finitely many
module isomorphism classes of dimension at most dim A.

Every ideal of R_x is recovered from the x-corner of the ideal it
generates in A, so R_x also has finitely many ideals. Every subspace of
rad R_x/(rad R_x)² lifts to an ideal; hence that quotient has dimension
at most one. Successive radical reduction gives
`R_x≅k[t_x]/(t_x^{N_x})`.

Endpoint subbimodules of A(x,y) form a chain. Such a subbimodule is
recovered from the corresponding corner of the ideal it generates, so
there are only finitely many. A module of finite length over the
commutative local algebra `R_x⊗R_y` with incomparable submodules has a
subquotient with two-dimensional socle, hence infinitely many submodules.
This proves the chain assertion. Successive quotients have dimension one.
Each cyclic endpoint subbimodule is generated from at least one endpoint:
its acting quotient is a chain ring with radical cotangent dimension at
most one, so one of the two endpoint generators generates that radical.

It follows that each ray is the complement of the next layer in its
endpoint subbimodule. Any choice of one representative per ray is a basis
adapted to every two-sided ideal.
Changing representatives changes their product, up to outside endpoint
units, by a middle-radical insertion. The endpoint chain therefore makes
the zero-or-ray product independent of those representatives.

The categorical filtration Fⁿ(x,y)=Jⁿ(P_y,P_x) of A consists of
endpoint subbimodules. A proper endpoint layer inserts an endpoint
radical, so its categorical degree is strictly larger. Initial forms
therefore give a bijection between the original rays and the nonzero
homogeneous lines of A₀. Multiplicativity of this bijection will be
proved at the final recovery.

The same endpoint facts apply to A₀, which is representation-finite by
Section 2.1. Its endpoint chains are homogeneous: a homogeneous generator
of the one-dimensional top generates the bimodule, and its radical
powers give the whole chain. Positive endpoint degrees make the successive
degrees strictly increase. Thus every nonzero homogeneous component
of A₀(x,y) is one-dimensional and represents exactly one of its rays.

If homogeneous f,g have degrees p,q, every element of
`R_x f(rad R_y)g R_z` has degree greater than p+q. Hence fg≠0
exactly when its ray product is nonzero. We use
`P=ray(A₀)` from now on. Products of its homogeneous lines are
zero or scalar multiples of another line; associativity gives both
associativity of P and the scalar two-cocycle. The endpoint and
initial-form arguments are in the
projective-ray comparison.
Only these elementary parts are used here. The
[dimension-induction proof](notes/2026-09-20-080250-dimension-induction-removes-layered-ray-comparison.md), Section 1,
explains why no layered path lifting is needed.

## 3. Scalar normalization and integral weights

This section proves `A₀≅kP` and integral freeness of the scalar-weight
group needed later. The proof uses projective supports and explicit
object values on the universal mesh-walk cover.

### 3.1. The universal walk cover and its projectives

Adjoin to the mesh quiver an edge t_Y:τY→Y and a triangle with boundary
`(σa)a−t_Y` for each mate pair. Denote this walk complex by K.
The triangles identify walks; the linear mesh relation remains the sum
specified in Section 2, including when it has only one zero monomial term.

The elementary walk reduction in the
scalar-normalization proof
shows that its fundamental group Π is free. Eliminating finite mate
chains and contracting nonperiodic translation paths leaves a graph
attached to periodic pieces. A periodic piece is a cyclic quotient of
a line times a finite tree and retracts to a circle. Each periodic
circle supplies a distinct free generator.

In the universal walk cover K̃ every ordinary arrow increases an integer
height by one. Let C̃ be the lifted mesh category and L its opposite
full category on lifted projectives. L is directed and locally bounded.
Choose one lift x̃ of each projective label. The covering Hom identity
defines a Π-grading

```text
A₀(x,y)_g=L(x̃,g ỹ).
```

A finite full subcategory H on objects g_i x̃_i has
`H(i,j)=A₀(x_i,x_j)_(g_i^(-1)g_j)`. Enlarge it to B with the same
labels and B(i,j)=A₀(x_i,x_j). This is representation-finite by
corner induction and Morita equivalence. Projection onto the displayed
homogeneous components is an H-bimodule retraction: cancellation in Π
gives π(pbq)=pπ(b)q. Thus every H-module M is a summand of
Res_H(M⊗_H B). Decomposing the induced module over the finite list
of indecomposable B-module types proves **every finite full subcategory
of L is representation-finite**.

It follows that L is thin. Its endomorphism rings are k by height.
In a directed full two-object category, every subspace of its only
possible nonidentity Hom is a two-sided ideal. Finite representation
type gives finitely many ideals, so that Hom has dimension at most one.

For each lifted object X̃ use the finite evaluation module
`V_X̃(x̃)=C̃(P_x̃,X̃)`. Combining its values over each projective
label recovers the original A₀-module X. Evaluation is fully faithful:
a map of the V's gives an A₀-map downstairs, whose unique decomposition
into lifted Hom spaces separates it into deck-degree blocks. The map
preserves each lifted projective block, so only the identity deck
component remains.
Faithfulness follows from projective evaluation downstairs. Since
End_C̃(X̃)=k by height, each V_X̃ is indecomposable. The connected
arrow quiver of C̃ and the presence of every lifted projective among
these evaluations show that L is connected. These are the only
L-modules the scalar argument needs; essential surjectivity of evaluation
is unnecessary. The full finite projection and block arguments are in
the [selected-evaluation proof](notes/2026-09-20-071836-scalar-normalization-without-covering-density.md),
Sections 1–3.

There is an exhaustion of L by finite convex full subcategories, each
step adding a source or a sink. Height and finite valency make finite
convex hulls finite. Between two such hulls, add a maximal missing vertex
below the current set, a minimal one above it, or an incomparable vertex.
Convexity ensures that these additions are extremal and remain convex.

### 3.2. Constructing a basis through projective supports

We first need a finite poset fact. If the incidence algebra of a poset
R is representation-finite, every weight on comparable pairs, additive
on compositions and valued in any abelian group, is a difference of
object values. To prove it, remove a minimal vertex s and put U={y:s<y}.
Different components of U must lie in different components of R\{s}.
Otherwise put one-dimensional spaces at all vertices, maps one inside
R\{s}, maps λ from s into one such U component, and maps one into
the others. Distinct λ give nonisomorphic modules of fixed dimension.
This contradicts finite type. Induction normalizes the old weights;
the remaining weights are constant on each component of U and are
removed by independent rescaling on the corresponding old components.
The same proof in multiplicative notation applies to k*-valued weights.

Let T be a finite directed thin representation-finite category, s a
source, and T'=T\{s}. The faithful quotient of T' acting on the thin
module rad T(s,−) is an incidence poset R. Surviving morphisms act
nontrivially between one-dimensional spaces, so their composable
products survive too, and their actions normalize all scalar products.
The quotient is representation-finite.

Suppose a multiplicative basis has been chosen on T'. Choose vectors
f_y∈T(s,y). On the surviving morphisms of R write

```text
f_y b_yz=μ_yz f_z.
```

Associativity gives μ_yz μ_zw=μ_yw. The poset fact gives
μ_yz=t_z/t_y, so replacing f_y by t_y f_y normalizes every new
nonzero product. The sink case is dual. Successive extension along the
exhaustion constructs a multiplicative basis on L.

Let D(T) be the group of k*-valued weights on nonzero morphism lines,
multiplicative on nonzero products. The same argument makes restriction
D(T)→D(T') a split surjection: on each component of R, the new weights
are a fixed potential times one arbitrary scalar. Potentials can be
read along fixed walks, so the splitting is a group homomorphism.
Consequently D(L) is a product of copies of k*, one for each successive
free parameter. It is abelian and divisible.

### 3.3. Scalar automorphisms and descent

A weight in D(L) scales the morphism lines and hence is an automorphism
of L. These automorphisms act on the finitely many indecomposable module
classes with any fixed finite support: restriction to that finite full
subcategory preserves their endomorphisms and isomorphisms. Their permutation
image is finite, abelian and divisible, so it is trivial. Each scalar automorphism
therefore fixes every selected V_X̃ up to isomorphism.

Fix such an automorphism α and choose isomorphisms of the transported
selected modules with the original ones, using the canonical choices at
projectives. Full faithfulness gives an object-fixing automorphism Φ
of C̃. Height makes the whole Hom space between the endpoints of an
arrow one-dimensional, so Φ(a)=w(a)a exactly. Preservation of the
quadratic relation line gives

```text
w(σa)w(a)=ν_X
```

at each mesh. Assign ν_X to its t-edge. Simple connectedness of K̃
gives object values q_X with w(a)=q_target(a)/q_source(a).
Conjugating Φ by these values fixes every arrow and hence every morphism.
Its restriction to the opposite projective category shows that every
scalar weight on L is a ratio of object values.

Take the multiplicative basis b_xy from Section 3.2. For a free deck
generator g write

```text
g(b_xy)=d_g(x,y)b_(gx,gy),       d_g(x,y)=a_g(y)/a_g(x).
```

The first equation defines a scalar weight, so the second is available
by the preceding paragraph. On each object orbit solve

```text
f(gx)=a_g(x)f(x)
```

for all free generators. The orbit graph is a Cayley tree, so a value
at one root determines consistent values everywhere. Then
`b'_xy=(f(y)/f(x))b_xy` is still multiplicative and is deck invariant.
It descends to one vector in each homogeneous ray line of A₀.
Products lift uniquely, so all nonzero products have coefficient one.
The endpoint chains of A₀ give

```text
A₀ ≅ kP,                                                   (3.1)
```

with a basis adapted to every radical power. The complete arguments
for Sections 3.2–3.3 are in the
[projective-support scalar proof](notes/2026-09-19-221013-scalar-normalization-by-projective-supports-and-free-generators.md).

### 3.4. Completing the proof outside characteristic two

Assume char k≠2. We need the following consequence of the periodic
calculation in Sections 11.1–11.3. If a finite square-free scalar mesh
category has a brick in every nonempty object-deletion quotient, then
for each n≥3 the linear map

```text
(f_a)_a ↦ (Σ_(a:X→Y) c_(Y,a)(f_(σa)a+(σa)f_a))_Y
```

from parallel arrow corrections of degree n−1 to parallel mesh errors
of degree n is surjective. Here a **brick** has endomorphism ring k.
The calculation is localized to translation-periodic vertices. The
uniform A and D arguments eliminate those families. The exceptional
trace possibilities force one of five D₄/E₇ object quotients, each with
a nonzero radical return at every object. The brick condition excludes
them. These exclusions are needed only for the possible odd-primary
traces in characteristics
three and five; the conclusion is uniform for char k≠2.

Our C has the required property. By Section 2.1 its objects are the
indecomposable A₀-modules. Choose a surviving object of least length.
Every radical endomorphism factors through its proper image, whose
indecomposable summands have been deleted. Its identity survives by
Krull–Schmidt, so it becomes a brick.

Choose arrow representatives b_a in the original category E. Their
mesh errors start in J³. If the errors lie in J^n, the displayed
surjectivity writes their initial forms as the effect of corrections
f_a of degree n−1. Replace b_a by b_a−f_a(b). Products of two
corrections have degree 2n−2≥n+1, so the new errors lie in J^(n+1).
Nilpotence finishes the process. The corrected arrows satisfy every
mesh relation and induce a surjection C→E. It is an isomorphism,
since gr E=C and the dimensions agree.

On the projective labels this gives A₀≅A, inducing the specified
initial forms. Section 3.3 therefore supplies the normed multiplicative
basis of A. The isomorphism identifies its rays and their products with
P=ray(A₀). Section 10.4 enlarges the basis to the original nonbasic
matrix sizes. This proves the asserted theorem outside characteristic
two.

### 3.5. Integral scalar weights

For a thin category T define the presented abelian group

```text
U(T)=Z⟨[r]:r a nonidentity nonzero morphism line⟩
     /⟨[rs]−[r]−[s]:rs≠0⟩,
```

with identity symbols zero. The source-extension argument works over
every abelian coefficient group. More explicitly, the new symbols are
`[sy]=c_D+u_y`, where u_y is a fixed signed sum of old symbols along
a walk in the support poset and c_D is one new symbol per component.
Thus `U(T)=U(T')⊕Z^{components of R}`, preserving old generators.
The exhaustion makes U(L) free abelian.

Let X be the objects of L and define

```text
∂:U(L)→Z^(X),       ∂[r:x→y]=e_y−e_x.
```

Connectivity gives its image as the group I_X of finite sums whose
coefficients add to zero. Its kernel is zero. Indeed a nonzero element
of the free abelian group U(L) is detected by a character into k*: choose a
nonzero integer coordinate m and a scalar a with a^m≠1. But every
such character is an object ratio by Section 3.3 and therefore kills
ker ∂. We have proved the equivariant identification `U(L)=I_X`.
In particular additive weights with values in any abelian group are
object differences upstairs.

The scalar group W(P) downstairs is obtained by identifying deck
translates in U(L), since rays and nonzero products lift uniquely.
Choose one lift x_v of each of the n projective labels and a base x₀.
In the quotient of I_X use the generators

```text
z_v=[e_(x_v)−e_(x₀)]  (v≠v₀),
t_g=[e_(g x₀)−e_(x₀)] (g∈Π).
```

The deck relations give `[e_(gx)−e_x]=t_g` and
`t_(gh)=t_g+t_h`. These are all relations: the inverse description
sends an object g x_v to e_v+[g] in `Z^{n−1}⊕Π_ab` and takes
its value on differences. Deck translation adds the same class at both
endpoints, so this description is well defined. Therefore

```text
W(P) ≅ Z^{n−1} ⊕ Π_ab,                                    (3.2)
```

which is free abelian because Π is free.

This proves integral freeness for P=ray(A₀), without comparing its
products with those of the original A. Section 8 will need freeness
for the different ray category Q_χ of a centralizer quotient. Its
dimension is smaller than dim A, so that use is supplied by the induction
hypothesis. At the end ray(A)≅P closes the induction and gives the
general conclusion: **W(Q) is free whenever kQ is representation-finite**,
by applying the result to A=kQ. The integral proof of (3.2) is in the
[object-value proof](notes/2026-09-19-222513-integral-weights-and-mesh-gradings-from-object-values.md),
Sections 2–3, before its general-Q application. The replacement order is
justified in the [dimension-induction proof](notes/2026-09-20-080250-dimension-induction-removes-layered-ray-comparison.md).

## 4. Positive deformations and their modules

The basis theorem outside characteristic two is complete. From this
section onward assume char k=2, unless a field-independent auxiliary
statement is explicitly being discussed. The following lifting arguments
also hold in other characteristics but are needed here only for this branch.

Let M₁,…,M_t be the graded indecomposable A₀-modules obtained by evaluation
from C. Their normalization has

```text
Hom(M_i,M_j)_d=0 for d<0,
Hom(M_i,M_j)_0=δ_{ij}k.                                    (4.1)
```

Every indecomposable graded module is a shift of one of these modules.
To see this, decompose an ungraded isomorphism into homogeneous parts.
The degree-zero identity in its inverse composite has an invertible
summand, since the graded endomorphism ring is local. This gives a
homogeneous isomorphism, and hence the required shift.

### 4.1. Nonnegative extensions vanish

For n≥1 and d≥0 we have

```text
Extⁿ_{A₀}(M_i,M_j)_d=0.                                    (4.2)
```

For n=1 and M_i nonprojective, its evaluated mesh is the graded almost
split sequence

```text
0→M_(τi)⟨2⟩→⊕_(Y→i) M_Y⟨1⟩→M_i→0,
```

where a shift ⟨a⟩ adds a to vector degrees. Suppose
`0→M_j⟨−d⟩→X→M_i→0` is a nonsplit graded extension. It stays nonsplit
after forgetting the grading, since the degree-zero part of a section
would be a graded section. Its epimorphism factors through the right
almost split map; taking the degree-zero part
makes the factorization graded. The induced map on kernels
M_j⟨−d⟩→M_(τi)⟨2⟩ has underlying degree −d−2 and is zero by (4.1).
The factorization therefore passes through M_i and splits the almost
split sequence, a contradiction. For projective M_i the assertion is immediate.

The graded projective cover of a normalized module has summands shifted
by a≥0, by (4.1). The same is true of each indecomposable summand of its
kernel: its nonzero map to a shifted projective forces its shift to be
nonnegative. Dimension shifting proves (4.2). The
[almost split proof](notes/2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md),
Section 4, gives the details and the stronger bound d>−2n using minimality.

### 4.2. Lifting the selected modules and their maps

A **positive deformation** B has the same vector space as A₀ and a
multiplication whose difference from that of A₀ strictly increases
categorical degree. Its associated grading is A₀.

Every M_i lifts uniquely, up to a filtered isomorphism with prescribed
leading term, to a B-module. Its action is constructed in increasing
degree. The first unsatisfied associativity equation is a module
two-cocycle; (4.2) supplies its correction. Ext¹ gives uniqueness and
lifts every homogeneous map. The process terminates because the spaces
have finitely many degrees. The full Hom category of the lifts therefore
has associated grading C. Since C is generated in degree one, this is
also the categorical radical grading of that Hom category.

Denote this finite full category on the selected lifts by E_B. At
projective labels choose the actual regular projectives e_xB; uniqueness
identifies them with the constructed lifts. Their opposite corner is
therefore B itself. We will put E_B in mesh normal form and recover B
from this corner.

The corrections just used can be made over a polynomial parameter ring:
fix linear splittings of the homogeneous coboundary maps over k and apply
them to the successive errors. They introduce no parameter denominators.
The resulting actions, Hom bases and mesh coordinates are polynomial.

### 4.3. First-order algebra and mesh deformations

We also need the converse construction for first-order deformations of
the mesh relations. The relevant flatness fact has a short dimension
proof. Suppose C has its standard first-arrow resolutions of the simples,
and replace its relations r_i by r_i−f_i, where f_i has higher degree.
Choose N with C_d=0 for d≥N, write m for the arrow ideal of kQ, and set

```text
B=kQ/(m^(N+1), r_i−f_i).
```

The leading terms give a surjection `C→gr_m B`, so
`m^N B=m^(N+1)B=0`. Each truncation relation of length N+1 therefore
has zero suffix after its first arrow is removed. These relations
contribute zero columns to the first-arrow presentation.

Let H_B and H_C be the matrices of Hom dimensions, M the arrow-count
matrix, R the relation-count matrix, and Z=I−M+R. Splitting the perturbed
relations by their first arrows gives an exact presentation with a possible
left kernel K. Exactness at the arrow term follows by writing a relation
as a sum of contextual defining relations: a term p(r_i−f_i)q with
p nonempty has zero suffix in B; with p an identity it gives the
defining relation column multiplied by q. Therefore

```text
Z H_B=I+K,          Z H_C=I,
```

where K is entrywise nonnegative. The leading-term bound gives H_B≤H_C;
multiplication by H_C gives `H_B=H_C+H_C K≥H_C`. Hence equality holds
and K=0. In particular gr_m B=C.

Put polynomial variables on the higher coefficients. A fixed homogeneous
path basis of C spans the resulting family over k[t]: reduction by
r_i−f_i raises path degree and terminates at the cutoff. Over the
fraction field k(t), the argument just given proves independence.
Hence the path list is already a k[t]-basis. Base change gives a free
family over every commutative k-algebra, including k[ε]/(ε²).

An algebra cocycle lifts all M_i and their maps by (4.2), and its lifted
arrows have first-order mesh errors. Conversely, the free first-order
mesh presentation restricts on the actual projective labels to an algebra
deformation. Evaluation and uniqueness of the lifted modules identify
these constructions. Thus, in every positive degree q,

```text
HH²(A₀)_q ≅ coker D_{q+1}(C),                              (4.3)
```

where D is the mesh derivative defined next. The comparison respects any
simultaneous integer gradings. The
[finite flatness proof](notes/2026-09-19-230622-finite-flatness-and-mesh-normal-forms.md)
also gives an Artinian coefficient version, using lengths in place of
dimensions. The lifting and comparison details are in
positive deformations
and weights and parameters.

## 5. Mesh corrections and the characteristic split

An arrow correction f_a of path degree m changes the mesh at Y to first
order by

```text
(D_m f)_Y=Σ_a c_{Y,a}(f_{σa}a + (σa)f_a).
```

Its output has degree m+1. We write
`Q_q(C)=coker D_{q+1}(C)` for corrections which increase degree by q>0.

Every nonempty quotient of C obtained by deleting objects has a brick.
Regard its objects as A₀-modules through Section 2.1 and choose an undeleted
X of least length. A radical
endomorphism factors through its proper image, whose indecomposable
summands have smaller length and have been deleted. Its identity cannot
factor through other indecomposables. Its endomorphism ring in the quotient
is therefore k.

**Mesh calculation, in arbitrary characteristic.** For a finite scalar
mesh category with this object-quotient property and square-free
irreducible spaces:

1. If char k≠2, Q_q(C)=0 for every q>0.
2. If char k=2, the sum of the positive correction spaces is a direct sum
   of at most one line per periodic component. Each nonzero line has a
   representative p_i which is a literal path in one mesh row. Its path
   degree is `d_i=2s_i+2`, so its correction degree is `q_i=2s_i`.
3. For a finite free scalar mesh lift over S=Z/4 of the normalized
   characteristic-two category, the corresponding positive correction
   modules satisfy `2Q_q(S)=0`.

Let I index the **actual nonzero lines**. A component passing a necessary
numerical test need not give a nonzero line. The possible models are:

| Periodic tree model | Period s and additional condition | Residual path degree |
|---|---|---:|
| D_n, N=n−2 | s+1≤N<2s; identity action for odd s, short-arm swap for even s | 2s+2 |
| E₆ with reflection | s=4 | 10 |
| E₇ | s=3 or 7 | 8 or 16 |
| E₈ | s=3, 7 or 13 | 8, 16 or 28 |

Section 11 explains the reduction to these calculations, gives the finite
exceptional trace tables and specifies the exact certificate alternative.
The assertion over S includes only the periods retained by the
object-deletion argument. In particular it does not include the
order-four trace group in an excluded reflected E₆ degree.

### 5.1. Normal form

Here E may be the original category or a category E_B from Section 4.2.
Choose N with C_d=0 for d≥N and arrow lifts b_a directly in E. Since
gr E=C, its radical satisfies J^N=0. Suppose the current errors
r_Y(b)−Σ_(d_i<n) λ_i(p_i)_Y(b) lie in J^n, initially with n=3.
Their classes in C_n are a derivative term D_{n−1}f plus a combination
of the representatives p_i with d_i=n. Retain those coefficients and
replace b_a by b_a−f_a(b), choosing parallel path representatives of f_a.

The new errors lie in J^(n+1). Previously retained words of degree d≥3
change only in degree at least n+d−2>n, and two corrections in a
quadratic mesh have degree 2n−2>n. Thus the earlier coefficients stay
fixed. Nilpotence ends the process with exact relations in E.

The corrected arrows give a surjection C(λ)→E, where

```text
C(λ)=kQ/(m^(N+1), r_Y−Σ_i λ_i(p_i)_Y).                   (5.1)
```

The leading relations give surjections C→gr C(λ)→gr E=C whose
composite is the specified identity. They are isomorphisms, so C(λ)≅E.
Section 4.3 separately gives the same fixed path basis for every
parameter value and for the polynomial family. Fixed linear splittings
make the arrow corrections polynomial for families with fixed associated
grading. The [direct normalization proof](notes/2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md),
Sections 2–3, gives the details, including the final Nakayama argument
needed for the stronger rigidity application without a known grading.

The empty-parameter case is the arrow argument already used in
Section 3.4. The integral conclusion (3.2) and its ray comparison also
give W(ray(A)) free there, completing the induction's auxiliary assertion.

### 5.2. Only the zero pattern is needed

The quadratic mesh coefficients can all be
normalized to one. On a periodic component use the scalar gauges from
the mesh calculation. On the remaining arrows the mate permutation has
chains; choose one scale at the start of each chain and solve successively
for the others. There is no closing condition on a chain.

Scale all internal arrows of residual component i by c_i and its rows
by c_i², and extend along the mate chains. This changes

```text
λ_i ↦ λ_i c_i^{d_i−2}.
```

Algebraic closure therefore gives an object-preserving isomorphism between
any two forms C(λ) whose parameters have the same zero pattern. To recover
the original algebra, it suffices to construct a family in which every
binary zero pattern occurs with nonzero coefficient in precisely those
coordinates.

## 6. Independent characters of the residual parameters

Let H be the group of all integer ray weights, that is, functions h
vanishing on identities and satisfying `h(rs)=h(r)+h(s)` whenever rs≠0.
It is a subgroup of a finite free abelian group. Put `L=Hom_Z(H,Z)` and
write ℓ(r)∈L for evaluation at r. The categorical grading is an element
g∈H. It is positive on every nonidentity ray.

An integer ray weight h pulls back to the projective category on the
cover and, by Section 3.5, is a difference b_y−b_x of object values.
Deck invariance makes b_(γx)−b_x independent of x. On the projective
objects of C̃ put q_(P_x)=−b_x, accounting for the opposite category.
Their deck changes c(γ)=q_(γP)−q_P give a homomorphism Π→Z.
Choose a value at one lift of each remaining object and extend by
q_(γX)=q_X+c(γ). Differences of q on arrows and t-edges descend
to a mesh weight restricting to h.

Conversely, a mesh weight restricting to zero has a potential on K̃
constant on all projective lifts, since their category is connected. Subtract this
constant. Its deck change is zero at projectives and hence everywhere;
it descends to object values zero at projectives. Thus

```text
0 → Z^{nonprojective objects} → {integer mesh weights} → H → 0.
```

Choosing lifts for a basis of H makes the mesh presentation simultaneously
graded by those weights and by categorical degree. Projective evaluation
gives compatible gradings on the normalized modules, with their regular
gradings at projectives. For the path p_i at row v_i define

```text
χ_i(h)=weight_h(p_i)−weight_h(r_{v_i}).
```

The difference is independent of the object shifts and is a character
in L. It satisfies `χ_i(g)=d_i−2=2s_i>0`.

The characters χ_i form part of an integer basis of L. Indeed (3.2)
identifies this dual lattice with `W(P)≅Z^{n−1}⊕Π_ab`. A closed mesh
walk lifting from X to γX evaluates a weight as q_(γX)−q_X, so it
gives the corresponding deck-generator coordinate, up to orientation.
Each periodic component contributes a distinct free generator of Π.
The path p_i travels s_i+1 sheets of that component, while its mesh row
travels one; their difference is exactly one period s_i. Thus χ_i is
the signed basis vector of that circle coordinate. Its positive
categorical value fixes the orientation. The
[object-value proof](notes/2026-09-19-222513-integral-weights-and-mesh-gradings-from-object-values.md),
Sections 4–5, gives the full lifting and coordinate arguments.

Together with (4.3), the mesh calculation gives

```text
HH²(A₀)_{positive}=⊕_{i∈I} k_{χ_i}.                        (6.1)
```

In particular each χ_i is primitive. Fine weights distinguish different
residual parameters even if their categorical degrees agree. This
independence will force the coordinates of our final family to be linear.

## 7. The local geometry needed for coefficient lifting

Fix χ∈L with χ(g)>0, and assume χ is primitive: χ is not nη for any
η∈L and integer n>1. At x put q_x equal to its local
radical generator if that generator has character χ, and put q_x=0
otherwise. Call x supporting when q_x≠0, and write q=Σ_x q_x.
A nonidentity ray r is **shiftable** if a
parallel ray r⁺ has character ℓ(r)+χ. Endpoint chains and primitivity
make this successor unique and give precisely three possibilities:

| Type | Source action | Target action |
|---|---|---|
| L | q_x r=r⁺ | r q_y=0 |
| R | q_x r=0 | r q_y=r⁺ |
| B | q_x r=r⁺ | r q_y=r⁺ |

An unshiftable ray is annihilated by q at both ends. The depth of a ray
is its position in its endpoint chain, with depth zero for a whole ray.
An **ordinary arrow** is a ray with no nontrivial radical factorization.

For a normalized one-cochain of character χ write
`D(r)=d_r r⁺` on shiftable nonidentity rays and zero otherwise. At a
nonzero product rs=t, its Leibniz equation is exactly:

| Type of t | Input types | Equation |
|---|---|---|
| L | (L,*) | d_t=d_r |
| L | (B,L) | d_t=d_r+d_s |
| R | (*,R) | d_t=d_s |
| R | (R,B) | d_t=d_r+d_s |
| B | (B,B) or (L,R) | d_t=d_r+d_s |

Here * means that no additional type condition is imposed. For example,
if the left action on t survives, the first factor is L or B. In the
first case a surviving second substitution would provide a missing right
action on that factor or on the output. In the second case the middle
action transfers to s. This gives the two L rows; the other rows follow
dually. An unshiftable nonzero output has no effective substitution.

### 7.1. Finite-type transfer and a uniform exclusion test

We can use a finite list of homogeneous labels directly. If B is a
representation-finite algebra graded by an abelian group and the labels
are (x_i,γ_i), let

```text
T(i,j)=B(x_i,x_j)_{γ_j−γ_i}.
```

The full ungraded category on the same labels is Morita equivalent to
a corner of B. Projection of each Hom onto the displayed degree is a
T-bimodule retraction, since multiplication by a selected homogeneous
map preserves the difference from that degree. For a T-module M,
induction and this retraction split M off the restriction of its induced
module. Krull–Schmidt then proves that T is representation-finite.
Repeated underlying vertices cause no problem; their labels are retained.

In our application distinct parallel rays have distinct categorical, and
hence fine, weights. After merging identical labels, these categories are
thin and directed. The faithful quotient of a thin projective support is
an incidence poset: its morphisms act on one-dimensional spaces, and
composition normalizes their scalars. Thus every full subposet is
representation-finite.

Here is one test for all the infinite-type diagrams used below. For a
bound quiver and a positive dimension vector d, put

```text
D=Σ_v d_v²,
N=Σ_{arrows u→v} d_u d_v,
F=Σ_{displayed relations u→v} d_u d_v.
```

The representation variety is nonempty and has dimension at least N−F;
each orbit has dimension at most D−1 because common scalar matrices
stabilize every representation. Consequently `N−F≥D` implies infinitely
many orbits in this dimension vector and hence infinite representation
type. For the relation-free diagrams used here the required vectors are:

| Diagram | Dimension vector | N=D |
|---|---|---:|
| A crown with n lower and n upper points | All entries one | 2n |
| Four-leaf star | Centre two, leaves one | 8 |
| Two adjacent trivalent vertices | Both centres two, four leaves one | 12 |
| Three arms of lengths 3,3,1 | Centre four; long arms 3,2,1; short arm two | 48 |

The count is independent of the orientation of a tree. In particular,
the full four-point crown, two lower points below both of two upper
points and no other comparisons, cannot occur in projective or injective
support. Section 11 records the two single-relation counts and the
radical-square-zero applications.

### 7.2. Precise local restrictions

The following is the local calculation input. Every assertion concerns
the normalized representation-finite ray algebra A₀ and the fixed χ.

**Local lemma.**

1. Nonzero parallel ray products admit cancellation. An ordinary path
   representing a whole shiftable ray is vertex-simple, and every
   nonempty segment is whole. A whole B ray f with a nonzero reverse
   product has a whole primitive reverse u:
   `fu=q_x` and `uf=q_y`.
2. Any two ordinary paths for a whole L ray are connected by replacements
   of equal-ray proper subpaths with a nonidentity outside context.
   The same holds for R rays. Such replacements are called interlacings.
3. A one-sided controlled Hom has dimension at most three; dimension
   three requires its controlling local ring to have length three.
   If rs has type L and r has type L, their depths agree. The dual
   assertion holds for an R second factor and R output.
4. Suppose whole B,L rays r:x→y and s:y→z have proper shiftable product.
   Then `rs=q_x f`, where f is whole L, the local length at x is three,
   and r has a primitive reverse. There is a dual R,B statement.
5. Suppose whole L,R rays r:x→y and s:y→z have proper shiftable product.
   It has depth two. If x=z, it is q_x² and the local length at x is
   four. If x≠z, its whole generator f is B and at least one of the
   following transport forms exists:

   ```text
   r=fa,   as=q_z²,   q_z³≠0;
   s=bf,   rb=q_x²,   q_x³≠0.
   ```

   The displayed returns have whole one-sided factors. A return
   `el=q_x²`, with q_x³≠0, will be called a local nondeep return.
6. If a zero ray product rs has nonzero endpoint span product, then r
   and s are whole, their span product is the one-dimensional line
   generated by a middle insertion `r t_y s`, and both outside endpoint
   radicals annihilate it. Here t_y is the actual middle local generator.
   For the fixed primitive χ, a surviving successor substitution requires
   ℓ(t_y)=χ and has input types R,L.
   A noncontrolling nonzero local action always lands in the endpoint
   socle.

For clarity, the span product is defined by multiplying endpoint
subbimodules: `U(r)U(s)=U(r*s)` if this is nonzero, and r*s=0 otherwise.
It is associative because products of subbimodules are associative. At
nonzero ray products r*s=rs. Clause 6 describes exactly its other nonzero
products; we call those pairs **active zero pairs**.

Cancellation follows from the strictly ordered homogeneous endpoint
layers. A repeated vertex or a proper segment of a whole path would
put its value in a proper endpoint layer. For the reverse assertion in
clause 1, a minimal return `fu=q_x^a` with a≥2 gives a four-point crown
with lower points q_x,f and upper points q_x^a,q_x f. A comparison would
either decrease a or make f proper. Thus a=1, and the other reverse
product follows from `fuf=q_x f≠0` and primitivity.

Clause 2 is the exclusion of essential one-sided whole contours. Its
proof first uses the four-leaf star to reduce to two disjoint paths.
Their terminal arrows have types B and R in the right-sided case.
If the B terminal has a reverse, a six-object homogeneous diagram is
the two-trivalent tree. If it has no reverse, its controlling local
square is zero, and an eight-object diagram is the tree with arm lengths
3,3,1. The factorization checks make these actual quotient categories;
the count in Section 7.1 excludes them. The argument is dual for L.
Those factorization checks, which remain necessary, are reproduced under
“One-sided common rays are impossible” in the
local-restriction source.

The endpoint-chain exclusions for clause 6 use the two single-relation
diagrams of Section 11. They show that unequal endpoint actions can
survive only in the socle, and that opposite middle controls annihilate
every second middle-radical insertion. They imply the stated one-dimensional
span and outside annihilation. The proofs are in
local ray geometry.

For clauses 3–5 one needs the one-sided length bound, the two-object
return calculation, the B,L restriction, and a complementary-path
argument. Their proofs are in the portions “One-sided lengths and the
two-object return,” “Proper products with a two-sided input” (the B,L
paragraph and its dual), and Steps 1–3 of “A complementary path forces
an endpoint return” of the local-restriction source. The latter shows
that a nonlocal proper whole L,R product
`rs=q_x^j f=fq_z^j` has an endpoint nondeep return through y. The same
argument gives f a primitive complement g:z→x with fg=q_x and gf=q_z.
One endpoint consequently has local length four. Since the Hom of f
has at least j+2 layers, j≤2.

Here is the remaining depth argument. The ray ideal generated by the
cubes of the supporting local generators deletes exactly their endpoint
depths at least three. The middle-power assertion follows from clause 6:
a third middle power transfers to an outside endpoint. If j=1, the rays
r,s,f, its primitive complement and all successor actions required for
the endpoint-return argument survive in this quotient. The two actions
on f identify its endpoints' fine characters. The endpoint-return argument
has already given a supporting local ring of length four, so its cube is
nonzero and the quotient has dimension less than dim A. It is the ray
linearization of its surviving table. By the induction hypothesis its
ray table agrees with that of its own graded companion, whose scalar
normalization identifies the quotient with that companion. This justifies
applying the local assertion in its stated scope. The quotient's local
fine character maps to χ under restriction of weights and is therefore
primitive. Apply the endpoint-return assertion to it. It forces
a local length of four, whereas all its supporting local rings now have
length at most three. Therefore j=2. If the return is `as=q_z²`, then
`(fa)s=fq_z²=rs`; cancellation gives r=fa. The other case is dual.
This proves exactly the transport assertion needed in clause 5. The
[proper-product note](notes/2026-09-19-181819-proper-products-without-the-whole-corner-bound.md)
records the character and survival checks for the cubic quotient.

## 8. Integral lifting by a centralizer and four-point crowns

Let G_χ be the abelian group on the coefficients d_r of shiftable
nonidentity rays, with exactly the nonzero-product relations in the table
of Section 7. A homomorphism G_χ→M, for an abelian group M, assigns
coefficients whose Leibniz defect vanishes at every nonzero product.
There are no zero-product equations in this definition.

We prove that G_χ is free, in a form which also extends every compatible
assignment on B rays.

### 8.1. The two-sided part is a ray algebra

We first use a general transfer observation. Let C′⊂B be a unital
subalgebra of a representation-finite algebra, let u:C′→B′ be a quotient,
and suppose a C′-bimodule map π:B→B′ extends u. For a B′-module N, the
maps

```text
N → (N⊗_{C′}B)|_{C′} → N,
n ↦ n⊗1,                 n⊗b ↦ nπ(b)
```

are C′-linear and split the identity. Thus every indecomposable N is a
summand of one of the finitely many restrictions of indecomposable
B-modules. Inflation along u preserves indecomposability, so B′ is
representation-finite.

Apply this to

```text
C_χ=Cent_{A₀}(q),     I_χ={c∈C_χ:qc=0},     B_χ=C_χ/I_χ.
```

The centralizer is spanned by the identities, the B rays and the
unshiftable rays. Indeed the commutator sends an L or R ray to its
successor with sign; these successors are distinct by the endpoint
weights. The ideal I_χ is spanned by the unshiftable nonidentity rays
and the identities at q_x=0. Thus B_χ has basis the supporting identities
and the B rays.

Projection onto this basis is a C_χ-bimodule map. A retained nonidentity
output has type B, so its inputs are B,B or L,R. If either factor lies
in C_χ, the L,R alternative is impossible. Hence multiplying a discarded
ray by a centralizer ray cannot create a retained ray. Identity factors
give the same conclusion. The transfer observation proves that B_χ is
representation-finite.

Its local length at x is N_x−1, and an original B Hom of length m
retains its first m−1 layers. Both endpoint actions agree, and the image
of q is central. If a displayed basis product rs is zero, every middle
insertion is zero as well, since `r q_y^j s=q_x^j(rs)=0`. Therefore
`B_χ=kQ_χ` for its displayed ray category. It is basic. If q=0 it is
zero. Otherwise a highest nonzero power q^d belongs to I_χ, since q
is nilpotent. Hence

```text
dim B_χ < dim C_χ ≤ dim A₀ = dim A.
```

The induction hypothesis applies to B_χ and proves that

```text
W=W(Q_χ)=Z⟨[b]:b is B⟩ / ⟨[rs]−[r]−[s]:r,s,rs are B⟩
```

is free abelian. The defining equations give a natural map W→G_χ.
This uses the conclusion only at a strictly smaller dimension; it does
not assume the current original-to-graded ray comparison.

### 8.2. Coefficients of whole one-sided rays

If an ordinary path for a B ray is not entirely B, it gives an L,R
factorization: cut immediately after its first L arrow, including the
preceding B prefix in the first factor. Such a B ray cannot occur as
the first factor of a shiftable B,L product. For if b=uv, with u L and
v R, and bs is L, then

```text
qbs=bqs=u(vqs)≠0.
```

The middle insertion vqs survives. The product table forces vs=0, since
no nonzero shiftable product admits input types R,L. This contradicts
bs≠0. The dual excludes its use as the second factor of a shiftable
R,B product.

If a whole L ray has an ordinary path starting with an L arrow a, every
path starts with that same a. Every proper prefix of the chosen path is
L: a B prefix would have an L,R factorization and could not be followed
to an L output. All paths are interlaced by the local lemma. A replacement
changing the first arrow therefore replaces a shorter whole L prefix;
induction on its positive categorical degree preserves a. A replacement
farther along the path preserves it directly. Dually, a whole R ray
with a path ending in an R arrow b has every path ending in b.

Let E_χ be free on variables X_a for ordinary L arrows and Y_b for
ordinary R arrows. For a whole L ray r choose a path and let p be its
all-B prefix before its first L arrow a. For a whole R ray s let p′
be the all-B suffix after its last R arrow b. In W⊕E_χ put

```text
d_r=[p]+X_a,                 d_s=Y_b+[p′].                 (8.1)
```

The brackets denote the sum of the B-arrow classes; an empty path has
sum zero. These expressions are path independent. Induct through an
interlacing. A replaced segment after the first L arrow has no effect
on the L expression. If the segment includes that first L arrow and
has type L, use induction. If it has type B before an L suffix, the
preceding observation makes all its paths entirely B, whose sums equal
its class in W. The argument for R is dual.

Concatenation now proves every whole-output equation with L or R output.
For a whole B ray f with a path starting in an ordinary L arrow a and
ending in an ordinary R arrow b, the remaining equation is

```text
X_a+Y_b=[f].                                               (8.2)
```

Every whole L,R equation reduces to this form by stripping its all-B
prefix and suffix. The central segment is whole by the whole-path lemma
and B by its surviving outside actions; additivity in W strips the same
prefix and suffix from the output class.

### 8.3. The crown comparison

Fix an ordinary L arrow a:x→y. If B rays f,t have paths starting with a,
then they are comparable by right factorization. They need not be whole.
Otherwise faithful projective support at x contains the four points

```text
lower: q_x, a;                  upper: q_x f, q_x t.
```

Every lower-to-upper comparison exists: for f=av, the B action gives
`q_x f=fq_z=a(vq_z)`, and similarly for t. The lower points are
incomparable. One direction factors the ordinary arrow a through q_x.
In the other, ah=q_x implies `a(ha)=q_x a≠0`; the local ray ha has
character χ and hence is q_y, by primitivity. This makes a B, a
contradiction. A comparison of upper points cancels q_x and compares
f,t. An upper point cannot precede a because that factors a through
q_x; it cannot precede q_x by positivity of degree. We obtain the
forbidden full four-point crown. This proves the comparison. There is
a dual comparison for B rays with a common ordinary R last arrow.

Now suppose whole B rays f,t give equations (8.2) with the same first
variable. They are comparable. If `fh=t` with h nonidentity, h is B.
Write `f=av`, `t=aw`, with v,w whole R. Cancellation gives vh=w.
The R,B observation in Section 8.2 says that every path for h is all B.
It therefore gives a path for w ending in B. But w has its chosen path
ending in R, and the terminal-arrow rigidity just proved makes that
impossible. Thus f=t. The dual argument handles a common last variable.
**Whole-output equations sharing a variable have the same output ray.**

### 8.4. Local returns have constant labels too

Consider a local nondeep return `el=q_x²`, q_x³≠0. Every path for e
starts with L. If it started with B arrow u:x→v, write e=uc. The reverse
product `u(cl)=q_x²` gives u a primitive reverse g, with ug=q_x and
gu=q_v. Cancelling u gives `cl=q_v g`. Its successor survives, since
`u(q_v²g)=q_x³≠0`. This is the depth-one whole L,R product excluded
by the local lemma. Wholeness already excludes a local first arrow.
The dual makes every path for l end in R.

By Section 8.2 these first and last arrows are fixed for e and l;
call them a,b. The return equation is

```text
X_a+Y_b=2[q_x].                                           (8.3)
```

Its variables occur in no whole-output row (8.2). For example, if a
whole B ray f starts with a, compare f with q_x², using el as the path
for the latter. A factorization `q_x²h=f` makes f proper. A factorization
`fh=q_x²` gives f a primitive reverse g′ with fg′=q_x, which makes
a have a primitive return and hence type B. Both alternatives are
impossible. The argument at b is dual.

Two return rows sharing X_a have the same base, the source of a; two
sharing Y_b have the same base, the target of b. Their labels 2[q_x]
therefore agree.

### 8.5. Solving and checking all equations

Make a bipartite graph on the ordinary L and R variables, with an edge
for every row (8.2) and (8.3), labelled by its right side in W. Edges
meeting at a vertex have the same label. Thus every component with an
edge has one label ω. Its equations are solved exactly by

```text
X_a=ω+z,                     Y_b=−z,
```

with one free parameter z for that component. An isolated vertex also
contributes one free parameter. If T is the quotient of W⊕E_χ by these
rows and c is the number of graph components, this proves

```text
T ≅ W ⊕ Z^c,                                                (8.4)
```

preserving the displayed copy of W.

It remains to check that no nonzero-product equation has been lost.
Assign B rays their classes in W, whole one-sided rays their values
(8.1), and proper one-sided rays the values

```text
d_{q_x^j r}=j[q_x]+d_r,       d_{s q_z^j}=d_s+j[q_z],         (8.5)
```

where r,s are whole and only shiftable rays are displayed. Every local
class occurring here exists in W. Give identities and unshiftable rays
coefficient zero. Let μ=dD be the Leibniz defect of these T-valued
coefficients.

All equations with a local input hold by (8.5), additivity in W and
the endpoint-socle clause of the local lemma. Zero pairs with a local
input have no surviving substitution, because an active zero pair has
types R,L. The identity dμ=0 consequently gives, for every local b,

```text
μ(br,s)=bμ(r,s),   μ(r,sb)=μ(r,s)b,   μ(rb,s)=μ(r,bs).        (8.6)
```

Whole outputs have already been checked. All B,B products, including
proper ones, are equations in W. For a proper whole B,L product
`rs=q_x f`, choose the primitive reverse u of r. Its surviving successor
gives `q_y(uf)=q_y s≠0`, hence uf=s by cancellation. This is a whole
B,L equation, so `d_s=[u]+d_f`. Since `[q_x]=[r]+[u]` in W, (8.5)
gives the required row. The R,B case is dual.

A proper whole L,R product is a local return, handled by (8.3), or
has a transport `r=fa`, `as=q_z²`, or its dual. Apply dμ=0 to f,a,s.
The term μ(a,s) is a local-return row, μ(f,as) has a local input, and
μ(f,a) has whole L output. All vanish, proving μ(r,s)=0.

For proper inputs with B output, the B,B case is in W, and in the L,R
case (8.6) strips outside endpoint powers. For L output with B first
factor, balance middle powers and move them across that B factor. For
L first factor and L output, depth preservation strips its source power
and leaves a whole output; the whole-factor assertion makes the other
input whole. Apply the whole-output equation and (8.6). The R cases are
dual. The product table exhausts the cases, so all nonzero-product
equations hold in T.

There is a map T→G_χ because (8.2) and (8.3) are actual whole-output
and return equations. The coefficients just constructed give a map
G_χ→T. Equations (8.1) and (8.5), expanded along ordinary paths, express
every generator in terms of W and the ordinary one-sided variables.
The two maps are inverse on those generators and hence everywhere.
We have proved

```text
G_χ ≅ W(Q_χ) ⊕ Z^c.                                       (8.7)
```

In particular G_χ is free, and every compatible assignment of B
coefficients extends over every abelian coefficient group. This theorem
concerns nonzero-product equations. Adding the zero-product equations
can impose relations such as 2[q_x]=0 and is a different assertion.

## 9. Characteristic-two coverage over Z/4

We now show that every residual Hochschild class has a cocycle
representative supported on active zero pairs and valued in their span
lines. This is the bridge from mesh parameters to an explicit
multiplication table.

Put `F=Z/2`, `S=Z/4`, `A_F=FP` and `A_S=SP`. Hochschild cochains are
normalized relative to the vertex identities. We retain categorical
degrees and the simultaneous fine weights throughout.

### 9.1. The split model and one coefficient lift

The all-one mesh presentation in characteristic two defines a finite
graded category C_F with `k⊗_F C_F=C`. Its opposite projective corner
is A_F: each nonzero homogeneous projective Hom line is one-dimensional
over F, and every nonzero product has its only possible nonzero
coefficient, one. Evaluate directly at the projective labels:

```text
M_i^F e_x=C_F(P_x,X_i).
```

These are graded A_F-modules and `k⊗_F M_i^F=M_i`. Evaluation identifies
C_F with their full Hom category: after the faithful extension F⊂k,
this map is the evaluation isomorphism for C. The same extension
commutes with graded Ext, as one sees by tensoring a projective
resolution with finitely generated terms. Thus (4.2) gives

```text
Extⁿ_{A_F}(M_i^F,M_j^F)_d=0       (n≥1, d≥0).               (9.1)
```

All constructions respect the chosen fine weights. At projective
labels the evaluated modules are the regular projectives of A_F.

Lift the action matrices of M_i^F arbitrarily to graded free S-modules.
Their associativity defect is even. Dividing by two and reducing gives
an Ext² class of degree zero; (9.1) supplies a correction. Since (2S)²=0,
one correction suffices. Ext¹ gives uniqueness and lifts homogeneous
maps of nonnegative degree. At projective labels take the actual
regular A_S-projectives.

The Hom modules are free over S, with their ranks over F. To check this,
lift a basis f₁,…,f_r. A map reducing to zero is an even matrix; division
by two gives an F-map which lifts again, so the f_i span. A relation
Σa_i f_i=0 first makes every a_i even. Write a_i=2b_i; division and
reduction make every b_i even, hence a_i=0. Negative-degree Hom spaces
vanish by the same two reductions. We obtain a finite free graded
category E_S with reduction C_F and actual projective corner A_S.

The nonnegative Ext vanishing holds over S as well. The module bar
cochain groups are free and reduce to those over F. For a cocycle z,
solve `z̄=db̄₀`, so `z−db₀=2z₁`. Then z̄₁ is a cocycle because
2dz₁=0. Solve `z̄₁=db̄₁`. We obtain `z=d(b₀+2b₁)`. This works in
each fine weight.

### 9.2. The scalar mesh presentation over S

The category E_S is generated by its degree-one arrows. Generation
holds after reduction, and a module N with N=2N is zero, since N=4N.
The map from length-two paths onto (E_S)₂ has free target, so its kernel
is a free direct summand. Choose a basis lifting the mesh relations and
form the quadratic presentation Q_S.

There is a graded surjection Q_S→E_S. Its reduction is C_F→C_F.
Above the top degree of C_F each piece of Q_S satisfies N=2N and is
zero. Thus Q_S is finite. Since E_S is free, the surjection splits as
an S-module map. Its kernel has zero reduction, so it is zero. Therefore

```text
Q_S≅E_S.
```

The mesh coefficients are units, since they reduce to one. Every
length-two path at a mesh row is a mate pair, by the square-free
irreducible spaces. This is the scalar mesh lift to which the
annihilator assertion in Section 5 applies.

### 9.3. An injective comparison and the Bockstein

For q>0, let Q_q(S) be the cokernel of the mesh derivative of E_S.
There is a natural injection

```text
Ψ_S:HH²(A_S)_q → Q_q(S).                                   (9.2)
```

To construct it, a cocycle μ defines multiplication m+εμ on the free
S[ε]/(ε²)-module A_S[ε]. The Ext vanishing just proved lifts the selected
modules and maps, with the actual projectives at their labels. Their
Hom category is free over S[ε]/(ε²), by the same basis-lifting argument.
Lift its irreducible arrows. Their mesh errors are εz_Y.

The presentation by relations r_Y−εz_Y maps isomorphically onto that
Hom category. Its leading relations bound the filtration and make it
finite, its reduction is E_S, and the free target splits the map. The
kernel N then satisfies N=εN=ε²N=0. Changing the arrows by εf changes
z by Df. Uniqueness of module lifting identifies the choices, so this
defines Ψ_S. If its value is zero, arrow changes remove the errors,
the Hom category becomes constant, and restriction to its actual
projective corner trivializes the original algebra deformation. This
proves injectivity.

The coefficient inclusion sends an F-cochain to twice any lift over S.
It is compatible with the mesh comparison:

```text
HH²(A_F)_q  --Ψ_F-->  Q_q(F)
     | i_*                 | j
     v                     v
HH²(A_S)_q  --Ψ_S-->  Q_q(S),
```

where j sends a row tuple to twice any lift. To verify compatibility,
take module and map corrections for a first-order F-cocycle and use
twice their lifts over S. Every equation is linear in ε; multiplication
by two makes it depend only on the mod-two base matrices. Thus the
mesh errors are twice the original row tuple.

By the mesh calculation `2Q_q(S)=0`, so j=0. Injectivity of Ψ_S implies
i_*=0. The short exact sequence of cochain complexes

```text
0 → C*(A_F) --×2--> C*(A_S) → C*(A_F) → 0
```

now gives a surjective connecting map

```text
β:HH¹(A_F)_q → HH²(A_F)_q.                                 (9.3)
```

For a derivation D̄ and any cochain lift D,
`β(D̄)=(dD)/2`. Division here means the inverse of F≅2S, not division
inside S. All maps preserve fine weights.

### 9.4. Moving the representative onto zero products

Fix a residual character χ_i and a nonzero class of that weight over F.
Its extension to k is the nonzero line in (6.1); cohomology commutes
with this field extension. Choose a derivation D̄ mapping to it under β.
Its successor coefficients define a homomorphism G_{χ_i}→F. Freeness
in (8.7) lifts this homomorphism to G_{χ_i}→S.

Use the lifted coefficients to define D. Then dD vanishes on every
nonzero ray product over S, and is even everywhere because D̄ is a
derivation. Thus

```text
μ=(dD)/2
```

is an F-cocycle in the required nonzero class and is zero at every
nonzero product. At a zero pair its only possible contribution is a
middle successor insertion. By the local lemma its value belongs to
the span-product line of an active zero pair. This proves the promised
coverage assertion.

## 10. An associative family containing the original algebra

### 10.1. The indicator cocycles

Let Z be the set of active zero pairs. For z=(r,s)∈Z, let ε_z send
(r,s) to r*s and every other pair of basis rays to zero. For any
cochains μ,ν supported in these lines,

```text
μ(ν(a,b),c)=0,                 μ(a,ν(b,c))=0.               (10.1)
```

Indeed a nonzero value of ν is annihilated by both endpoint radicals.
If its product with the next input is nonzero, that pair is outside
the support of μ. If the product is zero, every middle insertion is
also zero and the pair is again outside that support.

The associative span-product table is `m_*=m+Σ_z ε_z`. Its structure
constants are zero or one, so its associativity holds over Z. By (10.1),
the all-ones cochain Σ_z ε_z is an integral cocycle.

For μ=Σ_z a_z ε_z, the cocycle equation on a radical triple is

```text
(dμ)(a,b,c)=aμ(b,c)−μ(ab,c)+μ(a,bc)−μ(a,b)c.
```

If abc≠0, every term is zero. Otherwise there are at most one positive
and one negative term:

| ab | bc | Remaining expression |
|---|---|---|
| 0 | 0 | aμ(b,c)−μ(a,b)c |
| 0 | nonzero | μ(a,bc)−μ(a,b)c |
| nonzero | 0 | aμ(b,c)−μ(ab,c) |
| nonzero | nonzero | μ(a,bc)−μ(ab,c) |

Each term is zero or one coefficient times a basis ray. Since the
all-ones cochain is an integral cocycle, the two terms are either both
zero or use the same ray. Every nontrivial constraint is therefore
just `a_z=a_{z′}`. Let E range over the equivalence classes generated
by these equalities, and set

```text
μ_E=Σ_{z∈E} ε_z.
```

These **indicator cocycles** freely span all supported cocycles over
every coefficient ring. This is a basis of the supported cocycles;
some indicators can still be ordinary Hochschild coboundaries.

Each μ_E has one fine character. For (r,s)∈E with middle vertex y it is
`ℓ(r*s)−ℓ(r)−ℓ(s)=ℓ(t_y)`, and the equality constraints preserve this
character. Its categorical degree is positive.

By Section 9, for every residual χ_i at least one indicator of weight
χ_i has nonzero Hochschild class. Choose one and call it μ_i. Distinct
residual characters give distinct selected indicators.

### 10.2. Associativity and binary fibres

On the free module with basis the nonzero rays of P define

```text
m_t=m+Σ_{i∈I} t_i μ_i.                                    (10.2)
```

This is associative over k[t_i]. In its associator the linear terms
vanish because the μ_i are cocycles, and the quadratic terms vanish
by (10.1). Every scalar fibre B_t is a positive deformation of A₀.
Section 4 supplies its selected lifted modules and their finite Hom
category E_t, with associated grading C and opposite projective corner B_t.

The local rings and their endpoint actions are exactly those of A₀.
Indeed an active zero pair has whole nonlocal inputs by Section 7;
none of the corrections changes a product with a local input. Thus
the local unit orbits, the endpoint subbimodule chains, and their
displayed ray representatives are unchanged.

Their ray multiplication is unchanged too. For n∈rad R_y, the
unchanged product r n is a linear combination of proper ray vectors.
Indicators vanish on pairs with a proper input, so (r n)s is unchanged.
The outside endpoint actions are unchanged as well; consequently

```text
R_x r(rad R_y)s R_z
```

is the same subspace in B_t as in A₀. A changed zero-pair product is a
multiple of r*s in this subspace, while nonzero ray products have not
changed. Therefore `ray(B_t)=P` for every scalar t. The direct
[ray-preservation lemma](notes/2026-09-20-080250-dimension-induction-removes-layered-ray-comparison.md), Section 2,
gives the full argument.

For any two-sided ideal I of B_t, each e_x I e_y is an endpoint subbimodule and hence a tail
of the same chain. The displayed vectors therefore give a basis
adapted to I. The idempotents e_x remain primitive because their
local rings are unchanged. At a binary point the multiplication table
has only coefficients zero and one, so these vectors form a normed
multiplicative ray basis, in particular adapted to every ordinary
radical power.

### 10.3. The parameter coordinates are diagonal

It remains to identify one binary fibre with the given A. Perform the
polynomial module lifting of Section 4 and put the category of selected
lifts in the normal form (5.1), making each linear correction homogeneous
for the fine weights. Let F_j(t) be its residual coordinate at component j.

These functions are polynomial, vanish at t=0, and have parameter
weight χ_j when t_i is assigned parameter weight χ_i. Equivalently,
assign the actual coefficient variable degree −χ_i so that (10.2)
is homogeneous; the coefficient at p_j then has degree −χ_j. There
are no parameter denominators because every correction uses a fixed
linear splitting over k.

Since the χ_i are part of an integer basis, the only monomial in the
t_i with parameter weight χ_j is t_j. Therefore

```text
F_j(t)=a_j t_j.
```

The tangent comparison (4.3) sends μ_j to the nonzero jth residual
line, so a_j≠0. If the original algebra has normal-form parameters
λ_j, take

```text
t_j=1 if λ_j≠0,             t_j=0 if λ_j=0.
```

The resulting form has exactly the same zero pattern as C(λ).
Section 5.2 gives an object-preserving isomorphism `E_t≅E` between
the category on the selected lifts and the original indecomposable category.
Their opposite corners at the projective labels are B_t and A, so
restricting this isomorphism gives `B_t≅A`. Transporting the displayed
basis proves the theorem for basic algebras in characteristic two.
Section 10.2 gives ray(A)≅ray(B_t)=P, including associativity, and
therefore W(ray(A))≅W(P) is free. This closes the induction.

This comparison is the initial-form bijection of Section 2.2.
The mesh normal-form transformations are filtered, and the remaining
same-support isomorphism rescales arrows. Thus the induced automorphism
of C preserves categorical degree and fixes objects. Every homogeneous
projective Hom component is at most one-dimensional, so each such line
is fixed. The map B_t→A consequently sends a displayed ray vector to
an element with the same initial line, up to a nonzero scalar.

### 10.4. Returning to the original nonbasic algebra

Let B be the basic algebra of a general A, and let n_x be the
multiplicities of the indecomposable projective types in its regular
module. Morita equivalence identifies A with the block algebra

```text
(x,y)-block: Mat_{n_x×n_y}(e_x B e_y).
```

For each basis element b in e_x B e_y take its single-entry matrices
E_{xα,yβ}(b). The product with E_{zγ,wδ}(c) is zero unless
(y,β)=(z,γ); in that case it is E_{xα,wδ}(bc). Hence it is zero or
one basis element. The diagonal identity matrices are primitive
orthogonal idempotents, and the radical powers have the same blocks
with e_x(rad B)ⁿe_y in place of e_xBe_y. Thus this basis is normed
and belongs to the original algebra with its original multiplicities.
The theorem follows in every characteristic. ∎

## 11. Supporting calculations and their scope

This section describes the two calculation inputs used in the proof.
The mesh calculation has a symbolic route and an exact finite-certificate
route for its exceptional word algebras. The local calculation uses the
same homogeneous-transfer and dimension argument for each forbidden
diagram; its remaining work is checking that the diagram is an actual
corner, quotient, or bimodule retract.

### 11.1. Why only periodic tree models contribute

Write the derivative D on literal paths before taking the mesh quotient.
An arrow occurs in at most two mesh rows; a marked correction path has
at most its first and last incidences. Elimination therefore runs along
finite chains and cycles, using unit pivots. Chains contribute no cokernel.
Closing an incidence cycle rotates the entire path and eventually
translates it. Such a cycle has only periodic vertices. Tracking the
contextual mesh relations through the same elimination gives an exact
identification of the cokernel with that in the quotient on periodic
vertices. This is the periodic-localization argument in
mesh deformations.

The periodic components have repetition-tree models. One constructs the
tree by lifting sectional paths from a fixed vertex: their local stars
lift bijectively, and a sectional path cannot be a term of a mesh
relation. Uniform nilpotence of the finite mesh category bounds their
lengths, so the tree Δ is finite. The repetition quiver ZΔ maps locally
bijectively onto the component and respects meshes. Its preprojective
path category is uniformly nilpotent.

Here is the dimension argument forcing Δ to be Dynkin. Let d_v be the
total dimension of its preprojective at v and let M=2I−Adj(Δ). The
first-arrow presentation gives `Md>0`. For every real vector z,

```text
zᵀMz = Σ_{edges uv} d_u d_v(z_u/d_u−z_v/d_v)²
       + Σ_v ((Md)_v/d_v) z_v² > 0        if z≠0.
```

Thus M is positive definite. An elementary tree analysis gives A,D,E:
degree at least four or two trivalent vertices already gives a
nonpositive vector; with one trivalent vertex and arm lengths a,b,c,
the Schur complement requires

```text
1/(a+1)+1/(b+1)+1/(c+1)>1.
```

The resulting finite list is D and E. The free orbit action on ZΔ is
generated by a translation τ^s followed by a tree automorphism ρ,
with the additional odd A fold treated by the same path calculation.

In a tree model, eliminate successive leaf peaks and cut at a branching
vertex. Arrow correction rows become cyclic-word relations, twisted by
ρ when the cut crosses the orbit identification. A return word of word
degree j has path degree 2j. To correct a mesh it must satisfy

```text
s divides j−1,
```

and its cyclic cuts are twisted by `ρ^{(1−j)/s}`. The resulting trace
module maps onto the correction cokernel. It is an upper presentation:
a nonzero trace class need not survive in every actual component.
Scalar gauges use unit rescalings throughout, so the same reductions
apply over Z/4 to the lift in Section 9.

### 11.2. The unbounded A and D families

For the non-two conclusion these families have a shorter calculation.
An ordinary A trace moves to a leaf and vanishes; a reflected trace
equals its negative. In D, the two short-arm returns have square zero,
so alternating words span. Ordinary rotation kills odd words, and the
long-arm power relation kills twice the remaining even class. With the
short-arm interchange, even words vanish and the surviving odd class
is again killed by the fixed long-arm relation and division by two.
The D₄ three-cycle has square-zero returns x,y,z with x+y+z=0;
its possible classes above path degree two rotate to squares. The odd
A fold gives e_j+e_(j−1)=0 around an odd cycle. Thus all positive
corrections vanish when two is invertible. The full uniform arguments
are in the [twisted calculations](notes/2026-09-07-104547-dynkin-orbit-mesh-vanishing.md),
Sections 3–7. The rest of this subsection records the additional
characteristic-two bounds.

For A, paths have rectangular normal forms R^aL^b with the endpoint
bounds imposed by the leaves. Moving a cut towards a leaf kills every
positive ordinary trace. In the reflected models and the odd fold,
the brick condition on object quotients forces a period larger than
the bound for a possible positive return correction. Hence these
models have no positive correction.

For D_n put N=n−2. The central return algebra is

```text
R_N=Z⟨x,y⟩/(x²,y²,(x+y)^N).
```

Its words are the two alternating words A_j,B_j in each degree j≤N,
with A_N+B_N=0 and all higher words zero. Ordinary cuts leave only
even j; swapping the two short arms leaves only odd j. The remaining
fixed-arm relation identifies twice the surviving class with zero.
The sheet condition leaves possible degrees

```text
j=1+(2t+1)s≤N,
```

with s odd for the identity action and s even for the arm swap.
The order-three action on D₄ contributes no correction.

The top return matrix in path degree 2N sends a vertex to itself when
N is even and to its short-arm interchange when N is odd. If N≥2s,
an object quotient of type D_{2s+2} gives a nonzero radical endomorphism
at every vertex, contrary to the brick property. Thus N<2s, leaving
only `j=s+1` and `s+1≤N<2s`. This proves the D row of the table in
Section 5 and the order-two annihilator used over S. The leaf reductions,
twisted cuts and return-matrix argument are given in
periodic mesh calculations
and characteristic-two calculations.

### 11.3. The exceptional integral tables

For m=3,4,5 define

```text
R_m=Z⟨x,y⟩/(x^m,y³,(x+y)²).
```

The variables are arm returns of path degree two. Let T_m be the
additive quotient by ordinary commutators and positive powers of the
three arm elements x,y,x+y. For m=3 also let T_θ be the quotient by
the twisted cuts `uv−vθ(u)`, where θ exchanges x and y, and positive
powers of the fixed arm x+y. The complete positive-degree tables are:

| Quotient | Nonzero word degrees and additive groups |
|---|---|
| T₃ | 2: Z/2; 3: Z/3 |
| T₄ | 2: Z/2; 3: Z/3; 4: Z/2; 8: Z/2 |
| T₅ | 2: Z/2; 3: Z/3; 4: Z/2; 5: Z/5; 8: Z/2; 9: Z/3; 14: Z/2 |
| T_θ | 1: Z/2; 2: Z/4; 5: Z/2 |

All unlisted positive degrees are zero. The free integral ranks of
R₃,R₄,R₅ are respectively 12,24,60, with top word degrees 5,8,14.
These tables can be proved by the integral word reductions in the
periodic-calculation sources, or by the
[exact exceptional certificate](../../results/multiplicative-basis-conceptual-proof/exceptional-trace-certificate-2026-09-19.md).

For Section 3.4 only the following smaller ordinary calculation is needed,
after inverting two:

```text
(T₅)_+ is spanned by [yx²], [yx⁴], [(yx³)(yx⁴)],
annihilated respectively by 3, 5, 3.
```

The maps R₅→R₄→R₃ give surjections of their ordinary trace quotients.
The last two displayed words contain x⁴ and hence vanish in both
smaller targets. Thus E₆ and E₇ need no separate ordinary calculation.
The reflected E₆ trace vanishes when two is invertible, by the short
word argument in the twisted-calculation source. This is the
[ordinary exceptional consolidation](notes/2026-09-19-221013-scalar-normalization-by-projective-supports-and-free-generators.md),
Section 6. The complete integral tables above are needed only for the
characteristic-two bounds and the modulo-four comparison.

The certificate checks both inclusions of the original and reduced
integer ideals, every overlap of its monic word rules, and closure of
the finite normal-word list. It then constructs all cyclic-context
relations and the reflected generator cuts and verifies the integer
eliminations. Thus its vanishing assertions include every higher word
degree, not just the degrees sampled during discovery. It also checks
the return recurrence

```text
U₀=I,   U₁=Adj,   U_{n+1}=Adj U_n−U_{n−1}
```

through degree four for D₄ and sixteen for E₇, with all matrices
nonnegative and terminal matrix I. The first-arrow inequality makes
these matrices lower bounds for the corresponding path dimensions;
the terminal identities give returns at every vertex.

To apply the tables, use s|(j−1). The odd-primary degrees j=3,5,9
allow only periods dividing 2,4,8. The D₄ deletion excludes periods
one and two; the E₇ deletion inside E₈ excludes four and eight.
The reflected order-four entry has j=2 and therefore period one,
which is excluded by the D₄ argument as well. The surviving possibilities
are exactly the exceptional rows in Section 5, each with at most one
line and an integral upper presentation killed by two. Outside
characteristic two none remain.

Over S, a correction component with zero reduction is zero, since
N=2N implies N=0. For the remaining components, the displayed integral
upper presentations tensor to modules killed by two and still surject
onto the correction modules. This proves `2Q_q(S)=0` for q>0.

The certificate's established scope is these three integral presentations,
one reflected trace, and two graph recurrences. The reduction from all
periodic components, the sheet condition and the deletion exclusions are
the mathematical arguments in Sections 11.1–11.3. Together they cover
all exceptional periods. The symbolic A and D calculations remain
uniform arguments for their unbounded families.

### 11.4. The remaining local diagrams

Besides the relation-free diagrams in Section 7, the endpoint-action
calculation uses two categories with one relation. Their complete
dimension counts are:

| Arrows and relation | Dimensions greater than one | (N,F,D) |
|---|---|---|
| u₀→u₁→u₂→u₃, u₀→v₀→v₂, u₂→v₂, u₁→v₁; the two u₀→v₂ paths agree | d(u₁)=d(u₂)=2 | (14,1,13) |
| u→c→d, u→u′, l→c→r, l_d→d; the path l→c→r is zero | d(c)=3, d(u)=d(d)=2 | (22,1,21) |

Every unlisted vertex has dimension one. Both satisfy N−F=D, and the
orbit argument excludes finite representation type. The homogeneous
factorization checks giving these categories are precisely the unequal
endpoint-action and opposite-controls proofs in the local-ray source.

Two further exclusions use radical-square-zero quotients. Give such
a quotient its path-length grading and retain labels v₀,v₁ of degrees
zero and one. The only nonidentity Hom spaces are the arrow spaces
from v₀ to w₁. Homogeneous transfer makes this bipartite path category
representation-finite if the quotient was. In the two needed cases
it contains the four-cycle:

* Loops at x,y and arrows in both directions give edges
  x₀→x₁, x₀→y₁, y₀→x₁, y₀→y₁.
* Arrows x→y, y→z, x→z and a loop at y give edges
  x₀→y₁, x₀→z₁, y₀→y₁, y₀→z₁.

The all-ones vector has N=D=4. This handles the radical-square-zero
steps in the two-object return and complementary-path arguments.

The retained local factorization work is therefore specific: endpoint
actions, one-sided whole contours, one-sided lengths and depth, primitive
returns, the B,L and R,B proper products, and the complementary path
forcing an endpoint return. Section 8 does not require a classification
of essential B contours. It uses the four-point crown directly to
compare their coefficient rows. The small cubic ray quotient is used
only to exclude depth one in Section 7.

### 11.5. Proof dependencies and supporting records

The branch outside characteristic two is

```text
almost split maps → graded meshes → elementary realization
  → scalar normalization → periodic vanishing → arrow corrections
  → A≅k ray(A).
```

The characteristic-two continuation combines the same mesh calculation
with the following additional arguments. The mesh calculation itself
depends only on the reconstructed category and its brick quotients;
the positive-deformation comparison identifies its parameters on the
projective corner.

```text
graded reconstruction → rays of A₀ → scalar normalization
                                             │
                   ┌─────────────────────────┴──────────────────┐
                   v                                            v
       positive deformation theory                    W(P) free; weights
                   │                                            │
       mesh parameters on the corner                local ray restrictions
                   │                                            │
                   v                                            v
       modulo-four Bockstein surjectivity           centralizer and crowns
                   │                                            │
                   └─────────────────┬──────────────────────────┘
                                     v
                    zero-product cocycle coverage
                                     v
                    indicator family and binary fibre
                                     v
                  ray(A)≅P and W(ray(A)) free
```

At the current dimension, W(P) is obtained directly from the cover.
The induction hypothesis supplies the ray comparison for the smaller
cubic quotient and scalar-group freeness for the smaller centralizer
quotient. The final ray comparison then closes the induction.
Deformation arguments lift a selected finite
family containing the actual projectives and recover the algebra from
their corner. Over F, evaluation and faithful scalar extension give
the required Hom and Ext statements. The modulo-four comparison
requires an injection over S; the first-order isomorphism over the
field identifies residual characters and the tangent coordinates of
the family.

The following records give the longer proofs at the interfaces condensed
above and preserve the provenance of the replacement arguments:

| Part of this proof | Supporting record |
|---|---|
| Graded meshes from ordinary almost split sequences | [Complement and radical-layer induction](notes/2026-09-20-090525-radical-layers-from-stable-monomorphisms.md) |
| Graded realization from socles and injective presentations | [Evaluation and injective recognition, Sections 1–3](notes/2026-09-20-082415-graded-realization-from-socles-and-injective-presentations.md) |
| Endpoint chains and initial-form ray bijection | [Projective-ray note, Sections 2–3](notes/2026-09-07-151801-projective-ray-comparison-without-zero-detection.md) |
| The mesh-walk cover | [Scalar-removal proof, Section 2](notes/2026-09-07-120830-scalar-removal-from-normalized-modules.md) |
| Dimension induction and final ray comparison | [Ray-preservation and dimension proof](notes/2026-09-20-080250-dimension-induction-removes-layered-ray-comparison.md) |
| Elementary scalar normalization and invariant basis | [Projective-support proof, Sections 1–4](notes/2026-09-19-221013-scalar-normalization-by-projective-supports-and-free-generators.md) |
| Local finite type and scalar automorphisms using only selected evaluations | [Finite projection and evaluation proof, Sections 1–4](notes/2026-09-20-071836-scalar-normalization-without-covering-density.md) |
| Integral coefficients, mesh weights and independent characters | [Object-value proof, Sections 2–5](notes/2026-09-19-222513-integral-weights-and-mesh-gradings-from-object-values.md) |
| Finite mesh flatness and coefficient families | [Finite flatness proof, Sections 1–3](notes/2026-09-19-230622-finite-flatness-and-mesh-normal-forms.md) |
| Direct arrow normalization and almost split Ext vanishing | [Direct normalization and Ext proof](notes/2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md) |
| Selected module lifts, prime-field evaluation, and direct preservation of the ray basis | [Selected-module proof, Sections 1–2](notes/2026-09-19-203657-selected-modules-and-the-cycle-part-of-lifting.md) |
| Finite homogeneous transfer and the exact exceptional option | [Homogeneous transfer and certificates](notes/2026-09-19-165652-direct-homogeneous-transfer-and-exceptional-certificates.md) |
| Two-sided ray algebra | [Centralizer quotient proof, Sections 1–3](notes/2026-09-19-175008-two-sided-successors-as-a-finite-type-quotient.md) |
| Free coefficient extension and minimal proper-product interface | [Four-point crown proof](notes/2026-09-19-193332-direct-coefficient-extension-by-four-point-crowns.md) |
| Coefficient lift, injective comparison and Bockstein coverage | [Modulo-four proof](notes/2026-09-19-171534-modulo-four-bocksteins-without-completion.md) |
| Zero-product family and identification of its coordinates | Indicator construction, parameter criterion |

This is an all-characteristic research proof assembly. The earlier
[direct correctness audit](notes/2026-09-19-210800-correctness-audit-of-the-simplified-proof.md)
records its argument checks, retained-input boundaries and exceptional
certificate replay. The later reconstruction, scalar, finite-deformation,
weight, dimension-induction, normalization, Ext and radical-layer replacements have
the author-side checks recorded in their supporting notes; they are outside
that audit's scope. The [September 20 direct audit](notes/2026-09-20-094329-correctness-audit-of-elementary-replacements.md)
checks these replacement arguments and their interfaces, finding no
invalidating error. It records one graded-classification explanation to
expand during integration and states the retained-calculation limits.
None of these checks is owner verification.
Audits of older assemblies retain their original scope.
