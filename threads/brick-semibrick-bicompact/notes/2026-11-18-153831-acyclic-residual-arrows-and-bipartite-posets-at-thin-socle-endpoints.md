# Acyclic residual arrows and bipartite posets at thin socle endpoints

Date: 2026-11-18T15:38:31+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic and finite-dimensional over an algebraically closed
field. Let S be any nonzero subspace of one off-diagonal two-sided
socle corner in rad A, and put B=A/S. Use categorical composition with
S running from the projective vertex i to j. Let W₁,…,Wₙ be distinct
compatible indecomposable two-term presiltings over B. In Wₚ write
uₚ for the multiplicity of i in the negative term and vₚ for that of j
in the positive term. Assume uₚ,vₚ≤1 for each p. The socle ideal may
lie in any radical power.

Assume every nonnegative integral combination of the classes [Wₚ] is
covered by the two-term fan of A. Then lifts above direct sums of the
Wₚ are classified by a linear matrix problem with zero diagonal and
at most one surviving arrow from p to q. Its directed graph is
acyclic, including when uₚ=vₚ=1 at several labels. If no vertex of
this graph has both an incoming and an outgoing arrow, there are
only finitely many indecomposable lifts up to isomorphism, over all
multiplicities. In particular this finiteness holds whenever uₚ+vₚ≤1
for each p. The alternative to integral coverage produces an ordinary
fixed-dimension family stable at one integral weight by the
[missing vector criterion](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).

## The translations and the two endpoint representations

Choose arbitrary lifts of the individual differentials and let d be
their direct sum. A label with uₚ=vₚ=0 contributes no entry of S.
Every lift written in these bases has its copies as separate direct
summands, so omit such labels. For the remaining basic sum let R be
the finite-dimensional algebra of pairs r=(b,c) of target and source
term maps satisfying b d=d c modulo S. Its semisimple quotient is
kⁿ on the remaining labels. Indeed its map to the algebra of chain
endomorphisms over B is surjective with nilpotent kernel. The ideal
of null-homotopic endomorphisms there is radical by minimality, and
the Wₚ are pairwise nonisomorphic indecomposables.

Write U=⊕Uₚ and V=⊕Vₚ for the i and j multiplicity spaces, of
dimensions uₚ and vₚ at p. Let a(r),b₀(r) be the endpoint maps of
c and b on U and V given by their projective residue matrices. The
socle entries form F=S⊗Homₖ(U,V). Put

    ω(r)=b d−d c ∈ F,        K=ker(a,b₀),        D=ω(K).

Then ω(rs)=b₀(r)ω(s)+ω(r)a(s). The ideal K is radical. At every
remaining label at least one endpoint is a line, so the corresponding
diagonal character detects the scalar residue of its local
endomorphism algebra. The derivation identity gives b₀(R)D⊆D and
D a(R)⊆D. The units 1+k with k∈K act on a lifted coefficient ε∈F
as translations by ω(k), because their two endpoint actions are the
identity. Blocks of F and D are indexed by (q,p), the target and
source type. These constructions amplify entrywise to matrices at
all multiplicities. In particular the quotient F/D removes exactly
the translations just described.

For an overlapping label uₚ=vₚ=1 the diagonal Dₚₚ is all of S. The
class [Wₚ] is covered, so the chosen individual lift is presilting by
the [closed-orbit lifting theorem](2026-11-18-145023-lifts-of-indecomposable-presilting-quotient-complexes.md).
Its tangent is onto, hence ω maps Rₚₚ onto Fₚₚ=S. Subtracting a
scalar does not change ω. The radical of the local algebra Rₚₚ acts
by zero on each one-dimensional endpoint, so these values are all
in Dₚₚ. At any other label Fₚₚ is already zero.

Set L=F/D. Whenever L_qp≠0, every map r∈R_qp has zero action at
both endpoints. Indeed uₚ=v_q=1. If a(r)≠0, then u_q=1 also, so
D_qq=S and D_qq a(r)=S⊆D_qp. If b₀(r)≠0, then vₚ=1 also, so
b₀(r)Dₚₚ=S⊆D_qp. Either conclusion would make L_qp zero. Thus every
block of ω maps to zero in L: on a live block it comes from K, and
all other blocks have zero quotient. The remaining action on L is
ordinary multiplication on the left and right by the two endpoint
representations of the same unit of R. The full relative orbit is
the inverse image of its orbit on L because K supplies all translations
in D. This description preserves direct sums at arbitrary multiplicities.

Coverage implies an open orbit on the resulting L at every size.
An open projective orbit upstairs projects onto the open orbit
of the prescribed sum over B. Its intersection with the fibre over
the chosen representative is a relative open orbit, and its image
in L is open. At the size consisting of one copy each of p and q,
the two diagonals vanish. If L_qp≠0 then R_qp acts by zero on both
endpoints. Projection to L_qp consequently changes it just by the
two diagonal scalars. It must have dimension one, since otherwise
there is no open orbit on this projection. This also applies when
the reverse coefficient space is nonzero.

## Why the arrows cannot form a directed cycle

Order the labels with uₚ=1 by p≤₋p' if some r∈R_{p'p} acts
nontrivially at i. Likewise order those with v_q=1 by q≤₊q' when
the action at j is nonzero. These are partial orders: compositions
on a line are products of scalars, whereas a cycle through distinct
labels would lie in the nilpotent radical of R. Draw p→q when
L_qp≠0. Stability of D under the two endpoint actions gives

    p→q and p≤₋p' imply p'→q,
    p→q and q'≤₊q imply p→q'.

In the first case D_{q p'}⊆D_qp, and in the second D_{q' p}⊆D_qp,
viewing each as a subspace of S. Both spaces in each inclusion are
hyperplanes by the one-dimensional conclusion, hence equal.

