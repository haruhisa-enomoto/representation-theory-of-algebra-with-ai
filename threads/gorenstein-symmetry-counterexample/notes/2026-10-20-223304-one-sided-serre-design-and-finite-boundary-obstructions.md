# One-sided Serre duality: an abstract model and its finite-boundary obstructions

Date: 2026-10-20T22:33:04+09:00
Agent: /root
Status: proved/agent for the deductions and categorical model below; not independently audited or owner-checked. The Serre reformulation is standard. No GSC counterexample or novelty claim.
Scope: finite-dimensional algebras over any field, and the explicitly specified Hom-finite triangulated categories.

## Scope of the investigation

Owner direction (2026-10-20, discussion of using ARC's conceptual engineering
idea for GSC), verbatim:

> I am not sure but I am saying "using the core conceptual idea", not saying "use bimodule construction and similar algebra".

After the proposal to design one terminating regular side and one surviving
opposite obstruction before choosing an algebra construction, the owner said:

> Okay good. Attack that question

Interpretation (agent): investigate the homological mechanism itself. This is
a directed investigation within the existing GSC thread, not a new dimension
search, a manuscript instruction, or a change to other campaigns.

The resulting attack tests a categorical design: make the forward duality
representable by finite objects, while its inverse requires an infinite
complex. This design works on an infinite ray. Two finite replacements restore
symmetry, and an adjoint obstruction explains a wider class of failed
replacements. The missing datum remains a finite-dimensional realization.

## 1. The exact categorical target

Use right modules, set D=Hom_k(-,k), and put C=K^b(proj-A). A right Serre
functor S on a Hom-finite category means natural isomorphisms

```text
D Hom_C(P,Q) ≅ Hom_C(Q,SP).
```

It is fully faithful; it is not assumed essentially surjective. For a
finite-dimensional algebra A,

```text
id(_A A)<∞
    iff DA is perfect as a right A-module
    iff ν=- tensor_A^L DA restricts to an endofunctor of C.
```

In this case ν is a right Serre functor, with essential image

```text
im ν = K^b(inj-A) = thick_C(DA).
```

The projective-to-injective Nakayama equivalence proves the image assertion.
The inclusion into C uses the displayed one-sided finiteness assumption.
The usual Hom-duality on bounded projective complexes proves the Serre
pairing. Finally,

```text
id(A_A)<∞
    iff A belongs to thick_C(DA)
    iff ν is essentially surjective.
```

Thus a GSC counterexample is equivalent to a proper fully faithful right
Serre endofunctor of the perfect category of an ordinary finite-dimensional
algebra. This is an equivalent-strength formulation, not a solution.

The standard two-sided Serre characterization for proper dg algebras is
also stated and proved by Goodbody, *Reflecting Perfection for Finite
Dimensional Differential Graded Algebras*, arXiv:2310.02833v2,
`source/main.tex`, lines 533–563. The source was fetched and read in this
session. It does not assert that a right Serre functor alone is an
equivalence. The same right-Nakayama formulation already appears locally
in `gorenstein-symmetry-proof`, note
`2026-09-08-210542-euler-matrix-strong-nakayama-and-nonsplit-correction.md`,
Section 4.

## 2. A left adjoint rules out the desired asymmetry

**Proposition.** Let C be a Hom-finite triangulated category and S an exact
right Serre functor. If S has a left adjoint L:C→C, then S is an equivalence.

First, Serre duality gives full faithfulness:

```text
Hom(SX,SY) ≅ D Hom(Y,SX) ≅ D D Hom(X,Y).
```

Consider the unit Y→SLY of L⊣S and complete it to a triangle with cone Z.
For every X and shift, precomposition with this unit gives an isomorphism

```text
Hom(SLY,SX) → Hom(Y,SX),
```

by adjunction and full faithfulness. Consequently Hom(Z,SX[n])=0 for
every X,n. Serre duality gives Hom(X[n],Z)=0 for every X,n, so Z=0.
Every Y is therefore in the image of S.

Equivalently, the left orthogonal of im S is zero. Its image cannot be a
proper left-admissible subcategory.

