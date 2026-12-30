# All finite resolutions on three simples at Loewy length four

Date: 2026-12-24T18:19:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Results

Use the [three-simple realization](2026-12-24-180812-three-simples-with-fourth-radical-power-zero.md),
over any field. As in the [two-simple control theorem](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md)
allow finitely many matrix tests on the input, with
admissibility preserved by T. We keep connectedness, both
right finitistic dimensions zero and thick generation by
projectives and injectives. The extra tests below still
give **three simples and fourth radical power zero**.

All the control statements in §1 of the two-simple theorem
have the following form here. Use c_n for the supremum
of |T^n V|/|V| on nonzero finite terminating admissible
inputs and b_n for that of |Ωⁿ Y|/|Y| on nonzero finite
outputs of finite projective dimension. Denote their
respective root limits by ρ,r_f. Use empty supremum zero.

* The little and big dimensions are infinite exactly for
  unbounded termination lengths in the respective size
  classes. For t(V)≤l on those inputs, l≥0, the bounds are
  2l+40 with different actions, 3l+40 with identical actions.
* With different actions one has for fixed K

      c_n ≤ K b_{2n},          b_{2n+40} ≤ K c_n,          r_f²=ρ.      (1)

  There are actual finite predecessors by minimal syzygy
  of a nonzero projective iff there are nonzero admissible
  finite W_j with T W₀=0, T W_{j+1}≃W_j. This also holds
  with exponential size bounds.
* With identical actions r_f³=ρ(1+r_f) and the
  [moment measure theorem](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md)
  holds with d=2.

All assertions hold too on [four simples](2026-12-24-175026-four-simples-and-fourth-radical-power-zero.md)
with fourth radical power zero. We explain that simpler
case at the end. Use left modules, homological degrees
and the notation of the three-simple proof.

## 2. The linear terms of an arbitrary resolution

Let A=G⋉I and let P be a minimal finite-length projective
resolution of any module Y, possibly infinite dimensional.
Write C=G⊗_A P. This is again minimal. The following tests
are direct summands of the bimodule I, each tensored on the
left by the simple S₁. Describe a right module by its three
spaces at 0,1,3 and the actions of a_i,b_i,c_i,d_i.

1. Use the existing test of §4 of the construction on
   k,k²,k. Only the index-zero arrows act, with c₀ into
   the second copy, b₀ from first to second, and a₀
   projecting from the first.
2. Add a test on k,k,k with a₀,c₀ identities and all
   other arrows zero.
