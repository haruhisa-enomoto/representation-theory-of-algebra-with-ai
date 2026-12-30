# Third source kernels split and close the invertible paired action

Date: 2026-10-15T12:13:58+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: actual third-syzygy decompositions and a uniform ordinary exclusion.
No qualifying finite regular side or GSC counterexample is constructed.

## 1. Setup and result

Use the setup of the
[unpaired-row theorem](2026-10-15-120423-an-unpaired-pencil-exposes-the-negative-row-and-forces-a-pd-gap.md), with m>=3:

    S=k(0 --a_0,...,a_(m-1)-->1 --b-->0)/(ba_i),
    im h=k a_(m-1)b, K=ker h, A=[[S,S],[M,S]],
    right a_0 invertible, bK!=0,
    H=Ke_0, U=e_0H, V=e_1H, W=ker(b:U->V), R=bU,
    left a_0:V->W an isomorphism.

Identify W,V, write A_j for the left arrow maps, and write T_j for
the right arrow matrices on V. Thus A_0=T_0=1. As in that note,
bar X is the actual upper right A-module on a right-invariant
subquotient X, and 0->bar V->bar U->bar R->0 retains every top correction.
Write Q_i=e_iA, P_i=f_iA.

For an upper module N on two s-dimensional spaces, with a_0=1 and
right matrices L_j, assume L_(m-1) invertible. Form

    F_N=[A_j tensor 1_s - 1_V tensor L_j^t]_(1<=j<m).

If F_N surjects onto W^s, then there is an ACTUAL isomorphism

    Omega_A^3 N is isomorphic to ker F_N
                    direct_sum (Omega_A bar R)^s.       (1)

The kernel carries its full induced right A-action. All crossed lifts
and all coupled right actions are allowed.

Consequently, if T_(m-1) is invertible and for some j with 1<=j<m

    D_j=A_j tensor 1_n - 1_V tensor T_j^t
    is invertible, where n=dim V,                        (2)

then

    Omega_A^3 bar V is isomorphic to
       (bar V)^((m-2)n) direct_sum (Omega_A bar R)^n.     (3)

Thus pd_A(bar V)=infinity and BOTH regular injective dimensions
of A are infinite. The unpaired-row theorem supplies bar V as
a summand of a second injective syzygy; claim131 supplies the other side.

In particular, left A_(m-1)=0 and invertible right T_(m-1) ALWAYS give
both regular infinities. The necessary nonsplit two-step finite-pd gap
from the preceding note therefore has no realization under those hypotheses.
Its conditional proof remains correct, but (3) is the stronger exclusion.

There is also a singular-source test, not requiring L_(m-1) invertible.
If an unpaired j with 1<=j<m-1 satisfies A_j R=0 and
im L_j is not contained in im L_(m-1), then rad Q_0 is an actual
summand of Omega^2 N. Thus pd N=infinity. For N=bar V, finite
left regular dimension therefore requires im T_j subset im T_(m-1)
for every such j.

Finally, pairwise commuting right operators T_1,...,T_(m-1) on V
always force pd bar V=infinity. This strengthens the earlier cyclic-J
exclusion, since a cyclic J has a commutative centralizer. Commutativity
is required only on V, not on the whole extension U.

## 2. The second kernel and its minimal cover

The preceding note's actual source sequence gives, when F_N is surjective,

    0 -> K_N -> P_1^((m-1)s) --beta--> Omega^2 N
      --pi--> (bar R)^s -> 0,
    K_N=ker F_N.                                       (4)

Inside Omega^2 N, its upper part before quotienting by im beta is
(bar U)^s. The map beta on the selected negative entries is F_N.
Its ordinary lower part is injective through the distinct tau coordinates.

Let r=dim R. Choose k-linear lifts of a basis of R to U. They give an
A-linear map gamma:Q_0^(rs)->Omega^2 N, whose composite with pi is
the ordinary minimal projective cover of (bar R)^s. The actual minimal
cover of Omega^2 N is

    [beta,gamma]: P_1^((m-1)s) direct_sum Q_0^(rs)
                  -> Omega^2 N.                         (5)

The P_1 generators give the independent lower-vertex-1 top classes.
Modulo them the top is exactly the upper vertex-0 top of R^s,
of dimension rs. In particular no redundant projective summands
are being inserted into a syzygy calculation.

Projection to Q_0^(rs) gives an exact sequence

    0 -> K_N -> Omega^3 N -> (Omega bar R)^s -> 0.        (6)

We split this sequence by retaining the action of every arrow.

## 3. The correcting map has only a semisimple upper-vertex-1 source

