Date: 2026-09-19T22:25:13+09:00
Agent: Codex (GPT-6)
Status: proved/agent; author-side checks, without an independent audit

# Integral weights and mesh gradings from object values

The elementary scalar-normalization proof also supplies its integral
consequences. It gives a free presentation for additive weights, lifts
ray weights to mesh weights by extending values on objects, and makes
the residual characters explicit free-group coordinates. Thus the
common multiplicative-basis route can omit both the remaining homology
arguments for these statements and the root-of-unity construction of
compatible module gradings.

The input is the [projective-support scalar proof](2026-09-19-221013-scalar-normalization-by-projective-supports-and-free-generators.md).
Its universal mesh-walk cover, free deck group and projective evaluation
remain. We work over an algebraically closed field k, in arbitrary
characteristic, with right modules and left-to-right path composition.
Let C be a realized graded scalar mesh category, K its augmented walk
complex, C̃ the lifted category on the universal cover, G the deck
group, and L the opposite full category on the lifted projectives.
Work with one connected component.

The subsequent [finite-projection and evaluation argument](2026-09-20-071836-scalar-normalization-without-covering-density.md)
removes the density step retained in Section 1: a homogeneous bimodule
retraction gives local finite type, and the scalar input needs only
fully faithful selected evaluations. Sections 2–5 below apply unchanged
with that weaker input.

The later [dimension-induction proof](2026-09-20-080250-dimension-induction-removes-layered-ray-comparison.md)
removes the separate ray comparison retained below. Formula (3.1) is
first applied only to the current graded companion. The general-Q
assertion follows in simultaneous induction, and the smaller centralizer
quotient supplies exactly the earlier use needed by coefficient lifting.
That proof also treats the smaller cubic quotient and recovers the
initial-form ray comparison from the final indicator family.

In the common route C is realized by the retained graded realization
theorem. Outside characteristic two, the
[rigid-quotient argument](2026-09-19-213834-rigid-quotients-remove-realization-away-from-two.md)
has already identified C with the original module category, so no
separate realization is needed. Section 1 gives a useful change of
order before the integral argument.

## 1. Thinness follows from finite representation type

**Lemma 1.** Let T be a directed locally bounded k-category with
T(x,x)=k at every object. If its finite full subcategories are
representation-finite, then T is thin.

**Proof.** Its endomorphism rings are k. For distinct objects x,y,
at most one of T(x,y),T(y,x) is nonzero. The full two-object category
therefore has only its identities and one space of radical morphisms.
If that space had dimension at least two, a quotient would be the
two-arrow Kronecker category. The representations of dimension one at
each object with arrow maps 1 and λ, λ∈k, are pairwise nonisomorphic
and indecomposable. This contradicts representation-finiteness. ∎

Height on the mesh cover supplies directedness and the scalar
endomorphism rings required here.

The projective-evaluation proof in
[scalar removal from normalized modules](2026-09-07-120830-scalar-removal-from-normalized-modules.md),
Section 3, does not use thinness. The fibre Hom decomposition gives full
faithfulness, and the two fibre-sum identities give density using local
endomorphism rings and a finite subsum. Uniform path nilpotence then
shows that only finitely many indecomposables meet a fixed finite set;
fully faithful induction proves finite type of every finite full
subcategory of L. Lemma 1 now supplies thinness.

Consequently the scalar basis construction can start with the cover and
evaluation, without first proving endpoint chains or identifying rays.
The invariant upstairs basis descends to a basis of the projective
algebra: its morphism-line orbits are precisely the summands in the
fibre Hom decomposition. Two orbit representatives have unique
composable lifts after fixing the first source, so their product is
zero or another selected vector. The vectors are homogeneous, all
nonidentity ones have positive degree, and hence they span the radical.
Every radical power is spanned by their products and therefore by a
subset of the basis.

This proves normed basis existence before ray theory. The endpoint-chain
argument is still used to identify the basis with a ray transversal
for the standard-form conclusion, and in the characteristic-two local
geometry. The comparison between the original rays and the graded
companion is also retained where the common route needs it.

## 2. The universal additive weight group upstairs

For a thin category T let U(T) be the abelian group with one generator
[r] for every nonidentity nonzero morphism line and relations

```text
[rs]=[r]+[s] whenever rs≠0,
```

with identity symbols zero. Homomorphisms U(T)→M are exactly additive
weights with values in an abelian group M.

The source-extension proof in the projective-support note works over
every such M. Indeed its incidence-poset lemma has that scope. If s is
a source and P is the faithful support poset of rad T(s,−), choose
a root in each component D of P. Fix walks in P from that root to
each y, and let u_y be the corresponding signed sum of old symbols.
In U(T\{s}) the poset lemma gives [yz]=u_z−u_y. The new relations
are exactly solved by

```text
[sy]=c_D+u_y,    y∈D.
```

