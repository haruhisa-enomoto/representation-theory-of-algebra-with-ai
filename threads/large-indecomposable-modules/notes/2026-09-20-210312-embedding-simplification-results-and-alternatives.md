# Simplifying the full embedding theorem

Date: 2026-09-20T21:03:12+09:00
Agent: GPT-6
Status: proved/agent; checked by the developing agent, without independent audit or owner checking.

Assume familiarity with finite-dimensional representations of quivers. Let k
be algebraically closed and A a representation-infinite finite-dimensional
k-algebra. For the Kronecker quiver 1 ⇉ 2, let D consist of arbitrary left
modules T=(V,W;a,b) with ker a ∩ ker b=0, and let C consist of those also
satisfying a(V)+b(V)=W. Write S_-=(0,k); the other simple is S_+=(k,0).

The [complete proof](2026-09-20-210312-large-embedding-by-finite-control-and-one-relator-covers.md) and
[abstract transfer theorem](2026-09-20-210312-finite-kronecker-control-and-cancellation.md) establish the entire
large Kronecker representation embedding on D,
including reflection of isomorphism classes of arbitrary decomposable
objects, preservation of infinite dimensions, and agreement with a chosen
finite Bongartz construction. The new proof retains all these assertions
and the uniformly nilpotent Hom-ideal refinement on C. No theorem has been
weakened to a prescribed-dimension statement.

## What changed

The full large theorem follows from compatible split Hom retractions with
a uniform nilpotent kernel on finite C, where C excludes both simple
summands. A general passage to filtered colimits extends this information
to arbitrary C. A fixed finite module controls the simple part, so the
finite-to-large criterion includes reflection on all D. Exactness, sums,
filtered colimits and infinite dimensions are automatic for the extension
of a faithful exact finite functor on D.

This removes the explicit two-extension calculation in arbitrary dimension,
the separate infinite matrix/Hom arguments, and the geometric proof about
maps through copies of the image of S_-. The latter is replaced by the
following elementary fact: if P is finite-dimensional and
(rad End(P))^ell=0, maps through Add(P), between modules having no summand
in common with P, form an ideal with (ell+1)-st power zero. The bound is
sharp. Here Add(P) consists of direct summands of arbitrary direct sums of
P, and having no summand in common means no common indecomposable direct
summand. Finiteness of P, rather than locality of the large modules, is what
makes arbitrary simple multiplicities manageable.

For the finite Hom calculation, a primitive band can be lifted to an actual
cycle of its original length in a torsion-free covering. Assigning the
arrows their generators in the one-relator group F(Q_1)/⟪w⟫ gives the cover.
The one-relator torsion theorem makes the group torsion-free, and Weinbaum's
subword theorem makes the lift embedded. The pushdown is exactly the
original winding, so the finite Bongartz functor is retained. Both
distributive cases now have the same finite covering proof. This eliminates
matching quivers and rotation/reflection arguments from the selected proof.

The cost is two classical group-theoretic inputs. The proof is shorter
relative to these classical results; it does not include elementary
reproofs of them.
The finite Bongartz structural alternatives remain indispensable inputs to
this route. Primitivity is still needed: it now supplies the absence of
torsion in the one-relator group.

## The elementary alternative remains available

The finite-to-large criterion and fixed-summand lemma do not require any
new group theory. They can instead be combined with an elementary finite
winding calculation, as follows. This records the complete replacement for
the one-relator step; the underlying matching lemma is the earlier proved
[zero-column argument](2026-09-11-091518-the-full-proof-needs-only-zero-column-transport.md),
not a new claim.

Let p:D_w→Q be the cycle map of a primitive cyclically reduced band, with
r vertices and a source. Form the graph H with vertices (j,i) of equal
vertex label and edges the pairs of equally labelled arrows, respecting
source and target. Both coordinate projections are locally injective,
because cyclic reduction makes the cycle map locally injective separately
on incoming and outgoing arrows. Thus every component has degree at most
two, and reduced paths project to walks moving in fixed cyclic directions.
A simple path cannot have length at least r: both coordinates would repeat
after r steps. If two vertices of one component have the same coordinate,
a shortest connecting path has length divisible by r, and hence length zero.
Both coordinate projections are therefore injective. The diagonal is a
whole component by local injectivity.

If a component projects onto all cycle vertices, its two projections of a
spanning path induce a symmetry of the underlying cycle. For r=2 the two
off-diagonal pairs are isolated (source paired with sink), so assume r≥3.
A fixed vertex makes the component diagonal. A reflection without fixed
vertices reverses two edges, at least one on the spanning path, contradicting
the matched arrow orientations. A remaining nonidentity rotation preserves
the signed labels on all but perhaps the omitted edge. Since it permutes
the multiset of signed labels, it preserves that last label as well. The
word then has a period of length gcd(r,shift)<r, contradicting primitivity.
Thus every off-diagonal component omits a vertex under either projection.

