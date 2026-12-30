# One orbit of counterexamples with universal forward limits and a unique backward limit

Date: 2026-12-24T13:50:38+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This combines the construction of a counterexample with the
original question about limits of representations. For a nonzero
finite module M over a finite-dimensional algebra write

    h_M(Y)=dim Hom(M,Y) / dim M

on all finite targets. Use pointwise convergence. Write s for
one step of minimal syzygy on these profiles, with normalization
afterward. It is continuous where the resulting size is nonzero,
by the projective cover and the first Ext sequence. We use
left modules. All the algebras and all the finite modules
in the construction are fixed before selecting any limits.

## 1. Statement

Over every field there is a connected symmetric algebra R with
a one-dimensional nonprojective simple U as follows.

1. The **only** indecomposable nonprojective counterexamples
   to Tachikawa II, equivalently to Auslander–Reiten here, are
   Ω^j U for j∈ℤ. They are absolutely indecomposable and
   pairwise nonisomorphic. Write 𝒞=thick(U) in the stable
   category. It is exactly the subcategory of eventual
   self-Ext vanishing and is equivalent to the perfect
   category of the dual numbers with generator in degree −1.
2. The profiles of ΩⁿU, n→+∞, contain in their subsequential
   limits a copy of every compact metric space with a
   homeomorphism, on which s is that homeomorphism. The
   normalized dimension vectors still converge. More precisely
   for the horizontal shift τ on Σ={0,1}^{ℤ²} there is an
   affine homeomorphism Φ of the probability measures on Σ
   onto a subset of the limits with sΦ=Φτ (pushforward on
   measures). For every μ there are n_i→∞ with

       h_{Ω^{n_i+j} U} → Φ(τ^j μ)       for every fixed j∈ℤ.

3. In the other direction h_{Ω^{−n} N} for n→+∞ converges to
   **one common limit** h₋ for every nonprojective N, including
   U. In the forward direction h_{Ωⁿ M} converges to a common
   h₊ whenever M lies outside 𝒞. Both are fixed by s.
4. The three size factors can be separated arbitrarily far.
   For some integer b>1 and real λ>b, the forward factors
   on Φ, at h₊ and at h₋ are b, λ and 1/λ respectively.
   We may require b and λ/b to exceed any prescribed constants.
   Outside 𝒞 every pair with first argument M and arbitrary
   nonprojective second argument N satisfies

       dim Ext^i_R(M,N) / λ^i → a(M) b'(N) > 0.

   Thus the leading coefficients for all such pairs factor
   as a column times a row. The two factors do not depend
   on the other member of the pair.

In particular an exponential estimate of size, or even all
the individual vertex proportions of a module along this
orbit, need not show the difference between the dynamics
of one forward convergent subsequence and another. The
large family of limits here comes from repeatedly taking
**one particular** kernel of a projective cover, on an
algebra with only one orbit of counterexamples.

## 2. Starting with the forward motion