This has a construction-level consequence. In an enhanced setting, exact
functors with left adjoints remaining inside the chosen perfect category
are closed under finite sums, compositions, shifts, and cones of natural
transformations. For a triangle F→G→H, the triangle of left adjoints is
H^L→G^L→F^L. Therefore a functor assembled by these operations cannot become
a proper right Serre functor.

This restriction is on the actual adjoints inside C. An adjoint on an
unbounded derived category may fail to preserve perfect objects. A finite
bimodule or a finite-looking formula alone does not imply the hypothesis.
Nor does the proposition prohibit changing the category so that the
adjoint ceases to preserve it. These are precisely the distinctions that
a proposed realization must retain.

## 3. A right-admissible missing part must have zero Grothendieck group

There is a separate obstruction to preserving an ARC-like degree-zero
survivor in an admissible complement.

**Proposition.** Suppose C is a proper idempotent-complete triangulated
category, K_0(C) is a finitely generated free abelian group, and S is a
fully faithful exact endofunctor with a right adjoint R. Put

```text
N = (im S)^perp = ker R.
```

Then K_0(N)=0. If S is not essentially surjective, N is nonzero, but it
contains no nonzero object X with Hom(X,X[n])=0 for every n≠0.

Here proper means that the sum of the dimensions of all shifted Hom
spaces between any two fixed objects is finite.

The counit triangle

```text
SRY → Y → QY
```

has QY in N. Indeed applying R makes the first arrow an isomorphism,
because RS≅Id. These triangles give the semiorthogonal decomposition
with pieces im S and N, and therefore

```text
K_0(C) ≅ K_0(im S) ⊕ K_0(N)
       ≅ K_0(C) ⊕ K_0(N).
```

The summands of a finitely generated free abelian group are free. Comparing
ranks proves K_0(N)=0. If N=0 the counit triangles make S essentially
surjective.

Properness gives a well-defined integer Euler pairing on K_0(N). Since
this group is zero, every X in N has

```text
sum_n (-1)^n dim_k Hom(X,X[n]) = 0.
```

For a nonzero object with self-Hom concentrated in degree zero, this sum
would be dim End(X)>0, a contradiction.

Apply this to C=K^b(proj-A), whose K_0 is free on the indecomposable
projectives. If a hypothetical asymmetric Nakayama functor has a right
adjoint preserving C, its nonzero orthogonal complement must have zero
K_0 and cannot contain an exceptional object, or a self-orthogonal ordinary
module that is perfect. This conclusion does not assume a nonsingular
Cartan matrix.

The right-adjoint hypothesis is essential to this deduction. Without it,
one cannot identify the missing objects with an admissible complement or
infer this K_0 vanishing. In particular no such conclusion about the
Verdier quotient is asserted for an arbitrary hypothetical GSC
counterexample.

For ARC, retaining an object with nonzero degree-zero endomorphisms and
no nonzero shifted self-Hom is the desired outcome. In the admissible
complement considered here, exactly that pattern is impossible. A missing
object would instead need other self-Hom groups whose Euler contributions
cancel its identities, or the missing part would have to lack this
admissible description.

## 4. An explicit abstract model with the desired one-sidedness

Let P be the k-linear additive category generated by objects P_i, i≥0,
with

```text
Hom(P_i,P_j) = k if j=i or j=i+1, and 0 otherwise.
```

The endomorphism generators are identities. Write a_i:P_i→P_(i+1)
for the other generators, and impose a_(i+1)a_i=0. Take
C_infty=K^b(P), with idempotents split.

Translation S(P_i)=P_(i+1), S(a_i)=a_(i+1), is a right Serre functor.
Define the trace Hom(P_i,SP_i)→k by a_i↦1. The composition pairing

```text
Hom(P_i,P_j) × Hom(P_j,P_(i+1)) → k
```

is perfect: the only nonzero cases pair an identity with an arrow, in
either order. Compatibility with composition proves naturality.
The induced duality on bounded Hom complexes extends the pairing to
K^b(P), with the usual complex signs, and then to its summands.

S is not essentially surjective. Every object in its image is built from
P_i with i≥1, and Hom(P_i,P_0)=0 for these i. Thus P_0 cannot be in
the image.

This category is proper: between two bounded finite-support complexes,
the Hom complex is bounded and finite-dimensional. S has a right adjoint,
given on the generators by R(P_0)=0 and R(P_i)=P_(i−1) for i>0.
The missing complement is thick(P_0)≅Perf(k).

