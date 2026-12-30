# Passing to a new negative label with all the lower bounds intact

Date: 2026-12-22T18:47:25+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Continue the [notation and estimates](2026-12-22-184544-preserving-the-number-of-copies-of-a-negative-label-around-a-finite-submodule.md)
for split E-finite A at I=[u,s]. Let V=U^a for a simultaneous
negative label U orthogonal to W. We include the zero submodule
when convenient and write m(S,P(V)) for the minimum computed on
the inclusion of S⊆V. We allow any specified finite list of
coherent tests vanishing on the [least category 𝓜_I](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md).

**Step.** There exist an arbitrarily large simultaneous U′
orthogonal to W, a common arbitrarily large r, and columns

    q: V → V′=(U′)^r

with the following properties.

1. Each column uses ar linearly independent entries U→U′,
   each inducing zero on all specified tests.
2. For **every** S⊆V,

       m(qS,P(V′)) = m(S,P(V)).                                 (1)

3. One may use two columns with jointly independent entries
   over any field. Over an infinite field one may choose
   |k| columns such that the entries of any two together
   are independent.

**Compression over infinite fields.** Alternatively prescribe
a finite list of S⊆V. One can take r=a if (1) is required
only on this list. When using the step for different lists
of submodules one can use the **same U′**. Even the choice of
columns can be made so that entries are jointly independent
for any two selected with different parameters, regardless
of the lists. Each list may use |k| parameters.

## The reference module

Use a module G which is a union of simultaneous labels
orthogonal to W and kills the given tests. Include among the
tests the Hom and Ext¹ vanishings both ways on W-simples,
which are allowed by [Claim 246](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md).
Such a sequence exists by the vanishing criterion of Claim 245.
Starting with any simultaneous label, kill a basis of each test
under a monomorphism into another negative at s, one element
at a time. Then embed in an arbitrarily large simultaneous
one by the linear Hom test. Repeat and take the union. By
commutation with filtered colimits all the tests vanish.

By the [endpoint theorem for unions](2026-12-22-182841-all-directed-unions-of-a-monobrick-and-the-submodules-between-two-endpoints.md)
G is an infinite almost torsion module at u with annihilator
s. Its extension to the upper endpoint has quotient in W.
The Ext¹ vanishing from W makes that extension split and
the Hom vanishing from W into the extension makes the
quotient zero. Hence G is a permissible test object for P_s.

For all large U′ in this sequence there is a space of maps
U→U′ of dimension at least b|U′| inducing zero on the tests,
with b>0 independent of U′. Indeed embed U into one fixed
member of the sequence and move far enough along the sequence
to kill the tests on U. To get the asserted linear bound one
must also control restriction along the resulting embedding
U→T. Here Hom(T,U′)→Hom(U,U′) is injective since T/U∈s.
Now use the linear lower bound for the fixed negative T.

## Finite detection with independent entries

Fix a finite list of B∈N. There are finitely many maps
q_i:V→G, with all the entries U→G linearly independent,
whose tuple computes m_B(S,P(V)) for every S⊆V and every
listed B, in place of the tuple of **all** maps V→G.

Here are details allowing finite fields. Write E=Hom(U,G),
an infinite dimensional space, by the linear Hom bound on
the stages of G. After choosing some rows, require a new row
in E^a to have its entries independent modulo the span of
all earlier entries. Such new rows span E^a. Indeed any row
is the difference of two such, by choosing entries independent
even modulo the given row and the earlier ones. Consequently
one can require any one nonzero linear test on a new row to
be nonzero.

First arrange, for each B, that the subspace of V whose
images all land in the B-trace of G is the same as for all
rows. While it is larger, choose a vector witnessing the
difference. Evaluation modulo the trace is a nonzero linear
test and the dimension decreases. Call the final subspace
L_B. For v∈L_B apply (1) of the preceding note to q(v) for
each row q. This gives tensors in B⊗Hom(B,G). The span
in Hom(B,G) of the contractions **for all v**, at any one
q, is the image of a linear map

    L_B⊗B* → Hom(B,G)

depending linearly on q. Make the common kernel of these
maps the same as for all rows by the same procedure. Both
decreases use finite-dimensional domains. This achieves
the assertion since on S⊆L_B the rank of the contractions
on S⊗B* for the combined tuple is exactly m_B(S,P(V)).
We used here the pointed module calculation of the preceding
note, including the statement for products.

We can do this twice with jointly independent entries by
keeping the first list when requiring independence for the
second. Move far enough along G that all these maps land
in U′ and each entry kills the specified tests with target
U′. With finitely many entries and finite-dimensional values
this is possible by the vanishing on G.

Since the inclusion U′→G extends to P(U′)→G, the chosen
rows tested in P(U′) still give the required lower bounds.
This last use of the actual union allows arbitrary B∈N,
including negatives with W-quotients.

## Large columns and compression

Take 0<c<b/(3a). For a≥2 use the many-row estimate of
the preceding note with h=a−1 to choose a size bound.
Test all B through this bound by the preceding finite
construction. For a=1 no tests for B are needed.
Choose U′ sufficiently large, then r=⌈c|U′|⌉, and fill
both lists to length r using the b|U′| available dimension,
retaining independence of all entries together. For all B
beyond the size bound and every 0≠S⊆V, the many-row estimate
gives m_B(qS,P(V′))≥a. Since m(S,P(V))≤a and applying P(q)
can only decrease it, (1) follows for each list.

For an infinite field, take the affine pencil through the
two lists, using the first plus λ times the second. Entries
remain independent, jointly for any two different parameters.
For the bounded B require that both finite-dimensional common
kernels in the detection argument have the same dimensions
as for all rows. These are open conditions on λ and hold
at zero. Indeed on the fixed L_B the contractions are
defined for every row in the pencil. All rank assertions
are given by nonvanishing of minors in finite spans. Thus
at most finitely many λ need be discarded. The same large-B
estimate still applies.

Finally for compression take just the first large list of
r rows and use as parameter a matrix in Mat_{a×r}(k) acting
on this list. For a fixed S on the prescribed finite list
put d=m(S,P(V))≤a. For each B the requirement that the
new tuple in P(U′) have m_B≥d is open. Indeed liftability
to the trace is linear and inside this subspace the bad
condition is a determinantal rank bound. Only finitely many
B matter, by the second fact after (2) of the preceding note,
applied to U′ with h=a. A full-row-rank matrix gives a
monic column by independence of entries.

For each relevant S,B with d>0 the open condition is
nonempty. In the original tuple either a row lies outside
the trace, or the left supports together span at least d
dimensions. In the latter case at most d rows suffice to
witness this. Select these rows and fill to a by any
other rows. This works also when one row lies outside the
trace. A finite intersection of the resulting open conditions
and the full-rank condition is nonempty over an infinite
field.

For simultaneous use over all lists, take the matrices
one at a time, choosing one for each list, with its row
space disjoint from that of each earlier matrix. There
are at most |k| lists. Since r≥2a each disjointness is
a nonempty open condition. Fewer than |k| proper algebraic
subsets of a fixed affine space do not cover it, by induction
on dimension with the one-variable root bound. Repeating
each list |k| times gives the choices, indexed jointly by
the pairs of a list and a parameter. Disjointness gives the
stated joint independence.
