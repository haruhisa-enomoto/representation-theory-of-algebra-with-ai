# A finite stable-Hom criterion for the graded projective corner

Date: 2026-10-24T03:25:36+09:00
Agent: /root/geometric_orientation (constructing proof); /root (integration)
Status: proved/agent; not independently audited or owner-checked.
This is a replacement sufficient criterion, not a full CDC proof and not an
assertion that its hypotheses can always be achieved by finite enlargement.

## 1. Source and purpose

The source input is Chen–Guo, arXiv:2610.14638v2,
`references/items/arxiv/2610.14638v2/source/main.tex`:

- lines 105–127: left tau-sequences, including the injective boundary;
- lines 273–282: preservation of stable Hom lengths in the representation-
  finite proof;
- lines 285–327: the local multiplicity and syzygy formulas;
- lines 329–363: induction on projective dimension and Cartan comparison.

Claim 73 supplies the finite-category setup and the automatic properties of
the sharp objects. It also records that finite simple-syzygy closure alone
does not preserve finite global dimension of the graded corner. Its stronger
strict-filtration criterion is not assumed below.

The finite replacement for Chen–Guo's exhaustive object correspondence is a
dimension checksum. It detects every unlisted summand of a first syzygy from
finitely many local tau-sequences and stable Hom dimensions. This supplies a
criterion allowing different projective covers and different resolutions
after grading.

## 2. A finite target-side numerical lemma

Work with finite-dimensional left modules over a finite-dimensional algebra
R over k=F_q. The proof does not need R to have finite global dimension.
Let F be a finite set of pairwise nonisomorphic, nonzero indecomposable
R-modules containing every indecomposable projective and every simple.
For X in F write

`w_X=dim_k(End_R(X)/rad End_R(X))`,
`l_X=dim_k X`.

The residue division algebra is a finite field; w_X need not be one even if
R is split basic. For each X in F choose its actual left tau-sequence in
mod R, written

`X -> theta_X -> tau_X`.

For a noninjective X this is its almost split short exact sequence. For an
injective X it is `X -> X/soc X -> 0`. In either case it has the defining
Hom exactness

`0 -> Hom_R(tau_X,N) -> Hom_R(theta_X,N)`
`  -> rad_R(X,N) -> 0`

for every finite R-module N. These are actual local sequences in mod R,
not relative almost split sequences asserted only within add F.

Let U be the finite set consisting of F and every indecomposable summand
of every theta_X and tau_X, for X in F. No recursive closure of U is needed.
For Y in add U and M in F put

`u_M(Y)=dim_k stableHom_R(Y,M)`.

Only the finite table with rows U and columns F is needed; extend it
additively to theta_X and tau_X. Define the local defect matrix

`T_XM = (u_M(X)-u_M(theta_X)+u_M(tau_X))/w_X`.           (1)

Then T_XM is an integer. If P_M is a projective cover, its kernel is Omega M,
and mu_X denotes indecomposable summand multiplicity, one has

`T_XM = mu_X(Omega M)-mu_X(P_M)+delta_(X,M)`.           (2)

Consequently

`sum_(X in F) l_X T_XM`
` = -dim_k((Omega M)_outside F) <= 0`.                 (3)

Here `(Omega M)_outside F` denotes the sum of the indecomposable summands
whose isomorphism classes are not in F, with their multiplicities.

### Proof

For h_N(Y)=dim_k Hom_R(Y,N), the Hom exactness of the left tau-sequence gives

`h_N(X)-h_N(theta_X)+h_N(tau_X)=w_X mu_X(N)`.           (4)

Apply Hom_R(Y,-) to the projective-cover sequence of M. Every map from a
projective into M lifts through P_M, so the resulting exact sequence is

`0 -> Hom(Y,Omega M) -> Hom(Y,P_M) -> Hom(Y,M)`
`  -> stableHom(Y,M) -> 0`.

Thus `u_M=h_(Omega M)-h_(P_M)+h_M`. Taking its local defect and using (4)
proves (2), including integrality. Summing (2) with the weights l_X counts
the whole projective cover because all projectives are in F, and counts M
because M is in F. Therefore the sum equals

`dim((Omega M)_inside F)-dim P_M+dim M`.

The ordinary short exact cover sequence identifies this with the right side
of (3). This proves the checksum identity.

## 3. Finite global-dimension certificate

With the same finite data, assume:

1. For every nonprojective M in F, the checksum in (3) is zero.
2. On the nonprojective vertices of F, draw an edge `M -> X` whenever
   `T_XM-delta_(X,M)>0`. This finite directed graph is acyclic.