Thus this is an isomorphism of presented groups,

```text
U(T) ≅ U(T\{s}) ⊕ Z^{components of P},                 (2.1)
```

which preserves the old generators. The dual statement holds at a sink.
The finite convex exhaustion of L therefore makes U(L) a free abelian
group: at each step its chosen basis acquires free new generators.
This argument proves the integral presentation directly; it does not
infer integral freeness from divisibility of a scalar group.

Let X be the objects of L and write Z^(X) for the free abelian group
on them. There is a map

```text
∂:U(L)→Z^(X),       ∂[r:x→y]=e_y−e_x.
```

**Proposition 2.** This map identifies U(L) with

```text
I_X={Σ_x n_x e_x : finitely many n_x≠0 and Σ_x n_x=0}.
```

**Proof.** Connectivity shows that its image is I_X: differences of
vertices are sums of signed differences along walks of nonzero morphism
lines. To prove injectivity, suppose z≠0 lies in its kernel. Since
U(L) is free, choose a basis coordinate in which z has nonzero integer
coefficient m. Because k is infinite, there exists a∈k* with a^m≠1.
Sending that basis vector to a and all other basis vectors to one gives
a character U(L)→k* which does not kill z.

But Proposition 4 of the projective-support note proves that every such
character comes from object values. It therefore kills ker ∂, a
contradiction. ∎

It follows that **every additive weight on L with values in any abelian
group comes from object values**. Fix a base object x₀; a homomorphism
I_X→M gives the value at x from its value on e_x−e_(x₀).
This is the integral strengthening needed below. It uses only the
already proved k*-valued assertion and the explicit free presentation
(2.1); no other characteristic or coefficient-ring realization is used.

## 3. Integral weights downstairs

Use the invariant basis already constructed on L and its ray
identification downstairs, and write the projective algebra as kP.
Its additive scalar-weight group is

```text
W(P)=Z⟨[r]:r a nonidentity nonzero ray⟩
     /⟨[rs]−[r]−[s]:rs≠0⟩.
```

Every ray and every nonzero composable pair lift uniquely after fixing
the starting object. The presentation of W(P) is therefore the
presentation of U(L) with deck translates identified. In other words
it is the quotient by g u−u for g∈G, u∈U(L). Proposition 2
identifies this equivariantly with the corresponding quotient of I_X.

Choose one object x_v above each of the n projective labels downstairs,
and distinguish x₀=x_(v₀). In that quotient put

```text
z_v=[e_(x_v)−e_(x₀)]       (v≠v₀),
t_g=[e_(g x₀)−e_(x₀)]     (g∈G).
```

The deck relations give

```text
[e_(g x)−e_x]=t_g,      t_(gh)=t_g+t_h,
[e_(g x_v)−e_(x₀)]=z_v+t_g.
```

There are no other relations. To see this, every object has a unique
expression g x_v, since the action on objects is free. Send it to
e_v+[g] in Z^{n−1}⊕G_ab, with e_(v₀)=0, and extend additively
to differences. Applying a deck transformation adds the same [g]
to both endpoints of a difference, so the map is well defined on the
quotient. It is inverse to the map given by z_v and t_g. Consequently

```text
W(P) ≅ Z^{n−1} ⊕ G_ab.                                  (3.1)
```

The decomposition depends on the chosen lifts and base object. Its
conclusion that W(P) is free abelian does not: G is free.

For an arbitrary finite ray category Q with representation-finite kQ,
apply graded reconstruction and the established projective-ray comparison
to kQ. Its graded companion has ray category Q, so the preceding
argument proves W(Q) free. This is exactly the generality required for
the centralizer quotient in the characteristic-two coefficient proof.
It retains that ray comparison; it does not assume the module category
of kQ itself has already been normalized in characteristic two.

## 4. Lift weights by extending object values

Let H_Z be the group of integer ray weights on P and M_Z the group of
integer weights on ordinary mesh arrows and the added edges t_X,
satisfying

```text
w(σa)+w(a)=w(t_X)       for every a ending at X.
```

These weights grade the scalar mesh presentation. Restricting to its
homogeneous projective ray lines defines M_Z→H_Z.

**Proposition 3.** Restriction fits into the exact sequence

```text
0 → Z^{nonprojective objects of C} → M_Z → H_Z → 0,       (4.1)
```

where the first map is the difference of object values, set to zero
at the projectives.

**Proof of surjectivity.** Pull h∈H_Z back to L. By Proposition 2
there are integers b_x on its objects with

```text
h(r:x→y)=b_y−b_x.
```

Its deck invariance and the connectivity of L imply that
b_(gx)−b_x is independent of x. These constants define a homomorphism
G→Z. On the projective objects of C̃ set q_(P_x)=−b_x; the minus
sign accounts for the opposite projective category. Write c(g) for
their change under g.

