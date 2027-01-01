# Exact independent finite thresholds with radical cube zero

Date: 2027-01-01T07:44:34+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Use C=ℤ[t₁,…,t_d] and X=Spec C. Say enumerable for a
computably enumerable union of constructible tests.
All functions are evaluated at the kernel of the
structure map to the specialization field.

**Theorem.** Fix m,n≥1. For functions

    f:X→{m,m+1},                  B:X→{n,n+1}

the following conditions are necessary and sufficient
for the pair to be the little and big left finitistic
dimensions over every field of a free finite-rank
table over C with radical cube zero.

* f≤B.
* {f=m+1} and {B=n} are enumerable.

One can require connected split basic algebras and
the two right dimensions zero. Alternatively one
can prescribe a second such pair independently on
the right, using its own two thresholds, on a
connected split basic table with radical cube zero.
All constructions are effective in the enumerations.

In particular even at radical cube zero all quadruples
of **positive finite constants** occur, with just the
two little ≤ big inequalities. A fixed side can
instead have both constants zero. The proof gives
also f=1, B=N or N−1 according to an arbitrary
nonzero-module test, for every N≥2. Thus the
upper bound on finite B is known at construction
time and the last unit is still undecidable.

Necessity follows from [the specialization tests](2027-01-01-064729-prescribing-both-infinite-finitistic-dimension-loci-over-every-field.md#2-necessity-and-field-extensions)
at proved/agent status. The little side of sufficiency
uses [the common pair construction](2027-01-01-074202-the-possible-little-finitistic-dimensions-in-all-characteristics-at-radical-cube-zero.md#3-a-fixed-pair-of-adjacent-values).
For the big side we first build resolutions for
which all lengths from two onwards are possible
only on infinite-dimensional modules. The main
calculation alternates a splitting of a space into
two copies and its inverse. Equations about the
parameters are imposed only at the last pair of
maps, where the cokernel of the last differential
is unrestricted.

## 1. The algebra for a big threshold

Fix N≥2. For a finitely presented algebra H over C
use a quadratic presentation with identity symbol x₀,
m'≥1 letters x_i and a split array space E of slides
and padded relations as in [§1 of the pd-two proof](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md#1-the-three-vertices),
proved/agent. In particular all arrays below can be
taken in free coordinates over C.

Use a directed algebra Γ on vertices 0,…,N+1.
For each step i to i+1 with 0≤i<N use arrows
corresponding to

    x₀, x₁,…,x_{m'}, p₁,p₂.

The final step N to N+1 has just one arrow z.
Keep the following independent coordinates of paths
of length two, killing all paths of length three.
A row denoted ab uses the arrow for a on the first
step and the arrow for b on the next, so its actual
path is the product in reverse order. Each path has
coordinates its coefficients in the indicated rows.

At consecutive steps i,i+1 with 0≤i≤N−2 include
the m' slides x_j x₀−x₀ x_j. For i=0 include all
the remaining rows of E. Also include the following
rows, alternating between the two types as i decreases,
starting with type I at i=N−2.

    I:      p_a p_b − δ_{ab} x₀ x₀                (1≤a,b≤2),
    II:     p₁ p₁ + p₂ p₂ − x₀ x₀.

Finally at i=N−1 include just x₀ z. All coordinates
are spanned by products and are free over C by the
split presentation and the independent p entries.

Use a further vertex w carrying the ground field
on each fibre, with simple S_w. Form a square-zero
extension of Γ times that field. For the ideal use
these summands.

* S_w⊗D_i for each 0≤i<N, with D_i the right
  module on positions i+1,i and only the x₀ arrow
  acting as identity.
* S_w tensored with the right simple at each of
  0,N+1,w, with two copies for w.
* Each left simple at a Γ vertex tensored with
  the right simple at 0.

Call the algebra A. It is connected split basic,
free in the fixed integral coordinates and has
radical cube zero since the ideal is semisimple
on the left and killed on the right by the old
radical square. Both right dimensions vanish by
the left socle test, using the displayed ideal.

## 2. The upper bounds

Consider any minimal finite-length resolution,
allowing arbitrary terms. Reduce to the product
of the base algebras, with multiplicity spaces
W_j(i) at vertex i in degree j. By [the simple-summand
test](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md#2-low-degrees-in-a-general-square-zero-extension),
formula (3), each of the right modules paired with
S_w gives zero homology in positive degrees. Indeed
the loop makes S_w of infinite pd. It follows that

    W_j(0)=W_j(N+1)=W_j(w)=0                    for j≥1,

and the coefficients on the x₀ arrows

    W_j(i+1) → W_{j−1}(i)                       for j≥1

are injective, bijective for j≥2. Thus no term
above degree N is possible, by propagation to 0.

Suppose the last nonzero index h satisfies h≥2.
Its projectives can be only at vertex N. Indeed
at each i<N the projective has nonzero second
radical power, killed by any outgoing radical
differential since the radical cube vanishes.
Use now the two final maps out of degrees h,h−1
and only their positions along vertices N,N−1,N−2.
Identify the multiplicities at N,N−1 by the x₀
bijection, writing their common nonzero space as
W. Write E₀:W→U for the x₀ injection to the
multiplicity at N−2. The p coefficients on these
two steps are maps J_b:W→W from the top degree
and C_a:W→U from the next. The type I rows of
the zero composite say

    C_a J_b = δ_{ab} E₀                         (1≤a,b≤2).

Thus (J₁,J₂):W⊕W→W is injective by applying both
C_a. This excludes finite W. There is always a
module of pd one, since the x₀ map from the
projective at N to the one at N−1 is injective.
On the old projective use the row x₀ z and on
the added part use the disk D_{N−1}. Hence f=1.

If h=N, the propagation gives nonzero spaces
W₂(2)≃W₁(1). As in the cited pd-two proof, the
slides of the zero composite at i=0 identify the
two x-tuples using this bijection and the injection
into W₀(0). The other rows of E give the defining
relations, producing a nonzero H-module. This
argument is independent of the p coefficients.
We have proved B≤N, with equality only if H has
a nonzero module on that fibre.

## 3. Exact resolutions with infinite terms

Work first over Γ. Fix a countably infinite-dimensional
space W and an isomorphism W≃W⊕W, with components
C₁,C₂ and inverse components J₁,J₂. Thus

    C_a J_b = δ_{ab},                   J₁ C₁+J₂ C₂=1.

Use one projective term P_i⊗W at every i from N
down to a starting vertex l=0 or l=1, with degree
i−l. At the step i use differential from P_{i+1}
to P_i having coefficient 1 on x₀. The p coefficients
are C₁,C₂ when i=N−2, then alternate, using J₁,J₂
at i=N−1 and whenever the next lower pair is type I.
Equivalently type I sees C on its first step and
J on its second, type II the reverse.

For l=1 take all other x coefficients zero.
For l=0 suppose H has a nonzero module and use
a countably infinite-dimensional one, using the
same letter actions on every step. Such a module
exists by taking countably many copies of the
regular module of the specialized finitely generated
algebra. In both cases all products of consecutive
differentials are zero by the rows and the displayed
identities.

We spell out exactness. Each differential is given
by arrows. Its map out of the top to the first
radical layer is injective by x₀. For a step i
before the z step consider its induced map out
of the first layer of P_{i+1} to the second
layer of P_i. Denote the input coordinates by

    v₀, v₁,…,v_{m'}, u₁,u₂,

on the next arrows. The slides give the equations
v_j=x_j v₀ in the kernel. In type I the four
rows read C_a u_b−δ_{ab} v₀, giving exactly
u_b=J_b v₀ in the kernel. In type II the row
reads J₁u₁+J₂u₂−v₀, giving u_b=C_b v₀. Any
additional rows at i=0 hold there by the H-action.
Thus the kernel on first layers is exactly the
next top. Moreover the map onto second layers
is surjective for i≥1. Set v₀=0 and use the
independent v_j and the indicated isomorphisms
on u₁,u₂. At i=N−1 the action on the only
first-layer coordinate z is the identity to
the single second-layer coordinate. This proves
injectivity at the last term as well. These
calculations give exactness in every positive
degree, including every second layer there.

After induction of this resolution to A the tests
in §1 give just exact disks or spaces in degree zero.
For l=1 the D₀ position at vertex 1 is in degree
zero. The resolution therefore remains exact in
positive degrees and remains minimal. It proves

    f=1,              B=(N−1) + 1_{H≠0}.                              (1)

The arbitrary witnesses can always be countable.

## 4. Combining the tests

Put U={f=m+1}, V={B=n+1} for the prescribed functions.
Use [the positive classification, §2](2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md#2-input-algebras-deciding-an-indexed-pair-of-tests)
with constant tests and empty finite-module locus
to make H nonzero exactly on V. In (1) take N=n+1.
This realizes the required B with little dimension one.

To realize f use the [common pair construction](2027-01-01-074202-the-possible-little-finitistic-dimensions-in-all-characteristics-at-radical-cube-zero.md#3-a-fixed-pair-of-adjacent-values)
with sets U and {B≥m+1}. They are nested and have
the required enumerations. The resulting big
dimension is at most B since B≥m everywhere.
Taking the maximum of the two pairs now gives
precisely the desired values.

We include the connection argument for simultaneous
left and right prescriptions. Use the two blocks for
the left pair, and the opposites of the two blocks
for the independent right pair, omitting these last
blocks if zero right dimensions are desired.
For each block before taking opposites use a right
module D as follows. In (1) use D₀. In the common
pair construction use D_a on its three-vertex
pd-two part via the projection, as in §4 there.
These modules kill the radical square and the
left socle witnesses in the respective square-zero
ideals. On all lower witnesses used to attain
the maximum pd they give zero positive homology.

Add a middle vertex carrying K=k[x,y]/(x,y)² with
simple S. Connect each left block to K by S⊗D,
and K to each opposite block by D⊗S. Set all
products of connections equal to zero. These
connections preserve radical cube zero. For
minimal finite-length left resolutions restriction
to each left block remains a minimal resolution.
The last positive term cannot have a projective
from K or an opposite block, since the right
socle elements there, including x at K, kill
also the incoming connections. For a lower
witness induce its resolution from the chosen
left block. On the new part this gives the test
just specified with no positive homology, proving
the same lower bound by minimality. On the right
the identical argument uses the opposite blocks.
This proves the theorem, including the zero-side
alternative. The all-zero case can use K alone.