Suppose a directed cycle of shortest length exists. All its vertices
have both endpoints. A strict negative-end comparison between two
cycle vertices x<₋y would replace the edge x→x' by y→x'. For y=x'
this is a loop, and otherwise the cycle segment from x' to y gives
a shorter cycle. A strict positive-end comparison x<₊y would
replace the incoming edge y'→y by y'→x with the same contradiction.
Thus both endpoint actions on the selected cycle vertices reduce to
their scalar bases. At one copy of each of its t vertices there are
at least t independent arrow entries. The scalar group has dimension t
and its diagonal scalar acts trivially. It cannot have an open orbit,
contradicting coverage at this size.

## The incidence algebra when every live label is a source or a sink

Discard labels with no incident arrows, which now split off in L.
Write P for the live sources and Q for the live targets, and suppose
P∩Q is empty. The change-of-basis algebras effective on these two
lists are independently the incidence algebras C₋ of (P,≤₋) and
C₊ of (Q,≤₊), using lower matrix units for increasing comparisons.
Indeed each allowed endpoint scalar is obtained from its own block
of R. The ordered pairs of labels used on P and on Q are disjoint,
so all scalars can be prescribed independently. The resulting
algebra epimorphism lifts units, also at arbitrary multiplicities.

The upper triangular algebra Λ with diagonal C₋,C₊ and upper-right
bimodule DₖL is an incidence algebra. Keep both internal orders and
put q≤p exactly when p→q survives. The two closure relations proved
above give transitivity. Choose one linear form on S with kernel
D_qp for each different hyperplane that occurs. These forms provide
bases on the dual cross lines. Along any internal comparison with
a live composite the hyperplanes agree, and composition with its
normalized matrix unit takes one chosen form to the other with
coefficient one. This proves the incidence multiplication.

The orbits on L at the prescribed sizes classify prinjective right
Λ-modules. These modules restrict to a projective on C₋ and an
injective on C₊. Their structure maps have one-copy parameter space

    Hom_{C₊}(eₚ DₖL, Dₖ(C₊e_q)) ≅ Dₖ(eₚ DₖL e_q) ≅ L_qp.

This identification is natural for both endpoint maps. It gives
the same changes of basis and direct sums as in the relative lifts.

At every nonzero vector of multiplicities the dimension of the two
term endomorphism spaces for this incidence problem minus the
dimension of the parameter space is at least one. The group has an
open orbit, and its stabilizer contains a simultaneous scalar. This
difference is precisely the bipartite prinjective quadratic form.
The resulting weak positivity forces finite prinjective type for the
bipartite poset. One can use the critical induced bipartite posets
of [von Höhne and Simson, Theorem 1.2](https://doi.org/10.1006/jabr.1997.7261):
each minimal infinite case has a prin-preprojective component, and
weak positivity on that full corner implies finite type by
[Kasjan, Theorem 2.10(3) and the discussion of the critical bipartite posets](https://matwbn.icm.edu.pl/ksiazki/cm/cm76/cm76212.pdf).
The form on an induced corner is the restriction obtained by setting
the other multiplicities to zero.

It follows that only finitely many indecomposable residual matrices
occur. If such a matrix splits, its summand matrices lift blockwise
and all representatives above it are isomorphic by the translation
argument. Thus only finitely many indecomposable complexes upstairs
can reduce to this list, even when the comparative test for P∩Q
was made after removing zero coefficient blocks.

In particular, if B is brick-finite and in each of its signed silting
chambers crossing S every indecomposable summand has uₚ+vₚ≤1, stable
brick Brauer–Thrall II holds for A. Under integral coverage the
finitely many quotient chambers have finite lift type as above.
On orthants missing either endpoint the differential space is
unchanged. Thus A would be brick-finite. More generally any unbounded
quotient face in an E-finite brick-infinite algebra with B brick-finite
must either have an endpoint multiplicity at least two, or have an
overlapping label internal to a surviving directed path of length two.

## A corner of dimension greater than one

For each surviving arrow p→q let λ_qp be its chosen nonzero functional
on S. At a subspace T⊆S the relative problem over A/T is obtained by
keeping exactly the arrows with λ_qp(T)=0. In fact the term changes
over the prescribed B-differential lift to the same R-unit action, and
the newly removed entries project on L_qp to λ_qp(T). The translations
modulo T are the projected translations, so this description holds on
every multiplicity of the list. If T≠0 is in the kernels of all
λ_qp and A/T is brick-finite, the local lift problem over A has only
finitely many indecomposable presiltings. The orbit classifications
before and after this reduction agree and preserve decompositions.

It follows that on an unbounded thin-endpoint list of a minimal
brick-infinite algebra with integral coverage the λ_qp must span S*.
When dim S≥2 and B is brick-finite, each of the distinct hyperplanes
ker λ_qp is the annihilator in S of an unfaithful stable brick of A.
Indeed at the blockwise lift of one copy of p and q, the functional
on that one residual cell kills its whole tangent. Translations kill
it by definition and the linear part of the residual action has zero
tangent at the origin. Tangents projecting nontrivially over B cannot
produce an additional direction in the socle fibre. Thus the
functional is the restriction of an element of the dual degree-one
self-Hom; extend it from the socle directions modulo their intersection
with the full tangent, using rigidity downstairs. Its kernel in S is
the indicated hyperplane. Apply the [bounded stable-brick test](2026-11-18-153221-bounded-stable-bricks-detect-changes-above-a-brick-finite-quotient.md#a-stable-family-test-using-a-whole-socle-corner).
In particular the annihilators in S of these unfaithful bricks have
zero intersection on an unbounded list.
