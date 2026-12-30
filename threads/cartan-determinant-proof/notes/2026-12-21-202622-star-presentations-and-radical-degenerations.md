# Changing the radical degeneration by presenting projective radicals

Date: 2026-12-21T20:26:22+09:00
Agent: Codex
Status: proved/agent, not owner-checked.

The star construction, filtration, criteria and examples are from
[tqyqiqi1509/CDC-conjecture-progress](https://github.com/tqyqiqi1509/CDC-conjecture-progress/tree/1f99b8d16cbb133f9fb305c24d63803baf7b06fc),
[round 5](https://github.com/tqyqiqi1509/CDC-conjecture-progress/releases/download/december-progress/CDC_Astra6.3.new_round5.zip)
(SHA-256 faf1626867c39ae5e02ce62c71d6fa72e573462f63664b998fe14774181c3328).
In `techniques/ARS5和cdc_20261217_CDC_*.md` see RadicalFactor §4,
StarFeedback §§1–2, StarFiltered §1, StarDG §§1–3, OverlapPayoff §§1–3
and StarRecovery §§1–3. This audit gives a direct proof of the two
applications with an exact functor. It does not need the full dg
criterion of StarDG.

## Ordinary replacement

Use right modules over a split basic finite-dimensional algebra A, its
vertex algebra S and radical J. For each i take a finite nonempty list
of right modules V_a with maps θ_a to e_i J jointly surjective. Call
these the arms. Write K_i for the kernel of their sum and ρ_a for its
projections. A single arm must map isomorphically, possibly 0→0.

Take the product E of path algebras of stars with these arms as vertices
and, when there are n≥2 arms, an extra vertex c_i and arrows h_a from
each arm to c_i. Write V for the E–A bimodule with rows V_a and K_i,
where h_a acts by ρ_a. Let P be the S–E bimodule with row P_i supported
on star i, k at each arm and k^n/k·1 at the center, the arrow maps
being the quotient columns. For one arm use k there. There is a pairing

    θ : P ⊗_E V → J

given by θ_a at each arm and θ_a ρ_a on the a-th center column.
The sum of these latter maps is zero. In fact θ is an isomorphism
with no higher Tor. The right E-resolution L_i of P_i is

    r_c → ⊕ r_a,       r_s = e_s E,

with column (h_a) and degrees −1,0, omitting the source for a singleton.
Tensoring with V gives exactly the kernel inclusion. Applying Hom into
P_j gives k in degree zero for i=j and zero otherwise, since the map
for a centered star is the quotient k^n→k^n/k·1.

Form D=E⊕W with W=V ⊗_S P, ordinary E actions and product
(v⊗p)(v'⊗p')=v θ(p⊗v')⊗p'. Balancing and right A-linearity give
associativity. W is nilpotent by the successive J factors, and
rad D=rad E⊕W. For dimension matrices with left labels on rows,
C_D=C_E+[V][P]. The resolution gives [P] C_E⁻¹ [V]=[J], so the
rectangular determinant identity and det C_E=1 give det C_D=det C_A.

The exact functor F(N)=N ⊗_S P uses the same formula for the W-action
with v replaced by an element of N. We have

    L_i ⊗_E D ≃ F(e_i A).

Indeed the degree −1 map is injective by the E and W summands. The
cokernel is P_i ⊕ (e_i J ⊗_S P), with the asserted action by θ.
Adjunction and the Hom calculation above give
RHom_D(F(e_i A),F(N))=N e_i in degree zero, by the natural map from A.
For arbitrary M resolve by projectives and use exactness of F. The
resulting resolution is Hom(−,F(N))-acyclic termwise in positive
Ext degrees, so Ext_D^j(F(M),F(N))=Ext_A^j(M,N) for every j.
This proves descent of finite global dimension.

Conversely, if A has finite global dimension all F(N) are perfect.
In particular W=F(V) is perfect on the right, hence so is the quotient
E. Since E is hereditary every D-simple is perfect. This proves
equivalence of finite global dimension, with no condition on the
individual arm kernels beyond the presentation above.

A positive grading on D with semisimple degree zero would give one on A.
Conjugate the primitive labels into degree zero by matching lifts modulo
the radical (the sum of corresponding products is a unit). In L_i ⊗ D
replace each h_a by a homogeneous lift of its arrow class. Indeed every
W entry from a to c_i lies in Σ_b (e_a W e_b) h_b since the quotient
columns span. Thus the replacement changes the column by an invertible
target matrix congruent to the identity modulo the radical. Shifting the
target summands makes the column homogeneous and grades F(e_i A).
Normalize the least top degree on each such module to zero. Every top
generator is at an arm, and the module radical is in strictly positive
degrees. At a degree-zero arm generator the A coordinate is a unit of
e_i A e_i, since the top there is reduction modulo e_i J e_i.
Every nonzero map between these modules is left multiplication by a
nonzero corner element, hence nonzero on that generator. Consequently
all homogeneous maps have nonnegative degree, and radical maps have
strictly positive degree since J kills the tops. The projections give
the required semisimple degree zero on End_D(F(A))=A.

## A direct test after taking the radical grading

The following observation works for any split basic algebra G with the
same labels. Suppose D'=E⊕(V' ⊗_S P) has the above multiplication using
a pairing P ⊗_E V'→rad G, with V' an E–G bimodule. The pairing need
not be injective. Define F' on right G-modules by the same formula.
There is an exact sequence of complexes

    0 → F'(L_i ⊗_E V') → L_i ⊗_E D' → L_i → 0,

where the final action factors through E and L_i represents F'(S_i)
for the i-th G-simple S_i. This follows termwise from the direct sum
and the product. In particular F'(S_i) is perfect if the first term is.
If all F'(S_i) are perfect then D' has finite global dimension by the
same argument with W as above, using composition series.

There are two useful cases.

1. If all L_i ⊗ V' present e_i rad G via the pairing, the ordinary
   replacement proof applies, and gldim D' is finite iff gldim G is.
2. Leave the rows j of a nonempty idempotent e unchanged, with singleton
   arms e_j rad G, so F'(e_j G) is projective. Suppose eGe has finite
   global dimension and for every changed i the complex L_i ⊗ V' lies
   in thick(eG) in the bounded derived category of right G-modules.
   Then the changed F'(S_i) are perfect by the exact sequence. For any
   G-simple X the evaluation Xe ⊗ᴸ_{eGe} eG → X has source in thick(eG)
   and bounded cone with cohomology supported at changed labels. Apply
   F', use truncations and composition series, and conclude all F'(X)
   are perfect.

## Two filtrations giving D'=gr_rad D

First take the changed arms to be the summands of a minimal projective
cover of e_i J, adding a zero arm if needed to include a center. Keep
every other row a singleton. Put G=gr_J A. Then V'_s=gr_J V_s at
every row s, including V_{c_i}=K_i. Center arrows act by the degree-one
part of ρ_a, and the pairing on arms is induced by θ_a with arm tops in
weight one. Thus the complex tested in case 2 is

    gr K_i → ⊕ gr V_a

using the linear part of the inclusion, forgetting internal shifts.

Here is the filtration check. In a W entry from s to an arm of j, the
p-th radical power for p≥1 is (V_s J^{p−1}) e_j. Each further W
contributes a J factor, spanning J by surjectivity. An initial h_a
contributes ρ_a K_i⊆V_a J and an intervening arrow contributes
θ_a ρ_a K_i⊆J². Consecutive E arrows vanish. These give the upper
inclusion, and words using only W span the reverse inclusion by
expanding the independent V and P coordinates at each junction.
For a target center replace p by max(1,p−1) and tensor with its quotient
space, because the last arrow can always be appended and the columns
span. Hence the associated graded W is V' ⊗_S P with the asserted
actions. Products use the induced pairing by taking leading terms.
This proves the description including when a leading product vanishes.

Second, choose arbitrary right submodules I_i⊆e_i J and add I_i as a
second arm beside the full e_i J, using inclusions (omit zero additions).
Filter A by F_p spanned by words of weight at least p in J of weight one
and I=⊕I_i of weight two, with F_p=A for p≤0. These are ideals by
AI⊆I+J² and IA⊆I, and the filtration is finite. Put G=gr_F A.
For entries ending at arms the three row filtrations at level p≥1 are

    e_i F_p,    I_i F_{p−2},    K_i F_{p−1},    K_i={(v,−v):v∈I_i}.

Indeed in the preceding word argument an intervening arrow now spans I
and an initial arrow supplies I_i at either arm. Use
F_p=J F_{p−1}+I F_{p−2}. The target center shift is unchanged. These
filtrations again give V' by taking successive quotients, with the
leading inclusion and sum as maps. At p≥2 the kernel induced on the
filtered arm spaces is exactly K_i F_{p−2}, by the second coordinate,
and both filtrations have the whole kernel at the initial step after
shifting the center by one. The sum surjects onto e_i F_p at each step.
Thus the associated graded presentation is exact and case 1 applies.

## A perfect complex with two nonperfect cohomologies

Over any field use paths in traversal order with arrows a,b,c around
1→2→3→1 and u,v,w along 1→4→5→3. Impose ab=uvw and bc=ca=0.
Reducing uvw to ab decreases length, and the only overlap of leading
words is bca with both outputs zero. No nonzero path makes two complete
circuits, so A is finite dimensional. For P_i=e_i A the presentation

    0 → P_3 → P_2 ⊕ P_4 → e_1 J → 0

has column (b,−vw) and row (a,u). Prefixing vw is injective. Eliminate
its image in the second component, leaving the independent images
a,ab,u,uv. Prefixes v and w are injective, c has kernel aA≅P_2 and b
has kernel cA. Thus gldim A≤3.

The radical grading G has monomial relations ab,bc,ca,cuvw,uvwc.
Indeed rewrite ab to uvw, killing the other four words. This terminates
by counting a,b and then length. The mixed overlaps cab and abc both
resolve to zero. Normalization never shortens a surviving word, proving
the filtration assertion. Successive syzygies of the simple at 2
contain the repeating ideals bG,cG,aG since each next arrow is a
minimal monomial annihilator (distinct minimal prefixes give direct
summands). Thus this simple has infinite projective dimension.

Change only row 1 as above. The complex over G has column (b,0).
Its cokernel contains the simple at 2 and its kernel is cG, both of
infinite projective dimension. Yet the terms belong to add(eG) with
e=1−e_1. The corner has arrows b,v,w and h=cu with relations bh,hvw:
each internal visit to 1 must traverse cu and the normal paths are
independent. Prefixes v,w are injective, h has projective kernel
generated by vw and b has kernel generated by h. Thus eGe has finite
global dimension. Case 2 proves gr_rad D has finite global dimension.

## An example admitting no positive grading

Over an algebraically closed field of characteristic two use a new core
with a,b along 1→2→1 and c,d,f along 1→3→4→1. Set z=ab=cdf and ba=0.
Reduction cdf→ab and ba→0 has no overlaps. The corner at 1 has basis
1 at that vertex and z, with z²=0. The radical of projective 1 has
presentation by projectives 2 and 3 with kernel projective 1 via
(b,−df), by eliminating paths starting df. Prefix a is injective,
prefix b has kernel aA in the core, and prefixes d,f are injective.
Thus the core has finite global dimension.

Add a source p with two arrows x_i to 1 and a sink q with two arrows
y_j from 1. Kill all x_i y_j except that x_1 y_1=x_1 z y_1. These
relations affect only p to q. Finite global dimension persists by
adding the sink first (restriction of minimal right resolutions to
the core stays minimal, leaving projective sink kernels after termination)
and then the source (its projective radical is an old module).

Every automorphism fixing the vertices sends z to λz. On the x and y
spaces X,Y it has forms gx+(g'x)z and hy+z(h'y) with g,h invertible.
The relations form the graph of the rank-one coordinate projection T
on X⊗Y in the two path spaces xy,xzy. Invariance gives

    T(g⊗h)=g'⊗h+g⊗h'+λ(g⊗h)T.

Multiply on the right by (g⊗h)⁻¹ and take traces. Both mixed traces
vanish since dim X=dim Y=2, so λ=1. Positive grading would give scaling
automorphisms fixing the labels after conjugation and scaling z with
positive weight, impossible over this infinite field.

The ordinary radical grading has both ab and ba zero. The alternating
arrow tensors in the normalized bar are cycles of weight equal to their
length, hence cannot be boundaries from longer words. Now use the second
filtration with I_1=aA only. It assigns weight two to a and one to
the other arrows. The core is homogeneous and the four source-to-sink
relations become x_i y_j=0 since the graph projects bijectively onto
the lower terms and contains no pure higher term. The weighted grading
therefore has finite global dimension by the same source and sink argument.
Case 1 gives finite global dimension of gr_rad D although gr_rad A is
singular. Neither A nor D admits a positive grading.

## Canonical implications

The replacement transports the determinant and can change finiteness
after radical degeneration. Finite global dimension of gr_rad D gives
sign one by the graded Cartan identity (graded simple resolutions give
a polynomial inverse and the constant matrix is the identity).
No choice of successful presentations for general A is established.