Extend q to all objects of C̃: choose one lift of each nonprojective
label, assign it any integer, and put q_(gX)=q_X+c(g). Freeness of
the action on objects makes this well defined. Differences of q on
arrows and on t-edges are deck invariant, so descend to a mesh weight
w. At projectives a ray r:x→y is a map P_y→P_x and has weight

```text
q_(P_x)−q_(P_y)=b_y−b_x=h(r).
```

This proves surjectivity.

For the kernel, pull a mesh weight restricting to zero back to K̃.
Simple connectedness gives an object potential q. On every nonzero
projective Hom its difference is zero, so connectivity of L makes
q constant on all projective lifts. Subtract that constant. For every
g the function q_(gX)−q_X is constant on K̃, and its projective
value is zero; hence q is deck invariant. It descends to object values
on C, zero at projectives. Conversely these differences clearly lie
in the kernel. Their map is injective because each connected component
contains a projective. ∎

Choosing a lift for each of finitely many integer weights makes the
mesh presentation simultaneously graded by those weights and by its
categorical degree. Projective evaluation gives the compatible module
gradings, with the regular gradings at projectives. This construction
requires no roots of unity, semilinear intertwiners, eigenspace graph
or passage from a cyclic grading to an integer grading.

The familiar uniqueness assertion also has a short proof. For two
compatible h-gradings of one normalized module, decompose its identity
into h-homogeneous maps from the first grading to the second. Each
component has categorical degree zero and is therefore a scalar,
since End_0(M)=k. A nonzero component is a scalar identity and is
homogeneous, so the two gradings differ by its degree, a single shift.

## 5. Parameter characters are free generator coordinates

The exact sequence (4.1) makes the weight difference between a retained
path p_i and its mesh row independent of the chosen lift. Thus

```text
χ_i(h)=w(p_i)−w(t_(v_i))
```

is a well-defined element of the dual lattice Hom_Z(H_Z,Z).
By (3.1) this dual lattice is W(P), which is free.

There is no need to identify it with relative homology. A closed mesh
walk lifting from X to gX has weight q_(gX)−q_X=c(g). Its character
is therefore the corresponding coordinate of G_ab in (3.1), up to
the orientation sign coming from the opposite projective category.
Conjugating g by a path from a projective basepoint does not change
that coordinate.

The graph reduction of K already shows that each periodic component
contributes a separate circle and hence a member of a free basis of
G. For the retained residual path, p_i advances s_i+1 sheets and
t_(v_i) advances one, so their difference advances exactly one period
s_i. Therefore p_i t_(v_i)^(-1) is the corresponding circle generator.
The characters χ_i are signed distinct free basis vectors of the
G_ab summand. They form part of an integer basis, including in the
reflected cases. The categorical degree evaluates them as
χ_i(g_categorical)=2s_i>0, fixing the positive convention.

This preserves the existing parameter-independence and polynomial
diagonal-coordinate argument. Only its supporting proof has changed.

## 6. Scope and checks

The scalar construction and its integral and weight consequences now
use one mechanism: normalize scalars upstairs, identify additive
weights with object differences, and record deck changes by free
generators. Higher homology, first-homology vanishing, equivariant
resolutions and relative homology are unnecessary for these stages.
The separate general compatible-grading theorem remains valid and
reusable; it is no longer a prerequisite of the basis route.

The initial cover, graded mesh identification, common-route graded
realization, exceptional mesh calculations, and characteristic-two
local restrictions and Bockstein comparison remain. This result does
not remove Hochschild cohomology from the characteristic-two deformation
argument. The basis-first ordering in Section 1 does not remove ray
geometry where the standard-form or coefficient statements need it.

Author-side checks addressed the following interfaces. Thinness is
deduced only after local finite type, whose fibre-sum proof does not
use it. Formula (2.1) is a split integral presentation, which makes
character separation valid also in positive characteristic. The
object-difference identification is deck equivariant; the explicit
inverse in (3.1) checks all possible relations. Integer potentials
extend using a homomorphism G→Z, so no incompatible choices on an
object orbit are being made. The opposite-category sign is included
in (4.1). Compatible gradings are obtained from a simultaneous grading
of the actual mesh presentation. Finally, arbitrary Q uses its graded
companion and retained ray comparison, while the residual-character
argument uses the previously checked one-period displacement.

These are author-side checks of new arguments. Earlier independent or
direct audits do not automatically cover this replacement. No
computation or live manuscript edit is part of this checkpoint.

## Canonical implications

The common scalar, integral-weight and fine-weight stages now have
proofs using projective supports and object values, without their
previous homology and auxiliary module-gradability arguments. The
unified research assembly can use these proofs in every characteristic.
The characteristic-different-from-two normed-basis construction can
also precede endpoint and ray theory. The statements of the
multiplicative-basis theorems and their proved/agent status are unchanged.