Take K,S from [the construction using the two readings of a
cycle](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md), passing to the connected basic
block. Take H,N from [the three-simple implementation of
polynomial substitution](2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md#5-the-forward-orbit-of-one-simple)
using the [universal tuple](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md). Use b
larger than dim K and the exponential bound for the terms
and duals of the resolution of S, and as large as desired.
Put

    A₀=K⊗H,                 U=S⊠N.

The [two-sided calculation for a single injective
simple](2026-12-24-122801-one-injective-simple-and-all-the-tilting-complements-on-the-other-side.md#3-building-the-algebra)
applies. We will use these exact conclusions of that proof.

* The normalized Hom profiles of Ωⁿ_{A₀} U have the property
  in part 2 of the statement.
* For their minimal resolution P_n, the projective classes
  [P_n]/b^n converge in the split projective group tensored
  with ℝ to a nonzero positive class. The dimensions
  |Ωⁿ_{A₀} U|/b^n have a positive limit.

Next use [isolation at a single sink](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md#1-construction-and-result)
with these K,H and V₁=0 there. The hypotheses at the second
vertex hold by the description of the projective at the
source of H and the zero actions of the loops at 0.
Denote the result by A, its sink by c and the idempotent
at U by p. The module U over A is the inflation of the
one over A₀, also its induction since the positive and
ordinary tensors at the sink vanish. In particular no
projective at c occurs in its minimal resolution.

Now take Γ as in [the single-orbit construction](2026-12-24-134214-a-symmetric-algebra-with-one-orbit-of-indecomposable-counterexamples.md#1-construction-and-result)
from A, with q=1−p. The module U is again induced, with
the same resolution labels and no c-projective. The algebra
Γ is symmetric, and we have the full classification in
part 1 over Γ by that theorem.

## 3. A last modification at the sink label

Let T be the one-dimensional simple of Γ at c. Its first
self-Ext has dimension at least two. Indeed the copies of
Aq ⊗ qA in the first ideal give independent c-to-c classes
modulo radical square, since c belongs to q and reducing
both outer factors to their tops leaves those copies.
These classes persist by the projection back from the
symmetric trivial extension. In particular the socle line
at c is in the radical square. Otherwise rad² Γc would
be zero by essentiality of the simple socle, and the
radical would be a semisimple submodule of dimension at
most one. The same loop count holds on dividing out the
socle line.

Apply [the common-limit construction](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#1-operation-and-theorem)
to Γ at c with r≥100 (dim Γ)² as large as needed, and call
the result R. Its new loops satisfy x_i x_j=δ_{ij} s_c
where s_c is the trace-dual socle element. In this paragraph
s_c denotes an element of the algebra, unrelated to the
profile operation s. The size factor λ in that theorem
exceeds r+1. The new algebra is connected and symmetric.

As a Γ-bimodule R is a direct sum of Γ and r simple terms
supported on c at both sides. Thus R ⊗ᴸ_Γ U=U, since the
minimal resolution of U has no c-projectives, and again
the induced resolution is minimal. In particular the simple
has not changed and all its positive self-Ext still vanish.
Its thick subcategory still has the dual-number description,
by the complete-resolution calculation of
[§4 of the classification](2026-12-24-134214-a-symmetric-algebra-with-one-orbit-of-indecomposable-counterexamples.md#4-identifying-the-category-and-its-rigid-objects).
It remains to see why the added loops introduce no other
counterexamples.

## 4. Exactly which modules avoid the vertex?

For any left R-module M, count the copies of Rc in its
minimal projectives of high degree. If this count eventually
vanishes, the tail consists entirely of projectives at other
vertices and maps between them. Those projectives restrict
to the unchanged projectives of Γ, with every new x_i
acting by zero. Indeed the new vectors in (1) of the
common-limit construction are supported at c on both sides,
and kill the old radical. It follows that a sufficiently
high syzygy X of M has this same tail as its **minimal**
Γ-resolution and R ⊗ᴸ_Γ X=X.

Over Γ a nonprojective outside thick(U) cannot have such
a tail. The [positive growth proof](2026-12-24-134214-a-symmetric-algebra-with-one-orbit-of-indecomposable-counterexamples.md#2-either-growth-or-exactness-on-the-positive-end)
and the [multiplicity estimate](2026-12-24-133236-a-symmetric-algebra-where-every-pair-of-nonprojectives-has-large-high-ext.md#4-many-copies-of-every-unselected-simple)
give high positive multiplicities at **every** unselected
simple, in particular T. So X lies in thick(U) over Γ.
In the singularity categories, induction applies on the
subcategory of objects with bounded derived induction.
It is exact there, taking perfects to perfects, and its
domain contains thick(U) since it contains U. Hence X and
then M lie in 𝒞 over R. Conversely avoidance is eventual
vanishing of Ext to T. This is thick stably, and U has it.
Thus the modules with eventually zero count are exactly 𝒞.

The same reasoning on the right shows that **no** nonprojective
right module can eventually avoid c. In fact the negative
tail estimate over Γ applies to every left nonprojective,
and gives exponential growth of the c-multiplicity on that
end. Right projective resolutions correspond to left injective
resolutions by duality. If a sufficiently high right syzygy
over R became projective on restriction with the entire
indicated tail unchanged, then the resolution over R would
terminate too.

The common-limit theorem now proves parts 3 and 4 concerning
the two fixed points and the leading Ext coefficients,
absorbing the positive normalizing constant there in b'.
In particular every module outside 𝒞 has nonzero self-Ext
in all sufficiently high degrees. Inside 𝒞 every pair has
bounded graded maps since this holds on the generator.
The finite chains in the cited classification show that
the indecomposable objects with zero positive self-Ext are
precisely the shifts of U. This proves part 1 for R.

## 5. Why the forward limits are still universal

At each step the original projective resolution induces
to the next one and is exact off degree zero. Consequently
every syzygy is obtained from the corresponding old one by
ordinary induction: use the cokernel of the next projective
differential. All differentials remain radical since radical
entries go into radicals. The projectives at a given label
go to the projectives at that same label. Thus for the final
resolution P'_n the split classes [P'_n]/b^n still have a
nonzero positive limit. Passing to the ordinary class group
gives, for Z_n=Ωⁿ_R U,

    [Z_{n+1}]/b^{n+1} = [P'_n]/b^{n+1} − (1/b) [Z_n]/b^n.

This is a contraction with convergent inhomogeneous term,
so these classes and |Z_n|/b^n converge, the latter to a
positive number. In particular the successive forward size
ratios tend to b.

By adjunction, for each fixed R-target Y,

    dim Hom_R(Z_n,Y) = dim Hom_{A₀}(Ωⁿ_{A₀} U,Y₀),

where Y₀ is obtained by restricting to Γ, then to A and
then taking the old corner. Every A₀-target occurs this
way. Indeed inflate at the sink, use Γ→A, and give the
new loops zero action. This last extension works because
the trace-dual s_c belongs to the dual ideal of Γ for
the trivial extension trace, so acts by zero. There is no
need for a retraction R→Γ.

After normalization the limiting conversion factor is a
fixed positive number by the two size computations. We
therefore retain the affine embedding on probabilities,
its inverse on the image given by the indicated tests,
and every simultaneous limit from §2. The intertwining
with normalized syzygy follows by continuity and the
positive size factor b. Finally the [embedding of compact
metric homeomorphisms](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md#3-from-the-shift-to-every-compact-metric-system)
uses probability measures whose bit probabilities along
a row evaluate a separating sequence of continuous functions
on successive iterates of the point. This gives part 2
and completes the proof.
