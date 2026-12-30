# Source-resolution constraints on cofactor and trace obstructions

Date: 2026-10-24T07:34:46+09:00
Agent: /root/field_reductions
Recorded by: /root; constructing provenance retained.

Constructing agent: /root/field_reductions
Status: proved/agent; not independently audited or owner-checked.

Let A be a split basic finite-dimensional algebra over any field, with
primitive idempotents e_1,...,e_n and radical J. Assume A has finite global
dimension. Use left modules and the simple-row/projective-column Cartan
matrix C. Put Q=C^(-1) and epsilon=det C, so epsilon is either 1 or -1.
For a finite positive multiplicative filtration F with F^1 A=J, write
C_F(q) for the graded Cartan matrix and D_F(q)=det C_F(q).

This note proves two constraints coming from actual finite resolutions.
First, the entire derivative matrix C_F'(1)Q is an alternating matrix of
Rees-homology lengths. Second, a uniform weak sign of the normalized
cofactors on radical support forces restrictive self-Ext inequalities.
Neither result rules out the cofactor exclusion in all finite global
dimensions. No finite-global-dimension algebra excluding every unit
filtration is constructed here.

## 1. Rees torsion from the actual finite simple resolutions

Fix a minimal finite projective resolution of every simple S_i:

    0 -> P_d^(i) -> ... -> P_0^(i) -> S_i -> 0.

Zero terms may be added to use the same d. Every projective generator is
placed in internal degree zero. Let beta_(r,j,i) be the multiplicity of
Ae_j in P_r^(i). Exactness over A gives

    Q_ji=sum_r (-1)^r beta_(r,j,i).                  (1)

Choose an F-adapted Peirce basis x_a of J with weight w_a. Work with the
Rees algebra inside A[t,t^(-1)]

    R_F A = sum_(r in Z) F^r A t^(-r),

where F^r A=A for r<=0, and declare deg t=-1. It is free over k[t],
with basis e_i and x_a t^(-w_a), the latter of degree w_a. Its special
fibre is gr_F A and its generic fibre is A tensor k[t,t^(-1)].

Lift each source differential by its original A-valued matrix entries,
viewed as elements of R_F A of degree zero. This is legitimate because
A is contained in R_F A. In the displayed free basis, an entry x_a is
t^(w_a)(x_a t^(-w_a)), which has degree zero. Compositions still vanish
because they are the original compositions inside A[t,t^(-1)]. Augment
to S_i tensor k[t], on which the radical acts by zero. Denote the resulting
finite augmented complex by L_F^(i).

These are actual maps of finite free k[t]-modules and of Rees projective
modules. They become the exact source resolutions after inverting t.
Consequently every homology module H_r(L_F^(i)) is finite t-primary
torsion over k[t], hence finite-dimensional over k. The augmentation
is surjective, so H_(-1)=0. Also H_d=0: the leftmost kernel is a
submodule of a free k[t]-module and vanishes after inverting t.

Define the matrix of finite Laurent polynomials

    T_F(q)_(j,i)
      =sum_(r=0)^(d-1) (-1)^r
         Hilb_q(e_j H_r(L_F^(i))).                  (2)

Taking Euler Hilbert series in the augmented complexes gives the exact
identity

    C_F(q) Q - I = (1-q^(-1)) T_F(q).               (3)

Indeed the Hilbert series of R_F A e_j is its graded Cartan column
divided by 1-q^(-1), and that of S_i tensor k[t] is its simple column
divided by the same factor. Euler--Poincare is valid degree by degree;
all the complexes are bounded and their graded pieces are finite.

Differentiating (3) at q=1 yields the stronger matrix formula

    C_F'(1) Q = T_F(1).                             (4)

In particular,

    D_F'(1)/epsilon
      =trace T_F(1)
      =sum_i sum_(r=0)^(d-1) (-1)^r
           length_(k[t]) e_i H_r(L_F^(i)).          (5)

