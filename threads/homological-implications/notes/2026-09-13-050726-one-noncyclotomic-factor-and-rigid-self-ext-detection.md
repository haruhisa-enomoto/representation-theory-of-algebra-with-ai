# One noncyclotomic factor and rigid self-Ext detection

Date: 2026-09-13T05:07:26+09:00
Agent: /root
Status: proved/agent for sections 1–3; proved/literature for the explicitly matched inputs in section 4

The agent arguments are author-checked, not independently or owner-checked.
No publication novelty is claimed. The application to short Gorenstein
rings with an exact zero divisor already has a published Tachikawa II
proof. The criterion below isolates a growth mechanism, including an
eventual-vanishing version, without assuming a grading or Koszulity.

All algebras and modules are finite-dimensional over a field k unless
a quoted source is explicitly stated more generally. A module is rigid
when Ext^1(M,M)=0. Write D_k M=Hom_k(M,k).

## 1. Bounded rigid syzygies

**Lemma.** Let A be a finite-dimensional self-injective algebra over any
field. Suppose M is rigid, its minimal syzygies have bounded vector-space
dimensions, and Ext_A^i(M,M)=0 for all sufficiently large i. Then M is
projective.

First work over an algebraically closed field. For every fixed n there
are only finitely many isomorphism classes of rigid n-dimensional
A-modules. Indeed the affine representation scheme rep_n(A) has finitely
many irreducible components. At a module X, its tangent space modulo
the tangent space to the GL_n orbit identifies with Ext_A^1(X,X): an
infinitesimal change of the matrices is a derivation, and infinitesimal
change of basis gives an inner derivation. For a rigid X the two tangent
spaces agree. The orbit is smooth, since its stabilizer is the open
unit group in the vector space End_A(X). Thus local dimension, orbit
dimension and tangent dimension agree. The orbit is open near X and
contains an open subset of an irreducible component. Two distinct
rigid orbits cannot both contain open subsets of the same component.

Every syzygy of M is rigid, since syzygy is an equivalence on the
stable category and preserves Ext^1. Bounded dimension therefore
forces Omega^a M and Omega^b M to be isomorphic for some a<b.
Consequently M is periodic in the stable category, of period p=b-a.
If M is nonprojective, the stable identity gives nonzero elements of

    Ext_A^(jp)(M,M) = stable Hom_A(Omega^(jp) M,M)

for every j>=1. This contradicts eventual self-Ext vanishing.

Over an arbitrary field, extend scalars to an algebraic closure K.
Finite-dimensional self-injectivity is preserved: D_k A is projective,
and its scalar extension identifies with D_K(A tensor_k K).
Self-Ext commutes with field extension, so rigidity and eventual
vanishing are preserved. The scalar extension of a bounded-dimension
projective resolution is still a resolution with bounded-dimension
terms and syzygies; splitting off redundant projectives shows the
same bound for minimal syzygies over A tensor_k K. The preceding
argument makes M tensor_k K projective. Faithfully flat descent, or
base change on Ext^1(M,-), then makes M projective.

For a local algebra, bounded Betti numbers imply bounded syzygy
dimensions, since each syzygy is contained in a free module of rank
one of the Betti numbers. This is the form used below. Boundedness
alone is not asserted to imply periodicity: rigidity is essential.

## 2. The denominator criterion

Let (A,m) be a commutative local Frobenius k-algebra with A/m=k.
For a finite A-module X, set

    P_X(t)=sum_(i>=0) beta_i(X)t^i,
    beta_i(X)=dim_k Tor_i^A(k,X).

**Theorem.** Suppose that there are polynomials u,v in Q[t] such that:

1. u=1 or u is irreducible and nonconstant;
2. v divides 1-t^h in Q[t] for some h>=1;
3. gcd(u,v)=1 and u(0)v(0)!=0;
4. u(t)v(t)P_X(t) is a polynomial for every finite A-module X.

Then every finite A-module M satisfying

    Ext_A^1(M,M)=0,
    Ext_A^i(M,M)=0 for all sufficiently large i               (1)

is projective. In particular A satisfies Tachikawa II and ARC.

Condition 2 says that the remaining denominator has only distinct
cyclotomic factors. In the usual application u is the unique
noncyclotomic factor. Allowing u=1 or a cyclotomic polynomial does
not weaken the proof. No integer-degree dimension identity is being
interpreted modulo the characteristic of k.