This does not contradict Section 3: K_0(C_infty) is the direct sum of
countably many copies of Z. More directly, C_infty has no classical
generator. Any object belongs to the thick category on P_0,...,P_N for
some N. Objects of that category have zero Hom from P_(N+1), whereas
End(P_(N+1))≠0. Finite cones, shifts, sums, and summands of the proposed
generator therefore cannot generate P_(N+1).

The model is not an ordinary finite-dimensional algebra counterexample,
nor a proper dg algebra with one classical generator. It does exhibit
the requested mechanism without using the ARC triangular construction:
every forward dual is a finite object, while the backward dual at the
boundary is unavailable among finite complexes.

## 5. Two finite replacements and why they fail

### Finite truncation restores the missing dual by a long complex

Let C_N=K^b(add(P_0,...,P_N)), N≥1. It is the perfect category of a
finite radical-square-zero line algebra, up to the convention for opposites.
Its right Serre functor S_N satisfies

```text
S_N(P_i)=P_(i+1)                       (i<N),
S_N(P_N)=K_N=[P_0→P_1→...→P_N],       degrees -N,...,0.
```

The formula at the boundary is forced by representability. Applying
Hom(P_j,-) to K_N gives two adjacent copies of k with identity
differential for j<N, and k in degree zero for j=N. It therefore
represents the dual of Hom(P_N,-) on the projective generators and
their bounded complexes. The other representers are the indicated
P_(i+1).

The image of S_N contains P_1,...,P_N and K_N. Removing the later
terms of K_N by its finite filtration shows that it generates P_0 as
well. The image is thick, so S_N is an equivalence.

The inverse image of P_0 is

```text
S_N^(-1)(P_0)=K_N[-N]=[P_0→P_1→...→P_N], degrees 0,...,N.
```

One checks this by applying Hom(-,P_j): the result is k in degree zero
for j=0 and acyclic for j>0. This is the left Serre representing
property. The complex is minimal, since all differentials are radical
maps, so its projective support interval cannot be shortened by a
homotopy equivalence.

As N grows, the backward representative becomes arbitrarily long.
On the infinite ray it becomes an unbounded complex, outside C_infty.
Each finite cap instead restores symmetry. Thus arbitrary finite delay
does not produce one-sided nontermination in one finite algebra.

### Finite orbit folding also restores surjectivity

Let C be generated thickly by a finite collection of indecomposable
objects G_1,...,G_s, pairwise nonisomorphic up to shift. Suppose a fully
faithful exact endofunctor S sends each G_i to a shift of one of these
generators. Full faithfulness reflects isomorphisms, so the resulting
map on their shift-isomorphism classes is injective and hence a
permutation. Every generator has a preimage, so S is essentially
surjective.

Consequently identifying the ray with finitely many generating objects
up to shift loses the desired asymmetry. This does not cover general
relations expressing forward images as complexes.

## 6. Consequence for the attack

The categorical design is coherent, but the example loses the finite
generator required for a finite-dimensional algebra. The two attempted
finite realizations fail for explicit reasons: a cap supplies the missing
long dual, and a finite orbit folding supplies a preimage.

A successful design must retain forward dual representability while
preventing a compact backward representative. If it is implemented by
functors on a fixed perfect category, the missing left adjoint cannot
silently be supplied by the construction. If its missing part is a
right-admissible complement, that complement must be nonzero with zero
K_0 and cannot be an ARC-style self-orthogonal survivor.

The existing phantom and nonadmissible-closure routes in claims 35–47
already address related difficulties; this note does not claim that
those old constructions now work. In particular it does not prescribe
another bimodule family or assert that the abstract ray can be
compressed. No finite-dimensional A with exactly one finite regular
injective dimension has been obtained.

## Canonical implications

Record the adjoint and finite-K_0 obstructions as one reusable categorical
criterion. The ray and its finite caps are explanatory test constructions,
not new conjecture counterexamples or separate catalog milestones.
Link this directed investigation from the ledger and active map without
changing the existing campaign's scope or status.

No QPA calculation, independent proof audit, manuscript edit, or data/
output was performed.
