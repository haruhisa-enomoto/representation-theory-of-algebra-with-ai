Date: 2026-09-20T08:43:39+09:00
Agent: Codex (GPT-6)
Status: proved/agent; author-side proof checks, without an independent audit

# Direct arrow normalization and almost split Ext vanishing

Two arguments in the multiplicative-basis proof can be simplified.
Mesh normalization can correct arrows inside the category being normalized.
For a supplied higher presentation, one final ideal-generation argument
then identifies its defining ideal. This replaces the successive changes
of relation generators, including in the rigid-quotient proof outside
characteristic two. When the associated grading is already known, the
final ideal argument is unnecessary as well.

The extension vanishing used for module lifting has a direct proof from
an almost split sequence. It also gives the stronger bound
Extⁿ(M_i,M_j)_d=0 for d>−2n. The first simplification applies to the
non-two and common normal-form arguments; the second concerns the common
deformation stage. The periodic calculations and scalar cover remain.

We compose paths from left to right and use right modules.

## 1. Generators of an ideal are determined modulo its radical multiples

Let F=kQ/m^N, where Q is a finite quiver, m is its arrow ideal, and
N≥3. Suppose R_1,…,R_t∈m² generate an ideal I and their quadratic
parts r_1,…,r_t are linearly independent. All relations have specified
endpoints.

**Ideal-generation lemma.** If S_i∈I has quadratic part r_i for each i,
then I=(S_1,…,S_t).

**Proof.** Every element of I is a linear combination of the R_i modulo
mI+Im: in a contextual expression pR_iq, every nonidentity context puts
the term in that subspace. Independence of the r_i therefore gives

```text
I∩m³=mI+Im.
```

Consequently S_i−R_i∈mI+Im. For J=(S_i) we obtain
I=J+mI+Im. The bimodule I/J satisfies

```text
I/J=m(I/J)+(I/J)m.
```

Iteration kills it, since m is nilpotent: after 2N−1 iterations, every
term contains either N left or N right arrow factors. Hence I=J. ∎

This is the elementary bimodule form of Nakayama's lemma. Independence
of the quadratic parts is the hypothesis that makes the displayed
intersection equality valid. Nonempty scalar mesh relations satisfy it:
different rows have different terminal vertices, and each row is a
nonzero sum of distinct literal paths. An empty mesh row has no incoming
arrow at its terminal vertex and hence no possible higher parallel path;
it can be omitted in the mesh applications here.

## 2. Rigidity by correcting arrows in the quotient

Let C=kQ/(r_1,…,r_t) be finite-dimensional with independent homogeneous
quadratic relations. Choose N≥3 with C_d=0 for d≥N. For n≥3 let

```text
D_(n−1): ⊕_a C_(n−1)(source a,target a)
          → ⊕_i C_n(source r_i,target r_i)
```

be the derivative of the relations. Suppose it is surjective for
3≤n<N. Put

```text
F=kQ/m^N,       I=(r_i+u_i),       B=F/I,       u_i∈m³.
```

**Rigidity lemma.** B≅C by a filtered isomorphism fixing the objects and
the initial arrows. Equality gr B=C is not an assumption.

**Proof.** Write J=mB and b_a for the current arrow images. The leading
quadratic relations give a surjection π:C→gr_J B. Initially
r_i(b)∈J³. Suppose all these values lie in J^n. Lift their degree-n
classes through π to a tuple v in the target of D_(n−1), and choose f
with D_(n−1)f=v. Represent f_a by parallel paths of length n−1 and
evaluate those paths at the current arrows. Replace

```text
b_a by b_a−f_a(b).
```

On J^n/J^(n+1), the change of the relation values is −π(Df), so their
new values belong to J^(n+1). Two corrections in a quadratic relation
have degree 2n−2≥n+1. Every step leaves the initial arrows unchanged.
After n=N−1 all quadratic relations hold exactly in B.

Choose lifts of the final b_a to F, congruent to a modulo m². They
define an automorphism Φ of F: on its finite graded vector space the
substitution is the identity plus a strictly degree-raising map, with
a finite inverse. Exactness of the corrected relations says