**Proof.** Put M'=D_k M. Commutativity makes M' another left module,
and k-duality and tensor-Hom adjunction give

    D_k Ext_A^i(M,M) = Tor_i^A(M,M').                         (2)

Thus the derived tensor product M tensor_A^L M' has bounded homology.
Let F and G be the minimal free resolutions of M and M'. Their
total tensor complex T=F tensor_A G is minimal: every differential
has entries in m. In each degree its rank is the convolution of
the Betti numbers, so

    sum_(n>=0) rank_A(T_n)t^n = P_M(t)P_M'(t).                 (3)

The common denominator assumption applies to this product as well.
To see this without an assumption about complexes, choose n above
the largest nonzero homology degree of T, and put

    L=coker(T_(n+1) -> T_n).

The tail of T is a minimal free resolution of the finite module L.
Consequently the series in (3) differs from t^n P_L(t) by a
polynomial. Multiplying by uv gives a polynomial.

Write P_M and P_M' as reduced rational functions. Their denominators
divide uv. They cannot both have u in their reduced denominator:
otherwise their product has u with multiplicity two in its reduced
denominator, contrary to (3) and the preceding paragraph. Hence at
least one of M and M' has reduced denominator dividing v. Since
v divides 1-t^h, its Poincare series has the form

    f(t)/(1-t^h),         f(t) in Q[t].

Its Betti numbers are eventually periodic and therefore bounded.
Duality exchanges self-Ext of M and M', so whichever module has
bounded Betti numbers still satisfies (1). Section 1 proves it is
projective. Frobenius duality then proves M is projective in either
case. This proves the theorem.

For full self-orthogonality, T resolves M tensor_A M' itself. The
bounded-complex tail is needed only for the stronger hypothesis (1).

## 3. What the criterion does not give

The square-free requirement at u is necessary for this argument:
with u^2 in the common denominator, both factors in (3) could
retain one copy of u. With two noncyclotomic irreducible factors,
the two Poincare series could retain different factors. Repeated
cyclotomic factors give polynomially growing, rather than bounded,
Betti numbers. None of these situations is decided by the proof.

The tensor complex in (3) uses commutativity. For a general
noncommutative algebra, the tensor product of a right free module
and a left free module is not a free module in a common module
category to which the denominator hypothesis applies. A symmetric
Frobenius form does not repair this missing module structure.

Claim 164 separately transports the conclusion, including condition
(1), to bicharacter twists of finite-dimensional free-abelian graded
algebras satisfying the theorem: rigidity gives a compatible grading,
and untwisting preserves every ordinary self-Ext vector space and
projectivity. This transport does not manufacture a common denominator
for an arbitrary noncommutative algebra.

No common denominator of the prescribed form has been established
for all short Gorenstein algebras, much less all self-injective
algebras. General rationality already fails among short commutative
Gorenstein rings; see the source discussion below. This criterion
therefore does not settle the universal class in claim 27.

## 4. Exact source matches and the already-known family

### Henriques–Şega: the denominator has an extra hypothesis

Ines B. Henriques and Liana M. Sega, *Free resolutions over short
Gorenstein local rings*, arXiv:0904.3510v2, Math. Z. 267 (2011),
645–663. Source:
`references/items/arxiv/0904.3510v2/source/arxiv-source.tex`.

The theorem at source lines 137–148 and its final corollary at
1027–1042 give the following exact statement. If (R,m,k) is
commutative local Gorenstein, m^4=0, the embedding dimension e is
at least three, and some nonzero a in m has principal annihilator,
then

    H_R(t)=1+et+et^2+t^3,
    H_R(-t) P_X(t) is a polynomial for every finite X.          (4)

The structural theorem at 1002–1019 supplies a Koszul syzygy for
every finite module; lines 598–619 explain its implication for (4).
This is proved/literature at the stated scope. A balanced Hilbert
series or Gorensteinness alone is not the hypothesis. The introduction
at 132–134 explicitly notes Gorenstein m^4=0 examples with irrational
residue-field Poincare series, citing Bogvad; that is a warning from
the source, not an independently re-audited example here.

For e>=4,

    H_R(-t)=(1-t)(1-(e-1)t+t^2).

The quadratic is irreducible over Q because its discriminant lies
strictly between consecutive squares. Thus (4) satisfies section 2
with v=1-t. For finite-dimensional k-algebras this proves the
stronger test (1), in all module dimensions. It does not prove (4)
outside its hypotheses.

### Şega: Tachikawa II for this family is already published

Liana M. Sega, *Self-tests for freeness over commutative artinian
rings*, J. Pure Appl. Algebra 215 (2011), 1263–1269,
doi:10.1016/j.jpaa.2010.08.010.

No usable arXiv source was located. The published Benson original
was read through the repository's page-delimited derivative:

    references/derived/text/sega-self-tests-for-freeness.txt

The exact theorem is Theorem 2, published page 1264 (PDF page 2),
restated as Theorem 3.3 on page 1267 (PDF page 5). It proves that
for a commutative local Gorenstein R with m^4=0 and a nonzero
element with principal annihilator, every finite self-orthogonal
module is free. It also equates freeness with eventual vanishing of
Tor_i^R(M,M). This is proved/literature, not a new campaign result.

The relevant proof on pages 1267–1268 passes from Koszul syzygies
of M and its dual to the quadratic Hilbert factor, obtains constant
Betti numbers, and finishes with a length estimate. Section 2 above
instead uses rational denominators directly and the bounded rigid
syzygy argument, and also treats the eventual-vanishing condition (1).
No novelty claim is made for that variation.

The load-bearing theorem and proof on PDF pages 2, 5 and 6 were
checked against page images produced by the repository renderer.
The arbitrary-pair assertion in the paper's Remark 3.2 is not an
input here; the argument above uses e>=4 and has no need of it.

## Canonical implications

The denominator criterion is a reusable sufficient condition for
Tachikawa II, not a new universal implication or resolution. The
exact-zero-divisor family must not be reported as newly settled.
The regular-Hilbert-vector theorem in claim 76 remains useful without
this denominator or exact-zero-divisor hypothesis. No algebra search,
data/ output, manuscript edit or independent audit was performed.