3. For each matrix test first linearize it as in
   [§2 of the control theorem](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md#2-tests-by-simple-summands).
   If using the product B×B, test on each factor with
   identity on the other. Use three copies of k^p with
   a_i acting by the coefficients of the resulting p by p
   pencil, c₀ by the identity and all other arrows by zero.

The free ca products allow the last two tests. The radical
bounds persist. The first two tests are acyclic on (1)
of the construction. The third is acyclic there precisely
for inputs passing its test. Thus all the asserted minimal
resolutions on admissible inputs still work.

For each test D the complex D⊗_G C has zero positive
homology. Indeed S₁ has infinite pd by the simple summands
in the radical of its cover. A nonzero cycle gives a copy
of S₁ in the corresponding kernel on P in positive degree.
It lies in the radical of that kernel, since the kernel
has finite pd and a simple outside the radical would split
off. Projecting the differential from the radical of the
next projective onto the test summand gives exactly the
test boundaries, since the radical on the left kills S₁
and I²=0. This is the argument in §2 cited above.

Write U_n,V_n,W_n for the multiplicity spaces of P₀,P₁,P₃
in degree n of C. Write α_{n,i},β_{n,i},γ_{n,i},δ_{n,i}
for coefficients in the differential out of degree n along
a_i,b_i,c_i,d_i, respectively. In particular δ goes from
V_n to W_{n−1}. Suppress index zero on α,β,γ when no
second index is written.

The first test shows that for n≥2 the following is invertible.

    ( α_n    0   ) : V_n ⊕ W_n → U_{n−1} ⊕ V_{n−1}.
    ( β_n    γ_n )

Indeed the target slots are killed by the next differential
and the source slots receive no boundaries. The second test
says that W_{n+1}→V_n→U_{n−1} with γ_{n+1},α_n is exact
at V_n. Thus β_n takes ker α_n isomorphically to the
quotient of V_{n−1} by im γ_n, identified by α_{n−1}
with U_{n−2} for n≥3. Write

    V_n = V_n¹ ⊕ V_n²,
    V_n¹ = ker(α_{n−1} β_n),           V_n² = im γ_{n+1} = ker α_n

for n≥3. Then α_n identifies the first part with U_{n−1}
and α_{n−1}β_n identifies the second with U_{n−2}.

The length-two equations in the zero composite now identify
the linear part completely in high degrees.

* The free ca row gives α_{n,i} γ_{n+1,j}=0, so the α's
  vanish on part 2 and the γ's land there.
* The r_i row gives

      β_{n−1} β_{n,i} + γ_{n−1} δ_{n,i}=0.

  Applying α_{n−2} shows that every β_{n,i} lands in
  part 1. The ba slides give
  α_{n−1} β_{n,i}=α_{n−1,i} β_n. This kills part 1
  on the right since β_n takes values in part 1 and
  kills part 1 by its defining equation after applying
  α_{n−1}. Thus all β's kill part 1. Returning to the
  r_i row now gives δ_{n,i}=0.
* Group U_j,V_{j+1}¹,V_{j+2}²,W_{j+3} as a column at j.
  Identify these via the three index-zero maps. The slides
  in the ba and cb rows say that all three tuples of
  coefficients agree. The other equations of E are precisely
  the presentation of R on U_j.

For example all these calculations apply with all indices
of outgoing maps at least 6, and we may retain full columns
j≥8. The length-one differential there is a sum of the
shifted resolutions of Φ N(Z_j) for R-modules Z_j on U_j.
Signs of the shifts can be absorbed in the identifications.
These columns are direct summands for this differential
alone. All omitted terms occur in degrees ≤10.

## 3. Higher path lengths

We give the details because replacing C by its linear part
without an argument could lose extensions. We may arrange by
a change of basis that the differential on columns j≥16
goes only to the same column and later ones.

Write ∂=∂₁+∂₂+∂₃ by path length. Each component of ∂₂
from column j to column i<j is a degree-minus-one chain
map for ∂₁, since ∂₁∂₂+∂₂∂₁=0. The same applies to ∂₃
because the products have length four. For j≥16 a target
has to be a full column by degree. The chain map is
null-homotopic. Indeed it gives a derived map between
the resolved modules in Ext degree i+1−j. A negative degree
gives zero. In degree zero it is also zero since the map
between the generators in degree j would have to use a
positive-length path from 0 to 0. The resolutions are
bounded projective, so this vanishing suffices.

For a length-r component we can take a homotopy consisting
only of entries of length r−1, by projecting the homotopy
identity to length r. First remove all the stated length-two
components at once by conjugating by the identity plus
the signed homotopies. In length two this adds exactly the
commutator with ∂₁, and the change of basis is invertible
by nilpotence. Now do the same in length three. The length-one
part is unchanged and the length-three argument still works.
This proves the assertion without requiring any bound on
the finitistic dimension of G.

The diagonal differential is a complex. In a column j≥16
it gives the resolution of a module Z'_j whose associated
radical layers with their arrow maps are those of Φ N(Z_j).
Indeed filter the terms by path length plus the position
0,1,2,3 inside the column. The linear part is the associated
graded complex and is exact in positive positions, so the
assertion follows by the finite filtration. On the cokernel
this is exactly the filtration induced by the radical powers
of its projective cover. In particular the graph of the R-action
is still read as

    ker( (Z'_j at 0)^{m+1} → (J Z'_j / J² Z'_j at 1) )                 (2)

using all a arrows. The projection of this graph onto its
zeroth input is an isomorphism.

In the subcomplex on these columns its degree-j homology
is Z'_j. Indeed extending a sum of higher columns downwards
by one more column adds its homology in the bottom degree
and does not change the previous homology, by the long
exact sequence. The omitted terms are in degrees ≤18.
Thus H_j C≃Z'_j for j≥19.

The higher terms **within** a column have no effect on
its tensor answer. The only possibilities for the three
maps in order from the bottom are

* ba in the map out of position 1,
* r_i out of position 2,
* cb and cbb out of position 3.

For I the r_i and cbb actions are zero. Recall §3 of the
three-simple proof. The ba terms act by A_i B_j from
the extra Y₂ in position 1 to D₀ in position 0. Indeed
they kill the common H₀ since B_j on it goes into the
bottom of the shifted triple, killed by A_i. They also
kill Y₁ and U'. Eliminate them by a shear out of the
identity disk on Y₂. The cb terms act by B_i C_j into
K in the extra Y₁ in position 2. To see this, their
active image is in the bottom of the shifted triple,
contained in Y₁, hence in K by definition. Eliminate them
by a shear using K→Y₁ from position 3. All the test
summands kill the listed higher paths. This proves the
assertion also for arbitrary inputs.

## 4. Reading the tail

For the pencil tests of §2, a column j has homology only
in degrees j,j+1, the cokernel and kernel of the pencil.
Passing successively from higher columns to include the
next one down gives a filtration on homology by the column
answers. There is no connecting map on homology by degree.
The omitted terms end by 18 and all positive homology on
these tests vanishes. Thus all Z_j for j≥19 are admissible.

Now tensor with the whole I. On columns j≥19 the only
homologies are in degrees j+1 and j+2, equal to

    Φ N(T₀ Z_j),                      Φ N(T₁ Z_j),

respectively. Again the degree ranges give a filtration on
homology, and the omitted terms end by 21. Using the ideal
sequence on P gives

    H_n C ≃ H_{n−1}(I⊗_G C)             (n≥2).

So for n≥23, Z'_n is an extension with factors
Φ N(T₀ Z_{n−2}) and Φ N(T₁ Z_{n−3}). Applying (2) gives
an extension of the **R-modules**

    Z_n  with factors  T₀ Z_{n−2}, T₁ Z_{n−3}.                         (3)

Indeed the graph construction is functorial on these objects,
and identifies each graph with the vertex-0 space. That
vertex functor is exact. This argument does not need any
claim that all extensions over G are undeformed.

The terms of P are read directly from the columns of C,
since reduction preserves the top. Thus in degrees n≥23,

    |Ωⁿ Y| ≤ |P_n| ≤ K ∑_{i=0}³ |Z_{n−i}|,
    |Z_n| ≤ K |Ω^{n−1}Y|.                                              (4)

The second inequality uses the vertex-0 part of Tor_n^A(G,Y)
and dimension shifting. The assertions about vanishing also
work for arbitrary dimensions. Each fixed matrix rank on Z_n
is a continuous linear test of the outgoing profile for
finite Y of finite pd. Indeed (2) and the Tor description
use kernels, images and quotients of fixed finite systems
of linear equations after lifting arrows to resolutions.
Use [the finite test calculation](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md#1-reading-the-iterated-sizes).

## 5. Consequences

With different actions write Z_n=(V_n,V'_n). The two
factors of (3) are in distinct coordinates, so

    V_n ≃ T V_{n−2},                  V'_n ≃ T V_{n−3} ≃ V_{n−1}

for n≥24. All sufficiently late V_n terminate because C is
bounded. At 2n+40 the first bound of (4) uses just V_j with
2n+36≤j≤2n+40. Each is T^n of a module in the fixed strip
36 through 40 of size at most a constant times |Y|. For the
lower bound in (1), reduction of the inflated-input resolution
simply takes the direct sum of the given columns. At 2n the
vertex-0 homology contains T^n V, so its size is bounded by
a fixed multiple of |Ω^{2n} M(V)|. This proves (1) and the
termination criterion, including the stated cutoff (apply
the vanishing implication also at 2l+41).

From an infinite chain of actual predecessors Y_j of a
nonzero projective read V₃₂ on Y_j. By Tor dimension shifting
and (3), T takes a term to the one two places earlier.
The first two terms vanish. The sequence cannot vanish
identically by (4) applied to Ω⁴⁰ Y_j at large j. Choose a
nonzero parity and begin at its first nonzero term. The
converse uses X(W_{j+1}) and the interleaving in the
construction. All size bounds respect exponential bounds.

For identical actions use R=B and both outputs T in (3).
All late Z_n terminate by exactness of T and boundedness of
C. Indeed T^i Z_n is a subquotient of Z_{n+2i}. For a bound
l on termination indices expand (3) back to 20,21,22 by
steps two and three. Each path uses T once per step. This
gives the stated cutoff using (4). Conversely the minimal
resolution by columns with both branches gives unbounded
pd when the indices are unbounded, also on arbitrary modules.
For finite modules the same paths give the generating series
upper bound ∑ c_j(w⁻²+w⁻³)^j whenever ρ(w⁻²+w⁻³)<1, up to
a fixed factor at each w>0 coming from the starting and
ending strips in (4). For the reverse bound degree 2j+i
of the reduced resolution on input V has at least
binom(j,i)|T^j V| in vertex-0 homology. This proves the
root equation just as in the [one-step version](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md#5-size-termination-and-compatibility).
For the moment theorem the recurrence for the iterated
sizes and both estimates there now follow from (3),(4).
The required upper controls are |T^m Z_n|≤c_m|Z_n|.
This gives the theorem with d=2.

For the four-simple version the same proof simplifies.
Use separate identity disks at each step, and a pencil
as test on 0,1 with zero elsewhere. The three index-zero
maps are isomorphisms in high degrees. There are no loops
or return arrows, so the same columns follow from the
slides. Every higher path goes to a later column. The
column resolutions and tensor computation are the original
ones from the four-simple proof. Thus §§4–5 apply with no
deformations, the same estimates and the same constants
in the shifts.

## 6. One syzygy per operation

There is a useful refinement. For different actions and any
operation Θ in the theorem, denote the corresponding first
inflation by M and put

    C_Θ(V) = Ω⁴ M(V) ⊕ (A e₃ ⊗ V).

Then

    Ω² C_Θ(V) ≃ C_Θ(ΘV),           c |V| ≤ |C_Θ(V)| ≤ C |V|.           (5)

Indeed the left side is Ω⁶ M(V). In the minimal
resolution from degree 6 onwards the sole extra term
compared with that for ΘV shifted by two is A e₃⊗ΘV at
degree 6, from the last position of P(1,ΘV)[3]. No map
into this term occurs from degree 7, by the choice zero
into the acyclic part in [§5 of the four-simple proof](2026-12-24-175026-four-simples-and-fourth-radical-power-zero.md#5-the-minimal-resolution).
Taking the cokernel proves (5). At the next degree there
is just the shifted resolution, giving also

    |Ω C_Θ(V)| ≤ K |ΘV|.

Now take Θ=T² and define

    X₁(V)=C_Θ(TV) ⊕ Ω C_Θ(V).

The direct sum and (5) give

    Ω X₁(V) ≃ X₁(TV),          c |TV| ≤ |X₁(V)| ≤ C |TV|.               (6)

These are exact functors by the original kernel sequences.
In particular pd X₁(V)=t(V)−1 whenever TV≠0. Using c_n
for T one has

    c_n ≤ K b_n,                b_{n+41} ≤ K c_n,           r_f=ρ.     (7)

For the first inequality in even degrees use (1). In odd
degree 2j+1 the projective term of the minimal resolution
of M(V) on a terminating input includes the position 1
of the active column for Θ^j V. Thus b_{2j+1} bounds
c_{2j} up to a fixed factor by the top of the syzygy,
and c_{2j+1}≤K c_{2j}. For the second inequality apply (1)
to Θ at the next even index ≥n, using b_{j+1}≤K b_j and
c_{j+1}≤K c_j.

For a precise retraction use S for syzygy on outgoing
profiles and P for T on matrix ranks of terminating
admissible inputs. The continuous positive linear maps on
the corresponding closed cones

    H(r_V)=d_{X₁(V)},             D(d_Y)=½(P r_{V₃₂(Y)} + r_{V₃₃(Y)})

satisfy

    S H=H P,             D S=P D,             D H=P³⁸.                    (8)

Here r and d denote unnormalized ranks and Hom profiles.
The V_j are from §5 with operation Θ. For H use the polynomial
input formulas and continuity of minimal syzygy, for D the
Tor tests of §4. The first two identities follow by (6)
and V₃₄≃T² V₃₂. On C_Θ(V) the two recovered representations
in degrees 32,33 are Θ¹⁸V and zero respectively. Indeed
the active columns of M(V) have vertex-0 homology on the
first factor only at even degrees, and the shift is four.
On Ω C_Θ(V) they are zero and Θ¹⁹V. This proves the last
identity.

On a two-sided orbit h_t, (4) bounds |h_t| by a fixed
multiple of the sum of the sizes of V_{32},V_{33} read
at finitely many shifts from t. To use just D, read the
second summand at index 33 one step earlier for an index
32 test, or shift all tests in (4) down to 33. Explicitly
for n≥40 read V_{n−i} on h_{t−n}, for 0≤i≤4, as V₃₃
on h_{t−33−i}. Thus D detects zero, eventual vanishing
and the presence of exponential bounds backwards, including
on limits. Together with (8) this gives a retraction on
two-sided orbits after shifting by −38.

## 7. Applications at this size

The [applications of the one-step construction](2026-12-24-125528-which-resolution-phenomena-already-occur-on-two-simple-modules.md)
now work with three simples and fourth radical power zero.
Here is the transfer in detail.

* For the embedding of rank dynamics and the one sequence
  with all compact metric homeomorphisms, use X₁ in place
  of X. Equations (6),(8) replace the respective one-step
  formulas. In the test back and the orbit retraction use
  38 in place of 20. The dyadic section is unchanged. The
  sizes and last nonzero indices for X₁ are precisely the
  ones needed in that proof, and (7) gives radius one in
  the one-sequence construction.
* For the [eight tests](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md)
  combine different-action and identical-action cases by
  taking the product on input algebras as in §2 of the
  application proof. In the former use the square T² as in
  §6. Formula (3) and the bounds (4) apply on each factor
  and to their sum respectively. Thus for a nonzero orbit
  at least one factor contributes. A different-action
  contribution gives an input orbit via D, preserving
  zero tails and exponential bounds. An identical-action
  contribution gives a nonzero moment measure on positive
  rates, and excludes a zero tail. For actual predecessors
  in the different-action factors take V₃₂ on the sequence
  as in §5 and retain a nonzero parity. A chain for T²
  interleaves to one for T by inserting T of each term
  before it, starting at the first nonzero term. The
  converse uses (6). The positive radius and unbounded
  dimension tests follow from §5 and (7). Thus the same
  unions, input choices and undecidable pairs work.
* In the proof on [growth and decision complexity](2026-12-24-125528-which-resolution-phenomena-already-occur-on-two-simple-modules.md#3-arbitrary-laws-and-decision-complexity)
  the two inequalities on sizes may use (7), with 41
  replacing 20. In particular no time change is needed.
  For identical actions the test on radii uses
  r_f³=(1+r_f)ρ and a finite upper bound l on last
  iterate indices gives 3l+40. In a parameter specialization
  retain also bases for the short submodule K and quotient
  U' of §3 of the construction. These use finitely many
  matrix ranks and row reductions, so introduce only
  finitely many additional exclusions on the line.
* The [fixed two-counter program](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md)
  can use T itself and (1). On the inflated modules M_j
  a finite time t≥2 now gives pd 2t+4, and nontermination
  gives infinite pd. The modules are pairwise Hom-orthogonal
  absolute bricks because they are generated at 0 and
  (2) recovers the inputs, with every input map lifting.
  The bound |ΩⁿY|≤K(n+1)²|Y| on every finite-pd module
  follows from (1) and bounded one-step size. The radius
  is one. Undecidability and eventual domination of every
  computable function by the largest finite pd in size
  ≤d are unchanged, since input sizes are still proportional
  to j+1. For rigidity take the four-simple version. Any
  extension over its directed base has zero space at 3,
  hence is an extension over the three-vertex presentation
  algebra and splits by the same graph argument and
  semisimplicity on finite inputs as for the counter program.
  Over the square-zero extension the ideal action on the
  middle module factors from I⊗_G M_j to the submodule
  because both ends are inflated. That tensor is already
  zero by the two shifted outputs in the construction.
  Thus the first self-extension also vanishes there.
