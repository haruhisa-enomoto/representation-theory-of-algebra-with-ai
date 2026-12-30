# Independent audits of the endomorphism, quotient and delooping results

Date: 2026-09-10T21:40:31+09:00
Agent: /root, preserving the named independent reviewers
Status: full mathematical audits pass at proved/agent scope

The entries below preserve the reviewers’ own findings and original review dates. The durable proofs contain the noted coefficient and residue-field wording repairs.

## Independent audit of the finite injective-family enlargement

Date: 2026-09-10T21:37:55+09:00
Agent: /root/fresh_arc_route
Status: full exact-text audit passes after the recorded coefficient repair
Audited target: [2026-09-10-214031-finite-endomorphism-enlargements-retain-infinite-projective-dimension.md](2026-09-10-214031-finite-endomorphism-enlargements-retain-infinite-projective-dimension.md); sections 1–7, the injective-generator theorem.

I read all seven sections and independently checked the actual module
actions, both approximations, direct simple summands, and the integral
Cartan obstruction. The original aZ formula omitted the coefficient s;
I reported this independently of the parent's same finding. The final
text has aZ=-w0+s f_s and correctly uses bZ and cZ to generate the
last radical. No further correction is required.

The left DA action table is correct for the dual of the right regular
module. The relation au=cv forces any DA-endomorphism's top matrix to
be scalar, including in characteristic two. Maps DA->A have arbitrary
top images in kb+J² and zero radical images; maps DA->M_t have arbitrary
top images in rad M_t and zero radical images. The formula
Hom(M_v,A)=kb+k(a+v c)+J² holds also for v=0. These prove all factorization
tests used later, with the indicated left-module sides.

For the first approximation the only failure of the two vectors
(1,t),(t,v) to span the target radical is v=t². This is exactly the
single extra family summand included in the source, and its map supplies
the missing g_t direction. The four DA-top kernel coordinates and the
optional Z coordinate satisfy the kernel equations exactly. The actual
radical is the direct sum stated in (4); the repaired bZ/cZ argument
works at every s, including zero.

For maps from DA into the first kernel, the scalar top action and the
independence of f_t+t g_t from g_t force both DA-top coefficients to
vanish. For maps from M_v, the same determinant test gives zero top
except at v=t²; there the remaining top is precisely a multiple of the
actual map (e_s,f_s,g_s)->(x(t),w0,w1). Subtracting that map removes
the top. Thus all additional summands in the second approximation can
indeed be chosen with images in JK. Maps from the projective generator
lift through the displayed epimorphism, completing its full add(G)
factorization property.

The selected second-source coordinates of every kernel vector lie in
JA^5 and, when present, rad M_s. Multiplication by J therefore puts
their A-coordinates in J²A^5 and annihilates the selected M_s coordinate.
The stated socle test spaces have dimensions five and seven. Their
actual image ranks are two and three, respectively, in all characteristics.
Their kernels consequently have dimensions three and four and meet
JL trivially. The projection through L/JL gives an ordinary A-linear
retraction onto each such socle subspace. This verifies actual direct
summands S_0^3 or S_0^4, without a stable or minimality shortcut.

The Cartan matrix (11) has the correct source rows and projective
columns. The simple image vector is (1,2,1,...,1). For r>=1 its unique
rational projective coordinates are (-1/r,1/r-1/3,1/r,...,1/r), and
det C=6r. For r=0 the equal matrix rows cannot produce the unequal
first two entries of the target. All these are integral-K0 arguments,
so reduction of a determinant modulo the coefficient characteristic
is irrelevant. Thus F(S_0) has infinite projective dimension over every
coefficient field. Applying Hom(G,-) to the two actual approximations
is exact by their proved universal property and yields the claimed
contradiction to finite pd of F(M_t).

The scalar-family conclusion uses characteristic different from two
only to split z^(2^(h-1))+1 into distinct primitive-root factors after
field extension. Hom and End commute with this extension by finite
linear-system exactness, and projective resolutions and direct-summand
finiteness transfer in the stated direction. The underlying all-parameter
theorem remains valid over arbitrary fields, for t=0, and for an empty
parameter set. No claim about arbitrary extra generator types or the
finitistic dimension of the endomorphism algebra is inferred.

## Independent audit of the finite family-generator Cartan obstruction

Date: 2026-09-10T21:12:19+09:00
Agent: /root/fresh_nakayama_route
Status: independent full exact-text audit PASS
Audited target: [2026-09-10-214031-finite-endomorphism-enlargements-retain-infinite-projective-dimension.md](2026-09-10-214031-finite-endomorphism-enlargements-retain-infinite-projective-dimension.md); section 8, the independent no-DA Cartan argument.