Regard Omega bar R as a submodule of Q_0^r. Its upper-vertex-0
coordinates are ordinary socle paths a_i b. Its upper-vertex-1
coordinates are the r-generator relations for the right arrow actions
on R. Its lower coordinates are the whole lower S-row of Q_0^r.

The chosen gamma sends a generator of Q_0 to its negative lift p in U.
On Omega bar R its only possible nonzero values are therefore in
W at upper vertex 1:

- p(a_i b)=0, since the negative right b-action is zero;
- every lower coordinate factors through g, and pg=0;
- an upper-vertex-1 relation kills the image of p in R and hence
  takes its value in W.

Moreover the whole upper-vertex-1 space of Omega bar R has zero incoming
radical action. The upper-vertex-0 paths a_i b kill every a_j.
Negative actions from its lower row vanish because gK=0, while the
primitive product gx=a_(m-1)b again kills all forward arrows.
Thus an arbitrary linear map from this upper-vertex-1 space to
a module supported only at that vertex is A-linear.

Surjectivity of F_N supplies a k-linear preimage for every value of
gamma on these coordinates, in the upper-vertex-1 negative part
of P_1^((m-1)s). That target is a sum of upper vertex-1 simples:
right b and tau kill it. Choose these preimages and extend by zero
on every other vertex. This defines an A-linear map

    delta:(Omega bar R)^s -> P_1^((m-1)s),
    beta delta = gamma|_((Omega bar R)^s).               (7)

No B-linear section of U->R is being assumed. The correction is possible
because its domain and target at this step are semisimple vertex-1
quotients, even when the original extension U is nonsplit.

The map z |-> (-delta(z),z) takes values in the kernel of (5), and
projection back to Q_0^(rs) sends it to z. It splits (6), proving (1).

## 4. The returning row and the matrix criterion

Use N=bar V, so s=n and L_j=T_j. Every block D_j is B-linear for the
actual right actions: left A_j commutes with each right T_i, while
T_j^t in D_j acts on the multiplicity factor.

If one D_j is invertible, F_N is split surjective and solving for that
coordinate identifies

    K_N with (bar V)^((m-2)n)

as actual right modules. Substitution into (1) proves (3).
Because m>=3 and V!=0, bar V is a summand of its own third syzygy.
A finite projective dimension is impossible.

When A_(m-1)=0, the last block is -1_V tensor T_(m-1)^t and is
invertible whenever T_(m-1) is. This closes the whole previous
dimension44 replacement, including arbitrary P-to-W corrections,
not merely the four displayed points.

The same criterion applies to nonzero paired left actions. For example,
a nilpotent paired left action and an invertible paired right action
make the last block invertible. More generally disjoint spectra of
A_j and T_j after an algebraic field extension imply (2).
The matrix statement (2) itself is over the original field.

## 5. A singular paired action exposes rad Q_0 when the images fail to match

Let N have s-dimensional upper spaces, a_0=1 and b=0, but now allow
L_(m-1) singular. In addition to P_0^s and Q_1^((m-1)s), the minimal
cover of Omega N has t=dim coker L_(m-1) copies of Q_0. Their generators
map to a_0b times representatives of this cokernel. The unpaired relation
vectors are a_i-a_0L_i; together with g they account for all other tops.

Suppose A_j R=0 and choose a nonzero class y in coker L_(m-1) represented
by a vector in im L_j. Include y in the extra Q_0 generator basis.
The ordinary identity

    g c_j d - (a_j-a_0L_j) tau d = a_0b L_j g

and its paired-arrow analogue give a lower-vertex-0 kernel vector G
whose coordinate in this extra Q_0 is g. Its other coordinates are
linear combinations of c_jd, c_(m-1)d in P_0 and tau d in Q_1.
The coefficients subtract the im L_(m-1) component of the chosen
representative. These terms cancel the image a_0b y g exactly.

Every negative product of G is zero except the primitive x product
coming from the extra Q_0 coordinate: c_jd K=0 by A_j R=0,
c_(m-1)d K=0 by the paired relation, and tau d K=0 by the bridge
relations. Normalization gives dx=0. Hence

    Gx=a_(m-1)b in the extra Q_0,
    Gc_i=a_i tau in the extra Q_0.

Map the generators g,a_i of rad Q_0 respectively to G and to a_i
in that extra Q_0 coordinate. Their images are kernel vectors, since
a_0b y a_i=0. The displayed products, together with their b-products,
check the actual A-actions; all other negative products vanish on both
sides. This defines an A-linear section rad Q_0->Omega^2 N.
Projection to the extra Q_0 coordinate lands in rad Q_0 by minimality
of the cover, and retracts the section. Thus rad Q_0 splits.