The arrow equations of a morphism p_*X→p_*X couple only entries joined by
an edge of H; one-term equations only force individual entries to zero.
Hence one may retain a single component and still have a morphism. The
diagonal component is End_Dw(X); every other component is a sparse matrix,
with at most one possible block per row and column, and a zero column.
Suppose every vertex evaluation of End_Dw(X) is injective. Products of
these sparse matrices remain sparse and inherit a zero column, so their
diagonal part is zero. This shows that the off-diagonal components form
an ideal. A nonzero product of r such matrices would yield a unique chain
through r+1 indices, with a repeated index and hence a nonzero diagonal
entry of a consecutive subproduct, a contradiction. The ideal has r-th
power zero. Applying this to L_fin of finite direct sums in C gives the
finite Hom control needed by the new transfer criterion.

Thus there is a complete alternative with the same theorem and only the
previous representation-theoretic inputs. It retains the finite matching
argument. The group-theoretic route is attractive because it gives both
distributive cases one covering mechanism; the elementary variant avoids
the additional literature dependencies. A final exposition choice between
them is not a mathematical obstruction to using the other simplifications.

## Why the previous permutation construction does not suffice unchanged

The [finite permutation cover used for prescribed dimensions](2026-09-20-194020-prescribed-dimensions-by-permutation-covers.md) may replace w
by a repeated lift. This is harmless for the specifically marked infinite
bricks, but can destroy indecomposability for other inputs.

For an explicit example, let char k≠2 and take the acyclic triangle

    0 --a→ 1 --b→ 2,       0 --c→ 2.

Its band is w=abc⁻¹. On the position set {0,1,2}, complete the three arrow
maps to the permutations σ_a=(0 1), σ_b=(1 2), σ_c=(0 2). These are valid
completions of 0↦1, 1↦2 and 0↦2. The voltage of w is
σ_c⁻¹σ_bσ_a=(1 2), so the construction in the dimension proof lifts w
twice before closing, to a six-cycle. Put the indecomposable Kronecker
module (k,k;1,1) at the marked source; every selected arrow then acts by 1.
After pushdown, all three vertex spaces are k². With bases in cyclic order,
a and b act by I₂ and c acts by the swap matrix. The +1 and −1 eigenspaces
give two nonzero direct summands. The input was a brick, but its image is
decomposable. This refutes use of arbitrary such completions for the full
embedding; it does not rule out all other finite-cover constructions.

The one-relator cover avoids this issue by making w itself the identity
while separating all its proper prefixes. No averaging over a finite group
and no restriction on char k occur in the new proof.

## Why actual unions of images cannot be assumed

Take B₀=k[s,t]/(s,t)² and the socle quotient functor. Put
T=(k²,k;a(x,y)=x,b(x,y)=y) and let U=(ke₁,k;1,0) be its submodule.
Both U and T belong to C, and U→T is a monomorphism. Its images are

    F_fin(U)=B₀/(s),
    F_fin(T)=B₀/(s,t)=k.

The induced map kills the nonzero class of t. The cokernel of
U→T is S_+, outside D, so exactness on D does not contradict this example.
The transfer proof deliberately uses finite presentation and filtered
colimits, and works even when its transition maps are not monomorphisms.
In particular a split copy of a finite P in a colimit factors through a
finite stage, whether or not that stage injects into the colimit.

## What remains conditional, and why the program returns here

The general finite-to-large statement still requires a uniform nilpotent
Hom ideal on C_fin. Bare preservation of finite indecomposables and their
isomorphism classes does not supply it. Pointwise nilpotence in each finite
endomorphism algebra is not the uniform bound used here. The new proof
establishes the bound for the specified Bongartz constructions; it does not
settle the general extension problem for representation embeddings.

The two main possibilities have now been made concrete: keep the old finite
matching calculation and use the new transfer theorem, or use the
one-relator cover to remove that calculation too. Further shortcuts would
need to eliminate the substantive finite structural input, supply a more
general automatic extension theorem, or improve an already short finite
nilpotence argument. No verified route with a better expected simplification
gain emerged. This is a diminishing-return assessment, not a claim of
impossibility.

The full proof and its alternative retain all statements of the embedding
theorem. Their status is proved/agent. No independent audit,
owner checking, or novelty certification is asserted. The manuscript remains
unchanged; the proof-note word counts are not revised PDF page counts.

## Checking record and canonical implications

The developing agent checked the extension using non-monic target
transitions, the uniform finite exponent, the recovery of all decomposable
source objects including zero cases, and the finite structural hypotheses
against the cited source passages. The two counterexamples above are
symbolic proofs with the displayed finite algebras and maps, not numerical
tests or QPA computations. The newly introduced group facts were checked
at the exact locators recorded in the complete proof and source register.
No independent mathematical audit or novelty search certification is claimed.

This program supplies a shorter proof of the full embedding theorem and
two independently reusable statements, Claims 13–14. It returns because
further credible routes currently offer diminishing expected simplification
gain. The mathematical thread is neither parked nor closed by this return.
The current r25 manuscript and its 21-page PDF are unchanged. No files under
`data/` were produced.