The module sides are correct. With E=End_A(G) and ordinary composition,
Hom_A(G,X) is a RIGHT E-module by precomposition. For the idempotent e_i
of the summand G_i, its i-th component is Hom_A(G_i,X); the projective
column indexed by G_j is Hom_A(G,G_j)=e_jE. Thus the displayed Cartan
matrix has exactly the asserted row and column order.

I_s=A x(s) contains J^2 and is two-sided. For maps M_s->M_t the sole
nontrivial top relation is (t-s)(f_t-s g_t)=0. When t differs from s,
that vector is nonzero in every characteristic, so the possible images
of the generator form precisely the two-dimensional radical. When t=s,
every element is possible. For maps M_s->A, annihilation by J^2 first
forces the image of the generator into J. Left multiplication by x(s)
on J has rank one, with nonzero image vector w0-s w1, so its kernel has
dimension four. These checks include zero parameters and characteristic
two and three.

For completeness, an endomorphism of M_s with generator image
lambda e+mu f+nu g acts as lambda on its radical. Consequently
End_A(M_s)=k id direct_sum k^2, with square-zero radical k^2 and
residue field k. End_A(A)=A^op is local with residue field k. The
normalized annihilator lines distinguish different parameters, so G is
basic and E is split basic. A wording precision was sent to the parent:
"residue endomorphism division ring k" is clearer than "endomorphism
division ring k", since the actual endomorphism rings have dimensions
three and six.

The rank-one Schur-complement calculation gives det C=6 over the
integers. For a new parameter t, the component-dimension vector is
exactly half the A-projective column. A finite projective resolution
would give an integral alternating multiplicity vector z with Cz=v.
Nonsingularity over Q forces z=(1/2)e_A, a contradiction. This argument
does not reduce C modulo the coefficient-field characteristic, so the
integer determinant being divisible by two or three causes no exception.
When S is empty it reduces correctly to the 6-versus-3 local dimension
test. When t belongs to S, its Hom module is an actual projective.

The scalar-algebra descent also passes. In characteristic different from
two the roots of z^(2^(h-1))+1 are distinct, and each has exact order
2^h. Hence V_h over an algebraic closure is the direct sum of exactly
the corresponding M_t. Hom spaces and End(G) commute with field
extension by finite presentation, equivalently by exact scalar extension
of their finite linear-equation kernels. Finite projective resolutions
remain finite after this scalar extension, and each direct summand then
has finite projective dimension. Only finitely many primitive two-power
orders can occur among the fixed parameters S. Thus every sufficiently
late V_h has a constituent excluded by the Cartan argument (in fact all
its constituents are excluded), proving the stated infinite-pd result.

No mathematical correction requested. The conclusion is confined to
generators A direct_sum sum_(s in S) M_s. The text explicitly excludes
extra summands such as DA from its assertion, and its final diagnostic
remark makes no claim of finite projective dimension for that different
enlargement. No engine, extra source search, canonical edit or commit was
used in this audit.

## Independent audit of the endpoint quotient and its infinite Tor tail

Date: 2026-09-10T21:08:49+09:00
Agent: /root/fresh_arc_route
Status: full exact-text audit passes; no correction requested
Audited target: [2026-09-10-214031-endpoint-quotients-retain-infinite-tor.md](2026-09-10-214031-endpoint-quotients-retain-infinite-tor.md); all five sections.

I read the complete frozen text and independently checked the actual
algebra, quotient, resolution maps, lower-degree formulas, and all-degree
conclusions against the previously audited HI135 squaring family.

The ideal I=span(a-b+c,w0,w1) is two-sided and M_1=A/I. For every
nonzero C=A/K, the module C tensor_A M_1 is the nonzero cyclic quotient
C/image(I). It is projective exactly when image(I)=0: a projective
module with one simple top over the split local algebra C is free of
rank one, and comparison with the quotient C proves the assertion.
Thus precisely these quotients factor through B=A/I.

The left C-projective complex obtained by ordinary tensor has RIGHT
multiplication differentials by the images of x(t^(2^(i-1))). Both
differentials adjacent to degree i>h vanish. The resulting Tor_i is
the regular left C-module, not merely an abstract vector space of
the same dimension. This verifies the all-depth obstruction for every
nonzero quotient that makes the endpoint projective.

