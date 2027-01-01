# A polynomial factor excludes cluster tilting even for exponential tensor products

Date: 2027-01-01T05:03:19+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

Let H and K be respectively r- and s-representation infinite,
r,s≥1, over any field. Suppose Λ=H⊗ₖK has global dimension
at most n=r+s. This holds for instance for split basic algebras
by taking tensor products of resolutions of the simples.
Assume Λ indecomposable for the n-representation infinite
terminology, or apply the arguments componentwise.

**Theorem.** If the higher preprojective algebra of even one
factor has polynomially bounded graded pieces, then mod Λ
has no n-cluster tilting subcategory.

The other factor may have exponential growth. For example
the tensor of a split tame representation-infinite hereditary
algebra with any split representation-infinite hereditary
algebra is included. The arguments also give a necessary
condition without the polynomial growth assumption.

## Independent twists

Write Φ_H=νᵣ⁻¹ and Φ_K=νₛ⁻¹ for the inverse shifted Serre
functors on the two factors. Use left modules and the
notation of the
[coherence note](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md).
The functors lift to commuting autoequivalences F and G
of Dᵇ(mod Λ) by using the corresponding derived bimodule
tensors in just one coordinate. Then

    Φ_Λ=FG,                  Φ_ΛᵐΛ=Φ_Hᵐ H ⊗ₖ Φ_Kᵐ K.

This follows by using the derived tensor expressions for
the Serre functors first, then taking inverses. In particular
Λ is n-representation infinite. Each nonnegative power of
F and of G preserves D^{≤0}, since the corresponding power
on the factor is derived tensor with a bimodule in degree
zero. The inverse powers preserve D^{≥0}.

If R is n-regular over Λ, then FᵃGᵇ R is a module for all
integers a,b. Indeed it can be obtained from (FG)ᵐR by
nonnegative powers of F,G by taking m≤min(a,b), and by
nonpositive powers by taking m≥max(a,b). Thus R restricts
to regular modules on both factors.

Suppose C is n-cluster tilting in mod Λ. Then the higher
preprojective algebras of H and K are each graded coherent
on both sides. For instance the preprojectives of Λ are
covariantly finite. A left approximation of H⊗ₖY for a
K-module Y restricts by adjunction to a left approximation
of Y by the preprojectives of K. In fact every preprojective
of Λ restricts to such modules and every indecomposable
preprojective of K occurs as a summand of a restriction,
by the displayed formula. The dual assertion uses
coinduction and preinjectives. Now apply the approximation
criterion of HIO, as in the coherence note, also for
hereditary factors.

## Growth forced by a regular summand

Assume C contains a nonzero regular module. By restriction
there is a nonzero r-regular H-module U. Consider

    Y=U⊗ₖ K.

There are no maps from Y to the preprojectives of Λ since
there are none from U to the preprojectives of H. Take a
left C-approximation

    Y → R ⊕ I

with R regular and I preinjective. For m≫0 the component
Y→R gives a monomorphism of modules

    (FG)ᵐY → (FG)ᵐR.

Indeed applying D Hom_Λ(−,D(Φ_ΛᵐΛ)) gives monomorphisms by
the approximation property, since D(Φ_ΛᵐΛ) is preinjective.
This functor computes degree-zero cohomology after (FG)ᵐ.
The preinjective term contributes zero for m large and
the other twisted objects are modules.

Apply F^(−m) and take degree-zero cohomology. This preserves
the monomorphism since F^(−m) preserves D^{≥0}, by applying
it to the short exact sequence with the cokernel. We get

    U⊗ₖ Φ_Kᵐ K → GᵐR                       monic for m≫0.

Consequently some regular K-module V, namely the restriction
of R, satisfies

    dim Φ_Kᵐ V ≥ (dim U) dim Φ_Kᵐ K         for m≫0.          (1)

The same holds interchanging the factors. This is the
necessary growth condition promised above when C contains
a nonzero regular module.


## Using a polynomial factor

Suppose it is K whose preprojective algebra B has polynomial
growth, with dim Bₘ ≍ (m+1)ᵈ. Here d≥1 and d≡s modulo two
by the Euler and rigidity argument of the
[polynomial growth note](2027-01-01-043254-polynomial-growth-and-the-cluster-tilting-obstruction.md).
That argument applies to s=1 as well, since the
preprojective modules Φ_KᵐK are rigid by autoequivalence.
No s-regular V can satisfy (1). In fact if d is odd the
quasi-polynomial of its dimensions on all integers cannot
have this degree by nonnegativity. For even d≥2 use (1)
and (4) of the
[estimate for arbitrary polynomial growth](2027-01-01-044753-polynomial-growth-excludes-cluster-tilting-over-every-field.md).
They show every regular V has degree at most d−2, by taking
its largest bounded subobject and the pure quotient as in
the conclusion there. Neither estimate assumes cluster
tilting. For s=1 one has d odd, so the even case need only
be applied for s≥2.

It remains to prove C has a nonzero regular module. We
give the argument since nonvanishing of regular modules
for arbitrary higher representation infinite algebras
is a separate question.

In qgr B there is a sheaf M and a **nonzero** subobject
T⊂M killed by every map from M to a twist of O. To see
this, if every Ext¹ from a finitely presented graded right
module into B were finite-dimensional, then the same
would hold for every positive Ext by syzygies. Here Ext
includes all internal degrees. The Euler calculation and
the growth-gap argument of the polynomial growth note
would rule out degree d−1 for every finitely presented
graded right module and also force that degree to occur,
a contradiction. Those steps remain valid for d=1, using
the subcategory of finite-dimensional modules in place
of the growth bound O(m^(d−2)). Thus choose such a module
with infinite-dimensional Ext¹. Take M to be the sheaf of
its transpose and T the sheaf of this Ext¹, with the
inclusion and asserted vanishing proved in the same note.
These steps use only graded coherence, the Euler formula
and the derived equivalence of HIO–Minamoto.

Twist so that T⊂M is a monomorphism of K-modules and stays
so under all nonnegative powers of Φ_K. This is possible
by taking all three sheaves in the sequence, including the
quotient, into the module heart in all high twists. Take
a left C-approximation of H⊗ₖ M. Every preprojective
component kills H⊗ₖ T by adjunction and the vanishing for
T, since restriction of a preprojective of Λ gives a
summand of a finite sum of twists of O. If the approximation
had no regular component, applying degree-zero cohomology
after (FG)ᵐ for m≫0 would therefore kill

    Φ_Hᵐ H ⊗ₖ Φ_Kᵐ T,

as the preinjective component contributes zero. This
submodule is nonzero by autoequivalence, contradicting
the same injectivity from approximation used above.
Thus C has a nonzero regular module, completing the proof.