```text
Φ(r_i)∈I,           Φ(r_i)≡r_i mod m³.
```

The ideal-generation lemma gives I=(Φ(r_i)). Thus
B≅F/(r_i)=C. ∎

The arrow correction uses only the surjection C→gr B, since both
relation values and their derivatives pass through it. The final
ideal-generation lemma supplies the missing injectivity. Merely obtaining
a surjection C→B would not prove rigidity.

This applies to all five forbidden D₄/E₇ quotients in
[the non-two proof](2026-09-19-213834-rigid-quotients-remove-realization-away-from-two.md),
Section 3. Their nonempty mesh rows are independent. Their derivative
surjectivity is supplied by the same existing calculations, so their
transfer to the original module category is unchanged. The previous
relation-row correction at each degree is replaced by the one final
Nakayama argument.

The same method retains residual terms. Choose homogeneous path tuples
p_α whose degree-n classes span coker D_(n−1). At stage n subtract the
corresponding scalar combination of p_α with degree n and correct the
remaining derivative term by arrows. A previously retained word of
degree d≥3 changes only in degree at least n+d−2≥n+1. At termination,
the corrected relations r_i−Σ_α λ_α(p_α)_i vanish in B. Their lifts
under Φ have quadratic parts r_i, so the ideal-generation lemma again
identifies the ideal. This proves the finite residual normal form for
a supplied higher presentation, without assuming its flatness.

## 3. With a known associated grading, normalization is shorter still

Let E be a finite-dimensional category with radical J and a specified
object-fixing identification gr_J E=C. Choose initial arrow lifts in E,
and use the same residual representatives p_α. At stage n the error

```text
r_i(b)−Σ_(deg p_α<n) λ_α(p_α)_i(b)
```

lies in J^n. Its class is an element of C_n. Subtract its residual
component and correct its derivative component by arrows, as in Section 2.
The two degree estimates there preserve all earlier choices. Since J^N=0,
the corrected relations hold exactly after finitely many steps.

The resulting arrows give a surjection

```text
B_λ=kQ/(m^(N+1), r_i−Σ_α λ_α(p_α)_i) → E.
```

The leading relations and this map give surjections

```text
C → gr B_λ → gr E=C
```

whose composite is the specified identity: it is the identity on arrows,
which generate C. Both maps are therefore isomorphisms, and finite
filtrations give B_λ≅E. Surjectivity on filtration steps follows because
the chosen arrows generate each J^n modulo J^(n+1), then by finite
descending induction generate J^n itself.

If there are no residual representatives, the corrected arrows directly
give C→E, with the same conclusion. A preliminary higher presentation
of E and the ideal-generation lemma are both unnecessary in this case.
In particular this is the shortest route for the final normalization
of the original module category in characteristic different from two.

Section 5.1 of the common proof can use this argument for the original
category and for each category of selected lifted modules. The flatness
theorem remains necessary for arbitrary members of the mesh family and
its coefficient-ring versions; the particular category E here already
comes with its associated grading.

For a polynomial family with fixed associated grading C⊗k[t], choose
fixed linear splittings of the derivatives and residual coordinates over
k. The successive arrow corrections are then polynomial. The same
associated-graded surjections identify the resulting presentation over
k[t], so this argument also preserves the polynomial-coordinate input
used later in the proof.

## 4. Ext vanishing from one almost split sequence

Let A₀ be a basic representation-finite algebra over algebraically closed
k, with normalized graded indecomposables M_i, including the regularly
graded projectives, such that

```text
Hom(M_i,M_j)_d=0 for d<0,
Hom(M_i,M_j)_0=δ_ij k.
```

Assume their graded Hom category is generated in degree one with its
homogeneous mesh presentation. These are the hypotheses of claim 15.
A shift ⟨a⟩ adds a to vector degrees. Thus a degree-zero map
M⟨a⟩→N⟨b⟩ has underlying degree a−b.

**Ext bound.** For every n≥1,

```text
Extⁿ_(A₀)(M_i,M_j)_d=0 whenever d>−2n.                 (4.1)
```

**Proof in degree one.** A nonprojective M_i has the graded almost split
sequence obtained by evaluating its mesh:

