# Kernels of proportional quotients avoid every relative-simple extension of the fixed target

Date: 2026-11-18T19:21:39+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Work over an algebraically closed field k in the [minimum-rank
model](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
of a prospective brick-infinite E-finite algebra. Write K for its
brick-infinite functorially finite torsion class in mod B. Fix any
non-functorially finite t⊂K and put f=t^⊥. A t-relative simple D
belongs to t and has every proper submodule in f. An f-relative
simple F belongs to f and has every proper quotient in t. The
length ℓ is vector-space dimension for the basic algebra B.

Fix any finite Y∈f. There are arbitrarily long t-relative simples D
with the following property. Take **all** exact sequences up to
isomorphism

    ξⱼ : 0 → Fⱼ → Tⱼ → D → 0

in which Tⱼ is t-relative and Fⱼ is f-relative. The list is finite
and nonempty. For every sufficiently long relative simple X of either
side in K, one can choose an ordinary epimorphism p:X→Dʳ, with
r≥aℓ(X) for a constant a>0, whose kernel N satisfies

    N∈K∩f,           Hom(N,Y)=0,           Hom(N,Fⱼ)=0 for every j.

Each Fⱼ nevertheless embeds in N with multiplicity at least bⱼℓ(X)
for some bⱼ>0. There is also a fixed f-relative simple W∈K which
is a quotient of N with multiplicity r and embeds in X with
multiplicity at least bℓ(X). It has Hom(W,Y)=Hom(W,Fⱼ)=0 for all j.
The lengths of D and W can both be prescribed to exceed any bound.
Every nonzero scalar combination of the rows of p fails to factor
through each Tⱼ→D.

For each j the absence of an equal-vector extension pencil at X
requires the inequality

    dim Hom(N,X) − 1 ≥ r dim Hom(Fⱼ,N).

Thus the lower bound on the left is quadratic in ℓ(X), even though
all maps from N to the specified kernels Fⱼ vanish. The maps through
the different relative simple W already span a quadratic-dimensional
subspace of Hom(N,X). Their existence does not decide the required
containment in Ext¹(Dʳ,X).

## The extensions with three relative-simple terms

Use a strict separator θ of the cut. Its unnormalized values tend
to zero on the growing relative simples in K. Choose J with K^⊥=Sub J,
where Sub allows finite direct sums. For fixed L∈f let g(L) be the
least value of −θ[U] on nonzero submodules U of L, or +∞ for L=0.
This is positive by strict separation and finiteness of the set of
ordinary vectors of submodules of L. If A∈f and θ[A]>−g(L), then
Hom(A,L)=0. Indeed a nonzero image is a submodule of L, and the
kernel is a submodule of A, of nonpositive weight.

Take 0<2θ[D]<g(J) and a sequence ξ as in the statement. Its kernel
F belongs to K since it is in f and θ[F]=θ[T]−θ[D]>−g(J).
Every nonzero T→D is epic. Its kernel is in f with vector [F].
The [equal-vector test with source in K](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md#consequences-of-the-two-hypotheses)
gives a nonzero map from F to that kernel, which is monic by
f-relative simplicity and hence an isomorphism. A projective line
of epimorphisms all of whose kernels are isomorphic to the brick F
would give [D]=m[F] by the [degree calculation on a projective
line](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md#a-projective-line-of-embeddings-with-a-single-brick-quotient)
in its dual form. The opposite weight signs rule this out.
Thus Hom(T,D) is one-dimensional. Every monomorphism F→T gives a
torsion quotient of vector [D], in K. Its nonzero map to D is epic,
hence an isomorphism. All such embeddings now have the same image
and differ by scalars. Monicity is a nonempty open condition, so
dim Hom(F,T)=1 as well.

The brick T has open orbit at its vector. It is stable at
θ−(θ[T]/ℓ(T))ℓ, by negativity on all its nonzero proper submodules.
Every stable module at its vector receives a nonzero map from T by
the equal-vector test and is therefore isomorphic to T. Stability
is open, using the finitely many dimension-vector inequalities.
The extension is nonsplit since T has no map to F. In the ordinary
affine space Ext¹(D,F), represent classes by linear choices of
cocycles. An open neighborhood of ξ has middle term isomorphic to T.
The two Hom dimensions just proved imply that this neighborhood
is contained in kξ. Consequently Ext¹(D,F)=kξ.

Pullback and pushout of ξ along any nonzero F→D are nonzero, by
the two one-dimensional Hom spaces and their exact sequences. Every
nonzero F→D is monic or epic. If dim Hom(F,D)≥2, the
[morphism-pencil theorem](2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md)
gives orthogonal equal-vector bricks among its cokernels in the
monic case or its kernels in the epic case. The cokernels are in K.
In the epic case the kernels are in f with weight θ[F]−θ[D]>−g(J),
so are again in K. This contradicts the equal-vector test. Thus
dim Hom(F,D)≤1. For fixed D the [proportional quotient
bound](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md#proportional-embeddings-and-quotients)
now bounds ℓ(F). There are only finitely many f-relative types of
bounded length in K, and the one-dimensional extension space
determines T and its quotient up to isomorphism. Nonemptiness follows
from the [shortest larger t-relative source](2026-11-18-190921-nearest-relative-simple-extensions-and-infinite-simple-quotients-of-a-fixed-finite-object.md#minimizing-the-length-of-the-larger-relative-simple).

## Finding one finite quotient that avoids every extension on the list

Begin with a t-relative D₀ of arbitrarily large length with
2θ[D₀]<g(J⊕Y). Along any of the listed epimorphisms T→D, the positive
weight strictly decreases when passing from D to T. Thus the preceding
list theorem continues to apply at every step.

Use ordinary finite k-duals, denoted by a star. Fix an increasing
union H of duals Cᵢ* along a sequence of proper epimorphisms between
t-relative simples Cᵢ. The shifted union is simple in the large
tilted heart of the opposite algebra, and End(H)=k by the
[scalar endomorphism theorem on either side](2026-11-18-191607-finite-powers-across-a-torsion-cut-and-scalar-endomorphisms-of-all-path-unions.md#endomorphisms-of-a-chain-union).
For every fixed t-relative D, Hom(D*,H) has countably infinite
k-dimension by finite presentation and the proportional lower bound
on Hom(Cᵢ,D).

At a vertex D consider the images of Hom(Tⱼ*,H) in Hom(D*,H).
Restriction is injective because Fⱼ* is torsion for the opposite
cut and H is torsion-free there. If at every vertex reachable from
D₀ one of the restrictions were onto, we could build an infinite
chain using those edges. For its union G the inverse limit of the
isomorphisms of Hom spaces would give Hom(G,H)≅Hom(D₀*,H).
The shifted G and H are simple and End(H)=k, so this Hom space
has dimension at most one. This contradiction gives a reachable D
at which all the finitely many images are proper.

Choose a map D*→H outside their union, using that k is infinite.
It factors through an arbitrarily late finite stage C*. Dualizing
gives an epimorphism h:C→D which fails to lift through every Tⱼ→D.
Write L=ker h. Then L∈f, and Hom(L,J⊕Y)=0 by the weight bound
θ[L]>−θ[D]. In particular L∈K. For each j the pullback h*ξⱼ is
nonzero; since Ext¹(D,Fⱼ)=kξⱼ and Hom(C,Fⱼ)=0, the exact
sequence of h gives Hom(L,Fⱼ)=0. Choose the stage with ℓ(C)>ℓ(D)
and θ[C]<g(J⊕Y⊕⨁Fⱼ)/2. Take any f-relative quotient W of the
nonzero L. It belongs to K and has all the asserted Hom vanishings.
Adjoining to Y the finitely many internal f-relative simples up to
any given length forces W to exceed that length.

Pushing h out to W gives a nonsplit extension R of D by W, with
R∈t as a quotient of C. It cannot be t-relative, because W is
different from every Fⱼ. In fact one of the Fⱼ occurs as a proper
subquotient of W. Take a t-relative submodule of R. It is proper:
there is a nonzero proper torsion submodule, inside which one can
minimize length. It maps onto D and has kernel a proper nonzero
submodule of W. A zero kernel would split R. Push this smaller
kernel onto an f-relative simple, obtaining a torsion quotient of
the chosen submodule and another nonsplit extension over D. If its
middle is t-relative it is on the list. Otherwise repeat. Length
of the kernel strictly decreases at every repetition.

## Passing to proportional multiplicities inside K

Set B₀=J⊕Y⊕⨁Fⱼ. For every sufficiently long relative X and
every nonzero z:X→C, the map is epic, its kernel lies in f, and
θ[ker z]=θ[X]−θ[C]>−g(B₀). Hence Hom(ker z,B₀)=0. In particular
z* injects Ext¹(C,B₀) into Ext¹(X,B₀). Let V=Ext¹(C,B₀). The
linear family of maps

    z*|V ⊕ zᵛ : V ⊕ C* → Ext¹(X,B₀) ⊕ X*

consists of monomorphisms off zero, where zᵛ is the ordinary
vector-space dual. Set d=dim V+ℓ(C) and m=dim Hom(X,C). There
are at least ⌊m/d⌋ members whose images form a direct sum. Indeed,
evaluate at each nonzero vector of the fixed d-dimensional source.
Evaluation is injective on the parameter space. After selecting j
disjoint images, the maps whose images meet their span have dimension
at most jd+d−1 by incidence over its projective source. One can
therefore add a member whenever m≥(j+1)d.

The selected rows give z:X→Cʳ epic with kernel Lₓ∈f, and the
combined pullback Ext¹(Cʳ,B₀)→Ext¹(X,B₀) is injective. Also
Hom(X,B₀)=0 for all sufficiently long X since B₀ is fixed in f.
Consequently Hom(Lₓ,B₀)=0. The dimension m is bounded below by
a positive multiple of ℓ(X). Take r=⌊cℓ(X)⌋ for a fixed sufficiently
small c>0 and put p=hʳz. Its kernel fits into

    0 → Lₓ → N → Lʳ → 0.

In particular N∈K∩f and Hom(N,Y⊕⨁Fⱼ)=0. If any nonzero scalar
combination of the rows of p lifted to Tⱼ, restricting its lift to
N would land in Fⱼ, hence vanish. The lift would then descend to
Dʳ→Tⱼ and split ξⱼ on a nonzero scalar component. Also N surjects
onto Wʳ. Each Hom(Fⱼ,N) has dimension at least
dim Hom(Fⱼ,X)−r dim Hom(Fⱼ,D). Shrinking c for the finite list
makes each lower bound a positive multiple of ℓ(X). All nonzero
maps in these spaces are monic by relative simplicity and length.
The same incidence argument embeds the claimed multiplicities in N.
The stated copies of W in X follow from the proportional embedding
bound for W∈K.

## What the extension pencil must absorb

Write i:N→X for inclusion. Fix j. Pushing ξⱼ out along Fⱼ→X
injects Hom(Fⱼ,X) into Ext¹(D,X), since Hom(Tⱼ,X)=0 for all
sufficiently long X. In Ext¹(Dʳ,X) use r separate copies of the
subspace obtained from Hom(Fⱼ,N) by inclusion. They give a
subspace of dimension r dim Hom(Fⱼ,N), contained in the image
of i_*:Ext¹(Dʳ,N)→Ext¹(Dʳ,X).

If any of this subspace survives pullback along p, the [fixed-brick
pencil test](2026-11-18-191104-a-fixed-brick-as-source-of-the-equal-vector-test-for-an-extension-pencil.md#a-linear-test-at-the-given-quotient)
gives a common-vector semibrick at exactly [X]. Hence in the model
the entire subspace is in the kernel of p*. This kernel is an image
of Hom(N,X), of dimension dim Hom(N,X)−1 because End(X)=k and
Hom(Dʳ,X)=0. This proves the inequality. Independently the quotient
N→Wʳ and the proportional copies of W in X give quadratically many
maps by composition. Deciding whether some specified extension
survives pullback is still the finite existence question.