Here k[t]-length equals k-dimension because the homology is t-primary.
The sign in (5) uses deg t=-1: the derivative of 1-q^(-1) at 1 is +1.

Thus the cofactor trace is an invariant of finite, explicitly specified
source-resolution defects. No target resolution, target global-dimension
assumption, or identification of an ungraded source syzygy with a graded
target syzygy occurs. Formula (5) also identifies the precise missing
comparison: source finite global dimension makes this a finite alternating
sum, but does not force its positive and negative terms to balance.

## 2. Finite source global dimension does not give a fixed sign

Use the eleven-dimensional source and its actual simple resolutions
supplied by /root and recorded in Claim 96. Its global dimension is
three over every field. The supplied weighted determinant is

    D_F(q)=1+q^r-q^(y+z)+q^(x+u+v)-q^(x+s),
    r>=y+z,  s>=u+v.

Therefore

    D_F'(1)=(r-y-z)-(s-u-v).                        (6)

The two nonnegative multiplication defects are independently variable.
The first derivative can thus be positive, negative, or zero for this
single finite-global-dimension source. This uses the supplied source
formula as input and is not an independent audit of its construction.

Nor does first-derivative vanishing force a determinant-unit filtration.
Set all five arrow weights equal to one and set r=s=3. Both source
products disappear, and

    D_F(q)=1-q^2+2q^3-q^4
          =1-q^2(1-q)^2.

Thus D_F'(1)=0 while D_F(q) is nonconstant. In (5), the diagonal torsion
lengths balance with signs although their internally graded polynomial
contributions do not. This explains exactly why the trace condition is
weaker than the polynomial matching condition.

## 3. The self-Ext constraints of one-sign radical support

Put R=C-I, so R_ij=dim e_i J e_j. The normalized cofactor on this block is

    cof_ij(C)/epsilon=Q_ji.

Multiplying RQ=I-Q and taking the i-th diagonal entry gives

    sum_j R_ij Q_ji = 1-Q_ii.                       (7)

The diagonal term of Q comes from the actual finite simple resolution:

    Q_ii=chi_i:=sum_r (-1)^r dim Ext_A^r(S_i,S_i).

The strong no-loop theorem gives Ext_A^1(S_i,S_i)=0 under the present
finite-projective-dimension hypothesis. Thus, writing

    even_i=sum_(r>=2, r even) dim Ext_A^r(S_i,S_i),
    odd_i =sum_(r>=3, r odd)  dim Ext_A^r(S_i,S_i),

one has chi_i=1+even_i-odd_i.

### Nonnegative normalized cofactors

Suppose Q_ji>=0 whenever R_ij>0. Then (7) implies

    chi_i<=1,    odd_i>=even_i                    for every i.  (8)

If at least one supported Q_ji is nonzero, at least one inequality in
(8) is strict. Hence some simple has higher odd self-extensions.

There is a stronger corner condition. If R_ii>0, then the same support
assumption says chi_i>=0. Equation (7) implies

    (1+R_ii) chi_i <=1.

Since chi_i is an integer and 1+R_ii>=2, this forces

    chi_i=0,    odd_i=even_i+1                    if e_i J e_i!=0.  (9)

In particular every nontrivial projective corner in a finite source
satisfying this sign condition belongs to a simple of projective
dimension at least three.

If every simple has no higher odd self-extension, the only possibility
is Q_ji=0 on every radical-supported block. Thus a genuinely nonzero
nonnegative normalized-cofactor exclusion is impossible in that source
class. This includes global dimension at most two, using the no-loop
theorem. The statement is also meaningful in higher global dimension
under the specified self-Ext vanishing hypothesis.

### Nonpositive normalized cofactors

Suppose Q_ji<=0 whenever R_ij>0. Then (7) implies

    chi_i>=1,    even_i>=odd_i                    for every i.  (10)

Again at least one inequality is strict if some supported coefficient
is nonzero. Moreover R_ii>0 would force chi_i<=0 by the support
assumption, contradicting chi_i>=1. Consequently

    e_i J e_i=0 and End_A(Ae_i)=k                 for every i.  (11)