```text
0 → M_(τi)⟨2⟩ → ⊕_(Y→i) M_Y⟨1⟩ → M_i → 0.        (4.2)
```

Both maps have degree zero, since mesh arrows have degree one. Suppose
a class with d≥−1 is represented by a nonsplit graded extension

```text
0 → M_j⟨−d⟩ → X → M_i → 0.
```

It is nonsplit after forgetting the grading as well: the degree-zero
part of any ungraded section would be a graded section. The epimorphism
X→M_i therefore factors through the right almost split map in (4.2).
Taking the degree-zero part of a factorization makes it graded. The
induced map on kernels is

```text
M_j⟨−d⟩ → M_(τi)⟨2⟩,
```

and is zero because its underlying degree −d−2 is negative. The
factorization consequently passes through M_i and gives a section of
the right map in (4.2), a contradiction. For projective M_i the Ext
group is zero directly. This proves (4.1) for n=1.

**Higher degrees.** Every graded module is a direct sum of shifts of the
M_i. For completeness, decompose a graded indecomposable ungraded into
the M_i and take homogeneous parts of a splitting of its identity. One
degree-zero composite is invertible by locality of its graded
endomorphism ring. It identifies the module with a graded summand of a
shift of one M_i; ungraded indecomposability of M_i makes it the whole
shift.

In a minimal graded projective cover of a nonprojective normalized M_i,
each summand P⟨a⟩ has a≥1: its nonzero map to M_i is radical, so its
underlying degree is positive. Write a summand of the kernel as M_l⟨b⟩.
Every nonzero component of its inclusion into P⟨a⟩ is radical too.
Otherwise a component is a homogeneous scalar isomorphism and splits
off a nonzero summand inside the cover's kernel, contradicting minimality.
Hence b−a≥1, and b≥2.

Induction gives that Ω^r M_i is a sum of M_l⟨b⟩ with b≥2r; projective
summands contribute zero to the next syzygy. Dimension shifting reduces
Extⁿ(M_i,M_j)_d to terms

```text
Ext¹(M_l⟨b⟩,M_j)_d=Ext¹(M_l,M_j)_(d+b),
b≥2(n−1).
```

If d>−2n, then d+b>−2, and the degree-one result kills these terms. ∎

The common module-lifting argument only needs d≥0. For that weaker
conclusion, its original observation that syzygy shifts are nonnegative
already suffices. Thus the main proof can use the short almost split
argument without adding the stronger minimality estimates.

## 5. Provenance, scope and checks

Direct correction inside a category with known associated grading is
already the argument of
[periodic localization](2026-09-07-095230-periodic-localization-of-mesh-corrections.md),
Section 4. The residual version is also present in the proof of the
normal-form proposition in
positive deformations.
Section 3 restores that shorter argument with a finite cutoff. Sections
1–2 supply the final ideal-generation step allowing the same method in
the stronger rigidity application, where the associated grading is not
known. The earlier general row proof remains available for lists of
quadratic relations without the independence hypothesis.

Section 4 replaces the middle-term decomposition in
[positive extension vanishing](2026-09-07-163622-positive-deformations-and-a-multiplicative-candidate.md),
Section 2, and strengthens its bound. It uses the existing mesh sequence
and elementary factorization, without an Auslander–Reiten duality formula.

Author-side checks covered independence of the mesh rows, both sides in
the nilpotence argument, descent of derivatives through C→gr B, the
automorphism of the finite path algebra, preservation of retained terms,
strictness of the final filtered surjection, polynomial dependence with
fixed associated grading, the shifts in (4.2), and minimality in the
syzygy estimate. No computation or independent audit is claimed.

## Canonical implications

Claims 1 and 11 gain the direct finite normalization proof. Claim 15
strengthens its Ext vanishing to d>−2n, with its lifting and completeness
conclusions unchanged. Sections 4.1 and 5.1 of the common research
assembly use the shorter arguments. The non-two proof retains its five
rigid forbidden quotients, now with the final Nakayama argument replacing
successive relation-row changes. The graded-mesh theorem, periodic
calculations, scalar cover and characteristic-two local arguments remain.
