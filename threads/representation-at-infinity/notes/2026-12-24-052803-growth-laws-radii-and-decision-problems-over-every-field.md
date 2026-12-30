# A realization of growth laws, radii and decision problems over every field

Date: 2026-12-24T05:28:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix **any** field k. The following statements on finite-dimensional
algebras over k hold with prime-field input tables.

1. The [classification of the sequences b_n up to bounded shifts](2026-12-24-052142-all-growth-laws-for-the-largest-syzygy-ratios-up-to-bounded-shifts.md)
   holds unchanged. For a fixed upper bound on u₁ one can fix
   the number of simples and the shifts. The comparison constants
   can depend on the input.
2. The [classification of the radii by their rational upper cuts](2026-12-24-052027-which-real-numbers-are-finite-projective-dimension-growth-radii.md)
   holds unchanged. On a bounded interval one can fix the number
   of simples. In particular there are algebras over finite fields
   with noncomputable finite-pd growth radius.
3. Infinite little finitistic dimension and positivity of the
   finite-pd radius are respectively Π⁰₂-complete and Σ⁰₃-complete.
   The [additional promises](2026-12-24-052217-exact-decision-complexity-of-the-little-dimension-and-positive-radius.md) on the two
   reductions hold with a fixed number of simples. In the finite
   cases of the first problem there is no computable bound even
   in the length of the input multiplication table for the little
   finitistic dimension.

All realizations can be connected split basic, with radical
eighth power zero, both opposite finitistic dimensions zero
and Δ=0. In positive characteristic the dimension of the algebra
is allowed to vary. The fixed-dimension strengthening over
characteristic zero uses [another construction](2026-12-24-051912-a-fixed-multiplication-table-with-one-parameter-for-successive-dimension-losses.md).
Over a finite field only finitely many tables exist in each
dimension.

## 1. A universal list

Use the same universal list W_e of computably enumerable subsets
of ℕ³ and the fixed integer polynomial

    (b,j,z)∈W_e  ⇔   ∃𝐲∈ℕ^s   P(e,b,j,z,𝐲)=0