A finite-global-dimension algebra satisfying a nonzero condition of
this second sign must therefore have all projective endomorphism rings
equal to k, with a strict higher even self-Ext surplus at some simple.
This is a constraint, not a proof that such an algebra cannot exist.

For the proposed determinant-unit route it is natural to apply these
statements after det C=1 is known, when normalized cofactors are the
cofactors themselves. If epsilon=-1, their two signs are interchanged.
No part of this argument assumes or proves the missing Cartan sign.

## 4. A useful convexity fact for the first-derivative target

Any two filtrations F and G on a finite-dimensional vector space have a
simultaneously adapted basis. Applying the usual two-flag decomposition
separately in each Peirce block gives such a radical basis here. Let its
two positive integral weight vectors be f and g. Their multiplication
inequalities hold in that same basis. Therefore, for positive integers
a,b, the weight vector af+bg is again multiplicative and

    D_(af+bg)'(1)=a D_F'(1)+b D_G'(1).               (12)

The reason is that the cofactor matrix is fixed by the ordinary Cartan
matrix and every radical-block total weight is linear in the weights.

Consequently, if the derivative has both signs among positive
multiplicative filtrations, one can construct a filtration with derivative
zero: for integral nonzero values p>0 and -q<0, use q f+p g. A source
with no derivative-zero filtration must have the same strict sign for
every filtration. Claim 96's support-sign condition is sufficient for
this situation, but the converse need not follow from support alone:
the multiplication inequalities may restrict the possible weight vectors.

This reduces the first-derivative existence question to excluding a
uniform strict sign over all multiplicative filtrations. Formula (5)
describes that remaining condition as a uniform sign of a finite
alternating torsion-length trace. The actual finite resolutions supplied
so far do not exclude it universally.

## 5. Literature scope and prior-example attribution

The local catalog was checked and the relevant primary source read:
W. D. Burgess, K. R. Fuller, E. R. Voss and B. Zimmermann-Huisgen,
*The Cartan matrix as an indicator of finite global dimension for
Artinian rings*, Proc. Amer. Math. Soc. 95 (1985), 157--165. Local
page-delimited text:

    references/derived/text/
    burgess-fuller-voss-zimmermann-cartan-indicator-1985.txt.

Remark 10 on p.163 gives the Cartan nilpotence/acyclicity criterion for
radical-square-zero algebras. Example 11 on pp.163--164 gives laws of
finite and infinite global dimension with the same Loewy-three Cartan
matrix. These statements do not provide a general cofactor-sign theorem.

Attribution addendum for the earlier determinant-unit note:
Example 8 on p.162 already supplies its underlying five-dimensional
radical-square-zero algebra with a loop and two opposite arrows, of
Cartan determinant one and infinite global dimension. The weighted
unit grading and explicit walk-pairing proof in the earlier note remain
constructing arguments, but that underlying algebra is a literature
example rather than a new algebra.

The no-loop input is the already catalogued Igusa--Liu--Paquette theorem,
arXiv:1103.5361v1, local TeX

    references/items/arxiv/1103.5361v1/source/arxiv-source.tex,

lines 509--530. It is used only to remove Ext^1 from the self-Euler sums.
The matrix inequalities themselves hold without it, with the full odd
Ext sum beginning in degree one.

Root's eleven-dimensional source and determinant formula are imported
from

    threads/cartan-determinant-proof/notes/
    2026-10-24-071508-singular-determinant-unit-fibres-and-a-cofactor-obstruction.md.

No independent audit of these source results is performed. The new
arguments are the Rees-complex identity (3)--(5), the stated consequences
of (7) for actual self-Ext groups, and the common-basis interpolation
(12). No QPA computation or data output was used.

## Canonical implications

Claim 99 records the actual finite-source Rees-homology identity. The
self-Ext restrictions and derivative interpolation are supporting tools,
not a universal vanishing argument. The attribution addendum identifies
the existing literature source of the earlier five-dimensional algebra.