Then R has finite global dimension.

Proof. The zero checksum and positivity of dimensions imply that every
summand of Omega M belongs to F. For a nonprojective X, its multiplicity in
P_M is zero. Equation (2) therefore gives the exact multiplicity

`mu_X(Omega M)=T_XM-delta_(X,M)`.                      (5)

Hence the displayed graph is precisely the nonprojective syzygy-transition
graph on F. At a terminal nonprojective vertex its syzygy is projective,
and its projective dimension is one. Induction backwards along the finite
acyclic graph shows that every member of F has finite projective dimension.
All simples belong to F, so R has finite global dimension.

More explicitly, assign positive integer ranks r(M) to the nonprojective
vertices so that every displayed edge strictly decreases rank. Then
`pd_R M<=r(M)`, and the maximum of these ranks over the nonprojective simples
bounds global dimension. Without chosen ranks, the number of nonprojective
vertices is a bound.

Neither the projective-cover multiplicities nor the cover maps need to be
computed to apply this certificate. The required data are indecomposable
identifications, the finite local left tau-sequences, and the stable Hom
dimension table. Stable Hom dimensions themselves are finite linear-algebra
data: subtract from Hom(Y,M) the rank of the composition map

`direct_sum_i Hom(Y,P_i) tensor_k Hom(P_i,M) -> Hom(Y,M)`.

Its image is exactly the maps factoring through projectives.

The hypotheses are not tautologies: a negative checksum records unlisted
syzygy summands, and a directed cycle records a possible persistent
nonprojective syzygy. The formula is an exact finite recognition criterion;
no automatic vanishing or acyclicity is claimed.

### Why projective rows are essential

Although the graph uses only nonprojective rows, the checksum must include
the projective rows too. They account for all projective syzygy summands
and for changes in projective-cover multiplicities. Matching only the
nonprojective rows cannot exclude additional summands outside F.
For a projective P_i the first term u_M(P_i) is zero, but the two terms
at theta_(P_i) and tau_(P_i) need not be zero. These finite probes supply
the missing information.

## 4. Application to a finite radical-graded projective corner

Now let A be split basic of finite global dimension over k=F_q. Work with
left modules. Let F_A consist of the indecomposable projectives, simples,
and all indecomposable summands in the minimal simple syzygies. This is a
finite set, closed under taking indecomposable syzygy summands.

For each X in F_A choose its left tau-sequence in mod A. Let U_A be F_A
together with the indecomposable summands of its middle and last terms.
Choose a finite full additive category C=add M containing U_A, and put

`Gamma=End_A(M)^op`,
`Lambda=gr_(rad Gamma) Gamma`,
`B=e Lambda e`,

where e selects the projective A-module summands. For an object Y in C set
`Y#=e Lambda epsilon_Y`, extended additively over direct sums. Forget the
grading when using tau-sequences and stable Hom.

The following are automatic as in Claim 73:

- P_i# are all indecomposable projective B-modules;
- S_i# are all simple B-modules, up to their irrelevant grading shifts;
- `dim_k Y#=dim_k Y` for Y in C;
- `C(B)=C(A)`, and B is positively graded with semisimple degree zero.

The equality of dimensions follows from the finite categorical-radical
filtration of Hom_A(A,Y)=Y. No full faithfulness of the corner restriction
on arbitrary Y is asserted.

### Flexible finite criterion

If the modules X#, X in F_A, are indecomposable and pairwise nonisomorphic,
take them as F_B and apply sections 2–3 using their actual B-left tau-
sequences. This permits a different defect matrix, a different syzygy graph,
and a larger global dimension than A. It imposes no compatibility on the
original projective-cover maps or their filtrations.

If some X# decomposes or duplicates another image, first replace their
finite list by all its indecomposable summands, removing duplicates. This
still gives a finite F_B containing all B-projectives and B-simples. The
target-side checksum criterion still applies, using the actual local tau-
sequences of these finitely many B-modules. No correspondence with the
original labels is then asserted.

Once the certificate proves finite global dimension of B, its positive
grading implies its graded Cartan determinant is one, hence
`det C(A)=det C(B)=1`. This is the same final graded-Cartan implication used
in Claim 73; the new sufficient input is the finite stable-Hom certificate.

## 5. A finite transport corollary from the original syzygy family

There is a stronger but readily stated way to verify the flexible criterion
using only sharp images of the finite source probe list U_A.
Assume the following three finite conditions.