from [Section 2 of the arithmetic construction](2026-12-24-051912-a-fixed-multiplication-table-with-one-parameter-for-successive-dimension-losses.md#2-forcing-nonnegative-integers).
Here we will take the actual losses to be

    F_e(b,j)=2^{K+min {z : (b,j,z)∈W_e}},                               (1)

with K a fixed positive integer. Set L=2^K. At each b use the
initial list of these values stopping at the first missing
position. Let H_e(b) be its length, H_e=sup_b H_e(b) and w_m(e)
the largest reciprocal product in the sense of supremum over
all length-m subintervals of these lists. Use 1 at m=0 and zero
for an empty supremum at m>0. Set ρ_e=lim w_m(e)^{1/m}.

## 2. The presentation and the test selecting e

Use the [finite matrix presentation of integer arithmetic](2026-12-24-052617-finite-matrix-identities-for-arithmetic-in-every-characteristic.md)
throughout. All references to trees below mean the equations
of Section 1 there. Take a central unit g as base and a central
unit I for the program index. Give I an unconditional tree in
base g. Its auxiliary letters, called the parameter letters,
commute with every generator outside this tree. They need not
commute with one another. The additional test for index e will
be invertibility of M_e from (3) there, on this tree. Thus every
nonzero joint weight of g,I has integer index exactly e.

Use s,t with sts=s,tst=t, E=ts, U=st, and a unit h satisfying

    h s=g s h,          t h=g h t.

Take h commuting with all generators except s,t. Use a letter
w with (h−1)w=w(h−1)=U, Uw=wU=w. In particular U is zero on
the generalized h-weight 1. Take also a central unit B for
the label b.

For weights other than h=1 use the following relations. As in
Section 4 of the tree presentation multiply all their defining
differences by h−1.

* Use the arithmetic equations with parameters I,B,hg⁻¹,Z,𝐘
  to impose the polynomial P(e,b,j,z,𝐲)=0 on their **integer
  values**. Include all their trees, including one for hg⁻¹.
  Use more additions to form the integer z+K−1, with corresponding
  parameter X. All arithmetic parameters commute pairwise and
  with U and with the letters used in the arithmetic and the
  following size test. Except for the specified central letters
  and h they need not commute with s,t or the three block letters.
* On 1−U use a tree for X. Require its start projection p to
  have image isomorphic to that of U, using two letters r,l
  with r=p r U, l=U l p, lr=U and rl=p. These maps too commute
  with the arithmetic parameters. The tree acts on the specified
  summand, so its identity is 1−U.

As in [the first all-fields construction](2026-12-24-050657-zero-radius-and-quadratic-logarithmic-cost-over-every-field.md#2-passing-to-the-next-layer)
use b₀,c₀,d₀ to encode U and all generators other than s,t and the
parameter letters. The latter already commute with s,t. More
explicitly take R=2^K, distinct pairs (α_i,β_i) in {0,…,R−1}²
for the encoded list Z_i, and require

    s Z_i=p_i s,       Z_i t=t p_i,       p_i=w₀ c₀^{α_i} d₀ b₀^{β_i} w₀,
    w₀=c₀^{R−1} b₀^{R−1}.

The exponent K can be fixed sufficiently large before the index e
is chosen. The number of generators is at most a fixed constant
plus a constant times K, using at most K extra additions for the
offset. No term of the presentation so far depends on e.

Let Γ₀ denote this finitely presented algebra. The first substitution
σ on Γ₀ is compression of the letters by E, sending 1 to E. The
[compression proof](2026-12-24-044820-an-exact-corner-functor-with-factorial-loss-of-dimension.md#2-compression) applies
since E commutes with every encoded letter and with all parameter
letters, U compresses multiplicatively in s,t and the shift
relations for h compress. This also preserves all commutations
with the parameter letters. The second substitution preserves the
parameter algebra on g,I and its tree by restriction to E. To
define it, first retract to that algebra by setting s,t to zero,
h,B to 1 and all other auxiliary letters outside the parameter
algebra to zero, keeping required inverses of the units set to 1.
All conditional relations vanish. Multiply this retraction by E
in Γ₀. This gives a multiplicative map because E commutes with
the parameter algebra. If T and L' are the two functors on
modules then

    |L'V|=|TV|,              TL'=L'L'=0.

Both preserve the condition on M_e, since its action restricts
to the summand EV. This condition is closed under extensions.

## 3. Size and termination on finite modules

Fix a finite module satisfying the test. Extend scalars to an
algebraic closure. On joint generalized weights let λ be the
value of g and N its order. Group first by g,I,B,h. On a piece
with h-value different from 1 all conditional equations hold.
The arithmetic gives integer values e,b,j,z,𝐲 with the required
relation and with h-value λ^{j+1}. These are ordinary integers,
not residues modulo the characteristic. Indeed each integer
value is read in the interval from 0 to N−2 if N is finite,
with no upper bound if N is infinite. The digit j+1 is positive
and at most N−1 in the finite case. The h-value 1 is assigned
level zero. In particular there is no ambiguity of level.

One can further split each noninitial level by all the arithmetic
parameters, since they commute with the tests used there. On
such a piece V the second tree of Section 2 gives

    dim(1−U)V=(2^{K+z}−1) dim UV.

Indeed its depth is z+K−1 and its start has dimension dim UV.
Thus dim V=2^{K+z} dim UV. In particular every nonempty piece
has nonzero U-part. The isomorphism t:UV→EV on the whole
module carries weight λ^{j+1} to λ^j, preserving g,I,B.
Consequently every positive level forces the preceding level
with the same label. Summing over the auxiliary parameters and
retaining λ and b gives

    v_{j,b}(T V) ≤ v_{j+1,b}(V)/F_e(b,j).

Here the dimensions at a fixed λ are understood. At level zero
there is no need to read b arithmetically unless the component
occurs from a positive level. Any remaining part is killed
immediately. A possible wrap from the last level would use U
at h=1, which is zero. These arguments show termination on every
finite module, last nonzero index at most H_e, and c_m≤w_m(e)
for the suprema of size ratios of iterates on finite modules
satisfying the test.

Conversely choose b and a finite initial length q≤H_e(b). Pick
minimizing z and arithmetic witnesses at each of its q positions.
Use one root λ of sufficiently large finite order prime to the
characteristic over a finite extension. This order can exceed
all the intermediate values, e and q by more than two. Take h
scalar λ^i at level i for 0≤i≤q, B scalar λ^b, I scalar λ^e
and g scalar λ. Each positive level uses F_e(b,i−1) copies of
the preceding space, with s and t the first inclusion and
projection, zero in the missing directions. Use w the required
inverse on U and zero on 1−U. On the complement of the first
copy use the binary word tree for z+K−1, starting with one
copy of the preceding space. All remaining arithmetic equations
are realized as in Section 4 of the tree proof by taking the
initial dimension a sufficiently divisible multiple, simultaneously
for all the finitely many levels. Use zero for the conditional
letters on level zero except for the specified units. Take b₀,c₀
the usual shifts on the first R copies and place the previous
operators in the prescribed entries of d₀. There are at least
R copies at each step. Use zero encoding letters on level zero.

Finally tensor all these spaces with the same word tree for I
on a separate factor. Its noncentral parameter letters act only
on that factor. The encoded operators and s,t are tensored with
the identity there, so the commutation requirements and the
encoding both hold. The test M_e is the identity. Restriction of
scalars to k leaves the ratios unchanged. Each T deletes the
last level, giving the common last-index supremum H_e and

    (1−1/L) w_m(e) ≤ c_m ≤ w_m(e)                                       (2)

as in the comparison of sums of levels in the characteristic-zero
construction. This includes the initial module when no positive
level is possible.

## 4. Ordinary algebras with a fixed number of vertices

Apply [the realization](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md) to the fixed Γ₀.
Use both identical actions or the two actions of Section 2 with
any fixed multiplicity p≥1. As in [the varying mark argument](2026-12-24-051406-each-of-eight-resolution-tests-is-undecidable-with-the-others-fixed.md#2-holding-the-number-of-vertices-fixed),
linearize M_e and add its two-term test to the mark complex
implemented by U'. This changes no vertex, auxiliary global
dimension, shift or substitution diagram. The lifted second
action here uses the homomorphism into EΓ₀E just constructed.
All requirements of the [two-action calculation](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md)
are its multiplicativity with this unit, the stated two zero
compositions and the dimension equality. The localization test
is preserved by both functors. Apply the [additional vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md)
at the end.

Take a=d+1 for identical actions and a=d for different ones.
Increase a by shifting until it is common to both versions.
It is independent of the index e and the multiplicity p. The
proofs in the cited notes and (2) give, with a uniform C,

    a H_e ≤ findim A_e ≤ a H_e+C,
    r_f(A_e)^a = ρ_e (1+r_f(A_e))       for identical actions,
    r_f(A_e)^a = p ρ_e                  for different actions.           (3)

The first bound uses the common cutoff for the **vanishing**
of high homologies, independent of the size of the linearized
mark. For different actions we also have for fixed h₀ and
positive c,C' which can depend on e, with n sufficiently large,

    b_{am} ≥ c p^m w_m(e),         b_n ≤ C' p^{⌊n/a⌋} w_{⌊n/a⌋−h₀}(e).   (4)

The number of vertices is fixed for the chosen characteristic
since the algebra before imposing the extra mark is fixed. All
inputs to its construction use the prime field and all subsequent
mark matrices and multiplication tables are effective.

## 5. Consequences

For the [growth laws](2026-12-24-052142-all-growth-laws-for-the-largest-syzygy-ratios-up-to-bounded-shifts.md#1-encoding-a-submultiplicative-sequence)
use exactly the finite tuples t_i satisfying (2) there. In the
enumeration enter z=t_i at position i−1, since (1) here already
gives the loss L 2^{t_i}. Given u₁≤K₀ fix p=L K₀^a for an
integer K₀≥1. By (4) the proof of Section 2 there gives the
bounded-shift comparison without rescaling n, with the same
shift for all the lists. The comparison constant can depend
on the size of the varying mark. The upper-bound argument
on arbitrary fields is unchanged. This also gives arbitrarily
slow eventual growth of the largest finite pd up to size N
as in Section 3 of that proof, with fixed number of simples.

For the [radii](2026-12-24-052027-which-real-numbers-are-finite-projective-dimension-growth-radii.md#2-a-sequence-of-possible-losses)
use candidate rates γ=L⁻¹ 2^{−δ} for rational δ≥0. They are
dense in (0,1/L]. Use labels b encoding a positive rational q
and δ with γ≤q, decidable by integer powers. At an allowed
position j enter z=⌊(j+1)δ⌋−⌊jδ⌋. Then the reciprocal product
over m consecutive positions lies between γ^m/2 and 2γ^m.
The simultaneous finite searches for q in the cited proof
apply verbatim, yielding every ρ_e in [0,1/L] with the stated
upper cut. Choose p large enough in (3) to realize the requested
finite range of radii and use the same transformation of upper
cuts.

For the [decision problems](2026-12-24-052217-exact-decision-complexity-of-the-little-dimension-and-positive-radius.md#2-lower-bounds-in-a-fixed-dimension)
keep the enumerated triples unchanged. The increasing losses
L 2^j still give zero radius. The constant losses L 2^i at
each label i still give positive radius exactly when some list
is infinite in that reduction. Use identical actions and (3).
The moment measure argument still excludes an orbit ending at
a projective. The product with the fixed B-only case of the
eight-test theorem and the extra vertex have the same effect.
The proof excluding a computable bound on finite values uses
only the effective table, the lower bound in (3) and finiteness
when H_e is finite.

For completeness the upper bounds on the two decision problems
apply to prime-field inputs interpreted over k. Choose the split
vertex presentation with radical basis on these lists. For an
arbitrary prime-field table the same radical descent holds as
well, since a finite-dimensional semisimple algebra over a perfect
field remains semisimple on extension. The descent of finite
resolutions in [Section 1 of the radius proof](2026-12-24-052027-which-real-numbers-are-finite-projective-dimension-growth-radii.md#1-descent-of-finite-resolutions)
therefore gives identical values after extending the prime field.
The search for finite certificates is over the prime field,
independently of the size or a presentation of k.