The projective Cartan functional chi=(1,-1,-1,1) is zero on Q_0
and equals one on its simple top. It equals minus one on rad Q_0,
which therefore has infinite pd. This proves the singular-source test.

## 6. Commuting right row operators also force infinity

Suppose the T_j commute and bar V is perfect. Extend the field to
split their joint characters. Regard V as a finite module over
P=k[t_1,...,t_(m-1)] by t_j=T_j. For every character lambda in its
support, the finite Koszul complex

    V tensor_P^L k_lambda

is obtained by iterated cones of the commuting endomorphisms
T_j-lambda_j of V. Under exact upper inflation it therefore belongs
to thick(bar V). On the other hand, compute this tensor product by
a free resolution of V tensored with k_lambda. It is a complex of
k_lambda-vector spaces and splits in D(P) as the direct sum of its
Tor groups, all shifts of k_lambda. Its degree-zero Tor is nonzero
by Nakayama's lemma on the nonzero primary component. The finite
Koszul model bounds its cohomology. Hence the rank-one upper module
N_lambda is perfect. This argument uses the exact inflation on all
P-modules; no full-faithfulness assertion for finite-length derived
categories is needed.

Every composition factor of bar V, bar R and bar U is one of these
N_lambda. Thus bar U and bar(e_0B) are perfect by the earlier source
sequence. If a supported lambda has lambda_(m-1)=0, the kernel of
bar(e_0B)->N_lambda contains L_0, contradicting its Cartan obstruction.

Otherwise choose a supported N_lambda with largest finite pd d.
Use the earlier four-term source sequence with this N_lambda.
On each joint primary component V_theta the negative map goes from
(m-1) copies to one copy. Its kernel is nonzero there since m>=3.
Every nonzero module filtered by one N_theta has pd exactly pd N_theta
when that pd is finite. Therefore the whole kernel has pd d.
The remaining quotient is a quotient of bar U and is filtered by the
N_theta, so has pd at most d. The middle image has pd d+1 from the
projective term, but at most d-1 from its inclusion into Omega^2 N_lambda.
The ordinary nonzero image excludes d=0,1 as in the preceding note.
This contradiction proves the assertion. Finite resolutions would
survive the field extension, so the result holds over the original field.

## 7. Diagnostics and the remaining boundary

Exact GF(5), qpa-rust 0.2.1 diagnostics checked (3) for the noncyclic
dimension44 input with a nonsplit top correction and for a cyclic
dimension44 input with nonzero paired left action J_3(0)^2.
In both cases the actual third-syzygy vector is (27,21,24,18), and
QPA identifies it with (bar V)^3 direct_sum (Omega bar R)^3.
These are disposable discovery checks. The theorem rests on (5)--(7),
not on the finite list or its dimension vectors. No data/ file was produced.

For the paired-left-zero square-core route, the paired RIGHT action
must now be singular and pass Section 5's image test. In the preceding
noncyclic input, R=ker J, so A_1 R=0. The three replacements
T_2=diag(lambda,lambda,mu)+E_20 with (lambda,mu)=(0,0),(0,1),(1,0)
all fail im T_1 subset im T_2. Section 5 closes them for every lift;
their exploratory GF(5) decompositions had first exposed rad Q_0.

A changed input keeps the same T_1 and replaces T_2 by

    T_2=[[0,0,0],[1,0,0],[1,0,1]].

Now im T_2=R contains im T_1, while T_2 is singular. It retains the
noncyclic left pencil, proper reverse image, noncommuting right actions
and nonsplit top correction. The present theorem supplies no finite
side and does not decide this changed coefficient. A subsequent
GF(5) diagnostic nevertheless finds rad P_0 as a summand of its second
source syzygy. Its Cartan functional is one. A uniform explanation of
that new summand is still missing; this point is not a promising finite-
side witness merely because it passes the two displayed filters.

Other possibilities include a nonzero paired left action with all
relevant blocks D_j singular, or leaving the square-left-core hypotheses.
A nonterminating prefix alone is not an infinity certificate.

## Canonical implications

Strengthen claim134 by (2), its whole paired-left-zero and paired-right-
invertible specialization, and the singular-source image test. Remove
the weaker conditional gap from the catalog and present-facing frontier.
Close the previous nonsplit dimension44 input and its three failed
singular replacements. Also replace the cyclic-left-pencil catalog
condition by the stronger pairwise-commuting-right-row exclusion.
The image-matched singular family's uniform classification and genuinely
resonant nonzero paired actions remain open; none has a finite side.