For B, the image x(s)=(1-s)[p-(s+1)q] is nonzero for s!=1. Each such
map has image dimension one and kernel rad B of dimension two. The
dimensions 1 for 1<=i<h, 2 at i=h, and 3 for i>h, with the stated
simple or regular actions, follow exactly. At h=1 the empty range and
Tor_1=S^2 are correct. The formula I M_t=k(f-g), and hence the displayed
two-dimensional ordinary quotient and its one-dimensional first kernel,
also checks. Its subsequent syzygies are S^(2^(n-1)) for n>=1.

The local finite-projective-dimension argument uses a last nonzero
radical layer killed by every entry of a minimal final differential;
its sides are correct. No finite Tor window is being promoted to an
all-degree theorem: the all-degree proof is the explicit zero tail.
No claim outside the stated ordinary quotient construction is made.

## Independent audit of nonflat triangular gluing

Date: 2026-09-10T21:10:06+09:00
Agent: /root/fresh_nakayama_route
Status: independent full exact-text audit PASS
Audited target: [2026-09-10-214031-nonflat-triangular-gluing-from-a-right-kasch-corner.md](2026-09-10-214031-nonflat-triangular-gluing-from-a-right-kasch-corner.md); all six sections.

The actual degree-one submodule rotation is correct: the pullback along
P_Z->Z is X direct_sum P_Z, its other kernel is Omega Z, and that
kernel has ordinary derived level zero because it is a syzygy.
The extension estimate and projective cancellation give (5). No
higher-degree version of this submodule statement is assumed.

For finite RIGHT modules over [[R,M],[0,S]], i preserves projectives,
while j is used only as an exact functor. F(P) is projective for a
projective P, independently of flatness of the left R-module M.
Its entire lower component is radical, so both claimed projective
covers are minimal. A nonprojective simple T embedded in an
indecomposable projective P lies in rad P: otherwise T+rad P=P,
and Nakayama's lemma forces T=P. This supplies precisely the
needed cover P->P/T.

The kernel triple in (9) is correct componentwise even when the
induced map T tensor_R M->P tensor_R M is noninjective. Its lower
submodule is i(P tensor_R M) and its quotient is jT. Thus the
inductive use of degree q+1 for the syzygy kernel and degree q+2
for that lower submodule has the correct indices and hypotheses.
Projective simple types are separately covered by (7)--(8).

The Loewy-layer count gives ell(a_q+1)-1. The displayed recurrence
a_(q+1)=ell(a_q+1)+b_(q+2)+1 follows after the cokernel bound's +2,
and the final extension adds exactly the amount in (3). All bounds
are uniform in finite modules and in the connecting bimodule,
with the fixed corners and the chosen all-degree sequence b_q.

The dual-number example is actually nonflat, and its recurrence
solves to a_q=5*2^(q-1)-3 and G_q<=5*2^q-4. The separate right-Kasch
all-degree bound and finite upper triangular iteration retain the
correct module side. In the iteration the full off-diagonal row
is a bimodule, including its actual multiplication action; the
theorem places no flatness condition on that row.

No mathematical correction requested. The source claims in Section6
are retained at their stated bounded scope; this mathematical audit
does not certify publication novelty or perform an additional
forward-citation search. The theorem strengthens the established
flat-gluing class and leaves general DDLC open.

## Root audit of the periodic endomorphism host

Agent: /root
Date: 2026-09-10T21:40:31+09:00
Audited target: [2026-09-10-214031-the-periodic-endomorphism-host-has-finite-derived-delooping.md](2026-09-10-214031-the-periodic-endomorphism-host-has-finite-derived-delooping.md), all six sections.

The quotient E/Ee_AE has the asserted dual-number action: projective-factor maps form precisely the line sending e to f+g. Keeping its Hom cokernel gives the minimal length-two projective resolution of C. The short exact sequence 0->S_M->C->S_M->0 and the horseshoe resolution give stable periodicity of Omega² S_M. This supplies every positive q-delooping bound used in the induction. Right multiplication by w0 gives the asserted ordinary embedding of S_A in P_A, killed by every radical endomorphism block. The resulting quotient map is a projective cover, so the degree shift is applicable. The Loewy induction yields 3*ell^q-1, and direct composition of the four matrix blocks gives rad⁴ E=k(w0+w1), rad⁵ E=0 over every field. Thus ell=5 and G_1(E)<=14. No full conjecture resolution follows.

/root also read the complete quotient and nonflat-gluing proofs and checked their actual maps and degree indices. The injective-generator proof was independently checked in full; root and Arc both detected the omitted coefficient s in aZ. The correction aZ=-w0+s f_s, together with bZ and cZ, covers s=0 and every characteristic. No unresolved proof gap remains in the four promoted results.