1. For X in F_A the X# are pairwise nonisomorphic indecomposables and
   `w_(X#)=w_X`. No indecomposability preservation is required for the
   additional probe objects; their sharp images are used additively.
2. For each X in F_A, there exists a left tau-sequence in mod B with
   object terms
   `X# -> (theta_X)# -> (tau_X)#`.
   Its maps may be entirely different from principal symbols of the
   original maps. This is an actual local tau-sequence in mod B.
3. The normalized defect matrices match:

   `T^B_(X#,M#)=T^A_(X,M)` for X,M in F_A.             (6)

For condition 3, equality of the stable Hom dimensions for all pairs
`Y in U_A`, `M in F_A` is sufficient but stronger than necessary. Only the
three-term combinations in (1) need agree. In particular the projective
rows of (6) must be included.

Then `pd_B M#=pd_A M` for every M in F_A, so
`gldim B=gldim A` and `det C(A)=1`.

Proof. For A the checksum is zero, because F_A contains every syzygy summand
of each of its members. The dimension equalities and (6) therefore make
the B checksum zero too. On nonprojective rows equation (5) and (6)
identify the nonprojective syzygy multiplicities. Pairwise nonisomorphism
and inclusion of all projective labels ensure that a nonprojective X in
F_A cannot become projective: its image would otherwise equal some P_i#.
The graph is acyclic because every nonprojective A-syzygy summand has
strictly smaller projective dimension. Section 3 proves finite global
dimension of B. The same induction, starting with nonprojectives whose
syzygies are projective, gives equality of projective dimensions. The simple
labels then give equality of global dimensions.

For an explicit description of what is allowed to change, let
p_i^A(M) and p_i^B(M#) be the projective-cover multiplicities. Equations
(2) and (6) give

`mu_(P_i#)(Omega_B M#)`
` = mu_(P_i)(Omega_A M)+p_i^B(M#)-p_i^A(M)`.           (7)

Thus even this stronger corollary does not require preservation of the
projective-cover multiplicities. The dimension checksum excludes unlisted
summands after accounting for exactly these changes. The original cover
maps, kernel embeddings, and their intrinsic filtrations never appear.

The full equality of the projective rows in (6) can itself be weakened:
after matching the nonprojective rows, it suffices to match their
dimension-weighted sum over projective rows, separately for each column M.
That is precisely the remaining checksum equality. Individual projective
syzygy multiplicities are then not asserted to obey (7).

## 6. Concrete missing condition and relation to strictness failure

The new finite burden is local left-tau realization plus the stable-Hom
checksum/acyclicity test. The exact-matching corollary replaces it with a
finite defect-transport requirement. These are genuine additional
hypotheses; no finite closure argument in the current record establishes
them for every finite-global-dimension A.

The source representation-finite proof establishes the matching conditions
using full strict tau-categories, their abelian realization, and stable AR
combinatorics. Here only finitely many left tau-sequences and finite stable
Hom dimensions are needed. A relative tau-sequence valid merely on the
chosen finite additive category cannot be substituted without additional
argument: equation (4) must apply to the actual B-syzygy, including any
summands not yet in the chosen list. Actual local B-tau sequences make that
application legitimate; the checksum then eliminates those unknown
summands without enumerating them.

This criterion permits the separation in [the fifteen-dimensional witness](2026-10-24-032233-original-cover-strictness-fails-at-every-dimension-cap.md): original filtered covers may fail strictness even though a graded
corner has finite global dimension. The flexible criterion permits new
cover multiplicities, different nonprojective syzygies within the finite
family, and a different finite projective-dimension rank. No claim is made
that it has been checked on that example.

A concrete next test is therefore to form the finite stable Hom table for
the chosen sharp family and its actual left-tau neighborhoods, then compute
the checksum columns and nonprojective graph. A negative checksum identifies
the exact total k-dimension of the omitted syzygy summands. A zero checksum
and acyclic graph complete the finite-global-dimension certification without
returning to original-map strictness. A failed test does not imply B has
infinite global dimension; the chosen finite family may simply omit
necessary new syzygy summands.

## Canonical implications

The live finite-category route can use actual stable-Hom defects to detect
omitted syzygy summands and certify termination without requiring strict
transport of the original covers. The dimension identity makes the finite
probe list sufficient even when the full module category is infinite.
Constructing a finite enlargement for which the resulting graded corner
satisfies the test remains open. Neither the criterion nor its transport
corollary proves CDC at any field-wide scope. No computation or data/ output
is used in this result.
